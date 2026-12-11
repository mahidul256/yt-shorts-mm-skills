"""Brain Drain V2 (46 s, Bangla) — Meanwhile Mayank style mobile reel.

Fixes from V1 review:
  - Fonts: Goutomi-Unicode (Title / Bold), Kalpana-Unicode (Regular)
  - 9 completely distinct backgrounds (ZERO repeated adjacent plates, ZERO self-cuts at 20-22 s)
  - Col 3 "Another Room" uses P7_closed_door.png instead of green battery
  - Pure Bengali spoken-only titles matching voiceover.wav (45.28 s)
"""
import os
import sys

SKILL_HINT = "/data/user/0/ai.antigem/files/home/projects/meanwhile-mayank-style-mobile-AST"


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
    sys.exit("Can't find the skill folder (with scripts/mm_engine.py).")


SKILL = _find_skill()
sys.path.insert(0, os.path.join(SKILL, "scripts"))
import mm_engine  # noqa: E402
from mm_engine import *  # noqa: E402,F401

# Custom Bangla fonts: Goutomi (Title) + Kalpana (Regular)
mm_engine.FONT_TITLE = os.path.join(SKILL, "assets", "fonts", "Goutomi-Unicode.ttf")
mm_engine.FONT_SERIF = os.path.join(SKILL, "assets", "fonts", "Kalpana-Unicode.ttf")
mm_engine.FONT_SERIF_BOLD = os.path.join(SKILL, "assets", "fonts", "Goutomi-Unicode.ttf")

END = 46.0
R = Reel(END, name="brain_drain_v2")
tl = R.tl

SH = [("shadow", 0, 4, 4, "#000", 0.35)]
GLOW_G = [("glow", 9)]
TICK = "M 20 110 L 80 168 L 200 30"
CROSS1 = "M 20 20 L 80 80"
CROSS2 = "M 80 20 L 20 80"

# =========================================================================
# S1 (0.00 - 5.42): Pain — walnut_desk_top.jpg
# "পড়তে বা কাজ করতে বসে ফোনটা কি এভাবেই টেবিলে উল্টো করে রাখো?"
# =========================================================================
S1 = R.scene("walnut_desk_top.jpg")
book1 = S1.prop("P2_notebook_pen.png", 100, 820, 440, contact=True)
phone1 = S1.prop("P1_phone_facedown.png", 675, 790, 270, contact=True)
ring1 = S1.stroke(points=circle_points(810, 1065, 220, -90), width=13, color="#E3243B", draw=0, filters=SH)
particles(S1, 0.20, 5.40, n=10, box=(80, 1500, 920, 380), rise=820, size=(18, 40), seed=1)

show(S1, 0.00, 5.42)
tl.fromTo(book1, 0.12, dict(x=-650, y=500, rot=-18, opacity=0), 0.58, "power3.out", x=0, y=0, rot=0, opacity=1)
drift(S1, 0.00, 1.25, 540, 1080, 1.00, 1.10)
look(S1, 1.25, 360, 1070, 1.18, 0.90, "power2.out")
tl.fromTo(phone1, 2.45, dict(x=560, rot=18, opacity=0), 0.48, "power3.out", x=0, rot=0, opacity=1)
look(S1, 2.75, 760, 1075, 1.25, 1.05, "power2.inOut")
draw(ring1, 3.85, 0.55, "power2.out")
look(S1, 4.10, 760, 1075, 1.32, 0.95, "none")
whip_out(S1, 5.14)

title("টেবিলে উল্টো করে", "ফোন রাখো?", "gold", 0.15, 2.45, 5.10)

# =========================================================================
# S2 (5.14 - 8.10): Poke part 1 — office_desk_blur.jpg
# "ফোন সাইলেন্ট থাকলেও"
# =========================================================================
S2 = R.scene("office_desk_blur.jpg")
phone2 = S2.prop("P1b_phone_silent_screen.png", 365, 720, 350, shadow="pw")
pill2 = S2.pill("সাইলেন্ট", 405, 1410, 270, size=44, stops=[(0, "#FF9CA6"), (1, "#E3243B")], color="#FFF8F8")

show(S2, 5.14, 8.10)
whip_in(S2, 5.14)
drop(phone2, 5.45, -6, 0.42)
tl.fromTo(pill2, 6.45, dict(scale=0, opacity=0), 0.28, "back.out(2.5)", scale=1, opacity=1)
drift(S2, 5.30, 7.82, 540, 1060, 1.00, 1.24)
tilt_out(S2, 7.82, 1920)

title("ফোন সাইলেন্ট", "থাকলেও", "pink", 5.45, 6.20, 7.80)

