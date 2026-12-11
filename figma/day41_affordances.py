"""Day 41/45 · Affordances & Signifiers, explained with Blinkit's ADD button and the push/pull door.

Nobody tells you, yet you tap Blinkit's green-bordered ADD box, and it turns into − 1 +. A door with a pull handle that
says PUSH: you pull, it doesn't open; the fault is the door's. Things should work the way they look, and what's meant
to be pressed should look pressable: raised button, the next card peeking in, a slider knob, an underlined blue link.
Get it wrong and users tap plain text and skip the real button as decoration. Tip: make tappable things look tappable
(border, shadow, colour) and don't dress non-clickable things as buttons. Day 02 pattern; hook pays off yesterday's
teaser. Voice: Rakhi's Day 41 ElevenLabs Tisha K file at assets/voice/day41/full.mp3 (content-verified); script in
docs/scripts/day41.md.
"""
import os, sys, math
from engine import *
from fx import Stage, dot_text, flash, ring
import day02_hicks_law as D

D.DAY, D.NEXT = 41, "Microinteractions"
W, H = 1080, 1920
BY = (0.97, 0.80, 0.10)                            # Blinkit yellow
BG = (0.05, 0.55, 0.25)                            # Blinkit green
RED, GREEN, BLUE, YELLOW, ORANGE, COLS = D.RED, D.GREEN, D.BLUE, D.YELLOW, D.ORANGE, D.COLS
ANCHOR = D.ANCHOR
stage = Stage(W, H, ANCHOR)
K, hud, mono, phone = D.K, D.hud, D.mono, D.phone
DARK = (0.05, 0.05, 0.05)
GREY = (0.40, 0.40, 0.44)
CARD = (0.13, 0.13, 0.15)
PX, PY, PW, PH = W / 2, 1060, 480, 880
X0, Y0 = PX - PW / 2, PY - PH / 2


def add_btn(c, x, y, w, h, count, a=1.0, s=1.0):
    """Blinkit-style ADD box (count 0) or the − n + stepper (count > 0); (x, y) is the centre."""
    if count == 0:
        c.fill_rrect(x - w / 2, y - h / 2, w, h, 10 * s, (1, 1, 1), a)
        c.rrect_path(x - w / 2, y - h / 2, w, h, 10 * s); c.c.set_source_rgba(*BG, a); c.c.set_line_width(2.5 * s); c.c.stroke()
        c.font(SANS, int(24 * s), True); c.text(x - c.text_w("ADD") / 2, y + 9 * s, "ADD", BG, a)
    else:
        c.fill_rrect(x - w / 2, y - h / 2, w, h, 10 * s, BG, a)
        c.fill_rrect(x - w / 2 + 16 * s, y - 2 * s, 16 * s, 4 * s, 2 * s, (1, 1, 1), a)               # minus
        c.fill_rrect(x + w / 2 - 32 * s, y - 2 * s, 16 * s, 4 * s, 2 * s, (1, 1, 1), a)               # plus
        c.fill_rrect(x + w / 2 - 26 * s, y - 8 * s, 4 * s, 16 * s, 2 * s, (1, 1, 1), a)
        c.font(SANS, int(24 * s), True); c.text(x - c.text_w(str(count)) / 2, y + 9 * s, str(count), (1, 1, 1), a)


def finger(c, x, y, a=1.0, press=0.0):
    r = 26 * (1 - 0.15 * press)
    c.c.new_path(); c.c.set_source_rgba(1, 0.85, 0.72, 0.9 * a); c.c.arc(x, y, r, 0, 6.2832); c.c.fill(); c.c.new_path()


def product(c, x, y, name, price, col, count, a=1.0):
    c.fill_rrect(x, y, 200, 300, 18, CARD, a)
    c.fill_rrect(x + 30, y + 24, 140, 120, 16, col, a)
    c.font(SANS, 22, True); c.text(x + 16, y + 180, name, DOT, a)
    c.font(SANS, 20, True); c.text(x + 16, y + 214, price, DIM, a)
    add_btn(c, x + 100, y + 258, 120, 46, count, a)


