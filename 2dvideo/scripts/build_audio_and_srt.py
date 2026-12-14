#!/usr/bin/env python3
"""Combine speech segments, build verbatim SRT/timing JSON, and generate RMS data."""
import json
import os
import subprocess
import sys
from pathlib import Path
from pydub import AudioSegment
from pydub.silence import detect_leading_silence


def fmt_srt_time(ms: float) -> str:
    total_ms = max(0, int(round(ms)))
    hours, rem = divmod(total_ms, 3_600_000)
    minutes, rem = divmod(rem, 60_000)
    seconds, millis = divmod(rem, 1_000)
    return f"{hours:02d}:{minutes:02d}:{seconds:02d},{millis:03d}"


def trim_silence(seg: AudioSegment, silence_thresh: float = -42.0, pad_ms: int = 40) -> AudioSegment:
    if len(seg) == 0:
        return seg
    lead = detect_leading_silence(seg, silence_threshold=silence_thresh)
    trail = detect_leading_silence(seg.reverse(), silence_threshold=silence_thresh)
    start = max(0, lead - pad_ms)
    end = min(len(seg), len(seg) - trail + pad_ms)
    return seg[start:end] if end > start else seg


def ensure_parent(path: str) -> None:
    Path(path).expanduser().resolve().parent.mkdir(parents=True, exist_ok=True)


def main() -> None:
    if len(sys.argv) != 6:
        raise SystemExit(
            "Usage: build_audio_and_srt.py <manifest.json> <out_voice.mp3> "
            "<out.srt> <out_rms.json> <out_timing.json>"
        )

    manifest_path, out_mp3, out_srt, out_rms, out_timing = sys.argv[1:6]
    with open(manifest_path, "r", encoding="utf-8") as f:
        manifest = json.load(f)

    segments = manifest.get("segments")
    if not isinstance(segments, list) or not segments:
        raise ValueError("manifest.json must contain a non-empty 'segments' array")

    combined = AudioSegment.silent(duration=250)
    cursor_ms = 250.0
    srt_lines, caps, speak = [], [], {}

    for idx, item in enumerate(segments, start=1):
        for key in ("audio_path", "caption"):
            if key not in item:
                raise ValueError(f"Segment {idx} is missing required field: {key}")
        wav_path = item["audio_path"]
        if not os.path.isfile(wav_path):
            raise FileNotFoundError(f"Missing audio file for segment {idx}: {wav_path}")

        seg = trim_silence(AudioSegment.from_file(wav_path))
        if len(seg) <= 0:
            raise ValueError(f"Audio segment {idx} is empty after decoding")
        start_ms = cursor_ms
        end_ms = start_ms + float(len(seg))
        combined += seg

        pause_ms = max(0, float(item.get("pause_after_ms", 350)))
        combined += AudioSegment.silent(duration=int(pause_ms))
        cursor_ms = end_ms + pause_ms

        raw_text = str(item["caption"])
        clean_text = raw_text.replace("{", "").replace("}", "")
        srt_lines.append(
            f"{idx}\n{fmt_srt_time(start_ms)} --> {fmt_srt_time(end_ms)}\n{clean_text}\n"
        )
        cap = {"s": round(start_ms / 1000, 3), "e": round(end_ms / 1000, 3), "t": raw_text}
        if item.get("who_label"):
            cap["who"] = item["who_label"]
        caps.append(cap)

        speaker = item.get("speaker_key")
        if speaker:
            speak.setdefault(speaker, []).append(
                [round(start_ms / 1000, 3), round(end_ms / 1000, 3)]
            )

    combined += AudioSegment.silent(duration=650)
    total_sec = round(len(combined) / 1000, 3)

    for path in (out_mp3, out_srt, out_rms, out_timing):
        ensure_parent(path)

    combined.export(out_mp3, format="mp3", bitrate="192k")
    with open(out_srt, "w", encoding="utf-8", newline="") as f:
        f.write("\n".join(srt_lines))

    timing = {"total_seconds": total_sec, "fps": 30, "caps": caps, "speak": speak}
    with open(out_timing, "w", encoding="utf-8") as f:
        json.dump(timing, f, ensure_ascii=False, indent=2)

    make_rms = Path(__file__).with_name("make_rms.py")
    if not make_rms.is_file():
        raise FileNotFoundError(f"RMS helper not found: {make_rms}")
    subprocess.run([sys.executable, str(make_rms), out_mp3, out_rms], check=True)
    print(f"OK: {out_mp3} ({total_sec}s), {out_srt} ({len(caps)} captions), {out_rms}")


if __name__ == "__main__":
    main()
