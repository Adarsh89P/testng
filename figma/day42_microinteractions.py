"""Day 42/45 · Microinteractions, explained with Instagram's double-tap heart.

Double tap and a heart pops and vanishes: half a second, a hundred times a day. In slow motion: a big heart rises on
the photo, bounces, and the small heart below turns red; without a word, the app says "done". Flip: double tap and
nothing happens; you tap again and wonder if it liked. Tiny animations tell you what you did and make the moment a
little fun: pull-to-refresh spinner, a toggle sliding green, the password box shaking, the payment tick. These small
moments make an app feel alive. Tip: design a small response for every action; fast, light, useful; help, don't block.
Day 02 pattern; hook pays off yesterday's teaser. Voice: Rakhi's Day 42 ElevenLabs Tisha K file at
assets/voice/day42/full.mp3 (content-verified); script in docs/scripts/day42.md.
"""
import os, sys, math
from engine import *
from fx import Stage, dot_text, flash, ring
import day02_hicks_law as D

D.DAY, D.NEXT = 42, "Hook Model"
W, H = 1080, 1920
IGR = (0.93, 0.29, 0.35)                           # Instagram heart red
IGP = (0.83, 0.25, 0.60)                           # Instagram pink
RED, GREEN, BLUE, YELLOW, ORANGE, COLS = D.RED, D.GREEN, D.BLUE, D.YELLOW, D.ORANGE, D.COLS
ANCHOR = D.ANCHOR
stage = Stage(W, H, ANCHOR)
K, hud, mono, phone = D.K, D.hud, D.mono, D.phone
DARK = (0.05, 0.05, 0.05)
GREY = (0.40, 0.40, 0.44)
CARD = (0.13, 0.13, 0.15)
PX, PY, PW, PH = W / 2, 1060, 480, 880
X0, Y0 = PX - PW / 2, PY - PH / 2


def heart_path(c, x, y, s):
    c.c.new_path()
    c.c.move_to(x, y + 18 * s)
    c.c.curve_to(x - 34 * s, y - 6 * s, x - 22 * s, y - 34 * s, x, y - 18 * s)
    c.c.curve_to(x + 22 * s, y - 34 * s, x + 34 * s, y - 6 * s, x, y + 18 * s)
    c.c.close_path()


def heart(c, x, y, s=1.0, col=IGR, a=1.0, fill=True, lw=3.0):
    if s <= 0 or a <= 0: return
    heart_path(c, x, y, s); c.c.set_source_rgba(*col, a)
    if fill: c.c.fill()
    else: c.c.set_line_width(lw); c.c.stroke()
    c.c.new_path()


def pop_scale(u):
    """0→1 time: grow with overshoot, settle, then shrink away."""
    if u <= 0: return 0.0
    if u < 0.25: return 1.25 * ease(u / 0.25)
    if u < 0.45: return 1.25 - 0.25 * ease((u - 0.25) / 0.2)
    if u < 0.8: return 1.0
    if u < 1.0: return 1.0 - ease((u - 0.8) / 0.2)
    return 0.0


def post(c, liked, a=1.0):
    phone(c, PX, PY, PW, PH)
    c.c.new_path(); c.c.set_source_rgba(*IGP, a); c.c.arc(X0 + 50, Y0 + 82, 20, 0, 6.2832); c.c.fill(); c.c.new_path()
    c.font(SANS, 24, True); c.text(X0 + 82, Y0 + 90, "rakhi.ux", DOT, a)
    # photo: a sunset made of simple bands
    px0, py0, pw, ph = X0 + 12, Y0 + 120, PW - 24, 460
    c.fill_rrect(px0, py0, pw, ph, 6, (0.98, 0.62, 0.30), a)
    c.fill_rrect(px0, py0 + ph * 0.55, pw, ph * 0.45, 0, (0.20, 0.25, 0.45), a)
    c.c.new_path(); c.c.set_source_rgba(1, 0.88, 0.45, a); c.c.arc(PX, py0 + ph * 0.55, 70, 3.1416, 6.2832); c.c.fill(); c.c.new_path()
    heart(c, X0 + 46, Y0 + 620, 0.8, IGR if liked else DOT, a, fill=liked)
    c.font(SANS, 22, True); c.text(X0 + 30, Y0 + 680, "1,204 likes" if liked else "1,203 likes", DOT, a)
    return px0, py0, pw, ph


