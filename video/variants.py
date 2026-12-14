import asyncio, subprocess, sys, os
import numpy as np
import edge_tts
from faster_whisper import WhisperModel

V = ["Pre vuelo logístico C.O.D.", "Prevuelo logístico, C O D.", "El Pre Vuelo Logístico C-O-D.",
     "Pre-vuelo logístico, cé, o, dé.", "Pre-vuelo logístico COD.", "Pre vuelo logístico, ce o de.",
     "Estás quemando presupuesto en zonas sin cobertura."]
os.makedirs("build/var", exist_ok=True)
m = WhisperModel("small", device="cpu", compute_type="int8")

async def go():
    for i, t in enumerate(V):
        p = f"build/var/v{i}.mp3"
        await edge_tts.Communicate(t, "es-EC-LuisNeural", rate="+10%").save(p)
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "s16le", "-ac", "1", "-ar", "16000", "-"],
                             capture_output=True, check=True).stdout
        a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
        segs, _ = m.transcribe(a, language="es")
        print(i, repr(t), "=>", " ".join(s.text for s in segs))
asyncio.run(go())
