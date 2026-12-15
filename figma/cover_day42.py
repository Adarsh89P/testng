"""Day 42 reel cover (1080x1920): Microinteractions · Instagram's double-tap heart.

Dot-matrix law title + hook + a post with the big white heart mid-pop and the small heart turned red. Key content
stays inside the centre 1080x1440 (Instagram 3:4 grid crop). usage: python3 cover_day42.py OUT.png
"""
import sys
from dots import *
from cover import dot_matrix, bg_grid, W, H
import day42_microinteractions as M


def main(out):
    cv = Canvas(W, H); cv.c.set_source_rgb(0, 0, 0); cv.c.paint()
    bg_grid(cv)
    cv.pill(W / 2, 300, "DAY 42 / 45 · UX LAWS", size=34, fam=MONO, col=(0.05, 0.05, 0.05), bg=(0.95, 0.95, 0.96), bold=True)
    dot_matrix(cv, "MICRO", W / 2, 440, 140, pitch=10, r=3.7, col=M.IGR)
    dot_matrix(cv, "INTERACTIONS", W / 2, 590, 110, pitch=8, r=3.0, col=M.IGR)
    cv.font(SANS, 46, True)
    for i, ln in enumerate(["Aadha second ka dil,", "roz sau baar"]):
        cv.text(W / 2 - cv.text_w(ln) / 2, 740 + i * 62, ln, (1, 1, 1))
    px, py, pw, ph = W / 2, 1240, 460, 600
    x0, y0 = px - pw / 2, py - ph / 2
    cv.fill_rrect(x0, y0, pw, ph, 46, (0.06, 0.06, 0.07))
    cv.drrect(x0, y0, pw, ph, 46, spacing=8, r=2.2, col=(0.85, 0.85, 0.88))
    cv.c.new_path(); cv.c.set_source_rgba(*M.IGP, 1); cv.c.arc(x0 + 50, y0 + 50, 18, 0, 6.2832); cv.c.fill(); cv.c.new_path()
    cv.font(SANS, 22, True); cv.text(x0 + 80, y0 + 58, "rakhi.ux", (1, 1, 1))
    fx0, fy0, fw, fh = x0 + 14, y0 + 90, pw - 28, 380
    cv.fill_rrect(fx0, fy0, fw, fh, 6, (0.98, 0.62, 0.30))
    cv.fill_rrect(fx0, fy0 + fh * 0.55, fw, fh * 0.45, 0, (0.20, 0.25, 0.45))
    cv.c.new_path(); cv.c.set_source_rgba(1, 0.88, 0.45, 1); cv.c.arc(px, fy0 + fh * 0.55, 60, 3.1416, 6.2832); cv.c.fill(); cv.c.new_path()
    M.heart(cv, px, fy0 + fh / 2, 3.6, (1, 1, 1), 1.0)
    M.heart(cv, x0 + 46, y0 + 510, 0.9, M.IGR)
    cv.font(SANS, 22, True); cv.text(x0 + 80, y0 + 518, "1,204 likes", (1, 1, 1))
    cv.pill(px, y0 + 565, "double tap", size=22, fam=MONO, col=(0.9, 0.9, 0.92))
    cv.pill(W / 2, 1640, "Design with Rakhi · @rakhi.ux", size=30, fam=MONO, col=(0.85, 0.85, 0.88))
    cv.png(out)
    print("cover", out)


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "../output/reels/day42_microinteractions_COVER.png")
