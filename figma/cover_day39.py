"""Day 39 reel cover (1080x1920): Error Prevention · UPI shows the name before you pay.

Dot-matrix law title + hook + a UPI pay screen with the "Paying to Rahul Sharma" card. Key content stays inside the
centre 1080x1440 (Instagram 3:4 grid crop). usage: python3 cover_day39.py OUT.png
"""
import sys
from dots import *
from cover import dot_matrix, bg_grid, W, H
import day39_error_prevention as E


def main(out):
    cv = Canvas(W, H); cv.c.set_source_rgb(0, 0, 0); cv.c.paint()
    bg_grid(cv)
    cv.pill(W / 2, 300, "DAY 39 / 45 · UX LAWS", size=34, fam=MONO, col=(0.05, 0.05, 0.05), bg=(0.95, 0.95, 0.96), bold=True)
    dot_matrix(cv, "ERROR", W / 2, 440, 140, pitch=10, r=3.7, col=E.UP)
    dot_matrix(cv, "PREVENTION", W / 2, 590, 118, pitch=9, r=3.3, col=E.UP)
    cv.font(SANS, 46, True)
    for i, ln in enumerate(["Ek digit galat =", "₹5,000 kisi ajnabi ko?"]):
        cv.text(W / 2 - cv.text_w(ln) / 2, 750 + i * 62, ln, (1, 1, 1))
    px, py, pw, ph = W / 2, 1240, 460, 600
    x0, y0 = px - pw / 2, py - ph / 2
    cv.fill_rrect(x0, y0, pw, ph, 46, (0.06, 0.06, 0.07))
    cv.drrect(x0, y0, pw, ph, 46, spacing=8, r=2.2, col=(0.85, 0.85, 0.88))
    cv.font(MONO, 30, True); cv.text(px - cv.text_w("98765 43210") / 2, y0 + 80, "98765 43210", (0.9, 0.9, 0.92))
    cv.font(SANS, 64, True); cv.text(px - cv.text_w("₹5,000") / 2, y0 + 190, "₹5,000", (1, 1, 1))
    cv.fill_rrect(x0 + 30, y0 + 240, pw - 60, 120, 18, (0.20, 0.16, 0.34))
    cv.c.new_path(); cv.c.set_source_rgba(0.35, 0.55, 0.85, 1); cv.c.arc(x0 + 90, y0 + 300, 30, 0, 6.2832); cv.c.fill()
    cv.font(SANS, 22, True); cv.text(x0 + 136, y0 + 286, "Paying to", (0.6, 0.6, 0.65))
    cv.font(SANS, 32, True); cv.text(x0 + 136, y0 + 326, "Rahul Sharma", (1, 1, 1))
    cv.fill_rrect(x0 + 30, y0 + 400, pw - 60, 84, 42, E.UP)
    cv.font(SANS, 32, True); cv.text(px - cv.text_w("Pay") / 2, y0 + 453, "Pay", (1, 1, 1))
    cv.pill(px, y0 + 540, "ruko… yeh toh Rohan nahi!", size=22, fam=MONO, col=(0.05, 0.05, 0.05), bg=E.YELLOW, bold=True)
    cv.pill(W / 2, 1640, "Design with Rakhi · @rakhi.ux", size=30, fam=MONO, col=(0.85, 0.85, 0.88))
    cv.png(out)
    print("cover", out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../output/reels/day39_error_prevention_COVER.png")
