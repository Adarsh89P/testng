"""Day 41 reel cover (1080x1920): Affordances & Signifiers · Blinkit's ADD button.

Dot-matrix law title + hook + a big green-bordered ADD box with a finger about to tap, and the − 1 + it becomes. Key
content stays inside the centre 1080x1440 (Instagram 3:4 grid crop). usage: python3 cover_day41.py OUT.png
"""
import sys
from dots import *
from cover import dot_matrix, bg_grid, W, H
import day41_affordances as A


def main(out):
    cv = Canvas(W, H); cv.c.set_source_rgb(0, 0, 0); cv.c.paint()
    bg_grid(cv)
    cv.pill(W / 2, 300, "DAY 41 / 45 · UX LAWS", size=34, fam=MONO, col=(0.05, 0.05, 0.05), bg=(0.95, 0.95, 0.96), bold=True)
    dot_matrix(cv, "AFFORDANCES", W / 2, 440, 118, pitch=9, r=3.3, col=A.BY)
    dot_matrix(cv, "& SIGNIFIERS", W / 2, 570, 118, pitch=9, r=3.3, col=A.BY)
    cv.font(SANS, 46, True)
    for i, ln in enumerate(["Kisi ne nahi bataaya,", "phir bhi dabaa diya"]):
        cv.text(W / 2 - cv.text_w(ln) / 2, 730 + i * 62, ln, (1, 1, 1))
    cv.fill_rrect(W / 2 - 330, 900, 660, 520, 36, A.CARD)
    cv.fill_rrect(W / 2 - 130, 950, 260, 220, 26, A.BY)
    cv.font(SANS, 34, True); cv.text(W / 2 - cv.text_w("Maggi · ₹14") / 2, 1230, "Maggi · ₹14", (1, 1, 1))
    A.add_btn(cv, W / 2 - 110, 1330, 200, 76, 0, 1.0, 1.6)
    cv.font(SANS, 44, True); cv.text(W / 2 - 4, 1346, "→", (0.85, 0.85, 0.88))
    A.add_btn(cv, W / 2 + 160, 1330, 200, 76, 1, 1.0, 1.6)
    A.finger(cv, W / 2 - 70, 1380, 1.0)
    cv.pill(W / 2, 1640, "Design with Rakhi · @rakhi.ux", size=30, fam=MONO, col=(0.85, 0.85, 0.88))
    cv.png(out)
    print("cover", out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../output/reels/day41_affordances_COVER.png")
