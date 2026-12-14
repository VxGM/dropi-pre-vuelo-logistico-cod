"""Generate per-cue TTS clips, assemble narration.wav and timeline.json."""
import asyncio, json, os, subprocess, sys
import edge_tts
sys.path.insert(0, os.path.dirname(__file__))
from script import SCENES, VOICE, RATE, GAP

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "build", "audio")
os.makedirs(OUT, exist_ok=True)
SR = 48000


def dur(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "csv=p=0", path], capture_output=True, text=True)
    return float(r.stdout.strip())


async def synth(text, path):
    await edge_tts.Communicate(text, VOICE, rate=RATE).save(path)


async def main():
    clips = []
    for s in SCENES:
        for i, (_, spoken) in enumerate(s["cues"]):
            mp3 = os.path.join(OUT, f"{s['id']}_{i}.mp3")
            wav = mp3[:-4] + ".wav"
            if not os.path.exists(wav) or "--force" in sys.argv:
                await synth(spoken, mp3)
                # trim leading/trailing silence, normalize to mono 48k
                subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mp3, "-af",
                                "silenceremove=start_periods=1:start_threshold=-50dB,areverse,"
                                "silenceremove=start_periods=1:start_threshold=-50dB,areverse",
                                "-ar", str(SR), "-ac", "1", wav], check=True)
            clips.append(wav)

    # Build timeline
    t = 0.0
    timeline = {"scenes": [], "cues": []}
    concat = []
    k = 0
    for s in SCENES:
        start = t
        t += s["lead"]
        concat.append(("sil", s["lead"]))
        for i, (disp, _) in enumerate(s["cues"]):
            d = dur(clips[k]); k += 1
            timeline["cues"].append({"scene": s["id"], "start": round(t, 3), "end": round(t + d, 3), "text": disp})
            concat.append(("clip", clips[k - 1]))
            t += d
            if i < len(s["cues"]) - 1:
                concat.append(("sil", GAP)); t += GAP
        t += s["tail"]
        concat.append(("sil", s["tail"]))
        timeline["scenes"].append({"id": s["id"], "start": round(start, 3), "end": round(t, 3)})
    timeline["duration"] = round(t, 3)

    # Assemble audio with ffmpeg concat of silence + clips
    inputs, filters = [], []
    for n, (kind, v) in enumerate(concat):
        if kind == "sil":
            inputs += ["-f", "lavfi", "-t", f"{v:.3f}", "-i", f"anullsrc=r={SR}:cl=mono"]
        else:
            inputs += ["-i", v]
        filters.append(f"[{n}:a]")
    fc = "".join(filters) + f"concat=n={len(concat)}:v=0:a=1,loudnorm=I=-16:TP=-1.5:LRA=7,aresample={SR}[a]"
    subprocess.run(["ffmpeg", "-y", "-v", "error", *inputs, "-filter_complex", fc, "-map", "[a]",
                    "-ar", str(SR), "-ac", "2", os.path.join(HERE, "build", "narration.wav")], check=True)
    with open(os.path.join(HERE, "build", "timeline.json"), "w", encoding="utf-8") as f:
        json.dump(timeline, f, ensure_ascii=False, indent=1)
    for sc in timeline["scenes"]:
        print(sc)
    print("TOTAL", timeline["duration"], "audio", dur(os.path.join(HERE, "build", "narration.wav")))

asyncio.run(main())
