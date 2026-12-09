"""Day 40/45 · Consistency & Standards, explained with the search lens every app shares and Google's family of apps.

Every app's search icon is the same lens. Imagine Instagram's search as a torch, YouTube's as binoculars, Gmail's as a
fish: you'd keep hunting. Instead lens = search, three lines = menu, pull down = refresh; learn once, works everywhere.
Things that are the same should look and work the same. Google: Gmail, Drive, Photos share buttons, colours, swipes.
Inside your own app too: a green Save on one page and a blue one on another makes users stop and wonder. Tip: check for
an existing standard before inventing an icon; build a design system and stick to it. Day 02 pattern; hook pays off
yesterday's teaser. Voice: Rakhi's Day 40 recording at assets/voice/day40/full.mp3 (content-verified); script in
docs/scripts/day40.md.
"""
import os, sys, math
from engine import *
from fx import Stage, dot_text, flash, ring
import day02_hicks_law as D

D.DAY, D.NEXT = 40, "Affordances & Signifiers"
W, H = 1080, 1920
GB, GR, GY, GG = (0.26, 0.52, 0.96), (0.92, 0.26, 0.21), (0.98, 0.74, 0.02), (0.20, 0.66, 0.33)   # Google colours
RED, GREEN, BLUE, YELLOW, ORANGE, COLS = D.RED, D.GREEN, D.BLUE, D.YELLOW, D.ORANGE, D.COLS
ANCHOR = D.ANCHOR
stage = Stage(W, H, ANCHOR)
K, hud, mono, phone = D.K, D.hud, D.mono, D.phone
DARK = (0.05, 0.05, 0.05)
GREY = (0.40, 0.40, 0.44)
CARD = (0.13, 0.13, 0.15)


def lens(c, x, y, s=1.0, col=DOT, a=1.0):
    c.c.new_path(); c.c.set_source_rgba(*col, a); c.c.set_line_width(5 * s)
    c.c.arc(x - 6 * s, y - 6 * s, 16 * s, 0, 6.2832); c.c.stroke()
    c.c.new_path(); c.c.move_to(x + 6 * s, y + 6 * s); c.c.line_to(x + 20 * s, y + 20 * s); c.c.stroke(); c.c.new_path()


def burger(c, x, y, s=1.0, col=DOT, a=1.0):
    for i in range(3):
        c.fill_rrect(x - 20 * s, y - 14 * s + i * 12 * s, 40 * s, 5 * s, 2.5 * s, col, a)


def refresh(c, x, y, s=1.0, col=DOT, a=1.0, rot=0.0):
    c.c.new_path(); c.c.set_source_rgba(*col, a); c.c.set_line_width(5 * s)
    c.c.arc(x, y, 18 * s, rot + 0.5, rot + 5.6); c.c.stroke()
    ex, ey = x + 18 * s * math.cos(rot + 5.6), y + 18 * s * math.sin(rot + 5.6)
    c.c.new_path(); c.c.move_to(ex - 8 * s, ey - 8 * s); c.c.line_to(ex + 6 * s, ey - 2 * s); c.c.line_to(ex - 2 * s, ey + 10 * s); c.c.close_path(); c.c.fill(); c.c.new_path()


def torch(c, x, y, s=1.0, a=1.0):
    c.fill_rrect(x - 8 * s, y - 4 * s, 16 * s, 34 * s, 4 * s, (0.7, 0.7, 0.74), a)
    c.c.new_path(); c.c.set_source_rgba(0.7, 0.7, 0.74, a)
    c.c.move_to(x - 16 * s, y - 20 * s); c.c.line_to(x + 16 * s, y - 20 * s); c.c.line_to(x + 8 * s, y - 4 * s); c.c.line_to(x - 8 * s, y - 4 * s); c.c.close_path(); c.c.fill()
    c.c.set_source_rgba(*YELLOW, 0.5 * a); c.c.move_to(x - 16 * s, y - 22 * s); c.c.line_to(x - 30 * s, y - 50 * s); c.c.line_to(x + 30 * s, y - 50 * s); c.c.line_to(x + 16 * s, y - 22 * s); c.c.close_path(); c.c.fill(); c.c.new_path()


