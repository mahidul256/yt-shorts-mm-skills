"""Meanwhile Mayank style reel: Cha & Iron (Bangla, 33.08 s — Audio Synced)."""
import os
import sys

SKILL_HINT = "/data/user/0/ai.antigem/files/home/projects/meanwhile-mayank-style-mobile-AST"


def _find_skill():
    here = os.path.dirname(os.path.abspath(__file__))
    cands, d = [os.environ.get("MM_SKILL"), SKILL_HINT], here
    for _ in range(6):
        cands.append(d)
        d = os.path.dirname(d)
    for c in cands:
        if c and os.path.exists(os.path.join(c, "scripts", "mm_engine.py")):
            return c
    sys.exit("Can't find the skill folder (with scripts/mm_engine.py).")


SKILL = _find_skill()
sys.path.insert(0, os.path.join(SKILL, "scripts"))
import mm_engine  # noqa: E402
from mm_engine import *  # noqa: E402,F401

# Custom Bangla fonts
mm_engine.FONT_TITLE = os.path.join(SKILL, "assets", "fonts", "NotoSansBengali-Bold.ttf")
mm_engine.FONT_SERIF = os.path.join(SKILL, "assets", "fonts", "NotoSansBengali-Regular.ttf")
mm_engine.FONT_SERIF_BOLD = os.path.join(SKILL, "assets", "fonts", "NotoSansBengali-Bold.ttf")

VOICE = "/data/user/0/ai.antigem/files/home/.antigem/uploads/ed7f76fdf4314f39/Generated Audio December 09, 2026 - 9_16PM-enhanced-v2.wav"
END = 33.08
R = Reel(END)
tl = R.tl
SHADOW = [("shadow", 0, 4, 4, "#000", 0.35)]

# ===== A 0.00-5.06  walnut desk: thali + chai hand (0-2.75), chai glass + steam (3.04-5.06) =====
A = R.scene("walnut_desk_top.jpg")
thaliA = A.prop("thali_top_v3.png", 120, 880, 620, contact=True)
handA = A.prop("hand_holding_chai.png", 520, 1080, 560, shadow="soft", opacity=0)
chaiA = A.prop("chai_glass_top.png", 660, 880, 280, contact=True, opacity=0)

show(A, 0.0, 5.10)
drop(thaliA, 0.05, rot=-4)
tl.set(handA, 1.15, opacity=1)
tl.fromTo(handA, 1.15, dict(x=420, y=140), 0.75, "power3.out", x=0, y=0)
tl.to(handA, 2.85, 0.25, "power2.in", opacity=0)
tl.set(chaiA, 3.10, opacity=1)
drop(chaiA, 3.10, rot=6)
particles(A, 3.15, 5.05, 16)
drift(A, 0.0, 3.10, 28, -22)
look(A, 3.15, 720, 1000, 1.18, 1.85, "power2.inOut")

title("ভাত-ডাল খেয়েই", "গরম চা?", "peach", 0.10, 1.35, 2.95)
title("রোজকার", "অভ্যেস!", "gold", 3.15, 3.70, 4.95)

# ===== B 5.06-17.62  mustard paper:
#   5.06-11.02: "কিন্তু জানেন কি? এই এক কাপ চা আপনার শরীরের সব আয়রন নষ্ট করে দিচ্ছে?"
#   11.02-17.62: "গবেষণায় প্রমাণিত—খাবারের সাথে চা খেলে শরীর ৫০ শতাংশ পর্যন্ত কম আয়রন নিতে পারে"
B = R.scene("mustard_paper.jpg", ruled=True)
chaiB = B.prop("chai_glass_top.png", 140, 920, 300, contact=True, opacity=0)
ironB = B.prop("iron_sphere_glow.png", 560, 900, 340, contact=True, opacity=0)
cross1 = B.stroke("M 560 910 L 890 1230", width=22, color="#E3243B", draw=0, filters=SHADOW)
cross2 = B.stroke("M 890 910 L 560 1230", width=22, color="#E3243B", draw=0, filters=SHADOW)
cntB = B.counter(280, 740, "##", "%")
tl.set(cntB, 0.0, opacity=0)

