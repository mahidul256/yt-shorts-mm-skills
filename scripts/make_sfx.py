#!/usr/bin/env python3
"""Make the skill's 16 tactile sound effects (+ optional 5 music bed loops) in pure Python (NumPy + wave).

  python3 scripts/make_sfx.py [OUT_DIR]        default: the skill's assets/sfx
  python3 scripts/make_sfx.py --with-music     also writes 30s music loops to assets/music
Sounds: whoosh pop thud click tick paper ding_soft riser glitch shutter cash_chime error_buzz sparkle heartbeat page_flip stamp.
Want other sounds? Drop your own CC0 WAVs in with the same names or use scripts/add_asset.py.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mm_audio  # noqa: E402
import mm_env  # noqa: E402

args = [a for a in sys.argv[1:] if a != "--with-music"]
with_music = "--with-music" in sys.argv[1:]

out = args[0] if args else os.path.join(mm_env.ASSETS, "sfx")
sfx_paths = mm_audio.make_all(out)
for p in sfx_paths:
    print("  ", p)
print(f"Done: {len(sfx_paths)} SFX made in code.")

if with_music:
    music_dir = os.path.join(mm_env.ASSETS, "music")
    m_paths = mm_audio.make_music_beds(music_dir)
    for p in m_paths:
        print("  ", p)
    print(f"Done: {len(m_paths)} music bed loops made in code.")