# ------------------------------------------------------------------ scenes
def s2(cv, t, d, st):                                     # slow motion: big heart rises, bounces; small heart turns red → "ho gaya"
    T0, DUR = 0.8, 3.2                                    # slow-motion pop
    u = (t - T0) / DUR
    def world(c):
        px0, py0, pw, ph = post(c, u > 0.3)
        heart(c, PX, py0 + ph / 2, 3.4 * pop_scale(u), (1, 1, 1), 0.95)
        c.pill(PX, Y0 - 50, "SLOW MOTION  ×0.25", size=24, fam=MONO, col=DARK, bg=YELLOW, bold=True)
        labs = [("1. ubharta", 0.05), ("2. uchhalta", 0.25), ("3. laal", 0.32)]
        for j, (lab, at) in enumerate(labs):
            if u > at: c.pill(PX + 330, Y0 + 260 + j * 80, lab, size=26, fam=SANS, col=DARK if j < 2 else (1, 1, 1), bg=(0.95, 0.95, 0.96) if j < 2 else IGR, bold=True)
        if t > T0 + DUR + 0.6: white_pill(c, PX, Y0 + PH + 70, "bina likhe: ho gaya", 38)
    stage.compose(cv, t, d, world, K((0, ANCHOR, 1.0), (0.6, (PX + 60, Y0 + 440), 1.08), (d - 0.4, (PX + 60, Y0 + 520), 1.05)), seed=2)
    hud(cv); flash(cv, t, T0 + 0.3 * DUR, 0.05)


