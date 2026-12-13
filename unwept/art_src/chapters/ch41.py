"""Chapter 41 (Epilogue): Level Seven. One function per script panel."""
from chapter_kit import *
from shots import *
from locations import *
import chapter_kit as _ck
from chapters.ch40 import dock, duskdock, mot, hands_up
import random

MONL = dict(rim="#8ab8ff", shade="#1c2040", amb="#6a8ad0", amb_t=.18, key="#d8e8ff")
DAWNL = dict(rim="#ffc8a0", shade="#3a2a4a", amb="#d8a0a0", amb_t=.14, key="#fff0e0")
GL = dict(rim="#ffd8a0", shade="#3a3050", amb="#e0b090", amb_t=.14, key="#fff2dc")
SLEEP = dict(eyes="closed", mouth="flat", brow="soft")
SMILE = dict(eyes="normal", mouth="smile", brow="soft")
LAUGH = dict(eyes="closed", mouth="open", brow="soft")
WAVE = dict(eyes="normal", mouth="smile", brow="soft")
JOLT_CRY = dict(eyes="half", mouth="open", brow="worried", tears=True)
HAPPY_CRY = dict(eyes="closed", mouth="smile", brow="worried", tears=True)
TIRED = dict(eyes="half", mouth="smile", brow="worried", tears=True)
FOCUS = dict(eyes="normal", mouth="flat", brow="soft")
YEL = "#f2dc6a"
HAND = "#e8d4c4"


def px(x, y, w, h, c, op=None):
    return R(x, y, w, h, c, op=op)


def paper(x, y, w, h, seed, rot=0, col="#efe6d0"):
    rnd = random.Random(seed)
    g = R(0, 0, w, h, col, stroke="#b8ac94", sw=1.5)
    for _ in range(5):
        a, b = rnd.uniform(6, w - 6), rnd.uniform(6, h - 6)
        g += P(f"M {a:.0f},{b:.0f} q {rnd.uniform(-14, 14):.0f},{rnd.uniform(-14, 14):.0f} {rnd.uniform(8, 26):.0f},{rnd.uniform(-8, 8):.0f}", stroke="#5a5a6a", sw=1.4, op=.8)
    g += R(w * .12, h * .62, w * .5, h * .22, "none", stroke="#6a7a9a", sw=1.3)
    g += C(w * .72, h * .3, min(w, h) * .12, "none", stroke="#9a5a5a", sw=1.3)
    return G(g, x, y, 1, rot=rot)


