"""Shared helpers for ai-creator-studio scripts. Standard library only; media work goes through ffmpeg."""
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

# Works the same inside a plugin, in a copied skill folder and in a downloaded zip.
PLUGIN_ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = PLUGIN_ROOT / "templates"


# Windows consoles often default to a code page that cannot print Arabic or arrows.
for _stream in (sys.stdout, sys.stderr):
    if hasattr(_stream, "reconfigure"):
        _stream.reconfigure(encoding="utf-8", errors="replace")


def has_captions_filter(ffmpeg):
    """Burning captions and covers needs an ffmpeg built with libass (the 'ass' filter)."""
    try:
        out = subprocess.run([str(ffmpeg), "-hide_banner", "-filters"], capture_output=True, text=True,
                             encoding="utf-8", errors="replace").stdout
    except OSError:
        return False
    return re.search(r"^\s*\S+\s+ass\s", out, re.M) is not None


def pick_ffmpeg():
    """Prefer an ffmpeg that can burn captions. Homebrew's plain ffmpeg cannot; ffmpeg-full can, but it is
    installed outside PATH, so look for it. STUDIO_FFMPEG_DIR overrides the search."""
    dirs = [os.environ.get("STUDIO_FFMPEG_DIR"), os.path.dirname(shutil.which("ffmpeg") or ""),
            "/opt/homebrew/opt/ffmpeg-full/bin", "/usr/local/opt/ffmpeg-full/bin",
            "/home/linuxbrew/.linuxbrew/opt/ffmpeg-full/bin"]
    for d in filter(None, dirs):
        exe = shutil.which("ffmpeg", path=d)
        if exe and has_captions_filter(exe):
            os.environ["PATH"] = d + os.pathsep + os.environ.get("PATH", "")
            return True
    return False


CAPTIONS_OK = pick_ffmpeg()
CAPTIONS_FIX = ("this ffmpeg cannot burn captions (it was built without libass). Fix: macOS: brew install ffmpeg-full | "
                "Windows: winget install Gyan.FFmpeg | Linux: sudo apt install ffmpeg. Then run this again.")


def find_browser():
    """Chrome, Edge, Chromium or Brave already on this computer, for HTML to PNG without installing anything."""
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "chrome", "msedge"):
        if shutil.which(name):
            return shutil.which(name)
    spots = [f"/Applications/{a}.app/Contents/MacOS/{a}" for a in ("Google Chrome", "Microsoft Edge", "Chromium", "Brave Browser")]
    for base in filter(None, (os.environ.get(k) for k in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"))):
        spots += [os.path.join(base, "Google", "Chrome", "Application", "chrome.exe"),
                  os.path.join(base, "Microsoft", "Edge", "Application", "msedge.exe")]
    return next((s for s in spots if os.path.isfile(s)), None)


def die(msg, code=1):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(code)


def need(tool):
    if shutil.which(tool) is None:
        die(f"'{tool}' is not installed. Run scripts/doctor.py to see how to install it.")


def run(cmd, capture=True, cwd=None):
    """Run a command list. Returns CompletedProcess; raises a readable error on failure."""
    p = subprocess.run(cmd, capture_output=capture, text=True, encoding="utf-8", errors="replace", cwd=cwd)
    if p.returncode != 0:
        tail = (p.stderr or "")[-1500:]
        die(f"command failed: {' '.join(map(str, cmd[:6]))} ...\n{tail}")
    return p


def find_project(start=None):
    """Walk up from start (or cwd) to the folder that holds studio/brand.json."""
    here = Path(start or os.getcwd()).resolve()
    for d in [here, *here.parents]:
        if (d / "studio" / "brand.json").is_file():
            return d
    return None


def load_brand(project=None, explicit=None):
    """Load the user's brand.json. Falls back to the neutral sample so scripts still run."""
    if explicit:
        return json.loads(Path(explicit).read_text(encoding="utf-8"))
    proj = find_project(project)
    if proj:
        return json.loads((proj / "studio" / "brand.json").read_text(encoding="utf-8"))
    print("note: no studio/brand.json found, using the neutral sample brand", file=sys.stderr)
    return json.loads((TEMPLATES / "project" / "studio" / "brand.json").read_text(encoding="utf-8"))


def probe(path):
    need("ffprobe")
    out = run(["ffprobe", "-v", "error", "-show_format", "-show_streams", "-of", "json", str(path)]).stdout
    return json.loads(out)


def duration(path):
    return float(probe(path)["format"]["duration"])


def has_video(path):
    return any(s.get("codec_type") == "video" and s.get("disposition", {}).get("attached_pic", 0) == 0
               for s in probe(path)["streams"])


def next_version_dir(base, prefix="v"):
    """posts/x/out/v001, v002 ... never overwrite an earlier render."""
    base = Path(base)
    base.mkdir(parents=True, exist_ok=True)
    n = 1
    while (base / f"{prefix}{n:03d}").exists():
        n += 1
    d = base / f"{prefix}{n:03d}"
    d.mkdir()
    return d


def hex_to_rgb(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def ass_color(h, alpha=0):
    """#RRGGBB -> ASS &HAABBGGRR."""
    r, g, b = hex_to_rgb(h)
    return f"&H{alpha:02X}{b:02X}{g:02X}{r:02X}"


RTL_LETTERS = re.compile("[\u0590-\u08FF\uFB1D-\uFDFF\uFE70-\uFEFC]")


def ass_rows(rows, brand):
    """Caption rows as one .ass text. libass reads every row left to right unless told otherwise, which puts an Arabic
    full stop on the wrong side and flips a row that starts with an English word, so each row carries its direction."""
    if brand.get("direction") == "rtl" and RTL_LETTERS.search(" ".join(rows)):
        rows = [f"\u202B{r}\u202C" for r in rows]
    return r"\N".join(rows)
