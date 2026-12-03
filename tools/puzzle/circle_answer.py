"""Draw the answer circle on a "מצאו את הפרט" puzzle image (for the reveal post).

Usage: python3 tools/puzzle/circle_answer.py puzzles/YYYY-MM-DD.jpg puzzles/YYYY-MM-DD-answer.jpg CX CY RX RY
CX, CY = centre of the odd detail in ORIGINAL image pixels; RX, RY = ellipse radii.
Red ellipse with a white outline, anti-aliased. Read the result once to check it frames the detail.
Used: 2026-12-08 -> 1500 935 135 105 (phone); 2026-12-22 -> 655 480 170 345 (mirror).
"""
import sys
from PIL import Image, ImageDraw
src, dst, cx, cy, rx, ry = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:7])
im = Image.open(src).convert("RGB"); S = 3
big = im.resize((im.width * S, im.height * S))
d = ImageDraw.Draw(big)
box = [(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S]
d.ellipse(box, outline=(255, 255, 255), width=22 * S)
d.ellipse(box, outline=(220, 30, 40), width=13 * S)
big.resize(im.size, Image.LANCZOS).save(dst, quality=90)
print("ok", dst)
