"""Day 39/45 · Error Prevention, explained with UPI showing the receiver's name before you pay.

One wrong digit and ₹5,000 goes to a stranger. Before you tap Pay, UPI shows the name ("Rahul Sharma… arre, mujhe toh
Rohan ko bhejna tha!"), and the mistake is stopped before it happens: no refund hassle, no bank visits. Good design
doesn't say sorry after a mistake, it stops it. Delete confirmations, past dates disabled in ticket booking, Gmail's
forgotten-attachment nudge. Users will err (rushed, tired, one-handed); then the fault is the design's. Tip: block wrong
paths, preselect the right option, confirm big decisions once. Day 02 pattern; hook pays off yesterday's teaser.
Voice: Rakhi's Day 39 ElevenLabs Tisha K file at assets/voice/day39/full.mp3 (content-verified); script in
docs/scripts/day39.md.
"""
import os, sys, math
from engine import *
from fx import Stage, dot_text, flash, ring
import day02_hicks_law as D

D.DAY, D.NEXT = 39, "Consistency & Standards"
W, H = 1080, 1920
UP = (0.45, 0.32, 0.88)                            # UPI-app purple
RED, GREEN, BLUE, YELLOW, ORANGE, COLS = D.RED, D.GREEN, D.BLUE, D.YELLOW, D.ORANGE, D.COLS
ANCHOR = D.ANCHOR
stage = Stage(W, H, ANCHOR)
K, hud, mono, phone = D.K, D.hud, D.mono, D.phone
DARK = (0.05, 0.05, 0.05)
GREY = (0.40, 0.40, 0.44)
CARD = (0.13, 0.13, 0.15)
PX, PY, PW, PH = W / 2, 1060, 480, 880
X0, Y0 = PX - PW / 2, PY - PH / 2


def check(c, x, y, s=1.0, col=GREEN, a=1.0):
    c.c.new_path(); c.c.set_source_rgba(*col, a); c.c.set_line_width(5 * s)
    c.c.move_to(x - 14 * s, y); c.c.line_to(x - 4 * s, y + 10 * s); c.c.line_to(x + 16 * s, y - 12 * s); c.c.stroke(); c.c.new_path()


def cross(c, x, y, s=1.0, col=RED, a=1.0):
    c.c.new_path(); c.c.set_source_rgba(*col, a); c.c.set_line_width(5 * s)
    c.c.move_to(x - 12 * s, y - 12 * s); c.c.line_to(x + 12 * s, y + 12 * s)
    c.c.move_to(x + 12 * s, y - 12 * s); c.c.line_to(x - 12 * s, y + 12 * s); c.c.stroke(); c.c.new_path()


def upi_screen(c, typed, t_name, t, a=1.0):
    phone(c, PX, PY, PW, PH)
    c.fill_rrect(X0 + 10, Y0 + 50, PW - 20, 76, 12, (0.16, 0.10, 0.30))
    c.font(SANS, 28, True); c.text(X0 + 40, Y0 + 98, "Pay to mobile number", (1, 1, 1))
    c.fill_rrect(X0 + 30, Y0 + 170, PW - 60, 80, 16, CARD)
    c.font(MONO, 34, True); c.text(X0 + 56, Y0 + 223, typed, DOT)
    c.font(SANS, 64, True); c.text(PX - c.text_w("₹5,000") / 2, Y0 + 360, "₹5,000", DOT)
    if t > t_name:
        k = ease(min(1, (t - t_name) / 0.35))
        c.fill_rrect(X0 + 30, Y0 + 420, PW - 60, 120, 18, (0.20, 0.16, 0.34), k)
        c.c.new_path(); c.c.set_source_rgba(0.35, 0.55, 0.85, k); c.c.arc(X0 + 90, Y0 + 480, 30, 0, 6.2832); c.c.fill()
        c.font(SANS, 22, True); c.text(X0 + 136, Y0 + 466, "Paying to", DIM, k)
        c.font(SANS, 32, True); c.text(X0 + 136, Y0 + 506, "Rahul Sharma", DOT, k)


