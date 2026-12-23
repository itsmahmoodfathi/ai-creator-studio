#!/usr/bin/env python3
"""Test every script on synthetic media (tones and colour bars). Works on Windows, macOS and Linux.
Usage: python3 tests/run_tests.py      Needs ffmpeg. Leaves nothing behind.
The independent parts run at the same time, two at a time.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KIT = ROOT / "skills" / "studio-setup"
S = KIT / "scripts"
sys.path.insert(0, str(S))
import _common  # noqa: E402  (also picks an ffmpeg that can burn captions)


def py(script, *args, cwd, ok=(0,)):
    p = subprocess.run([sys.executable, str(S / script), *map(str, args)], cwd=cwd, capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    if p.returncode not in ok:
        raise AssertionError(f"{script} {args}: exit {p.returncode}\n{p.stdout[-600:]}\n{p.stderr[-1200:]}")
    return p.stdout.strip()


def ff(*args, cwd):
    subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, args)], check=True, cwd=cwd)


def test_setup(t):
    studio = t / "my studio"  # a space in the path, on purpose
    py("new_studio.py", studio, cwd=t)
    for f in ("AGENTS.md", "CLAUDE.md", "HANDOFF.md", "studio/brand.json", ".gemini/settings.json"):
        assert (studio / f).is_file(), f
    (studio / "HANDOFF.md").write_text("mine", encoding="utf-8")
    py("new_studio.py", studio, cwd=t)
    assert (studio / "HANDOFF.md").read_text(encoding="utf-8") == "mine", "setup overwrote a file"
    py("doctor.py", cwd=studio)
    py("contrast.py", cwd=studio)
    assert "PASS" in py("contrast.py", "#FFFFFF", "#121212", cwd=studio)


def voice_post(t, title, script, direction):
    studio = Path(py("new_studio.py", t / "my studio", cwd=t).rsplit("  (", 1)[0])
    brand = json.loads((studio / "studio/brand.json").read_text(encoding="utf-8"))
    brand["direction"] = direction
    (studio / "studio/brand.json").write_text(json.dumps(brand, ensure_ascii=False), encoding="utf-8")
    post = Path(py("new_post.py", title, cwd=studio))
    (post / "script.txt").write_text(script, encoding="utf-8")
    # 4 "spoken" lines: 4 tones with 0.6 s of silence between them
    ff("-f", "lavfi", "-i", "sine=f=220:d=8.2", "-af", "volume=-12dB,volume=0:enable='between(mod(t,2.2),1.6,2.2)'",
       "-ar", "48000", post / "media/voice.wav", cwd=t)
    return studio, post


def test_voice(t):
    studio, post = voice_post(t, "Test post", (KIT / "templates/post/script.txt").read_text(encoding="utf-8"), "ltr")
    m = json.loads(py("measure_audio.py", post / "media/voice.wav", "--json", cwd=studio))
    assert m["integratedLufs"] is not None
    py("level_audio.py", post / "media/voice.wav", post / "media/voice-14.wav", "--lufs", "-14", cwd=studio)
    py("transcribe.py", post / "media/voice-14.wav", post / "words.json", "--script", post / "script.txt", "--force-script", cwd=studio)
    lines = json.loads((post / "words.json").read_text(encoding="utf-8"))["lines"]
    assert [round(x["start"], 1) for x in lines] == [0.0, 2.2, 4.4, 6.6], lines
    py("captions.py", post / "words.json", post / "out", cwd=studio)
    video = Path(py("render_reel.py", "--audio", post / "media/voice-14.wav", "--ass", post / "out/captions.ass",
                    "--cover", "Don't {break}: a hook", "--handle", "--out", post / "out", cwd=studio))
    py("final_check.py", video, "--expect", "1080x1920", "--lufs", "-14", cwd=studio)
    py("frames.py", video, t / "frames", "--count", "4", cwd=studio)
    assert (t / "frames/contact-sheet.png").is_file()
    py("safezone.py", video.parent / "thumbnail-frame0.png", t / "sz.png", cwd=studio)
    # frame 0 must show the cover text: a plain background compresses to almost nothing
    assert (video.parent / "thumbnail-frame0.png").stat().st_size > 20000, "no cover text on frame 0"
    py("trim_silence.py", post / "media/voice.wav", "--apply", t / "trimmed.wav", cwd=studio)
    assert _common.duration(t / "trimmed.wav") < _common.duration(post / "media/voice.wav") - 0.5
    copy = json.loads((post / "copy.json").read_text(encoding="utf-8"))
    copy.update(shared="Sample post text.", title="Sample title", hashtags=["ai", "tips"], cta="Follow for more")
    (post / "copy.json").write_text(json.dumps(copy), encoding="utf-8")
    out = Path(py("pack.py", post, "--media", video, cwd=studio).splitlines()[0])
    assert (out / "CHECKLIST.md").is_file() and "Sample title" in (out / "youtube.txt").read_text(encoding="utf-8")
    py("pack.py", post, "--published", "2026-01-01 20:00", cwd=studio)
    assert (studio / "studio/post-log.csv").is_file()


def test_arabic(t):
    script = "أول سطر في الفيديو\n\nالسطر التاني فيه Power BI\n\nClaude بيكتب الكابشن.\n\nتابعني للمزيد\n"
    studio, post = voice_post(t, "أول بوست", script, "rtl")
    py("transcribe.py", post / "media/voice.wav", post / "words.json", "--script", post / "script.txt", "--force-script", cwd=studio)
    py("captions.py", post / "words.json", post / "out", "--mode", "highlight", cwd=studio)
    ass = (post / "out/captions.ass").read_text(encoding="utf-8")
    assert "Power" in ass and r"{\c" not in ass, "right-to-left captions must stay one colour"
    assert "\u202BClaude بيكتب الكابشن.\u202C" in ass, "a right-to-left row must carry its direction"
    py("render_reel.py", "--audio", post / "media/voice.wav", "--ass", post / "out/captions.ass", "--cover", "Claude كتب ده",
       "--no-wave", "--out", post / "out", cwd=studio)
    assert "\u202BClaude" in (post / "out/v001/overlay.ass").read_text(encoding="utf-8"), "cover has no direction"
    (post / "slides.json").write_text(json.dumps({"slides": [{"kind": "cta", "title": "تابعني."}]}), encoding="utf-8")
    py("carousel.py", post / "slides.json", post / "cta", cwd=studio, ok=(0, 2))
    page = (post / "cta/carousel-v001/slide-01.html").read_text(encoding="utf-8")
    assert "<bdi dir='ltr'>@" in page, "the handle must keep its own order on a right-to-left slide"


def test_long_and_clips(t):
    ff("-f", "lavfi", "-i", "testsrc2=s=1920x1080:r=30:d=4", "-f", "lavfi", "-i", "sine=f=330:d=4", "-shortest",
       "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-c:a", "aac", "long.mp4", cwd=t)
    py("cut_clip.py", "long.mp4", "0:01", "0:03", "clip.mp4", "--mode", "blur", cwd=t)
    py("cut_clip.py", "long.mp4", "1", "2", "crop.mp4", "--x", "0.3", cwd=t)
    py("render_reel.py", "--video", "clip.mp4", "--cover", "Clip hook", "--out", "clips", cwd=t)
    py("render_reel.py", "--video", "long.mp4", "--long", "--out", "longout", cwd=t)
    assert (t / "longout/v001/final.mp4").is_file()


def test_carousel(t):
    shutil.copy(KIT / "templates/carousel/slides.json", t)
    code_ok = (0,) if _common.find_browser() else (0, 2)
    py("carousel.py", "slides.json", "out", cwd=t, ok=code_ok)
    if code_ok == (0,):
        png = t / "out/carousel-v001/slide-01.png"
        v = [s for s in _common.probe(png)["streams"] if s["codec_type"] == "video"][0]
        assert (v["width"], v["height"]) == (1080, 1350) and (t / "out/carousel-v001/carousel.pdf").is_file()
    tpl = (KIT / "templates/carousel/slide.html").read_text(encoding="utf-8")
    (t / "slide.html").write_text(tpl.replace("<body>", "<body><!-- my own design -->"), encoding="utf-8")
    py("carousel.py", "slides.json", "out", cwd=t, ok=code_ok)
    assert "my own design" in (t / "out/carousel-v002/slide-01.html").read_text(encoding="utf-8"), "own slide.html ignored"


def run(fn):
    t = Path(tempfile.mkdtemp())
    try:
        fn(t)
        return fn.__name__, None
    except Exception as e:  # noqa: BLE001  report every part, not only the first failure
        return fn.__name__, f"{type(e).__name__}: {e}"
    finally:
        shutil.rmtree(t, ignore_errors=True)


def main():
    if not _common.CAPTIONS_OK:
        print("FAIL", _common.CAPTIONS_FIX)
        return 1
    with ThreadPoolExecutor(min(2, os.cpu_count() or 1)) as ex:
        results = list(ex.map(run, [test_voice, test_setup, test_arabic, test_long_and_clips, test_carousel]))
    for name, err in results:
        print("ok  " if err is None else "FAIL", name, err or "")
    return 1 if any(e for _, e in results) else 0


if __name__ == "__main__":
    sys.exit(main())