def binoculars(c, x, y, s=1.0, a=1.0):
    for dx in (-14, 14):
        c.c.new_path(); c.c.set_source_rgba(0.7, 0.7, 0.74, a); c.c.arc(x + dx * s, y + 6 * s, 13 * s, 0, 6.2832); c.c.fill()
        c.fill_rrect(x + dx * s - 7 * s, y - 18 * s, 14 * s, 20 * s, 4 * s, (0.7, 0.7, 0.74), a)
    c.c.new_path()


def fish(c, x, y, s=1.0, a=1.0):
    c.c.new_path(); c.c.set_source_rgba(*ORANGE, a); c.c.save(); c.c.translate(x - 4 * s, y); c.c.scale(1.0, 0.6)
    c.c.arc(0, 0, 20 * s, 0, 6.2832); c.c.restore(); c.c.fill()
    c.c.move_to(x + 12 * s, y); c.c.line_to(x + 30 * s, y - 12 * s); c.c.line_to(x + 30 * s, y + 12 * s); c.c.close_path(); c.c.fill()
    c.c.set_source_rgba(0, 0, 0, a); c.c.arc(x - 14 * s, y - 3 * s, 3 * s, 0, 6.2832); c.c.fill(); c.c.new_path()


def search_bar(c, x, y, w, name, col, icon, a=1.0):
    c.fill_rrect(x, y, w, 90, 45, CARD, a)
    c.font(SANS, 26, True); c.text(x + 30, y + 54, name, col, a)
    icon(c, x + w - 60, y + 46, 1.0, a=a) if icon is not lens else lens(c, x + w - 60, y + 46, 1.0, DOT, a)


# ------------------------------------------------------------------ scenes
APPS = [("Instagram", (0.88, 0.28, 0.55), torch), ("YouTube", (0.95, 0.15, 0.15), binoculars), ("Gmail", GR, fish)]
def s2(cv, t, d, st):                                     # what if: torch, binoculars, fish → you'd keep hunting
    def world(c):
        c.pill(W / 2, 520, "socho, ek din…", size=30, fam=MONO, col=DARK, bg=(0.95, 0.95, 0.96), bold=True)
        for j, (name, col, ic) in enumerate(APPS):
            at = 0.6 + j * 1.2
            k = ease(min(1, max(0, (t - at) / 0.4)))
            if k <= 0: continue
            y = 640 + j * 150
            c.fill_rrect(W / 2 - 380, y, 760, 110, 55, CARD, k)
            c.font(SANS, 30, True); c.text(W / 2 - 330, y + 66, name + " search", col, k)
            ic(c, W / 2 + 290, y + 60, 1.3, a=k)
            c.font(SANS, 44, True); c.text(W / 2 + 190, y + 72, "?", YELLOW, k * 0.9)
        if t > 4.2: white_pill(c, W / 2, 1180, "bas dhoondhte reh jaaoge", 38)
    stage.compose(cv, t, d, world, K((0, (W / 2, 760), 1.1), (d - 0.4, (W / 2, 880), 1.0)), seed=2)
    hud(cv)


