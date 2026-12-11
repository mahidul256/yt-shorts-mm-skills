"""Brain Drain (46 s, Bangla) — Meanwhile Mayank style mobile reel.

Topic: Phone pashe rakhlei keno IQ ar focus kome jay (even when silent)?
Source: Ward et al. (2017), University of Texas — Journal of the Association for Consumer Research.
Voiceover: assets/audio/voiceover.wav (45.28 s, aligned via scripts/align_voice.py).

13 shots (~3.0-3.8 s each), synced to exact speech pauses, dark -> calm music switch at 36.61 s.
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

# Bangla fonts (rendered in single calls so Pillow/raqm shapes conjuncts properly)
mm_engine.FONT_TITLE = os.path.join(SKILL, "assets", "fonts", "NotoSansBengali-Bold.ttf")
mm_engine.FONT_SERIF = os.path.join(SKILL, "assets", "fonts", "NotoSansBengali-Regular.ttf")
mm_engine.FONT_SERIF_BOLD = os.path.join(SKILL, "assets", "fonts", "NotoSansBengali-Bold.ttf")

END = 46.0
R = Reel(END, name="brain_drain_v1")
tl = R.tl

SH = [("shadow", 0, 4, 4, "#000", 0.35)]
GLOW_G = [("glow", 9)]
TICK = "M 20 110 L 80 168 L 200 30"
CROSS1 = "M 20 20 L 80 80"
CROSS2 = "M 80 20 L 20 80"

# =========================================================================
# S1 (0.00 - 2.45): Pain part 1 — Studying at the desk
# =========================================================================
S1 = R.scene("walnut_desk_top.jpg")
book1 = S1.prop("P2_notebook_pen.png", 260, 790, 560, contact=True)

show(S1, 0.00, 2.45)
tl.fromTo(book1, 0.12, dict(x=-680, y=520, rot=-20, opacity=0), 0.60, "power3.out", x=0, y=0, rot=0, opacity=1)
drift(S1, 0.00, 1.15, 540, 1080, 1.00, 1.12)
look(S1, 1.15, 540, 1070, 1.28, 0.95, "power2.inOut")
whip_out(S1, 2.16)

# =========================================================================
# S2 (2.16 - 5.42): Pain part 2 — Phone placed face-down beside notebook
# =========================================================================
S2 = R.scene("mustard_paper.jpg", ruled=True)
book2 = S2.prop("P2_notebook_pen.png", 100, 820, 430, contact=True)
phone2 = S2.prop("P1_phone_facedown.png", 670, 790, 275, contact=True)
ring2 = S2.stroke(points=circle_points(807, 1070, 220, -90), width=13, color="#E3243B", draw=0, filters=SH)

show(S2, 2.16, 5.42)
whip_in(S2, 2.16)
tl.fromTo(book2, 2.25, dict(x=-540, rot=-10), 0.45, "power3.out", x=0, rot=0)
tl.fromTo(phone2, 2.65, dict(x=560, rot=18, opacity=0), 0.48, "power3.out", x=0, rot=0, opacity=1)
look(S2, 2.95, 760, 1080, 1.24, 1.25, "power2.inOut")
draw(ring2, 3.85, 0.55, "power2.out")
whip_out(S2, 5.14)

title("পড়ার টেবিলে", "এই ভুলটা করো?", "gold", 0.15, 2.40, 5.10)

# =========================================================================
# S3 (5.14 - 8.10): Poke part 1 — Phone is on silent
# =========================================================================
S3 = R.scene("office_desk_blur.jpg")
phone3 = S3.prop("P1b_phone_silent_screen.png", 365, 720, 350, shadow="pw")
pill3 = S3.pill("সাইলেন্ট", 405, 1410, 270, size=44, stops=[(0, "#FF9CA6"), (1, "#E3243B")], color="#FFF8F8")

show(S3, 5.14, 8.10)
whip_in(S3, 5.14)
drop(phone3, 5.45, -6, 0.42)
tl.fromTo(pill3, 6.45, dict(scale=0, opacity=0), 0.28, "back.out(2.5)", scale=1, opacity=1)
drift(S3, 5.30, 7.82, 540, 1060, 1.00, 1.24)
tilt_out(S3, 7.82, 1920)

# =========================================================================
# S4 (7.82 - 11.20): Poke part 2 — IQ & focus drain
# =========================================================================
S4 = R.scene("mustard_paper.jpg", ruled=True)
brain4 = S4.prop("P3_brain_3d.png", 120, 790, 410, shadow="soft")
batFull4 = S4.prop("P4_battery_full.png", 600, 770, 340, contact=True)
batLow4 = S4.prop("P4b_battery_low.png", 600, 770, 340, contact=True, opacity=0)
glowRed4 = S4.blob(540, 740, 460, 520, [(0, "rgba(253,98,114,.60)"), (1, "rgba(253,98,114,0)")], opacity=0)

show(S4, 7.82, 11.20)
tilt_in(S4, 7.82, -1920)
tl.fromTo(brain4, 8.05, dict(x=-500, rot=-12, opacity=0), 0.45, "power3.out", x=0, rot=0, opacity=1)
drop(batFull4, 8.20, 6, 0.40)
tl.set(batFull4, 9.35, opacity=0)
tl.set(batLow4, 9.35, opacity=1)
tl.to(glowRed4, 9.35, 0.35, "power2.out", opacity=0.95)
shake(S4, 9.35, 11, 0.24)
look(S4, 8.35, 680, 1030, 1.24, 1.40, "power2.inOut")
tl.fromTo(batLow4, 9.95, dict(scale=1, rot=0), 0.28, "power2.out", scale=1.10, rot=-5, yoyo=True, repeat=1)
whip_out(S4, 10.92)

title("সাইলেন্ট থাকলেও", "কমছে ফোকাস!", "pink", 5.60, 9.30, 10.88)

# =========================================================================
# S5 (10.92 - 14.30): Proof part 1 — UT Austin 2017 Brain Study
# =========================================================================
S5 = R.scene("walnut_desk_top.jpg")
brain5 = S5.prop("P3_brain_3d.png", 315, 760, 450, shadow="soft")
glow5 = S5.blob(265, 710, 550, 550, [(0, "rgba(113,250,253,.45)"), (1, "rgba(113,250,253,0)")], opacity=0)
particles(S5, 11.10, 14.30, n=12, box=(80, 1500, 920, 380), rise=820, size=(20, 44), seed=5)

show(S5, 10.92, 14.30)
whip_in(S5, 10.92)
tl.fromTo(brain5, 11.20, dict(scale=0.35, y=400, opacity=0), 0.55, "back.out(2.0)", scale=1, y=0, opacity=1)
tl.to(glow5, 11.55, 0.45, "power2.out", opacity=0.9)
look(S5, 11.60, 540, 990, 1.28, 2.30, "power1.inOut")
tl.fromTo(brain5, 12.85, dict(scale=1), 0.35, "sine.inOut", scale=1.08, yoyo=True, repeat=1)
whip_out(S5, 14.02)

# =========================================================================
# S6 (14.02 - 17.15): Proof part 2 — Ward et al. 2017 Source Card
# =========================================================================
S6 = R.scene("walnut_desk_top.jpg")
card6 = source_card(
    S6, 150, 980,
    "WARD ET AL. · 2017 · UT AUSTIN",
    "ফোন কাছে রাখলেই কমে যায় Working Memory ও Fluid Intelligence",
    "Journal of the Association for Consumer Research",
    14.25, rot=-1.5, width=780
)
particles(S6, 14.10, 17.15, n=10, box=(80, 1500, 920, 380), rise=780, size=(18, 40), seed=6)

show(S6, 14.02, 17.15)
whip_in(S6, 14.02)
drift(S6, 14.30, 15.60, 540, 1160, 1.00, 1.08)
look(S6, 15.65, 540, 1180, 1.22, 0.75, "power2.out")
whip_out(S6, 16.87)

title("UT AUSTIN · ২০১৭", "BRAIN DRAIN!", "cyan", 11.50, 14.15, 16.83, size2=102)

# =========================================================================
# S7 (16.87 - 20.75): Data Comparison part 1 — Desk vs Pocket/Bag
# =========================================================================
S7 = R.scene("mustard_paper.jpg", ruled=True)
div7 = S7.dashed(537, 760, 620)
phone7 = S7.prop("P1_phone_facedown.png", 170, 760, 210, contact=True)
pill7a = S7.pill("ডেস্ক", 145, 1210, 260, size=42, stops=[(0, "#FF9CA6"), (1, "#E3243B")], color="#FFF8F8")
x7a1 = S7.stroke(CROSS1, width=22, color="#E3243B", svg=(225, 1345, 100, 100, 0, 0, 100, 100), draw=0, filters=SH)
x7a2 = S7.stroke(CROSS2, width=22, color="#E3243B", svg=(225, 1345, 100, 100, 0, 0, 100, 100), draw=0, filters=SH)

pocket7 = S7.prop("P5_pocket_bag.png", 640, 810, 320, contact=True)
pill7b = S7.pill("পকেট / ব্যাগ", 650, 1210, 300, size=38, stops=[(0, "#FF9CA6"), (1, "#E3243B")], color="#FFF8F8")
x7b1 = S7.stroke(CROSS1, width=22, color="#E3243B", svg=(750, 1345, 100, 100, 0, 0, 100, 100), draw=0, filters=SH)
x7b2 = S7.stroke(CROSS2, width=22, color="#E3243B", svg=(750, 1345, 100, 100, 0, 0, 100, 100), draw=0, filters=SH)

show(S7, 16.87, 20.75)
whip_in(S7, 16.87)
tl.set(div7, 16.87, sy=0)
tl.to(div7, 17.10, 0.32, "power3.out", sy=1)
drop(phone7, 17.30, -6, 0.35)
tl.fromTo(pill7a, 17.65, dict(scale=0), 0.24, "back.out(2)", scale=1)
draw(x7a1, 17.90, 0.16); draw(x7a2, 18.02, 0.16)
drop(pocket7, 18.75, 5, 0.35)
tl.fromTo(pill7b, 19.05, dict(scale=0), 0.24, "back.out(2)", scale=1)
draw(x7b1, 19.30, 0.16); draw(x7b2, 19.42, 0.16)
follow(S7, 17.20, [(300, 1080), (540, 1080), (770, 1080)], 1.22, 3.15)
whip_out(S7, 20.47)

# =========================================================================
# S8 (20.47 - 24.09): Data Comparison part 2 — Full 3-column vs Another Room
# =========================================================================
S8 = R.scene("mustard_paper.jpg", ruled=True)
div8a = S8.dashed(375, 760, 580)
div8b = S8.dashed(708, 760, 580)

phone8 = S8.prop("P1_phone_facedown.png", 135, 760, 155, contact=True)
pill8a = S8.pill("ডেস্ক", 95, 1115, 235, size=38, stops=[(0, "#FF9CA6"), (1, "#E3243B")], color="#FFF8F8")
x8a1 = S8.stroke(CROSS1, width=20, color="#E3243B", svg=(165, 1235, 95, 95, 0, 0, 100, 100), draw=0, filters=SH)
x8a2 = S8.stroke(CROSS2, width=20, color="#E3243B", svg=(165, 1235, 95, 95, 0, 0, 100, 100), draw=0, filters=SH)

pocket8 = S8.prop("P5_pocket_bag.png", 415, 780, 250, contact=True)
pill8b = S8.pill("পকেট / ব্যাগ", 410, 1115, 260, size=34, stops=[(0, "#FF9CA6"), (1, "#E3243B")], color="#FFF8F8")
x8b1 = S8.stroke(CROSS1, width=20, color="#E3243B", svg=(492, 1235, 95, 95, 0, 0, 100, 100), draw=0, filters=SH)
x8b2 = S8.stroke(CROSS2, width=20, color="#E3243B", svg=(492, 1235, 95, 95, 0, 0, 100, 100), draw=0, filters=SH)

bat8 = S8.prop("P4_battery_full.png", 770, 770, 200, contact=True)
pill8c = S8.pill("অন্য ঘর", 750, 1115, 240, size=38)
tick8c = S8.stroke(TICK, width=26, color="#3BE07A", svg=(820, 1235, 105, 95, 0, 0, 220, 200), draw=0, filters=GLOW_G)

show(S8, 20.47, 24.09)
whip_in(S8, 20.47)
draw(x8a1, 20.65, 0.14); draw(x8a2, 20.75, 0.14)
draw(x8b1, 20.85, 0.14); draw(x8b2, 20.95, 0.14)
drop(bat8, 21.85, -5, 0.35)
tl.fromTo(pill8c, 22.15, dict(scale=0), 0.25, "back.out(2)", scale=1)
draw(tick8c, 22.45, 0.28)
follow(S8, 20.65, [(240, 1060), (780, 1060)], 1.18, 1.75)
look(S8, 22.40, 540, 1060, 1.00, 1.15, "power2.out")
whip_out(S8, 23.81)

title("ডেস্ক বা পকেটে", "বেশি ক্ষতি!", "pink", 17.45, 20.55, 23.77, size2=122)

# =========================================================================
# S9 (23.81 - 27.40): Reason 1a — Brain reacts to phone presence
# =========================================================================
S9 = R.scene("B1_brain_dark_indigo.jpg")
glow9 = S9.blob(140, 700, 620, 620, [(0, "rgba(180,120,255,.65)"), (1, "rgba(180,120,255,0)")], opacity=0)
brain9 = S9.prop("P3_brain_3d.png", 110, 770, 420, shadow="soft")
phone9 = S9.prop("P1_phone_facedown.png", 690, 750, 265, shadow="soft")
particles(S9, 23.95, 27.40, n=14, box=(80, 1500, 920, 380), rise=850, size=(22, 46), seed=9)

show(S9, 23.81, 27.40)
whip_in(S9, 23.81)
tl.fromTo(brain9, 24.10, dict(scale=0.3, y=350, opacity=0), 0.48, "back.out(2.0)", scale=1, y=0, opacity=1)
tl.to(glow9, 24.30, 0.45, "power2.out", opacity=0.95)
tl.fromTo(phone9, 25.55, dict(x=540, rot=16, opacity=0), 0.50, "power3.out", x=0, rot=0, opacity=1)
follow(S9, 24.15, [(320, 990), (620, 990)], 1.26, 2.90)
whip_out(S9, 27.12)

# =========================================================================
# S10 (27.12 - 30.27): Reason 1b — Subconscious impulse pull
# =========================================================================
S10 = R.scene("B1_brain_dark_indigo.jpg")
glow10 = S10.blob(80, 720, 500, 500, [(0, "rgba(227,36,59,.45)"), (1, "rgba(227,36,59,0)")], opacity=0)
brain10 = S10.prop("P3_brain_3d.png", 110, 770, 420, shadow="soft")
phone10 = S10.prop("P1_phone_facedown.png", 690, 750, 265, shadow="soft")
path10 = S10.stroke("M 685 1010 C 635 940, 595 1030, 545 985", width=18, color="#E3243B", draw=0, filters=SH)
arrow10 = S10.shape("poly", [(32, 0), (-18, -24), (-18, 24)], "#E3243B", transform=(545, 985, 195), filters=SH, opacity=0)
particles(S10, 27.25, 30.27, n=14, box=(80, 1500, 920, 380), rise=850, size=(22, 46), seed=10)

show(S10, 27.12, 30.27)
whip_in(S10, 27.12)
draw(path10, 27.45, 0.55)
tl.fromTo(arrow10, 27.98, dict(opacity=0, scale=0.2), 0.18, "back.out(3)", opacity=1, scale=1)
tl.to(glow10, 28.00, 0.45, "power2.out", opacity=0.95)
shake(S10, 28.10, 10, 0.24)
look(S10, 27.50, 540, 990, 1.30, 2.35, "power2.inOut")
tl.fromTo(brain10, 28.60, dict(scale=1), 0.35, "sine.inOut", scale=1.08, yoyo=True, repeat=1)
whip_out(S10, 29.99)

title("অবচেতন মনে", "লুকানো তাগিদ", "violet", 24.45, 27.35, 29.95, size2=118)

# =========================================================================
# S11 (29.99 - 33.65): Reason 2a — Working memory under threat
# =========================================================================
S11 = R.scene("B1_brain_dark_indigo.jpg")
glow11 = S11.blob(120, 700, 520, 520, [(0, "rgba(180,120,255,.55)"), (1, "rgba(180,120,255,0)")], opacity=0)
brain11 = S11.prop("P3_brain_3d.png", 110, 760, 410, shadow="soft")
lockW11 = S11.group(580, 790, 200, 200 * 954 / 591, shadow="pw")
lockW11.image("padlock_open.png", 0, 0, 200)
particles(S11, 30.10, 33.65, n=14, box=(80, 1500, 920, 380), rise=850, size=(22, 46), seed=11)

show(S11, 29.99, 33.65)
whip_in(S11, 29.99)
tl.fromTo(brain11, 30.30, dict(scale=0.6, x=-300, opacity=0), 0.45, "power3.out", scale=1, x=0, opacity=1)
tl.to(glow11, 30.50, 0.40, "power2.out", opacity=0.90)
tl.fromTo(lockW11, 30.80, dict(y=-1900, opacity=0), 0.42, "power4.in", y=0, opacity=1)
tl.fromTo(brain11, 32.05, dict(scale=1), 0.35, "sine.inOut", scale=1.08, yoyo=True, repeat=1)
follow(S11, 30.60, [(350, 980), (620, 960)], 1.28, 2.65)
whip_out(S11, 33.37)

# =========================================================================
# S12 (33.37 - 36.61): Reason 2b — Focus locked & battery drained
# =========================================================================
S12 = R.scene("B1_brain_dark_indigo.jpg")
brain12 = S12.prop("P3_brain_3d.png", 80, 770, 360, shadow="soft")
lockW12 = S12.group(470, 800, 165, 165 * 954 / 591, shadow="pw")
lockOpen12 = lockW12.image("padlock_open.png", 0, 0, 165)
lockClosed12 = lockW12.image("padlock_closed.png", 2, 4, 165, opacity=0)
batLow12 = S12.prop("P4b_battery_low.png", 675, 760, 310, shadow="soft")
particles(S12, 33.45, 36.61, n=14, box=(80, 1500, 920, 380), rise=850, size=(22, 46), seed=12)

show(S12, 33.37, 36.61)
whip_in(S12, 33.37)
tl.set(lockOpen12, 33.80, opacity=0)
tl.set(lockClosed12, 33.80, opacity=1)
tl.fromTo(lockW12, 33.80, dict(scale=1.22), 0.22, "power2.out", scale=1)
shake(S12, 33.80, 13, 0.25)
tl.to(brain12, 33.85, 0.45, "power2.out", gray=0.65, bright=0.55)
drop(batLow12, 34.45, 8, 0.38)
look(S12, 34.10, 620, 980, 1.26, 2.10, "power2.inOut")
tl.fromTo(batLow12, 35.25, dict(scale=1), 0.24, "power2.out", scale=1.10, yoyo=True, repeat=1)
tilt_out(S12, 36.33, 1920)

title("লুকানো টানে", "ফোকাস লক হয়!", "pink", 30.65, 33.75, 36.29, size2=118)

# =========================================================================
# S13 ★ (36.33 - 41.23): THE FIX (Music Switch: Dark -> Calm)
# =========================================================================
S13 = R.scene("B2_another_room_door.jpg")
book13 = S13.prop("P2_notebook_pen.png", 80, 1260, 350, contact=True)
hand13 = S13.prop("P6_hand_phone_away.png", 520, 880, 520, shadow="soft")
tick13 = S13.stroke(TICK, width=28, color="#3BE07A", svg=(475, 1370, 140, 125, 0, 0, 220, 200), draw=0, filters=GLOW_G)
particles(S13, 36.50, 41.23, n=12, box=(80, 1500, 920, 380), rise=820, size=(20, 42), seed=13)

show(S13, 36.33, 41.23)
tilt_in(S13, 36.33, -1920)
drop(book13, 37.05, -4, 0.38)
tl.fromTo(hand13, 38.45, dict(x=560, opacity=0), 0.48, "power3.out", x=0, opacity=1)
tl.to(hand13, 39.35, 1.15, "power2.inOut", x=560, y=-160, scale=0.72, opacity=0)
draw(tick13, 40.00, 0.32)
look(S13, 36.80, 540, 1100, 1.20, 3.80, "power1.inOut")
whip_out(S13, 40.95)

title("সহজ সমাধান", "ফোন অন্য ঘরে", "lime", 37.10, 39.40, 40.91)

# =========================================================================
# S14 (40.95 - 46.00): Recap / Payoff — Full Focus Restored
# =========================================================================
S14 = R.scene("emerald_tiles.jpg")
glow14 = S14.blob(100, 720, 460, 460, [(0, "rgba(59,224,122,.50)"), (1, "rgba(59,224,122,0)")], opacity=0)
brain14 = S14.prop("P3_brain_3d.png", 120, 760, 410, shadow="soft")
batFull14 = S14.prop("P4_battery_full.png", 610, 740, 330, contact=True)
tick14 = S14.stroke(TICK, width=32, color="#3BE07A", svg=(430, 1290, 220, 200, 0, 0, 220, 200), draw=0, filters=GLOW_G)
particles(S14, 41.10, END, n=16, box=(80, 1500, 920, 380), rise=900, size=(22, 46), seed=14)

show(S14, 40.95, END)
whip_in(S14, 40.95)
tl.fromTo(brain14, 41.45, dict(scale=0.45, y=300, opacity=0), 0.48, "back.out(2.2)", scale=1, y=0, opacity=1)
tl.to(glow14, 41.70, 0.45, "power2.out", opacity=0.95)
drop(batFull14, 43.05, 5, 0.40)
draw(tick14, 44.10, 0.35)
look(S14, 41.30, 540, 1080, 1.24, 4.40, "power1.out")
tl.fromTo([brain14, batFull14], 44.65, dict(scale=1), 0.35, "sine.inOut", scale=1.06, yoyo=True, repeat=1)

title("আসল ফোকাস", "ফিরে আসবে!", "lime", 41.55, 44.00, size2=118)

# =========================================================================
# Sound: Voiceover + Dark -> Calm music switch + SFX
# =========================================================================
VOICE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "audio", "voiceover.wav")
if os.path.exists(VOICE):
    R.voice(VOICE)

R.music(procedural=True, switch=36.61)

CUES = """paper 0.12 0.5 0.35|whoosh 2.16 0.5 0.40|whoosh 2.65 0.5 0.35|click 3.85 0.3 0.35
whoosh 5.14 0.5 0.40|thud 5.82 0.4 0.36|pop 6.45 0.3 0.35
whoosh 7.82 0.5 0.40|thud 8.55 0.4 0.36|error_buzz 9.35 0.5 0.40
whoosh 10.92 0.5 0.40|pop 11.20 0.3 0.35
whoosh 14.02 0.5 0.40|shutter 14.25 0.4 0.38|ding_soft 14.70 0.6 0.35
whoosh 16.87 0.5 0.40|pop 17.30 0.3 0.35|tick 17.90 0.2 0.30|pop 18.75 0.3 0.35|tick 19.30 0.2 0.30
whoosh 20.47 0.5 0.40|pop 21.85 0.3 0.35|ding_soft 22.45 0.6 0.35
whoosh 23.81 0.5 0.40|heartbeat 24.30 0.8 0.35|whoosh 25.55 0.5 0.35
whoosh 27.12 0.5 0.40|riser 27.45 0.8 0.32 1.2|thud 28.10 0.4 0.38
whoosh 29.99 0.5 0.40|pop 30.30 0.3 0.35
whoosh 33.37 0.5 0.40|stamp 33.80 0.5 0.45|thud 34.80 0.4 0.38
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
