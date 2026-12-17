#!/usr/bin/env python3
"""Convert WAV files to high-quality MP3 using ffmpeg's LAME encoder.

Requires ffmpeg on the PATH (https://ffmpeg.org). Output goes to the data
folder next to this script.

Get ffmpeg on Windows (either way, then open a NEW terminal so PATH is reloaded):

    winget install --id Gyan.FFmpeg

or download a build from https://www.gyan.dev/ffmpeg/builds/, unzip it and add
its bin folder to the PATH. Check with `ffmpeg -version`, and check the MP3
encoder with `ffmpeg -encoders | findstr libmp3lame`.

Examples:

    python wavtomp3.py song.wav
    python wavtomp3.py recordings/ --bitrate 320
"""

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parent / "data"


def collect_wavs(inputs):
    wavs = []
    for item in inputs:
        path = Path(item)
        if path.is_dir():
            wavs.extend(sorted(path.glob("*.wav")))
        elif path.is_file() and path.suffix.lower() == ".wav":
            wavs.append(path)
        else:
            print(f"skipped (not a .wav file or folder): {path}", file=sys.stderr)
    return wavs


def convert(wav, bitrate):
    DATA_DIR.mkdir(exist_ok=True)
    mp3 = DATA_DIR / f"{wav.stem}.mp3"
    command = [
        "ffmpeg",
        "-n",  # never overwrite an existing MP3
        "-hide_banner",
        "-loglevel", "error",
        "-i", str(wav),
        "-codec:a", "libmp3lame",
        "-b:a", f"{bitrate}k",
        "-compression_level", "0",  # LAME's slowest, highest-quality algorithm
        str(mp3),
    ]
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode != 0:
        print(f"failed: {wav}: {result.stderr.strip()}", file=sys.stderr)
        return False
    print(f"{wav} -> {mp3}")
    return True


def main():
    parser = argparse.ArgumentParser(
        description="Convert WAV files to high-quality MP3 (LAME via ffmpeg)."
    )
    parser.add_argument("inputs", nargs="+", help="WAV files or folders containing WAV files")
    parser.add_argument(
        "-b", "--bitrate", type=int, default=320,
        help="constant bitrate in kbit/s (default: 320, the MP3 maximum)",
    )
    args = parser.parse_args()

    if shutil.which("ffmpeg") is None:
        sys.exit("ffmpeg not found on PATH: install it from https://ffmpeg.org")

    wavs = collect_wavs(args.inputs)
    if not wavs:
        sys.exit("no .wav file to convert")

    failures = sum(not convert(wav, args.bitrate) for wav in wavs)
    sys.exit(1 if failures else 0)


if __name__ == "__main__":
    main()
