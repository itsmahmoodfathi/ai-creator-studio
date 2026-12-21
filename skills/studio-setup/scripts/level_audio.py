#!/usr/bin/env python3
"""Level audio to a loudness target with one gain and a peak limiter.

Use it for GENERATED audio (AI voice, music-free mixes). A recorded human voice is kept as recorded
unless the creator chooses otherwise: levelling is a taste decision, so the skills ask first.

Usage: python3 level_audio.py IN OUT [--lufs -14] [--tp -1.0]
"""
import argparse
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import die, need  # noqa: E402
from measure_audio import measure  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp")
    ap.add_argument("out")
    ap.add_argument("--lufs", type=float, default=-14.0)
    ap.add_argument("--tp", type=float, default=-1.0)
    a = ap.parse_args()
    need("ffmpeg")
    aim = a.tp - 0.7  # room for the small peaks that AAC encoding adds later
    start = measure(a.inp)["integratedLufs"]
    if start is None:
        die("no sound found in the file")
    gain = a.lufs - start
    for _ in range(4):  # the limiter takes a little loudness away, so correct and measure again
        chain = (f"aresample=192000,volume={gain:.2f}dB,alimiter=limit={10 ** (aim / 20):.4f}:attack=2:release=60:level=0,"
                 "aresample=48000")
        q = subprocess.run(["ffmpeg", "-hide_banner", "-y", "-i", a.inp, "-af", chain, "-ar", "48000", a.out],
                           capture_output=True, text=True, encoding="utf-8", errors="replace")
        if q.returncode:
            die(q.stderr[-800:])
        r = measure(a.out)
        if r["integratedLufs"] is None or abs(a.lufs - r["integratedLufs"]) <= 0.2:
            break
        gain += a.lufs - r["integratedLufs"]
    print(f"{a.out}: {r['integratedLufs']} LUFS, true peak {r['truePeakDbtp']} dBTP")
    if r["truePeakDbtp"] is not None and r["truePeakDbtp"] > a.tp + 0.2:
        print("warning: true peak is above target; lower --lufs by 1 and run again", file=sys.stderr)


if __name__ == "__main__":
    main()