# ------------------------------------------------------------------ scenes
TAP = 3.4
def s2(cv, t, d, st):                                     # Blinkit: green-bordered ADD under each product → tap → − 1 +
    def world(c):
        phone(c, PX, PY, PW, PH)
        c.fill_rrect(X0 + 10, Y0 + 50, PW - 20, 76, 12, BY)
        c.font(SANS, 30, True); c.text(X0 + 40, Y0 + 100, "blinkit", DARK)
        c.font(SANS, 22, True); c.text(X0 + PW - 170, Y0 + 98, "10 minutes", DARK)
        items = [("Amul Milk", "₹34", (0.35, 0.55, 0.85)), ("Maggi", "₹14", BY), ("Bread", "₹45", (0.75, 0.55, 0.30)), ("Chips", "₹20", (0.85, 0.35, 0.30))]
        for j, (nm, pr, col) in enumerate(items):
            k = ease(min(1, max(0, (t - 0.2 - j * 0.15) / 0.35)))
            if k <= 0: continue
            product(c, X0 + 26 + (j % 2) * 228, Y0 + 160 + (j // 2) * 330, nm, pr, col, 1 if (j == 0 and t > TAP) else 0, k)
        tx, ty = X0 + 126, Y0 + 418
        if 1.4 < t < TAP + 0.8:
            press = max(0, 1 - abs(t - TAP) / 0.2)
            finger(c, tx + 30 + 60 * max(0, 1 - (t - 1.4) / 1.6), ty + 20 + 120 * max(0, 1 - (t - 1.4) / 1.6), 1.0, press)
        if t > 1.6: c.pill(PX + 335, Y0 + 240, "kisi ne bataaya?", size=24, fam=SANS, col=DARK, bg=(0.95, 0.95, 0.96), bold=True)
        if t > 2.4: c.pill(PX + 335, Y0 + 310, "phir bhi pata hai", size=24, fam=SANS, col=DARK, bg=BY, bold=True)
        if t > TAP + 0.3: c.pill(PX + 335, Y0 + 380, "ADD  →  - 1 +", size=24, fam=SANS, col=(1, 1, 1), bg=BG, bold=True)
    stage.compose(cv, t, d, world, K((0, ANCHOR, 1.0), (0.6, (PX + 60, Y0 + 400), 1.12), (d - 0.4, (PX + 60, Y0 + 440), 1.1)),
                  punch=0.05 * max(0, 1 - abs(t - TAP) / 0.12), seed=2)
    hud(cv); flash(cv, t, TAP, 0.07)


PULL = 1.8
def s3(cv, t, d, st):                                     # door with a pull handle that says PUSH → you pull, it doesn't open
    def world(c):
        shake = 8 * math.sin(t * 40) * max(0, 1 - abs(t - PULL - 0.5) / 0.6) if t > PULL else 0
        dx = W / 2 + shake
        c.fill_rrect(dx - 230, 560, 460, 760, 12, (0.30, 0.20, 0.12))
        c.rrect_path(dx - 230, 560, 460, 760, 12); c.c.set_source_rgba(0.55, 0.40, 0.25, 1); c.c.set_line_width(6); c.c.stroke()
        c.fill_rrect(dx - 190, 600, 380, 300, 10, (0.36, 0.25, 0.15)); c.fill_rrect(dx - 190, 960, 380, 320, 10, (0.36, 0.25, 0.15))
        # pull handle (a vertical bar)
        c.fill_rrect(dx + 140, 860, 24, 200, 12, (0.80, 0.80, 0.84))
        c.fill_rrect(dx + 128, 870, 20, 10, 4, (0.80, 0.80, 0.84)); c.fill_rrect(dx + 128, 1040, 20, 10, 4, (0.80, 0.80, 0.84))
        c.fill_rrect(dx - 110, 700, 220, 90, 12, (0.95, 0.95, 0.96))
        c.font(SANS, 56, True); c.text(dx - c.text_w("PUSH") / 2, 765, "PUSH", RED)
        if t > 0.8:
            k = ease(min(1, (t - 0.8) / 0.4))
            c.pill(W / 2 + 330, 960, "handle = kheencho", size=24, fam=SANS, col=DARK, bg=YELLOW, bold=True, a=k)
        if t > PULL:
            c.pill(W / 2 - 330, 960, "kheencha…", size=24, fam=SANS, col=DARK, bg=(0.95, 0.95, 0.96), bold=True)
        if t > PULL + 1.0: c.pill(W / 2 - 330, 1030, "nahi khula", size=24, fam=SANS, col=(1, 1, 1), bg=RED, bold=True)
        if t > PULL + 2.2: white_pill(c, W / 2, 1420, "galti aapki nahi, darwaaze ki", 36)
    stage.compose(cv, t, d, world, K((0, (W / 2, 900), 1.08), (d - 0.4, (W / 2, 1000), 1.0)), seed=3)
    hud(cv); flash(cv, t, PULL + 1.0, 0.06)


def s4(cv, t, d, st):                                     # law named: look the way it works; pressable things look pressable
    def world(c):
        c.pill(W / 2, 480, "ise kehte hain", size=28, fam=MONO, col=DARK, bg=(0.95, 0.95, 0.96), bold=True)
        dot_text(c, "AFFORDANCES", 104, W / 2, 600, ease(1 - t / 0.8), col=BY)
        dot_text(c, "& SIGNIFIERS", 104, W / 2, 720, ease(1 - (t - 0.2) / 0.8), col=BY)
        for j, (lab, at) in enumerate([("jaisi dikhe, waisa kaam", 2.2), ("dabaane laayak dikhe", 3.6)]):
            if t > at:
                k = ease(min(1, (t - at) / 0.4))
                c.pill(W / 2, 880 + j * 90, lab, size=32, fam=SANS, col=DARK if j == 0 else (1, 1, 1), bg=BY if j == 0 else BG, bold=True, a=k)
    stage.compose(cv, t, d, world, K((0, (W / 2, 660), 1.15), (1.9, (W / 2, 860), 1.0), (d - 0.4, (W / 2, 880), 1.02)), seed=4)
    hud(cv); flash(cv, t, 0.2)


def s5(cv, t, d, st):                                     # signifiers: raised button, peeking next card, slider knob, blue underlined link
    def world(c):
        c.font(SANS, 46, True); c.text(W / 2 - c.text_w("har jagah yahi law") / 2, 560, "har jagah yahi law", BY)
        cells = [(0.2, "ubhra button"), (1.2, "jhaankta card"), (2.2, "slider ka gola"), (3.2, "neela link")]
        for j, (at, title) in enumerate(cells):
            k = ease(min(1, max(0, (t - at) / 0.4)))
            if k <= 0: continue
            cx = W / 2 - 205 + (j % 2) * 410; cy = 640 + (j // 2) * 330
            c.fill_rrect(cx - 190, cy, 380, 300, 24, CARD, k)
            c.font(SANS, 26, True); c.text(cx - c.text_w(title) / 2, cy + 270, title, DOT, k)
            if j == 0:
                c.fill_rrect(cx - 110, cy + 110, 220, 74, 18, (0, 0, 0), k * 0.6)
                c.fill_rrect(cx - 114, cy + 96, 220, 74, 18, BG, k)
                c.font(SANS, 28, True); c.text(cx - 4 - c.text_w("Buy") / 2, cy + 143, "Buy", (1, 1, 1), k)
            elif j == 1:
                sl = 30 * math.sin(t * 2)
                c.c.save(); c.rrect_path(cx - 190, cy, 380, 300, 24); c.c.clip()
                c.fill_rrect(cx - 150 + sl, cy + 50, 220, 170, 16, (0.30, 0.30, 0.34), k)
                c.fill_rrect(cx + 90 + sl, cy + 50, 220, 170, 16, (0.22, 0.22, 0.25), k)
                c.c.restore(); c.c.new_path()
            elif j == 2:
                c.fill_rrect(cx - 140, cy + 136, 280, 8, 4, GREY, k)
                kx = cx - 140 + 280 * (0.5 + 0.35 * math.sin(t * 1.6))
                c.fill_rrect(cx - 140, cy + 136, kx - cx + 140, 8, 4, BLUE, k)
                c.c.new_path(); c.c.set_source_rgba(1, 1, 1, k); c.c.arc(kx, cy + 140, 22, 0, 6.2832); c.c.fill(); c.c.new_path()
            else:
                c.font(SANS, 34, True); c.text(cx - c.text_w("Terms dekho") / 2, cy + 150, "Terms dekho", BLUE, k)
                c.fill_rrect(cx - c.text_w("Terms dekho") / 2, cy + 160, c.text_w("Terms dekho"), 3, 1, BLUE, k)
    stage.compose(cv, t, d, world, K((0, (W / 2, 950), 1.0), (d - 0.4, (W / 2, 970), 1.0)), seed=5)
    hud(cv)


def s6(cv, t, d, st):                                     # when it's wrong: users tap plain text and skip the real button as decoration
    def world(c):
        c.font(SANS, 46, True); c.text(W / 2 - c.text_w("jab gadbad ho…") / 2, 560, "jab gadbad ho…", RED)
        c.fill_rrect(W / 2 - 400, 640, 800, 520, 26, CARD)
        c.font(SANS, 40, True); c.text(W / 2 - 340, 740, "Aaj ka offer", DOT)
        c.font(SANS, 30, True); c.text(W / 2 - 340, 820, "50% off, abhi lo", DIM)
        # taps landing on plain text
        for i, at in enumerate([0.6, 1.2, 1.8]):
            if t > at:
                r = 20 + 60 * min(1, (t - at) / 0.5); a = max(0, 1 - (t - at) / 0.6)
                c.c.new_path(); c.c.set_source_rgba(*YELLOW, a); c.c.set_line_width(4); c.c.arc(W / 2 - 200 + i * 60, 808, r, 0, 6.2832); c.c.stroke(); c.c.new_path()
        if t > 1.0: c.pill(W / 2 + 230, 810, "tap… tap…", size=26, fam=SANS, col=DARK, bg=YELLOW, bold=True)
        # the real button, flat and faint, reads like a label
        c.font(SANS, 30, True); c.text(W / 2 - 340, 1060, "Claim", (0.45, 0.45, 0.48))
        if t > 2.8:
            c.rrect_path(W / 2 - 360, 1010, 160, 70, 12); c.c.set_source_rgba(*RED, 1); c.c.set_line_width(3); c.c.stroke()
            c.pill(W / 2 + 80, 1045, "asli button = sajaavat?", size=26, fam=SANS, col=(1, 1, 1), bg=RED, bold=True)
    stage.compose(cv, t, d, world, K((0, (W / 2, 860), 1.05), (d - 0.4, (W / 2, 920), 1.0)), seed=6)
    hud(cv)


def s7(cv, t, d, st):                                     # tip: tappable looks tappable (border, shadow, colour); don't dress non-clickables as buttons
    def world(c):
        c.font(SANS, 46, True); c.text(W / 2 - c.text_w("kuch toh ishaara do") / 2, 560, "kuch toh ishaara do", BY)
        cues = [("border", 0.6), ("shadow", 1.4), ("rang", 2.2)]
        for j, (lab, at) in enumerate(cues):
            k = ease(min(1, max(0, (t - at) / 0.4)))
            if k <= 0: continue
            cx = W / 2 - 280 + j * 280
            if j == 0:
                c.rrect_path(cx - 100, 660, 200, 80, 16); c.c.set_source_rgba(*BG, k); c.c.set_line_width(4); c.c.stroke()
                c.font(SANS, 30, True); c.text(cx - c.text_w("ADD") / 2, 712, "ADD", BG, k)
            elif j == 1:
                c.fill_rrect(cx - 96, 672, 200, 80, 16, (0, 0, 0), k * 0.7)
                c.fill_rrect(cx - 100, 660, 200, 80, 16, (0.92, 0.92, 0.94), k)
                c.font(SANS, 30, True); c.text(cx - c.text_w("Next") / 2, 712, "Next", DARK, k)
            else:
                c.fill_rrect(cx - 100, 660, 200, 80, 16, BY, k)
                c.font(SANS, 30, True); c.text(cx - c.text_w("Pay") / 2, 712, "Pay", DARK, k)
            c.font(SANS, 28, True); c.text(cx - c.text_w(lab) / 2, 800, lab, DOT, k)
        if t > 3.4:
            k = ease(min(1, (t - 3.4) / 0.4))
            c.fill_rrect(W / 2 - 400, 900, 800, 220, 24, CARD, k)
            c.font(SANS, 28, True); c.text(W / 2 - 360, 960, "click nahi hota?", DIM, k)
            c.fill_rrect(W / 2 - 360, 1000, 260, 76, 38, (0.30, 0.30, 0.33), k)
            c.font(SANS, 26, True); c.text(W / 2 - 230 - c.text_w("Free delivery") / 2, 1048, "Free delivery", DOT, k)
            c.font(SANS, 26, True); c.text(W / 2 - 60, 1048, "toh button mat sajaao", RED, k)
    stage.compose(cv, t, d, world, K((0, (W / 2, 780), 1.05), (d - 0.4, (W / 2, 900), 1.0)), seed=8)
    hud(cv)


# Narration: the approved Day 41 script (docs/scripts/day41.md, Devanagari version). Voice-overs use exactly these lines.
SCENES = [
    Scene("ये बटन कुछ बोलता नहीं, फिर भी आप इसे दबा देते हो। डे फ़ोर्टी वन में, आज ब्लिंकिट के उस छोटे से ऐड बटन का राज़।", "", D.s0, min_dur=4.6,
          sfx=[(0.0, "riser"), (1.5, "pop_hi")]),
    Scene("ब्लिंकिट खोलो। हर प्रोडक्ट के नीचे, हरे बॉर्डर वाला एक डिब्बा, ऐड। किसी ने नहीं बताया, पर आपको पता है, इसे दबाना है। और दबाते ही, वो बन जाता है, माइनस, एक, प्लस।", "", s2,
          min_dur=6.6, whoosh=True, sfx=[(0.2, "pop"), (1.6, "pop_lo"), (2.4, "pop"), (TAP, "chime"), (TAP + 0.3, "pop_hi")]),
    Scene("अब एक दरवाज़ा सोचो, जिस पर खींचने वाला हैंडल लगा है, पर लिखा है, पुश। आप खींचते हो, वो खुलता नहीं। ग़लती आपकी नहीं, दरवाज़े की है।", "", s3,
          min_dur=5.6, whoosh=True, sfx=[(0.8, "pop"), (PULL, "tick"), (PULL + 0.4, "tick"), (PULL + 1.0, "buzz"), (PULL + 2.2, "drop")]),
    Scene("इसे कहते हैं, अफ़ोर्डेंस एंड सिग्निफ़ायर्स। चीज़ जैसी दिखे, वैसा ही काम करे। और जो दबाना है, वो दबाने लायक दिखे।", "", s4, min_dur=5.6,
          whoosh=True, sfx=[(0.2, "drop"), (2.2, "pop_hi"), (3.6, "chime")]),
    Scene("उभरा हुआ बटन, नीचे से झाँकता अगला कार्ड, स्लाइडर पर छोटा सा गोला, और नीली लाइन वाला लिंक, सब यही लॉ है।", "", s5, min_dur=5.4, whoosh=True,
          sfx=[(0.2, "pop"), (1.2, "pop"), (2.2, "pop"), (3.2, "pop"), (4.2, "ding")]),
    Scene("और जब ये गड़बड़ हो, तो यूज़र सादे टेक्स्ट पर टैप करता रहता है, और असली बटन को, सजावट समझकर छोड़ देता है।", "", s6, min_dur=5.0,
          whoosh=True, sfx=[(0.6, "tick"), (1.2, "tick"), (1.8, "tick"), (2.8, "buzz")]),
    Scene("तो डिज़ाइनर्स, जो टैप होता है, उसे टैप करने लायक दिखाओ। बॉर्डर, शैडो, रंग, कुछ तो इशारा दो। और जो क्लिक नहीं होता, उसे बटन जैसा मत सजाओ।", "", s7,
          min_dur=6.0, whoosh=True, sfx=[(0.6, "pop_hi"), (1.4, "pop_hi"), (2.2, "pop_hi"), (3.4, "drop")]),
    Scene("सच बताओ, आपने कभी पुश वाला दरवाज़ा खींचा है? कमेंट में पुश या पुल लिखो। और कल, एक डबल टैप, और एक छोटा सा दिल, जिसके लिए हम बार-बार वापस आते हैं।", "", D.s8,
          min_dur=5.6, whoosh=True, clicks=[2.6], sfx=[(2.62, "chime")]),
]

VO_CUTS = [8.82, 22.41, 32.8, 41.19, 49.89, 57.39, 68.55]

if __name__ == "__main__":
    import daily
    daily.run(41, "Affordances & Signifiers", SCENES, "day41_affordances", cuts=VO_CUTS)