# =========================================================================
# S3 (7.82 - 11.20): Poke part 2 — mustard_paper.jpg
# "তোমার আইকিউ আর ফোকাস কিন্তু কমতে থাকে!"
# =========================================================================
S3 = R.scene("mustard_paper.jpg", ruled=True)
brain3 = S3.prop("P3_brain_3d.png", 110, 790, 410, shadow="soft")
batFull3 = S3.prop("P4_battery_full.png", 600, 770, 340, contact=True)
batLow3 = S3.prop("P4b_battery_low.png", 600, 770, 340, contact=True, opacity=0)
glowRed3 = S3.blob(540, 740, 460, 520, [(0, "rgba(253,98,114,.60)"), (1, "rgba(253,98,114,0)")], opacity=0)

show(S3, 7.82, 11.20)
tilt_in(S3, 7.82, -1920)
tl.fromTo(brain3, 8.05, dict(x=-500, rot=-12, opacity=0), 0.45, "power3.out", x=0, rot=0, opacity=1)
drop(batFull3, 8.20, 6, 0.40)
tl.set(batFull3, 9.35, opacity=0)
tl.set(batLow3, 9.35, opacity=1)
tl.to(glowRed3, 9.35, 0.35, "power2.out", opacity=0.95)
shake(S3, 9.35, 11, 0.24)
look(S3, 8.35, 660, 1030, 1.24, 1.40, "power2.inOut")
tl.fromTo(batLow3, 9.95, dict(scale=1, rot=0), 0.28, "power2.out", scale=1.10, rot=-5, yoyo=True, repeat=1)
whip_out(S3, 10.92)

title("আইকিউ আর ফোকাস", "কমতে থাকে!", "pink", 8.05, 9.35, 10.88)

# =========================================================================
# S4 (10.92 - 17.15): Proof — B3_research_slate.jpg (ONE continuous scene)
# "ইউনিভার্সিটি অব টেক্সাসের ২০১৭ সালের ব্রেইন ড্রেন গবেষণায় দেখা গেছে—"
# =========================================================================
S4 = R.scene("B3_research_slate.jpg")
glow4 = S4.blob(290, 610, 500, 500, [(0, "rgba(113,250,253,.42)"), (1, "rgba(113,250,253,0)")], opacity=0)
brain4 = S4.prop("P3_brain_3d.png", 345, 635, 390, shadow="soft")
card4 = source_card(
    S4, 150, 1085,
    "ইউনিভার্সিটি অব টেক্সাস, ২০১৭",
    "ব্রেইন ড্রেন গবেষণায় দেখা গেছে",
    "ফোনের উপস্থিতিতেই কমে যায় কাজের স্মৃতি ও ফোকাস",
    13.55, rot=-1.5, width=780
)
particles(S4, 11.10, 17.10, n=14, box=(80, 1500, 920, 380), rise=850, size=(20, 44), seed=4)

show(S4, 10.92, 17.15)
whip_in(S4, 10.92)
tl.fromTo(brain4, 11.20, dict(scale=0.35, y=340, opacity=0), 0.52, "back.out(2.0)", scale=1, y=0, opacity=1)
tl.to(glow4, 11.50, 0.45, "power2.out", opacity=0.90)
look(S4, 11.55, 540, 940, 1.22, 1.75, "power1.inOut")
tl.fromTo(brain4, 12.50, dict(scale=1), 0.35, "sine.inOut", scale=1.05, yoyo=True, repeat=1)
look(S4, 13.70, 540, 1170, 1.18, 1.55, "power2.inOut")
tl.fromTo(brain4, 15.35, dict(scale=1), 0.35, "sine.inOut", scale=1.08, yoyo=True, repeat=1)
look(S4, 15.50, 540, 1190, 1.26, 1.30, "none")
whip_out(S4, 16.87)

title("২০১৭ সালের গবেষণা", "ব্রেইন ড্রেন!", "cyan", 11.35, 13.80, 16.83)

# =========================================================================
# S5 (16.87 - 24.09): Comparison — B4_warm_cream_paper.jpg (ONE continuous scene!)
# "ফোন ডেস্কে বা পকেটে থাকলে মস্তিষ্কের ক্ষমতা অনেক কমে, অন্য ঘরে থাকলে নয়।"
# Col 3 uses P7_closed_door.png ("অন্য ঘর")! ZERO self-cuts at 20-22 s!
# =========================================================================
S5 = R.scene("B4_warm_cream_paper.jpg")
div5a = S5.dashed(375, 760, 580)
div5b = S5.dashed(708, 760, 580)

