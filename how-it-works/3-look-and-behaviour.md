# How it looks and behaves

## Look (`edit-here/style.css`)

```text
COLOURS: white background, near-black headings, warm greys for panels and accents
FONT: Plus Jakarta Sans
SHAPES: rounded cards, panels and buttons

WHEN a page opens:
    let the parts rise and fade in, one after another
    IF the visitor's device asks for less motion:
        show everything at once
```

## Fitting the screen

```text
IF the screen is a laptop or desktop:
    place things side by side
    IF it is a smaller laptop:
        use slightly smaller text and gaps

IF the screen is a tablet or phone (900 pixels wide or less):
    stack everything in one column
    replace the menu links with a "Menu" button

IF the screen is 600 pixels wide or less:
    show a narrower chart with bigger labels on the trading page

IF the screen is very small:
    tighten the cards so nothing spills off the side
```

## The only interactive script (`edit-here/site.js`)

```text
WHEN the phone menu is open:
    IF the visitor presses the Escape key:
        close the menu
    IF the visitor taps outside it, or chooses a page:
        close the menu
```