def s3(cv, t, d, st):                                     # shared vocabulary: lens = search, ☰ = menu, pull = refresh; learned once
    def world(c):
        rows = [(lens, "search", 0.3), (burger, "menu", 1.3), (refresh, "refresh", 2.3)]
        for j, (ic, lab, at) in enumerate(rows):
            k = ease(min(1, max(0, (t - at) / 0.4)))
            if k <= 0: continue
            y = 620 + j * 170
            c.c.new_path(); c.c.set_source_rgba(*CARD, k); c.c.arc(W / 2 - 220, y, 64, 0, 6.2832); c.c.fill()
            if ic is refresh: refresh(c, W / 2 - 220, y, 1.4, DOT, k, rot=t * 2)
            else: ic(c, W / 2 - 220, y, 1.4, DOT, k)
            c.font(MONO, 40, True); c.text(W / 2 - 120, y + 14, "=", DIM, k)
            c.font(SANS, 46, True); c.text(W / 2 - 50, y + 16, lab, GB, k)
        if t > 3.6:
            k = ease(min(1, (t - 3.6) / 0.5))
            for i, col in enumerate([(0.88, 0.28, 0.55), (0.95, 0.15, 0.15), GR, GG, GB]):
                x = W / 2 - 280 + i * 140
                c.fill_rrect(x - 50, 1150, 100, 100, 26, col, k)
                lens(c, x, 1200, 1.0, (1, 1, 1), k)
            c.pill(W / 2, 1320, "ek baar seekha, har app mein chala", size=30, fam=SANS, col=DARK, bg=GREEN, bold=True, a=k)
    stage.compose(cv, t, d, world, K((0, (W / 2, 800), 1.08), (3.4, (W / 2, 960), 1.0), (d - 0.4, (W / 2, 980), 1.0)), seed=3)
    hud(cv)


def s4(cv, t, d, st):                                     # law named: same things should look the same and work the same
    def world(c):
        c.pill(W / 2, 480, "ise kehte hain", size=28, fam=MONO, col=DARK, bg=(0.95, 0.95, 0.96), bold=True)
        dot_text(c, "CONSISTENCY", 104, W / 2, 600, ease(1 - t / 0.8), col=GB)
        dot_text(c, "& STANDARDS", 104, W / 2, 720, ease(1 - (t - 0.2) / 0.8), col=GB)
        for j, (lab, at) in enumerate([("dikhe ek jaisa", 2.2), ("kaam kare ek jaisa", 3.4)]):
            if t > at:
                k = ease(min(1, (t - at) / 0.4))
                c.pill(W / 2 - 200 + j * 400, 900, lab, size=30, fam=SANS, col=DARK, bg=GG if j else GY, bold=True, a=k)
    stage.compose(cv, t, d, world, K((0, (W / 2, 660), 1.15), (1.9, (W / 2, 860), 1.0), (d - 0.4, (W / 2, 880), 1.02)), seed=4)
    hud(cv); flash(cv, t, 0.2)


def mini_app(c, cx, cy, name, col, a=1.0):
    phone(c, cx, cy, 250, 460)
    x0, y0 = cx - 125, cy - 230
    c.fill_rrect(x0 + 16, y0 + 50, 218, 50, 25, CARD, a)
    lens(c, x0 + 46, y0 + 74, 0.7, DOT, a)
    c.font(SANS, 22, True); c.text(x0 + 72, y0 + 82, name, col, a)
    for i in range(4):
        c.fill_rrect(x0 + 20, y0 + 130 + i * 60, 210, 44, 10, CARD, a * 0.7)
    c.c.new_path(); c.c.set_source_rgba(*GB, a); c.c.arc(x0 + 196, y0 + 400, 26, 0, 6.2832); c.c.fill(); c.c.new_path()
    c.fill_rrect(x0 + 186, y0 + 398, 20, 4, 2, (1, 1, 1), a); c.fill_rrect(x0 + 194, y0 + 390, 4, 20, 2, (1, 1, 1), a)


def s5(cv, t, d, st):                                     # Google: Gmail, Drive, Photos share buttons, colours, swipes
    def world(c):
        c.font(SANS, 46, True); c.text(W / 2 - c.text_w("Google ko dekho") / 2, 560, "Google ko dekho", GB)
        for j, (name, col, at) in enumerate([("Gmail", GR, 0.3), ("Drive", GY, 0.9), ("Photos", GG, 1.5)]):
            k = ease(min(1, max(0, (t - at) / 0.4)))
            if k <= 0: continue
            mini_app(c, W / 2 - 300 + j * 300, 900, name, col, k)
        for j, (lab, at) in enumerate([("wahi button", 2.4), ("wahi rang", 3.0), ("wahi swipe", 3.6)]):
            if t > at:
                c.pill(W / 2 - 300 + j * 300, 1200, lab, size=26, fam=SANS, col=DARK, bg=(0.95, 0.95, 0.96), bold=True)
        if t > 4.4: white_pill(c, W / 2, 1310, "ek seekha, baaki pehle se aate hain", 32)
    stage.compose(cv, t, d, world, K((0, (W / 2, 900), 1.0), (d - 0.4, (W / 2, 940), 1.0)), seed=5)
    hud(cv)


