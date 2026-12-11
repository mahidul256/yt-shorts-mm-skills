"""Meanwhile Mayank style reel: BANGLA STARTER (10 s, No-SynthID TTS ready).

Quick workflow:
  1. Generate a clean No-SynthID Bangla voiceover from SCRIPT.md (or use your own WAV):
       python3 ../../bangla-audio-tts-studio/tts_engine.py -f SCRIPT.md -o assets/audio/voiceover.wav
  2. Find exact pause timestamps:
       python3 ../../scripts/align_voice.py assets/audio/voiceover.wav
  3. Update scene durations, beats, and titles below, then check & render:
       python3 reel.py --check
       python3 reel.py --snap
       python3 reel.py
"""
import os
import sys

SKILL_HINT = ""     # new_reel.py fills this automatically


def _find_skill():
    here = os.path.dirname(os.path.abspath(__file__))
    cands, d = [os.environ.get("MM_SKILL"), SKILL_HINT], here
    for _ in range(6):
        cands.append(d)
        d = os.path.dirname(d)
    for root in (os.getcwd(), os.path.dirname(here)):
        for dp, dn, fn in os.walk(root):
            if dp[len(root):].count(os.sep) > 3:
                dn[:] = []
            elif "mm_engine.py" in fn and os.path.basename(dp) == "scripts":
                cands.append(os.path.dirname(dp))
    for c in cands:
        if c and os.path.exists(os.path.join(c, "scripts", "mm_engine.py")):
            return c
    sys.exit("Can't find the skill folder (with scripts/mm_engine.py). Unzip the skill here or set MM_SKILL.")


SKILL = _find_skill()
sys.path.insert(0, os.path.join(SKILL, "scripts"))
import mm_engine  # noqa: E402
from mm_engine import *  # noqa: E402,F401

# Bangla fonts (rendered in single calls so Pillow/raqm shapes conjuncts properly)
mm_engine.FONT_TITLE = os.path.join(SKILL, "assets", "fonts", "NotoSansBengali-Bold.ttf")
mm_engine.FONT_SERIF = os.path.join(SKILL, "assets", "fonts", "NotoSansBengali-Regular.ttf")
mm_engine.FONT_SERIF_BOLD = os.path.join(SKILL, "assets", "fonts", "NotoSansBengali-Bold.ttf")

END = 10.0
R = Reel(END)
tl = R.tl
SHADOW = [("shadow", 0, 4, 4, "#000", 0.35)]

# ===== A 0.00-3.30  Hook scene (mustard notebook) =====
A = R.scene("mustard_paper.jpg", ruled=True)
coinA = A.prop("demo_coin.png", 360, 1080, 360, contact=True)

show(A, 0, 3.30)
drift(A, 0, 1.60, 24, -20)
drop(coinA, 0.25, -4)
look(A, 1.65, 540, 1080, 1.24, 0.55, "expo.out")
whip_out(A, 3.10)

title("ছোট্ট একটি ভুল", "বড় ক্ষতি?", "gold", 0.15, 1.15, 3.00)

# ===== B 3.10-6.70  Data / Fact scene (walnut desk) =====
B = R.scene("walnut_desk_top.jpg")
pB = B.counter(300, 720, "##", "%")

show(B, 3.10, 6.70)
whip_in(B, 3.10)
tl.fromTo(pB, 3.35, dict(y=-1500, rot=-8), 0.45, "power4.in", y=0, rot=-2)
roll(pB, 65, 3.85, 0.85)
source_card(B, 210, 1120, "SOURCE · YEAR", "এখানে আসল সূত্রের তথ্য লিখুন", "Journal / Report Name", 4.60)
look(B, 3.30, 540, 1020, 1.16, 2.80, "sine.inOut")
tilt_out(B, 6.40, 1920)

title("গবেষণার তথ্য", "৬৫% প্রভাব!", "pink", 3.45, 4.70, 6.30)

# ===== C 6.40-10.00  Fix / Solution scene (emerald tiles) =====
C = R.scene("emerald_tiles.jpg")
coinC = C.prop("demo_coin.png", 360, 1060, 360, contact=True, opacity=0)
tickC = C.stroke("M 430 1520 L 500 1590 L 650 1430", width=26, color="#3BE07A", draw=0, filters=[("glow", 9)])

show(C, 6.40)
tilt_in(C, 6.40, -1920)
tl.set(coinC, 6.80, opacity=1)
drop(coinC, 6.80, 5)
draw(tickC, 8.20, 0.35)
shake(C, 8.30, 8, 0.22)
drift(C, 6.80, END, 0, -40)

title("সঠিক সমাধান", "আজই শুরু করুন!", "lime", 6.85, 8.10)

# ===== Sound: No-SynthID voiceover + 16 SFX + 6 procedural music moods =====
# VOICE = "assets/audio/voiceover.wav"
# if os.path.exists(mm_engine.asset(VOICE)):
#     R.voice(VOICE)

# Available SFX:
#   whoosh, pop, thud, click, tick, paper, ding_soft, riser,
#   glitch, shutter, cash_chime, error_buzz, sparkle, heartbeat, page_flip, stamp
R.sfx("shutter", 0.25, 0.36)
R.sfx("whoosh", 3.08, 0.40, 0.9)
R.sfx("tick", 4.10, 0.34)
R.sfx("page_flip", 4.60, 0.38)
R.sfx("riser", 6.10, 0.38, 0.9)
R.sfx("stamp", 6.80, 0.40)
R.sfx("sparkle", 8.20, 0.38)

# Available moods: default, suspense, lofi_warm, tech_pulse, emotional_piano, uplift
R.music(procedural=True, mood="suspense", switch=6.40)

if __name__ == "__main__":
    R.run()