show(B, 5.00, 17.70)
whip_in(B, 5.06)
tl.set(chaiB, 5.20, opacity=1)
drop(chaiB, 5.20, rot=-5)
tl.set(ironB, 6.60, opacity=1)
drop(ironB, 6.60, rot=10)
draw(cross1, 8.20, 0.30)
draw(cross2, 8.45, 0.30)
shake(B, 8.60, 12, 0.30)
tl.to([chaiB, ironB], 9.60, 0.50, "power2.out", scale=1.06)
look(B, 5.20, 540, 1020, 1.12, 5.40, "sine.inOut")

tl.to([chaiB, ironB, cross1, cross2], 10.95, 0.30, "power2.in", opacity=0)
tl.set(cntB, 11.20, opacity=1)
tl.fromTo(cntB, 11.20, dict(y=140), 0.45, "power3.out", y=0)
tl.to(cntB, 12.20, 0.55, "power2.out", scale=1.08)
roll(cntB, 50, 12.80)
source_card(
    B,
    180,
    1120,
    "St. John's Research Inst. · AJCN",
    "খাবারের সাথে ১ কাপ চা আয়রন শোষণ ৪৯%-৫৯% কমিয়ে দেয়।",
    "American Journal of Clinical Nutrition",
    14.80,
)
tl.to(cntB, 16.10, 0.55, "power2.out", scale=1.0)
look(B, 11.25, 540, 1000, 1.24, 6.00, "power1.inOut")
whip_out(B, 17.52)

title("শরীরের আয়রন", "নষ্ট হচ্ছে?", "pink", 5.25, 7.20, 10.85)
title("৫০% কম", "আয়রন!", "pink", 11.25, 13.80, 17.45)

# ===== C 17.62-23.95  stomach cutaway:
#   17.62-22.14: "চায়ের ভেতর থাকা ট্যানিন পেটে গিয়ে আয়রনকে তালা মেরে আটকে দেয়"
#   22.14-23.95: "রক্তে মিশতেই দেয় না"
C = R.scene("stomach_cutaway_burgundy.jpg")
tanninC = C.prop("molecule_amber.png", 160, 940, 320, shadow="soft", opacity=0)
ironC = C.prop("iron_sphere_glow.png", 600, 960, 300, shadow="soft", opacity=0)
lockC = C.prop("padlock_closed.png", 360, 880, 360, shadow="pw", opacity=0)
rbcC = C.prop("red_blood_cell.png", 640, 1280, 280, shadow="soft", opacity=0)
barrierC = C.stroke("M 520 920 L 520 1520", width=12, color="#E3243B", opacity=0)

show(C, 17.52, 24.05)
tilt_in(C, 17.62, -1920)
tl.set([tanninC, ironC], 17.85, opacity=1)
tl.fromTo(tanninC, 17.85, dict(x=-360), 0.65, "power3.out", x=0)
tl.fromTo(ironC, 17.85, dict(x=360), 0.65, "power3.out", x=0)
tl.to(tanninC, 19.30, 0.70, "power2.inOut", x=140)
tl.to(ironC, 19.30, 0.70, "power2.inOut", x=-140)
tl.set(lockC, 20.75, opacity=1)
drop(lockC, 20.75, rot=-5)
shake(C, 20.90, 14, 0.35)
look(C, 17.85, 540, 1050, 1.18, 4.10, "power2.out")

tl.to([tanninC, lockC], 22.00, 0.25, "power2.in", opacity=0)
tl.set([rbcC, barrierC], 22.15, opacity=1)
tl.fromTo(rbcC, 22.15, dict(x=300), 0.45, "power3.out", x=0)
tl.to(ironC, 22.50, 0.35, "power2.in", x=-40)
tl.to(ironC, 22.90, 0.25, "back.out(3)", x=-180)
shake(C, 22.85, 10, 0.25)
drift(C, 22.15, 23.90, -28, 18)
whip_out(C, 23.88)

title("ট্যানিন", "লক করে দেয়!", "cyan", 17.85, 20.30, 21.95)
title("রক্তে", "মিশতেই দেয় না", "pink", 22.15, 22.45, 23.80)

