#!/usr/bin/env python3
"""Render a finished vertical (or 16:9) video with ffmpeg only: no editor, no Remotion needed.

Inputs (one of):
  --audio voice.wav           voice-only video: the voice as a waveform that fills while it plays, on the brand
                              background (or --background image/video; --no-wave leaves the waveform out)
  --video take.mov            camera take, centre-cropped to the frame
Plus:
  --ass captions.ass          from captions.py (optional)
  --cover "Six word hook"     designed cover text on frame 0, inside the opening (never a prepended frame)
  --cover-seconds 2.5         how long the cover title stays
  --handle                    show the brand handle small in a corner the whole video
  --long                      16:9 using brand video.longWidth x longHeight
Output: OUTDIR/vNNN/final.mp4 and thumbnail-frame0.png (the exact first frame). Earlier versions are kept.

Usage: python3 render_reel.py --audio media/voice.wav --ass out/captions.ass --cover "Hook" --out posts/001-x/out
"""
import argparse
import array
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import CAPTIONS_FIX, CAPTIONS_OK, ass_color, ass_rows, die, duration, load_brand, need, next_version_dir, run  # noqa: E402


def wrap(text, width):
    """Break a cover hook into short lines of whole words, as even as possible."""
    def fill(limit):
        lines = []
        for word in text.split():
            if lines and len(lines[-1]) + 1 + len(word) <= limit:
                lines[-1] += " " + word
            else:
                lines.append(word)
        return lines
    best = fill(width)
    for narrower in range(width - 1, 0, -1):
        lines = fill(narrower)
        if len(lines) > len(best):
            break
        best = lines
    return best


def mix(a, b, share):
    """A colour between two hex colours."""
    return "#" + "".join(f"{round(int(a[k:k + 2], 16) * (1 - share) + int(b[k:k + 2], 16) * share):02X}" for k in (1, 3, 5))


