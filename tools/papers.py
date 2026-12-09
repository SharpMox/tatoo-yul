"""Whiten paper scans for the background test: greyscale, paper tone -> white, marks kept as soft grey.
Usage: python3 tools/papers.py <src> <out-name> [crop 0-1] [contrast]   -> img/paper-<out-name>.webp
Source: ambientCG Paper004 (CC0) -> paper-ribbed. paper-ribbed-beige = paper-ribbed x the tiger beige #f5f1e8.
img/paper-texture.webp is not from this script: it is the hand-drawn dark texture ("Background .JPG"),
colour-flipped to white with grey lines (255 - level * 170) and saved at 1600px."""
import sys
import numpy as np
from PIL import Image

src, name = sys.argv[1], sys.argv[2]
crop = float(sys.argv[3]) if len(sys.argv) > 3 else 1
k = float(sys.argv[4]) if len(sys.argv) > 4 else .6
im = Image.open(src).convert('L')
w, h = im.size
cw, ch = int(w * crop), int(h * crop)
im = im.crop(((w - cw) // 2, (h - ch) // 2, (w + cw) // 2, (h + ch) // 2))
im.thumbnail((2048, 2048))
g = np.asarray(im).astype(float)
out = np.clip(255 - (np.median(g) - g).clip(0) * k, 0, 255).astype('uint8')
Image.fromarray(out).save(f'img/paper-{name}.webp', quality=78)
print(name, im.size)