# ===== D 23.95-28.91  teal cloth:
#   24.03-28.76: "তাই চা ছাড়ার দরকার নেই—শুধু খাবার আর চায়ের মাঝে এক ঘণ্টার গ্যাপ রাখুন"
D = R.scene("teal_cloth_top.jpg")
openD = D.prop("padlock_open.png", 400, 560, 270, contact=True, opacity=0)
clockW = D.group(160, 840, 760, 760 * 944 / 903, shadow="pw", scale=0.78, opacity=0)
clockW.image("brass_clock_no_hands.png", 0, 0, 760)
CSVG = (0, 0, 760, 799, 0, 0, 760, 799)
hourH = clockW.line(375, 383, 375, 228, 16, "#1d1510", pivot=(375, 383), svg=CSVG)
minH = clockW.line(375, 383, 375, 150, 10, "#1d1510", pivot=(375, 383), svg=CSVG)
clockW.shape("ellipse", (375, 383, 18, 18), "#B8862E", svg=CSVG)

show(D, 23.88, 29.00)
whip_in(D, 23.95)
tl.set(openD, 24.10, opacity=1)
drop(openD, 24.10, rot=6)
tl.to(openD, 25.40, 0.45, "power2.out", scale=1.08)
tl.set(clockW, 25.90, opacity=1)
tl.fromTo(clockW, 25.90, dict(x=900, rot=14), 0.55, "expo.out", x=0, rot=0)
tl.set(hourH, 25.90, rot=30)
tl.fromTo(minH, 26.60, dict(rot=0), 1.90, "power2.inOut", rot=360)
tl.to(hourH, 26.60, 1.90, "power2.inOut", rot=60)
tl.to(clockW, 28.10, 0.35, "power2.out", scale=0.83)
look(D, 24.10, 540, 1140, 1.20, 4.60, "sine.inOut")
whip_out(D, 28.82)

title("১ ঘণ্টার", "গ্যাপ রাখুন!", "lime", 24.15, 26.80, 28.75)

# ===== E 28.91-33.08  emerald tiles:
#   29.06-33.08: "খাবারও হজম হবে, চায়ের মজাও থাকবে, শরীর পাবে পুরো আয়রন"
E = R.scene("emerald_tiles.jpg")
thaliE = E.prop("thali_top_v3.png", 60, 960, 460, contact=True, opacity=0)
chaiE = E.prop("chai_glass_top.png", 680, 1040, 300, contact=True, opacity=0)
sepE = E.stroke("M 550 880 L 550 1390", width=10, color="#3BE07A", opacity=0)
tickE = E.stroke("M 430 1560 L 500 1630 L 650 1470", width=26, color="#3BE07A", draw=0, filters=[("glow", 9)])

show(E, 28.82, END)
whip_in(E, 28.91)
tl.set([thaliE, chaiE, sepE], 29.10, opacity=1)
tl.fromTo(thaliE, 29.10, dict(x=-320), 0.55, "power3.out", x=0)
tl.fromTo(chaiE, 29.10, dict(x=320), 0.55, "power3.out", x=0)
draw(tickE, 31.10, 0.45)
tl.to([thaliE, chaiE], 31.50, 0.70, "power2.out", scale=1.08)
drift(E, 29.10, END, 0, -48)

title("পুরো", "আয়রন!", "lime", 29.10, 31.00, 32.85)

# ===== Sound: voiceover + SFX + procedural music (dark -> calm at 24.03s) =====
R.voice(VOICE)
R.sfx("thud", 0.10, 0.35)
R.sfx("whoosh", 1.15, 0.30)
R.sfx("click", 3.10, 0.32)
R.sfx("whoosh", 5.06, 0.35)
R.sfx("thud", 6.60, 0.35)
R.sfx("riser", 7.80, 0.30, 0.6)
R.sfx("thud", 8.55, 0.35)
R.sfx("pop", 11.20, 0.32)
R.sfx("tick", 13.70, 0.32)
R.sfx("paper", 15.00, 0.35)
R.sfx("whoosh", 17.62, 0.35)
R.sfx("thud", 20.75, 0.45)
R.sfx("pop", 22.15, 0.30)
R.sfx("thud", 22.85, 0.35)
R.sfx("ding_soft", 24.03, 0.42)
R.sfx("tick", 26.80, 0.30)
R.sfx("whoosh", 28.91, 0.35)
R.sfx("ding_soft", 31.10, 0.42)
R.music(procedural=True, switch=24.03)

R.run()