def wave_events(audio, brand, W, H, dur, stamp, bars=48):
    """The real waveform as bars; each bar changes colour when the voice reaches it."""
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", audio, "-ac", "1", "-ar", "8000", "-f", "s16le", "-"],
                         capture_output=True, check=True).stdout
    pcm = array.array("h", raw[: len(raw) // 2 * 2])
    if sys.byteorder == "big":
        pcm.byteswap()
    step = max(1, len(pcm) // bars)
    level = [(sum(x * x for x in pcm[i * step:(i + 1) * step]) / step) ** 0.5 for i in range(bars)]
    top = max(level) or 1
    span, tall, mid = W * 0.8, H * 0.13, H * (0.43 if H > W else 0.5)
    slot = span / bars
    rtl = brand.get("direction") == "rtl"
    c = brand["colors"]
    rest, played = (f"&H{ass_color(x)[-6:]}&" for x in (mix(c["background"], c["muted"], 0.35), c["accent"]))
    out = []
    for i, v in enumerate(level):
        h = max(slot * 0.6, tall * v / top)
        x = (W - span) / 2 + slot * (bars - 1 - i if rtl else i)
        at = int(1000 * dur * i / bars)
        box = f"m 0 0 l {slot * 0.6:.0f} 0 {slot * 0.6:.0f} {h:.0f} 0 {h:.0f}"
        out.append(f"Dialogue: 0,{stamp(0)},{stamp(dur)},Handle,,0,0,0,,{{\\an7\\pos({x:.0f},{mid - h / 2:.0f})\\bord0\\shad0"
                   f"\\1c{rest}\\t({at},{at + 120},\\1c{played})\\p1}}{box}")
    return out


def overlay_ass(brand, W, H, base_ass, cover, cover_s, handle, dur, wave=None):
    c = brand["colors"]
    f = brand.get("fonts", {})
    vertical = H > W
    title_size = int((124 if vertical else 100) * (H / (1920 if vertical else 1080)))
    handle_size = int(34 * (H / (1920 if vertical else 1080)))
    styles = [
        f"Style: Cover,{f.get('heading','Sans')},{title_size},{ass_color(c['text'])},{ass_color(c['highlight'])},"
        f"{ass_color(c['background'])},{ass_color(c['background'],0x40)},1,0,0,0,100,100,0,0,3,18,0,8,"
        f"{int(W*0.08)},{int(W*0.08)},{int(H*(0.17 if vertical else 0.12))},1",
        f"Style: Handle,{f.get('body','Sans')},{handle_size},{ass_color(c['muted'])},{ass_color(c['muted'])},"
        f"{ass_color(c['background'])},{ass_color(c['background'],0x80)},0,0,0,0,100,100,0,0,1,2,0,7,"
        f"{int(W*0.06)},{int(W*0.06)},{int(H*(0.06 if vertical else 0.05))},1",
    ]

    def t(x):
        cs = int(round(x * 100))
        h, cs = divmod(cs, 360000)
        m, cs = divmod(cs, 6000)
        s, cs = divmod(cs, 100)
        return f"{h}:{m:02d}:{s:02d}.{cs:02d}"
    events = wave_events(wave, brand, W, H, dur, t) if wave else []
    if cover:
        cover = cover.replace("{", "(").replace("}", ")").replace("\n", " ")
        cover = ass_rows(wrap(cover, 15 if vertical else 30), brand)
        events.append(f"Dialogue: 1,{t(0)},{t(cover_s)},Cover,,0,0,0,,{{\\fad(0,250)}}{cover}")
    if handle and brand.get("handle"):
        events.append(f"Dialogue: 1,{t(0)},{t(dur)},Handle,,0,0,0,,{brand['handle']}")
    if base_ass:
        txt = Path(base_ass).read_text(encoding="utf-8")
        head, _, ev = txt.partition("[Events]")
        style_lines = "\n".join(styles)
        head = head.replace("[V4+ Styles]\n", "[V4+ Styles]\n", 1)
        head = head.rstrip() + "\n" + style_lines + "\n\n"
        return head + "[Events]" + ev.rstrip() + "\n" + "\n".join(events) + "\n"
    return f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
{chr(10).join(styles)}

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
{chr(10).join(events)}
"""


def main():
    ap = argparse.ArgumentParser()
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--audio")
    src.add_argument("--video")
    ap.add_argument("--background", help="image or video behind a voice-only render")
    ap.add_argument("--no-wave", action="store_true", help="voice-only render without the waveform")
    ap.add_argument("--ass")
    ap.add_argument("--cover")
    ap.add_argument("--cover-seconds", type=float, default=2.5)
    ap.add_argument("--handle", action="store_true")
    ap.add_argument("--long", action="store_true")
    ap.add_argument("--brand")
    ap.add_argument("--out", required=True, help="folder that receives vNNN/")
    ap.add_argument("--crf", type=int, default=18)
    a = ap.parse_args()
    need("ffmpeg")
    wave = bool(a.audio and not a.background and not a.no_wave)
    wants_text = bool(a.ass or a.cover or a.handle or wave)
    if wants_text and not CAPTIONS_OK:
        die(CAPTIONS_FIX)
    brand = load_brand(explicit=a.brand)
    v = brand["video"]
    W, H = (v["longWidth"], v["longHeight"]) if a.long else (v["width"], v["height"])
    fps = v.get("fps", 30)
    main_in = str(Path(a.audio or a.video).resolve())
    dur = duration(main_in)
    outdir = next_version_dir(a.out).resolve()
    tmp = Path(tempfile.mkdtemp())
    ass_path = tmp / "overlay.ass"
    ass_path.write_text(overlay_ass(brand, W, H, a.ass, a.cover, a.cover_seconds, a.handle, dur,
                                    main_in if wave else None), encoding="utf-8")
    # ffmpeg runs inside tmp and gets a bare file name, so no drive letter, space or quote needs escaping
    burn = ",ass=overlay.ass" if wants_text else ""
    fit = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={fps}"
    cmd = ["ffmpeg", "-hide_banner", "-y"]
    if a.video:
        cmd += ["-i", main_in]
        vf = f"[0:v]{fit}{burn}[v]"
        amap = "0:a?"
    else:
        if a.background:
            is_img = Path(a.background).suffix.lower() in {".png", ".jpg", ".jpeg", ".webp"}
            cmd += (["-loop", "1"] if is_img else ["-stream_loop", "-1"]) + ["-i", str(Path(a.background).resolve())]
        else:
            cmd += ["-f", "lavfi", "-i", f"color=c={brand['colors']['background']}:s={W}x{H}:r={fps}"]
        cmd += ["-i", main_in]
        vf = f"[0:v]{fit}{burn}[v]"
        amap = "1:a"
    cmd += ["-filter_complex", vf, "-map", "[v]", "-map", amap, "-t", f"{dur:.3f}",
            "-c:v", "libx264", "-preset", "medium", "-crf", str(a.crf), "-pix_fmt", "yuv420p",
            "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", str(outdir / "final.mp4")]
    run(cmd, cwd=tmp)
    run(["ffmpeg", "-hide_banner", "-y", "-i", str(outdir / "final.mp4"), "-frames:v", "1",
         str(outdir / "thumbnail-frame0.png")])
    shutil.copy(ass_path, outdir / "overlay.ass")
    shutil.rmtree(tmp, ignore_errors=True)
    (outdir / "render.json").write_text(json.dumps({k: getattr(a, k) for k in vars(a)} | {"size": f"{W}x{H}"},
                                                   indent=2), encoding="utf-8")
    print(outdir / "final.mp4")


if __name__ == "__main__":
    main()