# ------------------------------------------------------------------ scenes
TN, TS = 1.6, 3.4
def s2(cv, t, d, st):                                     # UPI: type number → name pops up → "arre, mujhe toh Rohan ko bhejna tha!"
    def world(c):
        num = "98765 43210"
        upi_screen(c, num[:max(0, min(len(num), int(t * 9)))], TN, t)
        stopped = t > TS
        c.fill_rrect(X0 + 30, Y0 + 720, PW - 60, 90, 45, (0.30, 0.30, 0.33) if stopped else UP)
        c.font(SANS, 34, True); c.text(PX - c.text_w("Pay") / 2, Y0 + 777, "Pay", (1, 1, 1))
        if stopped:
            cross(c, PX + 150, Y0 + 765, 1.3)
            c.pill(PX + 270, Y0 + 400, "Rohan ko bhejna tha!", size=26, fam=SANS, col=DARK, bg=YELLOW, bold=True)
        if t > TN + 0.6: c.pill(PX + 270, Y0 + 330, "ruko…", size=26, fam=SANS, col=DARK, bg=(0.95, 0.95, 0.96), bold=True)
    stage.compose(cv, t, d, world, K((0, ANCHOR, 1.0), (0.6, (PX + 40, Y0 + 400), 1.12), (d - 0.4, (PX + 60, Y0 + 460), 1.1)),
                  punch=0.05 * max(0, 1 - abs(t - TS) / 0.12), seed=2)
    hud(cv); flash(cv, t, TS, 0.08)


def s3(cv, t, d, st):                                     # one name stopped a big mistake: no refund hassle, no bank visits
    def world(c):
        c.font(SANS, 46, True)
        for i, ln in enumerate(["Ek naam ne", "badi galti rok di"]):
            c.text(W / 2 - c.text_w(ln) / 2, 580 + i * 62, ln, DOT)
        # shield with a check
        k = ease(min(1, t / 0.6))
        cx, cy = W / 2, 860
        c.c.new_path(); c.c.set_source_rgba(*GREEN, 0.18 * k)
        c.c.move_to(cx, cy - 120); c.c.line_to(cx + 100, cy - 80); c.c.line_to(cx + 90, cy + 40)
        c.c.line_to(cx, cy + 120); c.c.line_to(cx - 90, cy + 40); c.c.line_to(cx - 100, cy - 80); c.c.close_path(); c.c.fill()
        c.c.new_path(); c.c.set_source_rgba(*GREEN, k); c.c.set_line_width(5)
        c.c.move_to(cx, cy - 120); c.c.line_to(cx + 100, cy - 80); c.c.line_to(cx + 90, cy + 40)
        c.c.line_to(cx, cy + 120); c.c.line_to(cx - 90, cy + 40); c.c.line_to(cx - 100, cy - 80); c.c.close_path(); c.c.stroke(); c.c.new_path()
        check(c, cx, cy, 2.4, GREEN, k)
        c.font(MONO, 32, True); c.text(cx - c.text_w("₹5,000 safe") / 2, cy + 190, "₹5,000 safe", GREEN, k)
        for j, (lab, at) in enumerate([("Refund ka jhanjhat", 1.8), ("Bank ke chakkar", 2.8)]):
            if t > at:
                kk = ease(min(1, (t - at) / 0.4))
                y = 1150 + j * 110
                c.fill_rrect(W / 2 - 280, y, 560, 84, 18, CARD, kk)
                c.font(SANS, 30, True); c.text(W / 2 - 240, y + 54, lab, DIM, kk)
                if t > at + 0.4:
                    c.fill_rrect(W / 2 - 250, y + 40, (c.text_w(lab) + 20) * min(1, (t - at - 0.4) / 0.3), 5, 2, RED)
                cross(c, W / 2 + 230, y + 42, 1.0, RED, kk)
    stage.compose(cv, t, d, world, K((0, (W / 2, 820), 1.08), (d - 0.4, (W / 2, 900), 1.0)), seed=3)
    hud(cv)