def s6(cv, t, d, st):                                     # inside your own app: green Save here, blue Save there → "same or different?"
    def world(c):
        c.font(SANS, 46, True); c.text(W / 2 - c.text_w("apne hi app mein") / 2, 560, "apne hi app mein", GB)
        for j, (pg, col, at) in enumerate([("Page 1", GREEN, 0.4), ("Page 2", BLUE, 1.4)]):
            k = ease(min(1, max(0, (t - at) / 0.4)))
            if k <= 0: continue
            cx = W / 2 - 220 + j * 440
            c.fill_rrect(cx - 190, 650, 380, 420, 26, CARD, k)
            c.font(MONO, 26, True); c.text(cx - c.text_w(pg) / 2, 700, pg, DIM, k)
            for i in range(3): c.fill_rrect(cx - 150, 740 + i * 60, 300, 36, 10, (0.20, 0.20, 0.23), k)
            c.fill_rrect(cx - 110, 960, 220, 70, 35, col, k)
            c.font(SANS, 30, True); c.text(cx - c.text_w("Save") / 2, 1006, "Save", DARK if j == 0 else (1, 1, 1), k)
        if t > 2.6:
            c.font(SANS, 80, True); c.text(W / 2 - 20, 900, "?", YELLOW)
        if t > 3.4: white_pill(c, W / 2, 1180, "ye wahi hai, ya kuch aur?", 38)
    stage.compose(cv, t, d, world, K((0, (W / 2, 860), 1.05), (d - 0.4, (W / 2, 920), 1.0)), seed=6)
    hud(cv)


def s7(cv, t, d, st):                                     # tip: reuse existing standards; build a design system and stick to it
    def world(c):
        c.font(SANS, 46, True); c.text(W / 2 - c.text_w("naya icon? pehle poochho") / 2, 560, "naya icon? pehle poochho", GB)
        if t > 0.4:
            k = ease(min(1, (t - 0.4) / 0.4))
            c.fill_rrect(W / 2 - 400, 640, 800, 120, 24, CARD, k)
            c.font(SANS, 30, True); c.text(W / 2 - 360, 712, "duniya pehle se kya use karti hai?", DOT, k)
        if t > 2.0:
            k = ease(min(1, (t - 2.0) / 0.4))
            c.font(MONO, 30, True); c.text(W / 2 - c.text_w("DESIGN SYSTEM") / 2, 850, "DESIGN SYSTEM", GY, k)
            items = [(lambda cc, x, y, a: cc.fill_rrect(x - 70, y - 30, 140, 60, 30, GB, a), "button"),
                     (lambda cc, x, y, a: [cc.fill_rrect(x - 75 + i * 52, y - 22, 44, 44, 10, col, a) for i, col in enumerate([GB, GR, GY])], "rang"),
                     (lambda cc, x, y, a: lens(cc, x, y, 1.3, DOT, a), "icons")]
            for i, (draw, lab) in enumerate(items):
                x = W / 2 - 260 + i * 260
                c.fill_rrect(x - 115, 890, 230, 200, 24, CARD, k)
                draw(c, x, 970, k)
                c.font(SANS, 26, True); c.text(x - c.text_w(lab) / 2, 1060, lab, DOT, k)
        if t > 4.0: white_pill(c, W / 2, 1200, "har screen par, usi par tike raho", 34)
    stage.compose(cv, t, d, world, K((0, (W / 2, 760), 1.05), (d - 0.4, (W / 2, 920), 1.0)), seed=8)
    hud(cv)


