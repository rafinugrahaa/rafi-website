# Rafi Nugraha's website

My personal website: who I am, the work I have done and how to reach me.

**Visit it: https://portfolio.rafinugraha.workers.dev**

![The home page on a computer screen](home.jpg)

## Read it in plain English

These pages explain the whole website as pseudo-code: the steps it follows, written as ordinary sentences.

1. [How the site is put together](1-how-it-works.md)
2. [What is on each page](2-pages.md)
3. [How it looks and behaves](3-look-and-behaviour.md)

## What is in each folder

| Folder | What it holds | Do you edit it? |
| --- | --- | --- |
| `edit-here/` | The words, the look, the photo, the logos and the hosting settings | Yes. This is where changes are made. |
| `live-site/` | The finished website that visitors see | No. It is created from `edit-here/`. |
| `docs/` | This page and the plain-English explanation | When the website changes |

## How to change something

| To change | Open |
| --- | --- |
| Words on a page | `edit-here/content.py` |
| Recommendations | The `QUOTES` list in `edit-here/content.py` |
| Page titles and search descriptions | `edit-here/build.py` |
| Colours, sizes and the phone layout | `edit-here/style.css` |
| Photo, logos and the Sourdough whitepaper | `edit-here/assets/` |

Then rebuild the website (you need Python 3.10 or newer):

    pip install pillow
    python edit-here/build.py

To see it on your own computer, run `python -m http.server -d live-site` and open http://localhost:8000.

## How changes go live

Cloudflare publishes `live-site/` every time a change reaches the `main` branch (the main copy on GitHub). Anything merged there is public, so rebuild and check before you merge.

## Good to know

When you change what the site says, how it looks or how it is built, update the plain-English pages too. `edit-here/wrangler.jsonc` holds the settings for Cloudflare, the company that hosts the site.

There is no database and there are no accounts, so hosting is free. Visits are counted with Cloudflare Web Analytics, which uses no cookies.