def s4(cv, t, d, st):                                     # law named: good design doesn't say sorry after, it stops the mistake
    def world(c):
        c.pill(W / 2, 480, "ise kehte hain", size=28, fam=MONO, col=DARK, bg=(0.95, 0.95, 0.96), bold=True)
        dot_text(c, "ERROR", 120, W / 2, 610, ease(1 - t / 0.8), col=UP)
        dot_text(c, "PREVENTION", 120, W / 2, 740, ease(1 - (t - 0.2) / 0.8), col=UP)
        if t > 2.2:
            k = ease(min(1, (t - 2.2) / 0.4))
            c.fill_rrect(W / 2 - 400, 860, 380, 200, 24, CARD, k)
            c.font(SANS, 30, True); c.text(W / 2 - 210 - c.text_w("galti ke baad") / 2, 930, "galti ke baad", DIM, k)
            c.font(SANS, 40, True); c.text(W / 2 - 210 - c.text_w("\"Sorry!\"") / 2, 1000, "\"Sorry!\"", RED, k)
        if t > 3.4:
            k = ease(min(1, (t - 3.4) / 0.4))
            c.fill_rrect(W / 2 + 20, 860, 380, 200, 24, CARD, k)
            c.font(SANS, 30, True); c.text(W / 2 + 210 - c.text_w("galti se pehle") / 2, 930, "galti se pehle", DIM, k)
            c.font(SANS, 40, True); c.text(W / 2 + 210 - c.text_w("rok do") / 2, 1000, "rok do", GREEN, k)
            check(c, W / 2 + 330, 990, 1.0, GREEN, k)
    stage.compose(cv, t, d, world, K((0, (W / 2, 680), 1.12), (1.9, (W / 2, 880), 1.0), (d - 0.4, (W / 2, 900), 1.02)), seed=4)
    hud(cv); flash(cv, t, 0.2)


def s5(cv, t, d, st):                                     # same law: delete confirm, past dates disabled, Gmail attachment nudge
    def world(c):
        c.font(SANS, 46, True); c.text(W / 2 - c.text_w("har jagah yahi law") / 2, 540, "har jagah yahi law", UP)
        at = [0.2, 2.0, 3.8]
        ks = [ease(min(1, max(0, (t - a) / 0.4))) for a in at]
        # 1. delete confirm
        k = ks[0]
        if k > 0:
            y = 610
            c.fill_rrect(W / 2 - 400, y, 800, 230, 24, CARD, k)
            c.font(SANS, 30, True); c.text(W / 2 - 360, y + 60, "Pakka delete karna hai?", DOT, k)
            c.fill_rrect(W / 2 - 360, y + 120, 300, 70, 35, (0.25, 0.25, 0.28), k)
            c.font(SANS, 26, True); c.text(W / 2 - 210 - c.text_w("Cancel") / 2, y + 165, "Cancel", DOT, k)
            c.fill_rrect(W / 2 - 30, y + 120, 300, 70, 35, RED, k)
            c.text(W / 2 + 120 - c.text_w("Delete") / 2, y + 165, "Delete", (1, 1, 1), k)
        # 2. date picker, past dates greyed
        k = ks[1]
        if k > 0:
            y = 870
            c.fill_rrect(W / 2 - 400, y, 800, 230, 24, CARD, k)
            c.font(SANS, 26, True); c.text(W / 2 - 360, y + 50, "Ticket · date chuno", DOT, k)
            for i in range(7):
                x = W / 2 - 330 + i * 105
                past = i < 3
                if i == 3: c.fill_rrect(x - 36, y + 95, 72, 72, 36, UP, k)
                c.font(SANS, 30, True); c.text(x - c.text_w(str(i + 8)) / 2, y + 142, str(i + 8), GREY if past else DOT, k * (0.5 if past else 1))
                if past: c.fill_rrect(x - 22, y + 130, 44, 3, 1, GREY, k)
        # 3. Gmail forgotten attachment
        k = ks[2]
        if k > 0:
            y = 1130
            c.fill_rrect(W / 2 - 400, y, 800, 230, 24, CARD, k)
            c.font(SANS, 26, True); c.text(W / 2 - 360, y + 50, "\"…resume attach kar raha hoon\"", DIM, k)
            c.fill_rrect(W / 2 - 360, y + 90, 720, 100, 18, (0.30, 0.22, 0.06), k)
            c.font(SANS, 28, True); c.text(W / 2 - 330, y + 150, "Attachment bhool gaye?", YELLOW, k)
    stage.compose(cv, t, d, world, K((0, (W / 2, 900), 1.0), (d - 0.4, (W / 2, 930), 1.0)), seed=5)
    hud(cv)


