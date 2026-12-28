# Rafi Nugraha's website

My personal website: who I am, the work I have done and how to reach me.

**Visit it: https://portfolio.rafinugraha.workers.dev**

![The home page on a computer screen](docs/home.jpg)

## Read it in plain English

Start with [`pseudocode/`](pseudocode/README.md). It explains the whole website without any code.

## What is in each folder

| Folder or file | What it holds | Do you edit it? |
| --- | --- | --- |
| `src/` | The words, the look, the photo and the logos | Yes. This is where changes are made. |
| `dist/` | The finished website that visitors see | No. It is created from `src/`. |
| `pseudocode/` | The plain-English explanation | When the website changes |
| `docs/` | The picture on this page | Rarely |
| `build.py` | The program that turns `src/` into `dist/` | Only to add or rename a page |
| `wrangler.jsonc` | Settings for Cloudflare, the company that hosts the site | Rarely |

## How to change something

| To change | Open |
| --- | --- |
| Words on a page | `src/content.py` |
| Recommendations | The `QUOTES` list in `src/content.py` |
| Page titles and search descriptions | `build.py` |
| Colours, sizes and the phone layout | `src/style.css` |
| Photo, logos and the Sourdough whitepaper | `src/assets/` |

Then rebuild the website (you need Python 3.10 or newer):

    pip install pillow
    python build.py

To see it on your own computer, run `python -m http.server -d dist` and open http://localhost:8000.

## How changes go live

Cloudflare publishes `dist/` every time a change reaches the `main` branch (the main copy on GitHub). Anything merged there is public, so rebuild and check before you merge.

## Good to know

There is no database and there are no accounts, so hosting is free. Visits are counted with Cloudflare Web Analytics, which uses no cookies.
