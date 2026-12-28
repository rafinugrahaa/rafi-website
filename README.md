# Rafi Nugraha's website

My personal website: who I am, the work I have done and how to reach me.

**Visit it: https://portfolio.rafinugraha.workers.dev**

![The home page on a computer screen](how-it-works/home.jpg)

## Read it in plain English

Start with [`how-it-works/`](how-it-works/README.md). It explains the whole website without any code.

## What is in each folder

| Folder or file | What it holds | Do you edit it? |
| --- | --- | --- |
| `edit-here/` | The words, the look, the photo and the logos | Yes. This is where changes are made. |
| `live-site/` | The finished website that visitors see | No. It is created from `edit-here/`. |
| `how-it-works/` | The plain-English explanation | When the website changes |
| `wrangler.jsonc` | Settings for Cloudflare, the company that hosts the site | Rarely |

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

There is no database and there are no accounts, so hosting is free. Visits are counted with Cloudflare Web Analytics, which uses no cookies.