def s6(cv, t, d, st):                                     # users will err (rushed, tired, one-handed) — then it's the design's fault
    def world(c):
        phone(c, W / 2, 900, 300, 540)
        c.font(SANS, 34, True); c.text(W / 2 - c.text_w("user") / 2, 910, "user", DIM)
        tags = [("jaldi mein", 0.6, (-300, 700)), ("thaka hua", 1.4, (300, 760)), ("ek haath se", 2.2, (-290, 1050))]
        for lab, at, (dx, y) in tags:
            if t > at:
                k = ease(min(1, (t - at) / 0.4))
                c.pill(W / 2 + dx, y, lab, size=30, fam=SANS, col=DARK, bg=YELLOW, bold=True, a=k)
        if t > 3.4:
            white_pill(c, W / 2, 1300, "galti user ki nahi, design ki", 36)
    stage.compose(cv, t, d, world, K((0, (W / 2, 900), 1.05), (d - 0.4, (W / 2, 980), 1.0)), seed=6)
    hud(cv)


def s7(cv, t, d, st):                                     # tip: block wrong paths, preselect the right option, confirm big decisions once
    def world(c):
        c.font(SANS, 46, True); c.text(W / 2 - c.text_w("designers, yeh 3 kaam") / 2, 560, "designers, yeh 3 kaam", UP)
        items = [(0.4, "galat raaste band"), (1.8, "sahi option pehle se"), (3.2, "bade faisle pe confirm")]
        for j, (at, lab) in enumerate(items):
            k = ease(min(1, max(0, (t - at) / 0.4)))
            if k <= 0: continue
            y = 650 + j * 220
            c.fill_rrect(W / 2 - 400, y, 800, 190, 24, CARD, k)
            c.font(SANS, 32, True); c.text(W / 2 - 360, y + 60, lab, DOT, k)
            if j == 0:
                c.fill_rrect(W / 2 - 360, y + 100, 260, 60, 30, (0.25, 0.25, 0.28), k)
                c.font(SANS, 24, True); c.text(W / 2 - 230 - c.text_w("Pay") / 2, y + 140, "Pay", GREY, k)
                c.font(SANS, 22, True); c.text(W / 2 - 80, y + 140, "pehle naam check", DIM, k)
            elif j == 1:
                for i, (opt, on) in enumerate([("Standard", True), ("Express", False)]):
                    x = W / 2 - 340 + i * 280
                    c.c.new_path(); c.c.set_source_rgba(*(GREEN if on else GREY), k); c.c.set_line_width(3); c.c.arc(x, y + 130, 16, 0, 6.2832); c.c.stroke()
                    if on: c.c.new_path(); c.c.arc(x, y + 130, 8, 0, 6.2832); c.c.fill()
                    c.c.new_path(); c.font(SANS, 26, True); c.text(x + 30, y + 140, opt, DOT, k)
            else:
                c.fill_rrect(W / 2 - 360, y + 100, 250, 60, 30, GREEN, k)
                c.font(SANS, 24, True); c.text(W / 2 - 235 - c.text_w("Confirm") / 2, y + 140, "Confirm", DARK, k)
                c.font(SANS, 22, True); c.text(W / 2 - 80, y + 140, "bas ek baar", DIM, k)
    stage.compose(cv, t, d, world, K((0, (W / 2, 820), 1.05), (d - 0.4, (W / 2, 940), 1.0)), seed=8)
    hud(cv)


