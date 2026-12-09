# tatoo-yul

Live site (GitHub Pages, from `main`): https://sharpmox.github.io/tatoo-yul/

Website test for Yul: the tiger jaws frame the page.

- `img/header.webp`: upper jaw, sticky; it scrolls 200px, then sticks. Filled inside, transparent outside.
- `img/footer.webp`: lower jaw. In the last 200px of scroll the header drops back so the jaws close.
- `*-ink.webp`: line-art-only versions (fully transparent).

- Entry screen: the jaws as at the end of the page, mouth open, a pulsing star (`img/star.webp`); clicking it opens the jaws onto the page.
- Background test picker (bottom right, `?bg=plain|paper-texture|paper-ribbed`): on paper backgrounds the jaws are the line art over white, clipped by `img/*-fill.png` (built by `tools/header_fill.py`), because the regular jaws' cream fill has blocky edges. Paper images: `tools/papers.py`.

Open `index.html` in a browser (or `python3 -m http.server`). No build step.
