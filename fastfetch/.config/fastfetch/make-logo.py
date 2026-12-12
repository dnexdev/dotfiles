#!/usr/bin/env python3
"""Render an image as truecolor ASCII for fastfetch's file-raw logo.

usage: make-logo.py IMAGE COLS ROWS > logo.txt
A white background connected to the edges is made transparent, transparent
borders are trimmed and transparent pixels become spaces.
Every glyph keeps its pixel's colour; brighter pixels get denser glyphs.
"""
import subprocess
import sys

RAMP = "=+*xo%#&@"


def main():
    img, cols, rows = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    data = subprocess.run(
        ["magick", img,
         # flood-fill a plain white background to transparent from the edges
         "-bordercolor", "white", "-border", "1", "-fuzz", "3%", "-fill", "none",
         "-draw", "color 0,0 floodfill", "-shave", "1x1",
         "-trim", "+repage", "-resize", f"{cols}x{rows}!",
         "-modulate", "105,120", "-depth", "8", "rgba:-"],
        check=True, capture_output=True).stdout

    px = [data[i:i + 4] for i in range(0, len(data), 4)]
    lum = [0.2126 * r + 0.7152 * g + 0.0722 * b for r, g, b, a in px if a >= 128]
    lo, hi = min(lum), max(lum)

    out = []
    for y in range(rows):
        line = []
        for r, g, b, a in px[y * cols:(y + 1) * cols]:
            if a < 128:
                line.append(" ")
                continue
            t = (0.2126 * r + 0.7152 * g + 0.0722 * b - lo) / (hi - lo)
            ch = RAMP[round(t * (len(RAMP) - 1))]
            line.append(f"\x1b[38;2;{r};{g};{b}m{ch}\x1b[0m")
        out.append("".join(line).rstrip())
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
