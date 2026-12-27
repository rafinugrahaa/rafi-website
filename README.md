# Rafi Nugraha's website

Twelve plain web pages. No database, no accounts and no tracking, so it can be hosted for free.

- `src/content.py`: all the words and page layouts. Change text here.
- `src/style.css`: colours, sizes and how pages adapt to phones.
- `src/assets/`: photo, logos, font and the Sourdough whitepaper.
- `build.py`: turns `src/` into the finished website in `dist/`.

## Build

    pip install pillow
    python build.py

To look at it on your own computer, run `python -m http.server -d dist` and open http://localhost:8000.

`python build.py --preview` makes the private click-through version in `preview/`.

## Before launch

In `build.py`, set `SITE_URL` to the final address and `LIVE = True`. Until then the pages ask search engines not to list them.
