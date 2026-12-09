"""Day 40 reel cover (1080x1920): Consistency & Standards · why every app's search is the same lens.

Dot-matrix law title + hook + a row of app tiles that all share the lens, and one odd-one-out (a fish). Key content
stays inside the centre 1080x1440 (Instagram 3:4 grid crop). usage: python3 cover_day40.py OUT.png
"""
import sys
from dots import *
from cover import dot_matrix, bg_grid, W, H
import day40_consistency_standards as C


def main(out):
    cv = Canvas(W, H); cv.c.set_source_rgb(0, 0, 0); cv.c.paint()
    bg_grid(cv)
    cv.pill(W / 2, 300, "DAY 40 / 45 · UX LAWS", size=34, fam=MONO, col=(0.05, 0.05, 0.05), bg=(0.95, 0.95, 0.96), bold=True)
    dot_matrix(cv, "CONSISTENCY", W / 2, 440, 118, pitch=9, r=3.3, col=C.GB)
    dot_matrix(cv, "& STANDARDS", W / 2, 570, 118, pitch=9, r=3.3, col=C.GB)
    cv.font(SANS, 46, True)
    for i, ln in enumerate(["Har app mein search", "ek hi lens kyun?"]):
        cv.text(W / 2 - cv.text_w(ln) / 2, 730 + i * 62, ln, (1, 1, 1))
    cols = [(0.88, 0.28, 0.55), (0.95, 0.15, 0.15), C.GR, C.GG, C.GB, C.GY]
    # 2 x 3 grid of app tiles with the lens; the last one is a fish (the odd one out)
    for i, col in enumerate(cols):
        x = W / 2 - 250 + (i % 3) * 250; y = 1060 + (i // 3) * 250
        cv.fill_rrect(x - 90, y - 90, 180, 180, 44, col)
        if i == 5:
            C.fish(cv, x, y, 2.0)
        else:
            C.lens(cv, x, y, 2.2, (1, 1, 1))
    cv.pill(W / 2 + 250, 1440, "ye kaun?", size=26, fam=MONO, col=(0.05, 0.05, 0.05), bg=C.GY, bold=True)
    cv.pill(W / 2, 1640, "Design with Rakhi · @rakhi.ux", size=30, fam=MONO, col=(0.85, 0.85, 0.88))
    cv.png(out)
    print("cover", out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../output/reels/day40_consistency_standards_COVER.png")
