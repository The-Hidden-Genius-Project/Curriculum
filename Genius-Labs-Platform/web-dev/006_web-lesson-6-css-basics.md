# Lesson 6: CSS Basics

**Section:** CSS

Learn how CSS connects to HTML, the anatomy of a rule, selectors, colors, and typography.

- **Difficulty:** beginner
- **Estimated time:** 60 min
- **Labs lesson id:** `web-lesson-6-css-basics`

---

## What CSS does (and how it gets attached)

**CSS** = **C**ascading **S**tyle **S**heets. It's the language that controls how your HTML looks — colors, fonts, spacing, layout. HTML gives the page its bones; CSS gives it its skin.

There are three ways to attach CSS to HTML:

```html
<!-- 1. External stylesheet (best for real projects) -->
<link rel="stylesheet" href="styles.css">

<!-- 2. Internal <style> in the <head> (good for learning + small pages) -->
<style>
  h1 { color: #ffe000; }
</style>

<!-- 3. Inline (avoid for anything bigger than a one-off) -->
<h1 style="color: #ffe000;">Yellow!</h1>
```

Most real sites use external stylesheets. We'll use `<style>` in the `<head>` for these lessons because it keeps everything in one file you can see.

## The anatomy of a CSS rule

```css
h1 {
  color: #ffe000;
  font-size: 32px;
}
```

Parts:

- **Selector** — `h1` — which element(s) to style
- **Curly braces** `{ }` — the declaration block
- **Declarations** — `color: #ffe000;` — each is **property: value;**
- **Semicolon** — ends each declaration (technically optional on the last one, but always include it — fewer bugs)

## Selectors (the big four)

### Element selector

Targets all elements of a kind.

```css
p { color: #333; }       /* every <p> */
h1 { font-size: 36px; }  /* every <h1> */
```

### Class selector

Targets every element with a given `class`. Class selectors start with a **dot**.

```html
<p class="lead">A leading paragraph.</p>
```

```css
.lead { font-size: 20px; font-weight: bold; }
```

You can put multiple classes on one element: `<p class="lead warning">`.

### ID selector

Targets the one element with a given `id`. ID selectors start with a **hash**.

```html
<div id="hero">…</div>
```

```css
#hero { background: black; color: white; }
```

IDs must be **unique** in a page. As a rule of thumb: prefer classes for styling, save IDs for JavaScript hooks and link anchors.

### Descendant selector

Selects elements *inside* other elements.

```css
article p { line-height: 1.6; }     /* every <p> inside an <article> */
.card .title { font-weight: 700; }   /* .title inside .card */
```

## Cascading and specificity (the short version)

When two rules target the same element, the **more specific** rule wins:

- ID > class > element
- `#hero h1` beats `.card h1` beats `h1`

And later rules beat earlier rules at the same specificity. That's the "cascading" in CSS. Don't worry about the exact math yet — just know that *specific beats general*.

## Color values

Three flavors you'll use constantly:

```css
color: red;                 /* named color */
color: #ffe000;             /* hex (HGP Electric Yellow) */
color: rgb(255, 224, 0);    /* same color, RGB */
color: rgba(255, 224, 0, 0.5);  /* RGB + alpha (0=transparent, 1=opaque) */
```

Hex codes are most common in design files; `rgba()` is useful when you need transparency. There are over 140 named colors — `rebeccapurple`, `tomato`, `gainsboro`, etc. — fine for quick mockups, less common in real designs.

## Typography

```css
body {
  font-family: "Lora", Georgia, serif;
  font-size: 16px;
  font-weight: 400;
  line-height: 1.6;
  color: #1a1a1a;
}

h1 {
  font-family: "Roboto Slab", "Lora", serif;
  font-size: 36px;
  font-weight: 700;
}
```

Key properties:

- **`font-family`** — list multiple fonts. The browser uses the first one it can find. Always end with a generic family (`serif`, `sans-serif`, `monospace`) as a final fallback.
- **`font-size`** — `16px` is a typical body size.
- **`font-weight`** — `400` is normal, `700` is bold. Some font families support `100` (thin) through `900` (heaviest).
- **`line-height`** — vertical spacing between lines. `1.4`–`1.6` is comfortable for reading.
- **`text-align`** — `left` (default), `center`, `right`, `justify`.

> **Tip:** Once you start using real designs (Figma, Sketch), you'll see designers pick font sizes in specific increments — 14, 16, 18, 24, 32 px. Stick to a small set per project for visual rhythm.

## Knowledge check

1. What does CSS stand for?
   - [ ] Computer Style Source
   - [x] Cascading Style Sheets
   - [ ] Creative Style Syntax
   - [ ] Coded Style System
   > CSS = Cascading Style Sheets. "Cascading" refers to how rules from different sources are combined and resolved.

2. Which is the recommended way to attach CSS to a real project?
   - [ ] Inline style="..." on every element
   - [ ] A <style> tag in every page
   - [x] An external stylesheet linked with <link rel="stylesheet" href="...">
   - [ ] JavaScript that sets style properties
   > External stylesheets keep styles in one place, are cached by the browser, and let multiple pages share the same look.

3. What's the syntax for a class selector?
   - [ ] class:warning
   - [x] .warning
   - [ ] #warning
   - [ ] @warning
   > Class selectors start with a dot: .warning. ID selectors start with a hash: #warning.

4. In `h1 { color: red; }`, what is `color`?
   - [ ] The selector
   - [x] The property
   - [ ] The value
   - [ ] The class
   > color is the property. "red" is the value. h1 is the selector. The whole `color: red;` is a declaration.

5. If both `h1` and `.title` target the same element with different colors, which wins?
   - [ ] h1 always wins
   - [x] .title wins (class is more specific than element)
   - [ ] Whichever appears first wins
   - [ ] They get blended
   > Class selectors beat element selectors. The specificity hierarchy (roughly): inline > id > class > element.

6. Why end every font-family with a generic family like `serif` or `sans-serif`?
   - [ ] It's required syntax
   - [x] It's a fallback in case none of the named fonts are available
   - [ ] It speeds up rendering
   - [ ] It centers the text
   > If "Lora" isn't installed and "Georgia" isn't either, the browser falls back to whatever generic serif font the OS provides.

7. What does the "a" in `rgba(255, 0, 0, 0.5)` control?
   - [ ] Anti-aliasing
   - [x] Alpha (transparency); 0 is fully transparent, 1 is opaque
   - [ ] Alignment
   - [ ] Animation speed
   > rgba() is rgb() plus an alpha channel. 0.5 means 50% opaque (half see-through).

8. A `font-weight` of 400 means…
   - [ ] Bold
   - [ ] Italic
   - [x] Normal weight
   - [ ] The thinnest weight
   > 400 = normal. 700 = bold. The full range goes from 100 (thin) to 900 (black/heaviest).

9. Which `line-height` is comfortable for reading body text?
   - [ ] 0.8
   - [ ] 1.0
   - [x] 1.5
   - [ ] 3.0
   > 1.4–1.6 is comfortable for reading. Below 1.2 feels cramped; above 2.0 starts to feel disconnected.

10. In `article p { color: gray; }`, what gets styled?
   - [ ] Every <p> on the page
   - [ ] Every <article> on the page
   - [x] Only <p> elements that are inside an <article>
   - [ ] Only the first <p> in the document
   > Space-separated selectors mean "descendant of." `article p` = every <p> nested anywhere inside an <article>.

