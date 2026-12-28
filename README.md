# Rafi Nugraha's website

Twelve plain web pages. No database and no accounts, so it can be hosted for free. Visits are counted with Cloudflare Web Analytics, which uses no cookies.

- `src/content.py`: all the words and page layouts. Change text here.
- Recommendations: add real quotes to `QUOTES` in `src/content.py`. The page appears on the live site once there is at least one.
- `src/style.css`: colours, sizes and how pages adapt to phones.
- `src/assets/`: photo, logos, font and the Sourdough whitepaper.
- `build.py`: turns `src/` into the finished website in `dist/`.

## Build

    pip install pillow
    python build.py

To look at it on your own computer, run `python -m http.server -d dist` and open http://localhost:8000.

`python build.py --preview` makes the private click-through version in `preview/`.

## Publishing

The site is live at https://portfolio.rafinugraha.workers.dev. Cloudflare publishes `dist/` each time a change reaches the `main` branch on GitHub, so run `python build.py` before uploading a change. `wrangler.jsonc` holds the Cloudflare settings.
