"""Add subtle code-synthesized ticks (no copyright) at scene changes; write build/narration_mix.wav."""
import json, os, wave
import numpy as np

B = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build")
TL = json.load(open(os.path.join(B, "timeline.json"), encoding="utf-8"))
with wave.open(os.path.join(B, "narration.wav")) as w:
    sr, ch, n = w.getframerate(), w.getnchannels(), w.getnframes()
    a = np.frombuffer(w.readframes(n), np.int16).astype(np.float32).reshape(-1, ch) / 32768

def tick(f=1800, d=0.045, amp=0.05):
    t = np.arange(int(sr * d)) / sr
    return amp * np.sin(2 * np.pi * f * t) * np.exp(-t * 90)

for s in TL["scenes"][1:]:
    i = int(s["start"] * sr)
    k = tick()
    a[i:i + len(k)] += k[:, None][: len(a) - i]
a = np.clip(a, -1, 1)
with wave.open(os.path.join(B, "narration_mix.wav"), "wb") as w:
    w.setnchannels(ch); w.setsampwidth(2); w.setframerate(sr)
    w.writeframes((a * 32767).astype(np.int16).tobytes())
print("mixed", len(a) / sr)