# Col 1: Desk
phone5 = S5.prop("P1_phone_facedown.png", 135, 760, 155, contact=True)
pill5a = S5.pill("ডেস্ক", 95, 1115, 235, size=38, stops=[(0, "#FF9CA6"), (1, "#E3243B")], color="#FFF8F8")
x5a1 = S5.stroke(CROSS1, width=20, color="#E3243B", svg=(165, 1235, 95, 95, 0, 0, 100, 100), draw=0, filters=SH)
x5a2 = S5.stroke(CROSS2, width=20, color="#E3243B", svg=(165, 1235, 95, 95, 0, 0, 100, 100), draw=0, filters=SH)

# Col 2: Pocket
pocket5 = S5.prop("P5_pocket_bag.png", 415, 780, 250, contact=True)
pill5b = S5.pill("পকেট", 410, 1115, 260, size=38, stops=[(0, "#FF9CA6"), (1, "#E3243B")], color="#FFF8F8")
x5b1 = S5.stroke(CROSS1, width=20, color="#E3243B", svg=(492, 1235, 95, 95, 0, 0, 100, 100), draw=0, filters=SH)
x5b2 = S5.stroke(CROSS2, width=20, color="#E3243B", svg=(492, 1235, 95, 95, 0, 0, 100, 100), draw=0, filters=SH)

# Col 3: Another Room (P7_closed_door.png instead of green battery!)
door5 = S5.prop("P7_closed_door.png", 770, 745, 200, contact=True)
pill5c = S5.pill("অন্য ঘর", 750, 1115, 240, size=38)
tick5c = S5.stroke(TICK, width=26, color="#3BE07A", svg=(820, 1235, 105, 95, 0, 0, 220, 200), draw=0, filters=GLOW_G)

show(S5, 16.87, 24.09)
whip_in(S5, 16.87)
tl.set([div5a, div5b], 16.87, sy=0)
tl.to([div5a, div5b], 17.12, 0.35, "power3.out", sy=1)

# Beat 1: Desk
drop(phone5, 17.30, -6, 0.35)
tl.fromTo(pill5a, 17.65, dict(scale=0), 0.25, "back.out(2)", scale=1)
draw(x5a1, 17.95, 0.16); draw(x5a2, 18.08, 0.16)

# Beat 2: Pocket
drop(pocket5, 18.85, 5, 0.35)
tl.fromTo(pill5b, 19.20, dict(scale=0), 0.25, "back.out(2)", scale=1)
draw(x5b1, 19.50, 0.16); draw(x5b2, 19.63, 0.16)

# Continuous smooth camera glide (no self-cut at 20-22 s!)
follow(S5, 17.25, [(250, 1060), (480, 1060)], 1.24, 3.30)
tl.fromTo([phone5, pocket5], 20.80, dict(scale=1), 0.32, "sine.inOut", scale=1.06, yoyo=True, repeat=1)

# Beat 3: Another Room (door drops on "অন্য ঘরে থাকলে নয়")
drop(door5, 22.05, 4, 0.38)
tl.fromTo(pill5c, 22.40, dict(scale=0), 0.25, "back.out(2)", scale=1)
draw(tick5c, 22.70, 0.28)
look(S5, 22.00, 540, 1060, 1.00, 1.05, "power2.out")
whip_out(S5, 23.81)

title("ডেস্কে বা পকেটে", "ক্ষমতা কমে!", "pink", 17.30, 19.65, 21.85)
title("অন্য ঘরে", "থাকলে নয়!", "lime", 22.00, 22.55, 23.80)

# =========================================================================
# S6 (23.81 - 30.27): Reason 1 — B1_brain_dark_indigo.jpg (ONE continuous scene)
# "কারণ ফোন দেখলে ব্রেন ভেতরে ভেতরে চেক করার তাগিদ থামাতে থাকে।"
# =========================================================================
S6 = R.scene("B1_brain_dark_indigo.jpg")
glow6 = S6.blob(120, 700, 560, 560, [(0, "rgba(180,120,255,.65)"), (1, "rgba(180,120,255,0)")], opacity=0)
brain6 = S6.prop("P3_brain_3d.png", 110, 770, 420, shadow="soft")
phone6 = S6.prop("P1_phone_facedown.png", 690, 750, 265, shadow="soft")
path6 = S6.stroke("M 685 1010 C 635 940, 595 1030, 545 985", width=18, color="#E3243B", draw=0, filters=SH)
arrow6 = S6.shape("poly", [(32, 0), (-18, -24), (-18, 24)], "#E3243B", transform=(545, 985, 195), filters=SH, opacity=0)
particles(S6, 23.95, 30.20, n=16, box=(80, 1500, 920, 380), rise=880, size=(22, 46), seed=6)