# Narration: the approved Day 40 script (docs/scripts/day40.md, Devanagari version). Voice-overs use exactly these lines.
SCENES = [
    Scene("हर ऐप में सर्च का आइकॉन, एक ही लेंस। कभी सोचा, क्यों? डे फ़ोर्टी में, आज इस लेंस का राज़।", "", D.s0, min_dur=4.6,
          sfx=[(0.0, "riser"), (1.5, "pop_hi")]),
    Scene("सोचो, एक दिन इंस्टाग्राम में सर्च बन जाए एक टॉर्च, यूट्यूब में दूरबीन, और जीमेल में, एक मछली। आप हर ऐप में, बस ढूँढते रह जाओगे।", "", s2,
          min_dur=6.0, whoosh=True, sfx=[(0.6, "pop"), (1.8, "pop"), (3.0, "pop_lo"), (4.2, "buzz")]),
    Scene("पर ऐसा होता नहीं। लेंस मतलब सर्च, तीन लाइनें मतलब मेन्यू, और नीचे खींचो, तो रिफ़्रेश। आपने ये एक बार सीखा, और हर ऐप में चल गया।", "", s3,
          min_dur=6.0, whoosh=True, sfx=[(0.3, "pop_hi"), (1.3, "pop_hi"), (2.3, "pop_hi"), (3.6, "chime")]),
    Scene("इसे कहते हैं, कंसिस्टेंसी एंड स्टैंडर्ड्स। जो चीज़ एक जैसी है, वो दिखे भी एक जैसी, और काम भी एक जैसा करे।", "", s4, min_dur=5.4,
          whoosh=True, sfx=[(0.2, "drop"), (2.2, "pop_hi"), (3.4, "pop_hi")]),
    Scene("गूगल को देखो। जीमेल, ड्राइव, फ़ोटोज़, सबमें वही बटन, वही रंग, वही स्वाइप। एक ऐप सीखा, तो बाकी सब, पहले से आते हैं।", "", s5, min_dur=6.0,
          whoosh=True, sfx=[(0.3, "pop"), (0.9, "pop"), (1.5, "pop"), (2.4, "tick"), (3.0, "tick"), (3.6, "tick"), (4.4, "chime")]),
    Scene("और ये सिर्फ़ बाहर की बात नहीं। अपने ही ऐप में, एक पेज पर सेव बटन हरा, दूसरे पर नीला, तो यूज़र रुक के सोचेगा, ये वही है, या कुछ और?", "", s6,
          min_dur=6.0, whoosh=True, sfx=[(0.4, "pop"), (1.4, "pop"), (2.6, "buzz"), (3.4, "drop")]),
    Scene("तो डिज़ाइनर्स, नया आइकॉन बनाने से पहले पूछो, क्या दुनिया पहले से कोई इस्तेमाल करती है? एक डिज़ाइन सिस्टम बनाओ, और हर स्क्रीन पर, उसी पर टिके रहो।", "", s7,
          min_dur=6.0, whoosh=True, sfx=[(0.4, "pop_hi"), (2.0, "chime"), (4.0, "ding")]),
    Scene("चलो एक मज़ेदार सवाल, किस ऐप ने आपको सबसे ज़्यादा कन्फ़्यूज़ किया है? कमेंट में उसका नाम लिखो। और कल, एक छोटा सा बटन, जो बिना कुछ कहे बोलता है, मुझे दबाओ।", "", D.s8,
          min_dur=5.6, whoosh=True, clicks=[2.6], sfx=[(2.62, "chime")]),
]

VO_CUTS = [9.2, 19.98, 31.22, 39.22, 49.14, 59.91, 70.26]

if __name__ == "__main__":
    import daily
    daily.run(40, "Consistency & Standards", SCENES, "day40_consistency_standards", cuts=VO_CUTS)
