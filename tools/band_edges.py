"""Edge masks for the series band (img/band-edge-top.png, img/band-edge-bottom.png), made from the paper scan itself
so the band's edges dissolve into grain like the ribs do, instead of a straight cut. Also prints the ribs' grey,
the band's fill colour. Run: uv run --with pillow --with numpy python tools/band_edges.py"""
from PIL import Image
import numpy as np

paper = np.asarray(Image.open('img/paper-ribbed.webp').convert('L')).astype(float)  # 2048 px wide = 1024 css px, tiles
H = 72                                       # 36 css px of edge, about three ribs
strip = paper[400:400 + H]                   # any rows: the scan tiles, so the mask tiles too
dark = np.clip((250 - strip) / 30, 0, 1)     # the grain: 0 on clean paper, 1 on a dark speck
g = np.linspace(0, 1, H)[:, None]            # 0 at the outer edge, 1 where the band is solid
alpha = np.clip(g * 1.3 - 0.15 + (dark - 0.25) * 2.2, 0, 1) ** 1.5  # grain-led: it breaks up along the ribs
a8 = (alpha * 255).astype(np.uint8)
top = Image.fromarray(np.dstack([np.zeros_like(a8)] * 3 + [a8]), 'RGBA')  # CSS masks read alpha, not brightness
top.save('img/band-edge-top.png', optimize=True)
top.transpose(Image.FLIP_TOP_BOTTOM).save('img/band-edge-bottom.png', optimize=True)
print('rib grey', int(np.median(paper[paper < 246])))
