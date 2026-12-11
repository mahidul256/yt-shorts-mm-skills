#!/usr/bin/env python3
"""Add a custom plate, prop, SFX, or music track into the shared asset library.

Usage:
  python3 scripts/add_asset.py --type plate /path/to/bg.png --name dark_wood_bg --desc "Dark wood studio top-down"
  python3 scripts/add_asset.py --type prop  /path/to/icon.png --name battery_icon --desc "Li-ion battery cutout"
  python3 scripts/add_asset.py --type sfx   /path/to/whoosh.mp3 --name custom_whoosh
  python3 scripts/add_asset.py --type music /path/to/track.mp3 --name calm_lo_fi
"""
import argparse
import os
import re
import subprocess
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(HERE)
ASSETS = os.path.join(SKILL, "assets")
LIB = os.path.join(ASSETS, "library")
CATALOG = os.path.join(LIB, "CATALOG.md")

sys.path.insert(0, HERE)
import library_preview  # noqa: E402
import mm_audio  # noqa: E402
import prep_plate  # noqa: E402


def _slug(name: str) -> str:
    clean = re.sub(r"[^a-zA-Z0-9_-]+", "_", name.strip()).strip("_").lower()
    if not clean:
        raise ValueError("Invalid asset name.")
    return clean


def _has_transparency(im: Image.Image) -> bool:
    if im.mode != "RGBA":
        return False
    alpha = im.getchannel("A")
    lo, _ = alpha.getextrema()
    return lo < 250


def _append_catalog_row(section_header: str, row: str) -> None:
    if not os.path.exists(CATALOG):
        return
    txt = open(CATALOG, encoding="utf-8").read()
    filename = row.split("`")[1]
    if f"`{filename}`" in txt:
        return
    idx = txt.find(section_header)
    if idx == -1:
        return
    next_sep = txt.find("\n---", idx)
    insert_at = next_sep if next_sep != -1 else len(txt)
    before = txt[:insert_at].rstrip("\n")
    after = txt[insert_at:]
    open(CATALOG, "w", encoding="utf-8").write(f"{before}\n{row}\n{after}")


def add_plate(src: str, name: str, desc: str, width: int, height: int) -> str:
    dst = os.path.join(LIB, "plates", f"{name}.jpg")
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    prep_plate.prep(src, dst, width, height)
    _append_catalog_row("## Plates (", f"| `{name}.jpg` | Custom | {desc or name} | Custom background plate |")
    library_preview.sheet("plates", "_preview_plates.jpg", T=200, cols=5)
    return dst


def add_prop(src: str, name: str, desc: str, tol: float, holes: bool, force_cutout: bool) -> str:
    dst = os.path.join(LIB, "props", f"{name}.png")
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    im = Image.open(src)
    if _has_transparency(im) and not force_cutout:
        im.convert("RGBA").save(dst)
        print(f"Copied transparent RGBA prop -> {dst} ({im.width}x{im.height})")
    else:
        cmd = [sys.executable, os.path.join(HERE, "cutout.py"), src, dst, "--tol", str(tol)]
        if holes:
            cmd.append("--holes")
        subprocess.run(cmd, check=True)
    out_im = Image.open(dst)
    _append_catalog_row(
        "## Props (",
        f"| `{name}.png` | {out_im.width}×{out_im.height} | custom | {desc or name} | Custom prop |",
    )
    library_preview.sheet("props", "_preview_props.jpg")
    return dst


def add_audio(src: str, kind: str, name: str) -> str:
    folder = "sfx" if kind == "sfx" else "music"
    dst = os.path.join(ASSETS, folder, f"{name}.wav")
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    samples = mm_audio.read_audio(src)
    mm_audio.write_wav(dst, samples, sr=mm_audio.SR)
    dur = len(samples) / mm_audio.SR
    print(f"Saved {kind.upper()} 48 kHz WAV ({dur:.2f}s) -> {dst}")
    return dst


def main() -> int:
    parser = argparse.ArgumentParser(description="Add custom images or audio into meanwhile-mayank-style-mobile-AST.")
    parser.add_argument("--type", required=True, choices=["plate", "prop", "sfx", "music"], help="Asset type")
    parser.add_argument("source", help="Path to source image (.png/.jpg/.webp) or audio (.wav/.mp3/.m4a/.ogg)")
    parser.add_argument("--name", help="Target asset name without extension (defaults to source filename)")
    parser.add_argument("--desc", default="", help="Short description for CATALOG.md (plates/props)")
    parser.add_argument("--width", type=int, default=1080, help="Plate width (default 1080)")
    parser.add_argument("--height", type=int, default=1920, help="Plate height (default 1920)")
    parser.add_argument("--tol", type=float, default=28.0, help="Cutout background tolerance for props")
    parser.add_argument("--holes", action="store_true", help="Remove enclosed background holes during prop cutout")
    parser.add_argument("--force-cutout", action="store_true", help="Run cutout even if PNG already has alpha")
    args = parser.parse_args()

    src = os.path.abspath(args.source)
    if not os.path.isfile(src):
        parser.error(f"Source file not found: {src}")

    stem = os.path.splitext(os.path.basename(src))[0]
    name = _slug(args.name or stem)

    if args.type == "plate":
        add_plate(src, name, args.desc, args.width, args.height)
    elif args.type == "prop":
        add_prop(src, name, args.desc, args.tol, args.holes, args.force_cutout)
    else:
        add_audio(src, args.type, name)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