def s3(cv, t, d, st):                                     # flip: double tap and nothing happens → "like hua bhi?"
    def world(c):
        px0, py0, pw, ph = post(c, False)
        for i, at in enumerate([0.6, 0.8, 1.8, 2.0, 2.8, 3.0]):
            if t > at:
                r = 18 + 50 * min(1, (t - at) / 0.35); a = max(0, 1 - (t - at) / 0.45)
                c.c.new_path(); c.c.set_source_rgba(1, 1, 1, a); c.c.set_line_width(4); c.c.arc(PX + (i // 2) * 40 - 40, py0 + ph / 2, r, 0, 6.2832); c.c.stroke(); c.c.new_path()
        if t > 1.2: c.pill(PX + 330, Y0 + 260, "na dil", size=26, fam=SANS, col=DARK, bg=(0.95, 0.95, 0.96), bold=True)
        if t > 1.6: c.pill(PX + 330, Y0 + 340, "na rang", size=26, fam=SANS, col=DARK, bg=(0.95, 0.95, 0.96), bold=True)
        if t > 2.2: c.pill(PX + 330, Y0 + 420, "phir tap…", size=26, fam=SANS, col=DARK, bg=YELLOW, bold=True)
        if t > 3.6:
            c.font(SANS, 80, True); c.text(PX - 20, py0 + ph / 2 + 30, "?", YELLOW)
            white_pill(c, PX, Y0 + PH + 70, "like hua bhi, ya nahi?", 38)
    stage.compose(cv, t, d, world, K((0, (PX + 60, Y0 + 440), 1.08), (d - 0.4, (PX + 60, Y0 + 520), 1.05)), seed=3)
    hud(cv)


def s4(cv, t, d, st):                                     # law named: tiny animations say what you did and add a bit of fun
    def world(c):
        c.pill(W / 2, 480, "ise kehte hain", size=28, fam=MONO, col=DARK, bg=(0.95, 0.95, 0.96), bold=True)
        dot_text(c, "MICRO", 120, W / 2, 610, ease(1 - t / 0.8), col=IGR)
        dot_text(c, "INTERACTIONS", 104, W / 2, 735, ease(1 - (t - 0.2) / 0.8), col=IGR)
        for j, (lab, at) in enumerate([("chhote animation", 2.0), ("kya kiya, bataate hain", 3.0), ("thoda mazaa bhi", 4.0)]):
            if t > at:
                k = ease(min(1, (t - at) / 0.4))
                c.pill(W / 2, 880 + j * 85, lab, size=30, fam=SANS, col=DARK if j < 2 else (1, 1, 1), bg=(0.95, 0.95, 0.96) if j < 2 else IGR, bold=True, a=k)
        if t > 4.0: heart(c, W / 2 + 230, 1050, 0.9 * pop_scale(min(0.79, (t - 4.0) / 1.2)), IGR)
    stage.compose(cv, t, d, world, K((0, (W / 2, 670), 1.15), (1.8, (W / 2, 860), 1.0), (d - 0.4, (W / 2, 880), 1.02)), seed=4)
    hud(cv); flash(cv, t, 0.2)


def s5(cv, t, d, st):                                     # examples: refresh spinner, toggle sliding green, password shake, payment tick
    def world(c):
        c.font(SANS, 46, True); c.text(W / 2 - c.text_w("har jagah yahi law") / 2, 560, "har jagah yahi law", IGR)
        cells = [(0.2, "ghoomta gola"), (1.4, "switch hara"), (2.6, "box hilta"), (3.6, "payment tick")]
        for j, (at, title) in enumerate(cells):
            k = ease(min(1, max(0, (t - at) / 0.4)))
            if k <= 0: continue
            lt = t - at
            cx = W / 2 - 205 + (j % 2) * 410; cy = 640 + (j // 2) * 330
            c.fill_rrect(cx - 190, cy, 380, 300, 24, CARD, k)
            c.font(SANS, 26, True); c.text(cx - c.text_w(title) / 2, cy + 270, title, DOT, k)
            if j == 0:
                c.c.new_path(); c.c.set_source_rgba(*DOT, k); c.c.set_line_width(7)
                c.c.arc(cx, cy + 130, 44, t * 6, t * 6 + 4.6); c.c.stroke(); c.c.new_path()
            elif j == 1:
                p = ease(min(1, max(0, (lt - 0.4) / 0.4)))
                col = tuple(GREY[i] + (GREEN[i] - GREY[i]) * p for i in range(3))
                c.fill_rrect(cx - 80, cy + 90, 160, 80, 40, col, k)
                c.c.new_path(); c.c.set_source_rgba(1, 1, 1, k); c.c.arc(cx - 40 + 80 * p, cy + 130, 32, 0, 6.2832); c.c.fill(); c.c.new_path()
            elif j == 2:
                sh = 14 * math.sin(lt * 45) * max(0, 1 - lt / 0.9) if lt > 0.2 else 0
                c.rrect_path(cx - 140 + sh, cy + 95, 280, 70, 14); c.c.set_source_rgba(*RED, k); c.c.set_line_width(3); c.c.stroke()
                c.font(MONO, 30, True); c.text(cx - 110 + sh, cy + 142, "* * * * * *", DOT, k)
            else:
                p = ease(min(1, max(0, lt / 0.5)))
                c.c.new_path(); c.c.set_source_rgba(*GREEN, k); c.c.arc(cx, cy + 130, 60 * p, 0, 6.2832); c.c.fill(); c.c.new_path()
                if lt > 0.4:
                    q = min(1, (lt - 0.4) / 0.4)
                    pts = [(cx - 26, cy + 130), (cx - 6, cy + 152), (cx + 30, cy + 108)]
                    c.c.new_path(); c.c.set_source_rgba(1, 1, 1, k); c.c.set_line_width(8); c.c.move_to(*pts[0])
                    if q < 0.4:
                        f = q / 0.4; c.c.line_to(pts[0][0] + (pts[1][0] - pts[0][0]) * f, pts[0][1] + (pts[1][1] - pts[0][1]) * f)
                    else:
                        f = (q - 0.4) / 0.6; c.c.line_to(*pts[1]); c.c.line_to(pts[1][0] + (pts[2][0] - pts[1][0]) * f, pts[1][1] + (pts[2][1] - pts[1][1]) * f)
                    c.c.stroke(); c.c.new_path()
    stage.compose(cv, t, d, world, K((0, (W / 2, 950), 1.0), (d - 0.4, (W / 2, 970), 1.0)), seed=5)
    hud(cv)


def s6(cv, t, d, st):                                     # small moments, big difference: machine vs alive
    def world(c):
        lx, rx = W * 0.27, W * 0.73
        for x, lab, col in [(lx, "machine", GREY), (rx, "zinda", IGR)]:
            c.fill_rrect(x - 200, 640, 400, 460, 24, CARD)
            c.font(SANS, 36, True); c.text(x - c.text_w(lab) / 2, 710, lab, col)
        c.fill_rrect(lx - 110, 840, 220, 80, 14, (0.30, 0.30, 0.33))
        c.font(SANS, 28, True); c.text(lx - c.text_w("Like") / 2, 890, "Like", DIM)
        c.font(MONO, 24, True); c.text(lx - c.text_w("tap → kuch nahi") / 2, 1010, "tap → kuch nahi", DIM)
        u = ((t - 0.6) % 1.6) / 1.6 if t > 0.6 else 0
        heart(c, rx, 880, 2.2 * max(0.55, pop_scale(min(0.79, u * 1.0)) if u < 0.79 else 0.55 + 0.45 * (1 - (u - 0.79) / 0.21)), IGR)
        c.font(MONO, 24, True); c.text(rx - c.text_w("tap → dil uchhla") / 2, 1010, "tap → dil uchhla", DOT)
        if t > 3.0: white_pill(c, W / 2, 1200, "chhote pal, bada farq", 40)
    stage.compose(cv, t, d, world, K((0, (W / 2, 880), 1.02), (d - 0.4, (W / 2, 930), 1.0)), seed=6)
    hud(cv)


def s7(cv, t, d, st):                                     # tip: a small response for every action — fast, light, useful
    def world(c):
        c.font(SANS, 46, True); c.text(W / 2 - c.text_w("har action ka chhota jawaab") / 2, 560, "har action ka chhota jawaab", IGR)
        items = [("tez", "~0.3 sec", 1.4), ("halka", "aankh pe bojh nahi", 2.2), ("kaam ka", "kuch bataaye", 3.0)]
        for j, (lab, sub, at) in enumerate(items):
            k = ease(min(1, max(0, (t - at) / 0.4)))
            if k <= 0: continue
            y = 650 + j * 150
            c.fill_rrect(W / 2 - 380, y, 760, 120, 24, CARD, k)
            c.font(SANS, 38, True); c.text(W / 2 - 340, y + 74, lab, DOT, k)
            c.font(SANS, 26, True); c.text(W / 2 + 340 - c.text_w(sub), y + 72, sub, DIM, k)
        if t > 4.2: white_pill(c, W / 2, 1160, "madad kare, raasta na roke", 38)
    stage.compose(cv, t, d, world, K((0, (W / 2, 760), 1.05), (d - 0.4, (W / 2, 900), 1.0)), seed=8)
    hud(cv)


# Narration: the approved Day 42 script (docs/scripts/day42.md, Devanagari version). Voice-overs use exactly these lines.
SCENES = [
    Scene("डबल टैप, और एक दिल उछलकर गायब। बस आधा सेकंड, पर आप ये रोज़ सौ बार करते हो। डे फ़ोर्टी टू में, आज इस छोटे से दिल का जादू।", "", D.s0,
          min_dur=4.6, sfx=[(0.0, "riser"), (1.5, "pop_hi")]),
    Scene("चलो, उस आधे सेकंड को स्लो मोशन में देखो। फ़ोटो पर एक बड़ा सा दिल उभरता है, थोड़ा उछलता है, और नीचे वाला छोटा दिल, लाल हो जाता है। बिना कुछ लिखे, ऐप ने बोल दिया, हो गया।", "", s2,
          min_dur=6.6, whoosh=True, sfx=[(0.8, "riser"), (1.0, "pop_hi"), (1.6, "pop"), (1.8, "chime"), (4.6, "ding")]),
    Scene("अब सोचो, आपने डबल टैप किया, और कुछ नहीं हुआ। ना दिल, ना रंग। आप फिर टैप करोगे, फिर से, और सोचोगे, लाइक हुआ भी, या नहीं?", "", s3,
          min_dur=5.6, whoosh=True, sfx=[(0.6, "tick"), (0.8, "tick"), (1.8, "tick"), (2.0, "tick"), (2.8, "tick"), (3.0, "tick"), (3.6, "buzz")]),
    Scene("इसे कहते हैं, माइक्रोइंटरैक्शन्स। छोटे-छोटे एनिमेशन, जो बताते हैं कि आपने क्या किया, और उस पल को, थोड़ा मज़ेदार भी बना देते हैं।", "", s4, min_dur=5.6,
          whoosh=True, sfx=[(0.2, "drop"), (2.0, "pop_hi"), (3.0, "pop_hi"), (4.0, "chime")]),
    Scene("पुल करके रिफ़्रेश का घूमता गोला, स्विच का खिसककर हरा होना, ग़लत पासवर्ड पर बॉक्स का हिलना, और पेमेंट के बाद वो टिक, सब यही लॉ है।", "", s5, min_dur=6.0,
          whoosh=True, sfx=[(0.2, "pop"), (1.8, "pop_hi"), (2.8, "buzz"), (4.0, "chime")]),
    Scene("ये छोटे पल, बड़ा फ़र्क़ डालते हैं। यही वो चीज़ है, जो एक ऐप को मशीन नहीं, ज़िंदा महसूस कराती है।", "", s6, min_dur=5.0,
          whoosh=True, sfx=[(0.6, "pop_hi"), (2.2, "pop_hi"), (3.0, "chime")]),
    Scene("तो डिज़ाइनर्स, हर एक्शन का एक छोटा सा जवाब डिज़ाइन करो। पर ध्यान रहे, तेज़, हल्का, और काम का। एनिमेशन ऐसा, जो मदद करे, रास्ता ना रोके।", "", s7,
          min_dur=6.0, whoosh=True, sfx=[(1.4, "pop_hi"), (2.2, "pop_hi"), (3.0, "pop_hi"), (4.2, "ding")]),
    Scene("सच बताओ, आप पोस्ट लाइक करने के लिए, डबल टैप करते हो, या दिल वाला बटन दबाते हो? कमेंट में डबल या बटन लिखो। और कल, वो एक लूप, जिसकी वजह से आप सुबह उठते ही, सबसे पहले फ़ोन उठाते हो।", "", D.s8,
          min_dur=5.6, whoosh=True, clicks=[2.6], sfx=[(2.62, "chime")]),
]

VO_CUTS = [11.39, 25.41, 36.85, 46.65, 57.65, 65.51, 77.71]

if __name__ == "__main__":
    import daily
    daily.run(42, "Microinteractions", SCENES, "day42_microinteractions", cuts=VO_CUTS)