def room(h, seed, win="dawn", mon_glow=True, hy=None):
    """Lily's cluttered apartment: wall of game sketches, window, floor."""
    rnd = random.Random(seed)
    sky = {"dawn": ("#f0b890", "#7a5a7a"), "night": ("#101830", "#04060e"), "dusk": ("#e07a5a", "#3a2a4a")}[win]
    g = vgrad(W, h, [(0, "#3a3450"), (1, "#241e34")])
    g += R(0, h * .86, W, h * .14, "#1a1522")
    g += R(30, 40, 170, 230, "#1a1420")
    wid = uid("win")
    g += f'<defs><linearGradient id="{wid}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{sky[1]}"/><stop offset="1" stop-color="{sky[0]}"/></linearGradient></defs>'
    g += R(40, 50, 150, 210, f"url(#{wid})") + R(112, 50, 5, 210, "#1a1420") + R(40, 150, 150, 5, "#1a1420")
    if win == "dawn":
        g += rglow(115, 240, 160, "#ffd0a0", .4)
    for i in range(9):
        g += paper(240 + (i % 5) * 108 + rnd.uniform(-8, 8), 50 + (i // 5) * 120 + rnd.uniform(-6, 6), 84, 104, seed * 10 + i, rot=rnd.uniform(-7, 7))
    return g


def monitor(x, y, w, h, glow="#6ab0ff", back=False):
    g = R(x - w / 2 - 10, y - h / 2 - 10, w + 20, h + 20, "#14121c", rx=8)
    g += R(x - w / 2, y - h / 2, w, h, "#1c2c4a" if not back else "#0a0a12")
    g += R(x - 14, y + h / 2 + 10, 28, 30, "#14121c") + R(x - 50, y + h / 2 + 38, 100, 8, "#14121c", rx=3)
    return g


def desk(y, h, items=True, seed=1):
    g = R(0, y, W, h - y, "#5a3e2c") + R(0, y, W, 8, "#8a6a4a") + R(0, y + 8, W, 6, "#000", op=.25)
    if items:
        g += R(40, y - 38, 44, 38, "#e8e0d0", rx=5, stroke="#8a8070", sw=2) + E(62, y - 38, 22, 5, "#5a3a2a")
        g += R(110, y - 6, 120, 6, "#d8d0c0", op=.9)
    return g


# ---------------------------------------------------------------- P1
def p1():
    h = 600
    g = room(h, 1, "dawn")
    g += monitor(170, 330, 220, 130)
    g += rglow(170, 330, 260, "#6ab0ff", .3)
    g += hd("lily17", 520, 330, 1.05, SLEEP, MONL, rot=14)
    g += desk(430, h) + R(300, 420, 150, 14, "#2a2a34", rx=3) + paper(560, 408, 90, 30, 77, rot=-4)
    g += P("M 440,392 l 38,-12", stroke="#e8c050", sw=5) 
    g += dim_(h)
    return panel(h, g + vignette(W, h, .5), zone="bottom")


def dim_(h):
    return R(0, 0, W, h, "#0a0614", op=.12)


# ---------------------------------------------------------------- P2
def p2():
    h = 580
    g = duskdock(h, 4101, "dawn", .42, .84)
    g += rglow(400, h * .42, 380, "#ffe0a8", .35)
    g += hd("miriam", 230, h * .6, 1.05, WAVE, DAWNL)
    g += hd("jonah", 560, h * .62, 1.0, WAVE, DAWNL, flip=True)
    g += dock(h, h * .9) + dim_(h) * 0 + mot(W, h, 20, 41, rmax=2, y0=h * .3)
    return panel(h, g + vignette(W, h, .35), zone="top", at=[(30, 4, 42)])


# ---------------------------------------------------------------- P3
def p3():
    h = 520
    g = duskdock(h, 4102, "dawn", .45, .8) + rglow(400, h * .45, 420, "#ffe0a8", .5)
    g += fig("miriam", "miriam", 310, h * .8, .3, SMILE, rim="#ffd8a0", lit=DAWNL)
    g += fig("jonah", "jonah", 400, h * .8, .3, SMILE, rim="#ffd8a0", lit=DAWNL)
    g += dock(h, h * .8) + mot(W, h, 30, 42, rmax=2.2, y0=h * .2)
    return panel(h, g + vignette(W, h, .4), zone="top")


# ---------------------------------------------------------------- P4
def p4():
    h = 620
    g = duskdock(h, 4103, "dawn", .4, .9) + rglow(240, h * .3, 360, "#ffe0a8", .4)
    s, z = shot_close("jonah", h, LAUGH, DAWNL, side=1)
    g += s + mot(W, h, 18, 43, rmax=2, y0=h * .1)
    return panel(h, g + vignette(W, h, .35), zone=z, at=[(4, 8, 44)])


# ---------------------------------------------------------------- P5
def p5():
    h = 640
    g = room(h, 5, "dawn") + desk(h * .84, h, False) + rglow(400, h * .4, 380, "#ffd0a0", .25)
    s, z = shot_close("lily17", h, JOLT_CRY, DAWNL, side=1, tilt=-6)
    g += s
    return panel(h, g + vignette(W, h, .45), zone=z, at=[(4, 62, 42)])


# ---------------------------------------------------------------- P6
def p6():
    h = 640
    g = vgrad(W, h, [(0, "#1c2236"), (1, "#0e1020")])
    g += R(60, 40, 680, 440, "#10121c", rx=16) + R(84, 62, 632, 396, "#1a3a66")
    g += rglow(400, 260, 420, "#6ab0ff", .3)
    # window chrome and folder
    g += R(84, 62, 632, 34, "#2a4a80") + T(100, 88, "documents / old", 22, "#cfe0ff", font="VT323")
    g += P("M 130,150 l 56,0 l 14,16 l 70,0 l 0,86 l -140,0 Z", "#f0c050") + R(130, 176, 140, 76, "#ffd870")
    g += T(200, 290, "untitled_mom_build_09", 28, "#ffffff", font="VT323", anchor="middle")
    for i, (nm, xx) in enumerate((("sprites", 360), ("lake_v1.bmp", 500), ("notes.txt", 620))):
        g += R(xx - 24, 170, 48, 62, "#cfe0ff", op=.8) + T(xx, 262, nm, 20, "#cfe0ff", font="VT323", anchor="middle", op=.8)
    g += R(460, 340, 220, 90, "#0e2244", rx=6) + T(480, 382, "last opened", 20, "#8aa8d8", font="VT323") + T(480, 414, "a long time ago", 24, "#cfe0ff", font="VT323")
    g += R(0, 480, W, 160, "#2a1e2c") + R(0, 480, W, 8, "#4a3a44")
    # sticky note on the bezel edge
    note = R(0, 0, 150, 150, "#f4e07a", stroke="#c8b050", sw=2) + R(0, 0, 150, 18, "#e4cf60")
    note += T(75, 62, "for jonah", 24, "#6a5a2a", font="Caveat", anchor="middle") + T(75, 92, "& lily", 24, "#6a5a2a", font="Caveat", anchor="middle")
    note += T(75, 126, "(unfinished)", 20, "#8a6a3a", font="Caveat", anchor="middle")
    g += G(note, 620, 420, 1, rot=7) + E(710, 580, 80, 8, "#000", op=.4, flt="blur6")
    return panel(h, g + vignette(W, h, .5), zone="bottom")


# ---------------------------------------------------------------- P7
def p7():
    h = 700
    cells = [(0, "night", "sketch"), (1, "dawn", "code"), (2, "dusk", "test")]
    g = R(0, 0, W, h, "#0a0814")
    cw = 266
    ch = h * .76
    exprs = [FOCUS, dict(eyes="half", mouth="flat", brow="worried"), dict(eyes="wide", mouth="o", brow="soft")]
    for i, win, kind in cells:
        x0 = i * (cw + 1)
        c = room(ch, 20 + i, win)
        c += monitor(60, ch * .5, 100, 70, glow="#6ab0ff") if kind != "sketch" else ""
        if kind == "sketch":
            c += G(paper(0, 0, 110, 150, 61, rot=-6, col="#f4ecd8"), 20, ch * .5, 1)
        if kind == "code":
            for j in range(6):
                c += R(30, ch * .5 - 30 + j * 10, 20 + (j * 37) % 50, 5, ["#8aff9a", "#6ab0ff", "#ffd870"][j % 3], op=.9)
        if kind == "test":
            c += R(20, ch * .5 - 30, 80, 56, "#2a5a9a") + E(60, ch * .5 - 2, 12, 12, "#ffe070", flt="glow")
        c += rglow(80, ch * .5, 200, "#6ab0ff", .25)
        c += hd("lily17", 175, ch * .56, .8, exprs[i], MONL if win != "dawn" else DAWNL, rot=[-8, 6, 0][i], flip=(i == 1))
        c += desk(ch * .84, ch, True, i)
        c += P(f"M {60 + i * 20},{ch * .3} l 40,60", stroke="#e8c050", sw=5, op=.9) if kind != "test" else ""
        cid = uid("cl")
        g += f'<defs><clipPath id="{cid}"><rect x="{x0}" y="0" width="{cw}" height="{ch}"/></clipPath></defs><g clip-path="url(#{cid})">' + G(c, x0, 0, 1) + "</g>"
    g += mot(W, h, 20, 44, col="#ffe8a0", rmax=2)[:0]
    g += R(0, ch, W, h - ch, "#0a0814")
    return panel(h, g + vignette(W, h, .4), zone="bottom")


# ---------------------------------------------------------------- pixel helpers
def pxlake(x0, y0, w, h, c=16, seed=1, sun=True, figs=True):
    """A chunky pixel-art lake at sunrise with a dock and two waving figures."""
    g = ""
    bands = ["#2a2a6a", "#3a3a8a", "#5a4a9a", "#8a5a9a", "#c87a8a", "#f0a07a", "#ffc890", "#ffe0a8"]
    hz = y0 + h * .55
    n = int((hz - y0) // c) + 1
    for r in range(n):
        g += px(x0, y0 + r * c, w, c, bands[min(len(bands) - 1, int(r / n * len(bands)))])
    for r in range(int((y0 + h - hz) // c) + 1):
        col = ["#e8b890", "#c8809a", "#6a5aa0", "#3a4a8a", "#2a3a7a", "#243268"][min(5, r)]
        g += px(x0, hz + r * c, w, c, col)
    rnd = random.Random(seed)
    for _ in range(14):
        g += px(x0 + int(rnd.uniform(0, w) // c) * c, hz + int(rnd.uniform(1, 6)) * c, c * rnd.choice((2, 3)), c, "#ffe8b8", op=.7)
    if sun:
        sx = x0 + w * .5
        for r in range(4):
            wd = (4 - r) * c * 2
            g += px(sx - wd / 2, hz - (r + 1) * c, wd, c, "#fff0b8" if r < 2 else "#ffe090")
    # hills
    for k, hh in enumerate((2, 3, 2, 1, 2)):
        g += px(x0 + k * (w // 5), hz - hh * c, w // 5 + 1, hh * c, "#3a2a5a")
    # dock
    dy = y0 + h * .78
    g += px(x0 + w * .22, dy, w * .56, c, "#8a5a3a") + px(x0 + w * .22, dy + c, w * .56, c // 2, "#5a3a2a")
    for k in range(5):
        g += px(x0 + w * .24 + k * w * .12, dy + c, c // 2, c * 2, "#4a2e1e")
    if figs:
        for fx, col in ((x0 + w * .36, "#e8d0c0"), (x0 + w * .62, "#f0f0f0")):
            fx = int(fx // c) * c
            g += px(fx, dy - 4 * c, c, c, col) + px(fx, dy - 3 * c, c, 2 * c, "#4a6aaa" if col != "#e8d0c0" else "#9a5a6a")
            g += px(fx - c, dy - 5 * c, c, c, col) + px(fx + c, dy - 5 * c, c, c, col)
            g += px(fx - c, dy - 3 * c, c, c, "#4a6aaa" if col != "#e8d0c0" else "#9a5a6a") + px(fx + c, dy - 3 * c, c, c, "#4a6aaa" if col != "#e8d0c0" else "#9a5a6a")
            g += px(fx - c * .5, dy - 1 * c, c * .5, c, "#2a2a3a") + px(fx + c * .5, dy - 1 * c, c * .5, c, "#2a2a3a")
    return g


def crt(h, inner, y0=40, y1=None, glow="#9ab8ff"):
    """Wrap a screen drawing in a monitor bezel with desk edge."""
    y1 = y1 if y1 is not None else h - 40
    g = R(0, 0, W, h, "#0c0a14") + R(20, y0 - 20, W - 40, y1 - y0 + 40, "#16121e", rx=18)
    g += inner
    g += rglow(W / 2, (y0 + y1) / 2, 520, glow, .12)
    return g


# ---------------------------------------------------------------- P8
def p8():
    h = 640
    y0, y1 = 50, 590
    inner = pxlake(50, y0, 700, y1 - y0, 20, 8)
    inner += R(60, 60, 220, 56, "#0a0a1a", op=.75) + T(76, 104, "LEVEL 7", 56, "#ffe890", font="VT323")
    for k in range(0, y1 - y0, 6):
        inner += R(50, y0 + k, 700, 1.5, "#000", op=.08)
    g = crt(h, inner, y0, y1)
    return panel(h, g + vignette(W, h, .4), zone="bottom")


# ---------------------------------------------------------------- P9
def p9():
    h = 640
    g = R(0, 0, W, h, "#16121e") + R(0, 0, W, h * .45, "#1a3a66", op=.5) + rglow(300, 180, 500, "#6ab0ff", .3)
    g += R(0, h * .86, W, h * .14, "#14101a")
    note = R(0, 0, 400, 340, "#f4e07a", stroke="#c8b050", sw=3) + R(0, 0, 400, 36, "#e4cf60")
    note += T(200, 110, "for jonah & lily", 32, "#5a4a22", font="Caveat", anchor="middle")
    note += T(200, 215, "(unfinished)", 40, "#8a6a3a", font="Caveat", anchor="middle", op=.8)
    note += P("M 40,206 Q 200,192 360,212", stroke="#2a2a5a", sw=6)
    note += T(200, 300, "(finished)", 46, "#2a2a5a", font="Caveat", anchor="middle")
    g += E(300, 490, 200, 14, "#000", op=.4, flt="blur10") + G(note, 110, 130, 1, rot=-3)
    pen = R(0, 0, 220, 16, "#2a2a3a", rx=7) + R(200, 3, 36, 10, "#d8d8e0", rx=4) + P("M -2,8 l -22,0", stroke="#222", sw=4)
    from cast import kit
    gx0, gy0 = kit.hand_grip(0, 0, 1, 3.0, -30, "hold")
    wx, wy = 590 - gx0, 270 - gy0
    s, z = shot_hand(h, "hold", x=wx, y=wy, s=3.0, ang=-30, skin=HAND, lit=MONL)
    g += s + G(pen, 590 - 97, 270 + 51, 1, rot=-32)
    return panel(h, g + vignette(W, h, .45), zone="top")


# ---------------------------------------------------------------- P10
def p10():
    h = 460
    y0, y1 = 24, h - 24
    c = 8
    g = ""
    bands = ["#06081a", "#0a1030", "#101a48", "#1a2a62", "#2a3a7a"]
    hz = y0 + (y1 - y0) * .62
    for r in range(int((hz - y0) // c) + 1):
        g += px(60, y0 + r * c, 680, c, bands[min(4, int(r * 5 / ((hz - y0) / c)))])
    rnd = random.Random(10)
    for _ in range(40):
        g += px(60 + int(rnd.uniform(0, 680) // c) * c, y0 + int(rnd.uniform(0, 14)) * c, c / 2, c / 2, "#ffffff", op=.8)
    # lake
    for r in range(int((y1 - hz) // c) + 1):
        g += px(60, hz + r * c, 680, c, ["#2a3a7a", "#1e2c68", "#162258", "#101a48", "#0c1438"][min(4, r // 2)])
    for k in range(10):
        g += px(60 + int(rnd.uniform(0, 600) // c) * c, hz + (k % 5 + 1) * c * 2, c * 4, c / 2, "#8aa8ff", op=.4)
    # hill
    hx = 470
    for r in range(9):
        wd = (r + 1) * c * 5
        g += px(hx - wd / 2, hz - (9 - r) * c, wd, c, "#12102a" if r > 1 else "#1a1840")
    # lantern
    ly = hz - 9 * c - 4
    g += px(hx - c / 2, ly - 3 * c, c, 3 * c, "#2a2230") + px(hx - c, ly - 5 * c, c * 2, 2 * c, "#ffd870") + px(hx - c * 1.5, ly - 5.5 * c, c * 3, c / 2, "#2a2230")
    g += rglow(hx, ly - 4 * c, 90, "#ffd870", .5)
    # title
    g += T(400, 120, "STILLWATER", 110, "#ffe890", font="VT323", anchor="middle")
    g += T(400, 120, "STILLWATER", 110, "#ffe890", font="VT323", anchor="middle", op=.4, flt="glow")
    g += T(400, 168, "- for jonah & lily -", 34, "#cfd8ff", font="VT323", anchor="middle")
    g += T(400, 392, "PRESS START", 44, "#ffffff", font="VT323", anchor="middle")
    for k in range(0, y1 - y0, 6):
        g += R(60, y0 + k, 680, 1.5, "#000", op=.1)
    g = R(0, 0, W, h, "#0c0a14") + R(30, 6, 740, h - 12, "#16121e", rx=14) + g
    return panel(h, g + vignette(W, h, .35), zone="top", drop=())


# ---------------------------------------------------------------- P11
def p11():
    h = 640
    inner = ""
    c = 12
    rnd = random.Random(11)
    for r in range(0, 540 // c):
        inner += px(50, 50 + r * c, 700, c, ["#08081a", "#0c1030", "#121a46", "#1a2860"][min(3, r * 4 // (540 // c))])
    for _ in range(60):
        inner += px(50 + int(rnd.uniform(0, 700) // c) * c, 50 + int(rnd.uniform(0, 540) // c) * c, c / 2, c / 2, "#ffffff", op=.55)
    inner += px(50, 470, 700, 120, "#0a1030") + px(50, 470, 700, c, "#2a3a7a")
    for k in range(8):
        inner += px(50 + int(rnd.uniform(0, 640) // c) * c, 490 + (k % 4) * 22, c * 4, c / 2, "#8aa8ff", op=.35)
    g = crt(h, inner, 50, 590)
    return panel(h, g + vignette(W, h, .4), zone="top")


# ---------------------------------------------------------------- P12
def p12():
    h = 720
    g = room(h, 12, "night") + R(0, 0, W, h, "#0a0f20", op=.55) + rglow(560, 300, 520, "#8ab8ff", .35)
    g += monitor(600, 250, 260, 160, glow="#8ab8ff")
    g += R(470, 170, 260, 160, "#1c3a6a") + T(600, 262, "START", 60, "#ffe890", font="VT323", anchor="middle")
    g += hd("lily17", 250, 380, 1.9, TIRED, MONL, rot=-4)
    g += R(0, 600, W, 120, "#3a2a22") + R(0, 600, W, 8, "#6a5040")
    g += R(420, 580, 300, 20, "#22222c", rx=4) + R(560, 570, 120, 18, "#3a5a9a", rx=4, stroke="#8ab8ff", sw=2) + T(620, 586, "START", 14, "#fff", font="VT323", anchor="middle")
    g += rglow(620, 575, 80, "#8ab8ff", .5)
    return panel(h, g + vignette(W, h, .45), zone="bottom", at=[(56, 66), (6, 82, 46)])
