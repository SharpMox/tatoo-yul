"""Build img/header-fill.png, the mask for the dark background (bg 10): it on dark the jaws are drawn from the
line-art files (*-ink.webp) over cream clipped by these masks: the regular jaws' cream fill was cut in blocky
rectangles that also chop strokes, invisible on paper but showing as straight lines on dark.
Inside = everything the background cannot reach from below without crossing an ink line. Gaps between lines
narrower than 2*R px are sealed first. The lower jaw is the mirror: flooded from its top (mouth) edge.
Usage: python3 tools/header_fill.py [R]  -> img/header-fill.png, img/footer-fill.png"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

R = int(sys.argv[1]) if len(sys.argv) > 1 else 5
def body_start(row, w, min_run=40):
    """Index of the first run of drawing at least min_run px wide: thin whiskers that reach the edge don't
    stop the fill."""
    d = np.diff(np.concatenate(([0], row.astype(int), [0])))
    for st, en in zip(np.where(d == 1)[0], np.where(d == -1)[0]):
        if en - st >= min_run:
            return st
    return 0                                            # no solid drawing in this row: leave it


def to_edges(inside, below, n=.08):
    """Close the bays between the outermost curls and the screen edges: on the band's side of the outermost
    curl's tip (the drawing within n of the width), fill each row from the edge to the drawing."""
    inside = inside.copy()
    h, w = inside.shape
    k = int(w * n)
    solid = np.asarray(Image.fromarray(inside.astype('uint8') * 255).filter(ImageFilter.GaussianBlur(3))) > 128
    for side in (slice(None), slice(None, None, -1)):
        a, b = inside[:, side], solid[:, side]          # b: specks removed, so stray dots don't stop a row
        rows = np.where(b[:, :k].any(1))[0]
        if not len(rows):
            continue
        span = range(rows[0], h) if below else range(0, rows[-1] + 1)
        for y in span:
            a[y, :body_start(b[y], w)] = True
    # round off the filled bays' corners and streaks
    sm = Image.fromarray(inside.astype('uint8') * 255).filter(ImageFilter.GaussianBlur(4))
    return np.asarray(sm) > 128


def build(name, seeds, below, out_name=None, r=None):
    r = r or R
    ink = np.asarray(Image.open(f'img/{name}-ink.webp').getchannel('A')) > 64   # line art only, strokes intact
    m = Image.fromarray(ink.astype('uint8') * 255)
    # round closing (blur + threshold): Max/MinFilter use square windows and leave stair-stepped edges
    m = m.filter(ImageFilter.GaussianBlur(r)).point(lambda v: 255 if v > 25 else 0)
    m = m.filter(ImageFilter.GaussianBlur(r)).point(lambda v: 255 if v > 230 else 0)
    w, h = m.size
    for x, y in seeds(w, h):                             # flood the background in from the given edges
        if m.getpixel((x, y)) == 0:
            ImageDraw.floodfill(m, (x, y), 128)
    inside = np.asarray(m) != 128
    if below:                                           # lower jaw only: close the bays at the screen edges
        inside = to_edges(inside, below)
    inside = inside.astype('uint8') * 255
    out = Image.fromarray(inside).filter(ImageFilter.GaussianBlur(1))
    rgba = Image.new('RGBA', out.size, (0, 0, 0, 0)); rgba.putalpha(out)  # CSS masks read alpha
    rgba.save(f'img/{out_name or name + "-fill"}.png', optimize=True)
    a = np.asarray(out) > 128
    print(name, 'edge heights:', round(a[:, 0].mean(), 3), round(a[:, -1].mean(), 3))


build('header', lambda w, h: [(x, h - 1) for x in range(w)], below=False)                     # under the upper jaw only
top_edge = lambda w, h: [(x, 0) for x in range(w)]
build('footer', top_edge, below=True, r=10)    # lower jaw: flooded from the mouth side only, so the band reaches the bottom
