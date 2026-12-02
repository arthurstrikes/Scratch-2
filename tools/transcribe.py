"""Local speech-to-text for any video or audio file (Hindi, English, Hinglish).

Usage:  python3 tools/transcribe.py <path-to-video> [model]
Model defaults to "turbo" (about 1.6 GB, downloaded once per container).
Audio never leaves the machine. Needs: pip install faster-whisper, ffmpeg.
"""
import subprocess
import sys

import numpy as np
from faster_whisper import WhisperModel


def main() -> None:
    src = sys.argv[1]
    model_name = sys.argv[2] if len(sys.argv) > 2 else "turbo"
    # Decode with ffmpeg ourselves: faster-whisper's own decoder breaks on newer PyAV.
    raw = subprocess.run(
        ["ffmpeg", "-loglevel", "error", "-i", src, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
        check=True, capture_output=True,
    ).stdout
    audio = np.frombuffer(raw, dtype=np.int16).astype(np.float32) / 32768
    model = WhisperModel(model_name, device="cpu", compute_type="int8")
    segments, info = model.transcribe(audio, beam_size=5, vad_filter=True)
    print(f"# language={info.language} confidence={info.language_probability:.2f}")
    for s in segments:
        print(f"[{int(s.start // 60):02d}:{s.start % 60:04.1f}] {s.text.strip()}")


if __name__ == "__main__":
    main()