show(S6, 23.81, 30.27)
whip_in(S6, 23.81)
tl.fromTo(brain6, 24.15, dict(scale=0.35, y=320, opacity=0), 0.48, "back.out(2.0)", scale=1, y=0, opacity=1)
tl.to(glow6, 24.35, 0.45, "power2.out", opacity=0.95)
tl.fromTo(phone6, 25.55, dict(x=540, rot=16, opacity=0), 0.48, "power3.out", x=0, rot=0, opacity=1)
follow(S6, 24.20, [(320, 990), (640, 990)], 1.24, 3.60)
draw(path6, 27.25, 0.55)
tl.fromTo(arrow6, 27.78, dict(opacity=0, scale=0.2), 0.18, "back.out(3)", opacity=1, scale=1)
shake(S6, 27.90, 10, 0.24)
look(S6, 27.80, 540, 990, 1.32, 2.00, "power2.inOut")
tl.fromTo(brain6, 28.80, dict(scale=1), 0.35, "sine.inOut", scale=1.08, yoyo=True, repeat=1)
whip_out(S6, 29.99)

title("চেক করার তাগিদ", "থামাতে থাকে!", "violet", 24.35, 27.35, 29.95)

# =========================================================================
# S7 (29.99 - 36.61): Reason 2 — B5_deep_teal_cyber.jpg (NEW distinct plate!)
# "এই লুকানো চেষ্টায় তোমার Working Memory আর ফোকাস চুপচাপ খরচ হয়ে যায়।"
# =========================================================================
S7 = R.scene("B5_deep_teal_cyber.jpg")
glow7 = S7.blob(80, 720, 440, 440, [(0, "rgba(113,250,253,.45)"), (1, "rgba(113,250,253,0)")], opacity=0)
brain7 = S7.prop("P3_brain_3d.png", 80, 770, 360, shadow="soft")
lockW7 = S7.group(470, 800, 165, 165 * 954 / 591, shadow="pw")
lockOpen7 = lockW7.image("padlock_open.png", 0, 0, 165)
lockClosed7 = lockW7.image("padlock_closed.png", 2, 4, 165, opacity=0)
batLow7 = S7.prop("P4b_battery_low.png", 675, 760, 310, shadow="soft")
particles(S7, 30.15, 36.50, n=16, box=(80, 1500, 920, 380), rise=880, size=(22, 46), seed=7)

show(S7, 29.99, 36.61)
whip_in(S7, 29.99)
tl.fromTo(brain7, 30.30, dict(scale=0.5, x=-300, opacity=0), 0.45, "power3.out", scale=1, x=0, opacity=1)
tl.to(glow7, 30.50, 0.40, "power2.out", opacity=0.85)
tl.fromTo(lockW7, 30.85, dict(y=-1900, opacity=0), 0.40, "power4.in", y=0, opacity=1)
look(S7, 31.65, 450, 970, 1.24, 1.55, "power2.out")
tl.set(lockOpen7, 33.40, opacity=0)
tl.set(lockClosed7, 33.40, opacity=1)
tl.fromTo(lockW7, 33.40, dict(scale=1.22), 0.22, "power2.out", scale=1)
shake(S7, 33.40, 13, 0.25)
tl.to(brain7, 33.45, 0.45, "power2.out", gray=0.65, bright=0.55)
drop(batLow7, 34.45, 8, 0.38)
look(S7, 34.50, 620, 980, 1.24, 1.65, "power2.inOut")
tl.fromTo(batLow7, 35.25, dict(scale=1), 0.24, "power2.out", scale=1.10, yoyo=True, repeat=1)
tilt_out(S7, 36.33, 1920)

title("লুকানো চেষ্টায়", "ফোকাস খরচ!", "pink", 30.40, 33.75, 36.29)

# =========================================================================
# S8 ★ (36.33 - 41.23): THE FIX — B2_another_room_door.jpg (Music Switch 36.61)
# "সমাধান সহজ, কাজের সময় ফোনটা পাশের ঘরে রেখে দাও।"
# =========================================================================
S8 = R.scene("B2_another_room_door.jpg")
book8 = S8.prop("P2_notebook_pen.png", 80, 1260, 350, contact=True)
hand8 = S8.prop("P6_hand_phone_away.png", 520, 880, 520, shadow="soft")
tick8 = S8.stroke(TICK, width=28, color="#3BE07A", svg=(475, 1370, 140, 125, 0, 0, 220, 200), draw=0, filters=GLOW_G)
particles(S8, 36.50, 41.23, n=12, box=(80, 1500, 920, 380), rise=820, size=(20, 42), seed=8)

