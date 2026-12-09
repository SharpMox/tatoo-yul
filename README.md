# tatoo-yul

Live site (GitHub Pages, from `main`): https://sharpmox.github.io/tatoo-yul/

Website test for Yul: the tiger jaws frame the page.

- `img/header.webp`: upper jaw, sticky; it scrolls 200px, then sticks. Filled inside, transparent outside.
- `img/footer.webp`: lower jaw. In the last 200px of scroll the header drops back so the jaws close.
- `*-ink.webp`: line-art-only versions (fully transparent).

- Pages: `#gallery` (home: books + drawings), `#tattoo`, `#about` (bio + artist statement), `#contact`, Shop greyed out; left nav column, stub content. The entry screen only shows on a bare visit.
- Entry screen: the jaws as at the end of the page, mouth open, a pulsing star (`img/star.webp`); clicking it opens the jaws onto the page.
- Background test picker (bottom right, `?bg=plain|paper-texture|paper-ribbed-white`); the jaws are the same on all three, with flat paper bands under them out to the screen edges (`img/*-fill.png`, `tools/header_fill.py`). Paper images: `tools/papers.py`.

Open `index.html` in a browser (or `python3 -m http.server`). No build step.
