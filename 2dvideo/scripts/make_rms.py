#!/usr/bin/env python3
"""Extract normalized 30-fps RMS envelope from an audio file using FFmpeg."""
import json
import subprocess
import sys
from pathlib import Path
import numpy as np

if len(sys.argv) != 3:
    raise SystemExit("Usage: make_rms.py <input_audio> <output_json>")

src, out = sys.argv[1:3]
cmd = ["ffmpeg", "-v", "error", "-i", src, "-ac", "1", "-ar", "30000", "-f", "f32le", "-"]
raw = subprocess.run(cmd, capture_output=True, check=True).stdout
audio = np.frombuffer(raw, dtype=np.float32)
if audio.size == 0:
    raise ValueError(f"No decoded audio samples in {src}")

# At 30 kHz, 1,000 samples represent one 30-fps frame.
usable = (audio.size // 1000) * 1000
if usable == 0:
    rms = np.array([float(np.sqrt(np.mean(audio.astype(np.float64) ** 2)))])
else:
    frames = audio[:usable].reshape(-1, 1000).astype(np.float64)
    rms = np.sqrt(np.mean(frames * frames, axis=1))
peak = float(rms.max()) if rms.size else 0.0
if peak > 1e-12:
    rms = rms / peak
else:
    rms = np.zeros_like(rms)

Path(out).expanduser().resolve().parent.mkdir(parents=True, exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    json.dump([round(float(x), 4) for x in rms], f)
print(f"{len(rms)} frames written to {out}")