# Narration: the approved Day 39 script (docs/scripts/day39.md, Devanagari version). Voice-overs use exactly these lines.
SCENES = [
    Scene("एक नंबर ग़लत, और पाँच हज़ार रुपये, किसी अजनबी के पास। डे थर्टी नाइन में, आज उस एक नाम की कहानी, जो ये होने नहीं देता।", "", D.s0,
          min_dur=4.6, sfx=[(0.0, "riser"), (1.5, "pop_hi")]),
    Scene("आप यूपीआई में नंबर डालते हो। पे दबाने से पहले, स्क्रीन पर नाम आता है, राहुल शर्मा। आप रुकते हो। अरे, मुझे तो रोहन को भेजना था!", "", s2,
          min_dur=6.0, whoosh=True, sfx=[(0.2, "tick"), (0.6, "tick"), (1.0, "tick"), (TN, "pop_hi"), (TN + 0.6, "pop"), (TS, "buzz")]),
    Scene("बस, एक नाम ने, एक बड़ी ग़लती, होने से पहले ही रोक दी। ना रिफ़ंड का झंझट, ना बैंक के चक्कर।", "", s3, min_dur=5.0,
          whoosh=True, sfx=[(0.2, "chime"), (1.8, "pop_lo"), (2.2, "drop"), (2.8, "pop_lo"), (3.2, "drop")]),
    Scene("इसे कहते हैं, एरर प्रिवेंशन। अच्छा डिज़ाइन, ग़लती के बाद सॉरी नहीं बोलता, ग़लती को होने ही नहीं देता।", "", s4, min_dur=5.6,
          whoosh=True, sfx=[(0.2, "drop"), (2.2, "buzz"), (3.4, "chime")]),
    Scene("डिलीट से पहले, पक्का डिलीट करना है? टिकट बुकिंग में, बीती तारीख़ें बंद। और जीमेल में, अटैचमेंट लिखा पर लगाया नहीं, तो वो टोक देता है। सब यही लॉ है।", "", s5,
          min_dur=6.6, whoosh=True, sfx=[(0.2, "pop"), (2.0, "pop"), (3.8, "pop"), (5.4, "ding")]),
    Scene("क्योंकि यूज़र ग़लती करेगा ही। जल्दी में, थका हुआ, एक हाथ से फ़ोन पकड़े। और तब ग़लती उसकी नहीं, डिज़ाइन की होती है।", "", s6, min_dur=5.6,
          whoosh=True, sfx=[(0.6, "pop_lo"), (1.4, "pop_lo"), (2.2, "pop_lo"), (3.4, "drop")]),
    Scene("तो डिज़ाइनर्स, ग़लत रास्ते बंद करो, सही ऑप्शन पहले से चुनो, और बड़े फ़ैसले से पहले, बस एक बार, कन्फ़र्म करवाओ।", "", s7, min_dur=5.6,
          whoosh=True, sfx=[(0.4, "pop_hi"), (1.8, "pop_hi"), (3.2, "chime")]),
    Scene("सच बताओ, कभी ग़लत इंसान को पैसे भेजे हैं? कमेंट में हाँ या ना लिखो। और कल, एक सवाल, हर ऐप में सर्च का आइकॉन, एक ही लेंस क्यों होता है?", "", D.s8,
          min_dur=5.6, whoosh=True, clicks=[2.6], sfx=[(2.62, "chime")]),
]

VO_CUTS = [10.22, 20.55, 28.37, 36.17, 47.92, 57.18, 66.14]

if __name__ == "__main__":
    import daily
    daily.run(39, "Error Prevention", SCENES, "day39_error_prevention", cuts=VO_CUTS)
