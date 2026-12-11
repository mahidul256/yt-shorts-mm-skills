#!/usr/bin/env python3
"""Start a new reel from a starter template (`starter` or `bangla`), the demo coin, and the four planning
templates (SCRIPT, BEAT_SHEET, IMAGES_NEEDED, PROGRESS).

Usage:  python3 scripts/new_reel.py TARGET_DIR [DURATION_SECONDS] [--template bangla|starter]
Then:   put the voice-over in TARGET_DIR/assets/audio/ and follow SKILL.md "Workflow".
Never overwrites: each attempt is a new folder (_v1, _v2 ...).
"""
import argparse
import os
import shutil
import sys

SKILL = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def main(a):
    parser = argparse.ArgumentParser(description="Create a new Meanwhile Mayank style reel workspace.")
    parser.add_argument("target_dir", help="Target directory for the new reel (e.g. mm_reels/my_topic_v1)")
    parser.add_argument("duration", nargs="?", type=float, default=10.0, help="Duration in seconds (default 10.0)")
    parser.add_argument(
        "-t",
        "--template",
        choices=["starter", "bangla"],
        default="bangla",
        help="Reel template to use (default: bangla)",
    )
    args = parser.parse_args(a)

    T = os.path.abspath(args.target_dir)
    D = args.duration
    if os.path.exists(os.path.join(T, "reel.py")):
        print(f"{T}/reel.py exists: not overwriting. Pick a new folder (_vN).")
        return 1
    for sub in ("assets/img", "assets/audio", "assets/images_in", "out"):
        os.makedirs(os.path.join(T, sub), exist_ok=True)

    tpl_dir = os.path.join(SKILL, "templates", "bangla_starter" if args.template == "bangla" else "starter")
    src = open(os.path.join(tpl_dir, "reel.py"), encoding="utf-8").read()
    src = src.replace('SKILL_HINT = ""', f"SKILL_HINT = {SKILL!r}")
    src = src.replace("END = 10.0", f"END = {D:g}")
    open(os.path.join(T, "reel.py"), "w", encoding="utf-8").write(src)

    shutil.copy(os.path.join(SKILL, "templates", "starter", "demo_coin.png"), os.path.join(T, "assets", "img", "demo_coin.png"))
    for name, out in (("SCRIPT_TEMPLATE.md", "SCRIPT.md"), ("BEAT_SHEET_TEMPLATE.md", "BEAT_SHEET.md"),
                      ("IMAGES_NEEDED_TEMPLATE.md", "IMAGES_NEEDED.md"), ("PROGRESS_TEMPLATE.md", "PROGRESS.md")):
        shutil.copy(os.path.join(SKILL, "templates", name), os.path.join(T, out))
    print(f"new {args.template} reel at {T} ({D:g} s). Next: voice-over -> align_voice.py -> BEAT_SHEET.md -> IMAGES_NEEDED.md -> reel.py")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
