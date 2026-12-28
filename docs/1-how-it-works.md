# How the site is put together

## Building it (`edit-here/build.py`)

```text
TO BUILD THE WEBSITE:
    empty the live-site folder
    copy into it the photo, logos, font, whitepaper, styles, small script and tab icon

    IF there are no real recommendations:
        leave out the Recommendations page and its menu link

    FOR EACH page:
        take its words and layout from edit-here/content.py
        add the top menu
        add the link to the next page, if it has one
        add the title and description that search engines and link previews show
        add the visitor counter (no cookies)
        save it as a finished page in live-site

    make a "This page does not exist" page
    make the two files that help search engines find every page
```

## Putting it online

```text
WHEN a change reaches the main branch on GitHub:
    Cloudflare takes the live-site folder
    Cloudflare publishes it at portfolio.rafinugraha.workers.dev

WHEN someone asks for an address that does not exist:
    show the "This page does not exist" page
```

## What every page shares

```text
TOP OF THE PAGE:
    a hidden "Skip to content" link, which appears for keyboard users
    "Rafi Nugraha" (goes to Home)

    ON A COMPUTER:
        My work, How I can help, Recommendations, Crypto trading, About
        a "Get in touch" button
    ON A PHONE:
        a "Menu" button that opens all the links, including Home

    underline the page the visitor is on

MIDDLE:
    the page itself (see 2-pages.md)

BOTTOM:
    on most pages, a "Next" link to the following page
    on story pages, also an "All stories" link
```

## The path a visitor is guided along

```text
My work -> How I can help -> Recommendations -> Crypto trading -> About -> Get in touch

Stories: Sourdough -> Andalin -> PopBox -> AIESEC -> SejutaCita -> Toastmasters -> How I can help
```