show(S8, 36.33, 41.23)
tilt_in(S8, 36.33, -1920)
drop(book8, 37.05, -4, 0.38)
tl.fromTo(hand8, 38.45, dict(x=560, opacity=0), 0.48, "power3.out", x=0, opacity=1)
tl.to(hand8, 39.35, 1.15, "power2.inOut", x=560, y=-160, scale=0.72, opacity=0)
draw(tick8, 40.00, 0.32)
look(S8, 36.80, 540, 1100, 1.20, 3.80, "power1.inOut")
whip_out(S8, 40.95)

title("কাজের সময় ফোন", "পাশের ঘরে!", "lime", 36.90, 39.20, 40.91)

# =========================================================================
# S9 (40.95 - 46.00): Recap / Payoff — emerald_tiles.jpg
# "ফোন চোখের আড়ালে গেলেই তোমার আসল ফোকাস ফিরে আসবে।"
# =========================================================================
S9 = R.scene("emerald_tiles.jpg")
glow9 = S9.blob(100, 720, 460, 460, [(0, "rgba(59,224,122,.50)"), (1, "rgba(59,224,122,0)")], opacity=0)
brain9 = S9.prop("P3_brain_3d.png", 120, 760, 410, shadow="soft")
batFull9 = S9.prop("P4_battery_full.png", 610, 740, 330, contact=True)
tick9 = S9.stroke(TICK, width=32, color="#3BE07A", svg=(430, 1290, 220, 200, 0, 0, 220, 200), draw=0, filters=GLOW_G)
particles(S9, 41.10, END, n=16, box=(80, 1500, 920, 380), rise=900, size=(22, 46), seed=9)

show(S9, 40.95, END)
whip_in(S9, 40.95)
tl.fromTo(brain9, 41.45, dict(scale=0.45, y=300, opacity=0), 0.48, "back.out(2.2)", scale=1, y=0, opacity=1)
tl.to(glow9, 41.70, 0.45, "power2.out", opacity=0.95)
drop(batFull9, 43.05, 5, 0.40)
draw(tick9, 44.10, 0.35)
look(S9, 41.30, 540, 1080, 1.24, 4.40, "power1.out")
tl.fromTo([brain9, batFull9], 44.65, dict(scale=1), 0.35, "sine.inOut", scale=1.06, yoyo=True, repeat=1)

title("আসল ফোকাস", "ফিরে আসবে!", "lime", 41.40, 43.80)

# =========================================================================
# Sound: Voiceover + Dark -> Calm music switch + SFX
# =========================================================================
VOICE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "audio", "voiceover.wav")
if os.path.exists(VOICE):
    R.voice(VOICE)

R.music(procedural=True, switch=36.61)

CUES = """paper 0.12 0.5 0.35|whoosh 2.45 0.5 0.35|click 3.85 0.3 0.35
whoosh 5.14 0.5 0.40|thud 5.82 0.4 0.36|pop 6.45 0.3 0.35
whoosh 7.82 0.5 0.40|thud 8.55 0.4 0.36|error_buzz 9.35 0.5 0.40
whoosh 10.92 0.5 0.40|pop 11.20 0.3 0.35|shutter 13.55 0.4 0.38|ding_soft 14.05 0.6 0.35
whoosh 16.87 0.5 0.40|pop 17.30 0.3 0.35|tick 17.95 0.2 0.30|pop 18.85 0.3 0.35|tick 19.50 0.2 0.30|pop 22.05 0.3 0.35|ding_soft 22.70 0.6 0.35
whoosh 23.81 0.5 0.40|heartbeat 24.35 0.8 0.35|whoosh 25.55 0.5 0.35|riser 27.25 0.8 0.32 1.2|thud 27.90 0.4 0.38
whoosh 29.99 0.5 0.40|pop 30.30 0.3 0.35|stamp 33.40 0.5 0.45|thud 34.80 0.4 0.38
whoosh 36.33 0.5 0.40|paper 37.05 0.4 0.32|whoosh 39.35 0.6 0.38|sparkle 40.00 0.8 0.36
whoosh 40.95 0.5 0.40|pop 41.45 0.3 0.35|cash_chime 44.10 1.0 0.40|ding_soft 44.65 0.8 0.35"""

for c in CUES.replace("\n", "|").split("|"):
    c = c.strip()
    if not c:
        continue
    f = c.split()
    R.sfx(f[0], float(f[1]), float(f[3]), float(f[2]), float(f[4]) if len(f) > 4 else 0.0)

if __name__ == "__main__":
    R.run()
