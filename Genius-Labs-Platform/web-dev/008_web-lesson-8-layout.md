# Lesson 8: Layout & Positioning

**Section:** CSS

Lay out a page with display, position, and an introduction to Flexbox.

- **Difficulty:** beginner
- **Estimated time:** 60 min
- **Labs lesson id:** `web-lesson-8-layout`

---

## How elements lay themselves out

By default, the browser stacks block elements **top to bottom** and inline elements **left to right** along the same line. This is called **normal flow**.

To build real layouts (sidebars, navbars, grids of cards), you'll change how elements lay themselves out using `display`, `position`, and especially **Flexbox**.

## display: the big-picture lever

We saw `block`, `inline`, and `inline-block` in the last lesson. Two more matter most for layout:

- **`display: flex`** — turns the element into a **flex container**. Its direct children become flex items, arranged in a row by default.
- **`display: grid`** — turns it into a 2D grid container with rows and columns. Powerful for complex layouts.

We'll dig into Flexbox below. Grid is a whole separate topic — we'll touch it lightly in the portfolio capstone.

## Flexbox: arrange things in a row or column

Set `display: flex` on a container, and its children automatically line up in a row:

```html
<div class="row">
  <div class="card">A</div>
  <div class="card">B</div>
  <div class="card">C</div>
</div>
```

```css
.row {
  display: flex;
  gap: 16px;   /* space between items */
}
```

That's it — three cards side by side with 16px between them.

### The container-level properties you'll use constantly

```css
.row {
  display: flex;
  flex-direction: row;        /* row | row-reverse | column | column-reverse */
  justify-content: flex-start; /* main-axis: flex-start | center | flex-end | space-between | space-around */
  align-items: stretch;        /* cross-axis: stretch | flex-start | center | flex-end */
  gap: 16px;
  flex-wrap: nowrap;           /* nowrap | wrap (let items wrap to next line) */
}
```

**Main axis vs cross axis:** If `flex-direction` is `row` (the default), the main axis is horizontal, the cross axis is vertical. `justify-content` works along the main axis; `align-items` along the cross axis. Switch to `column` and they swap.

### A common layout: navbar

```css
nav {
  display: flex;
  justify-content: space-between;  /* logo on left, links on right */
  align-items: center;             /* vertically centered */
  padding: 16px 24px;
}
```

### Centering anything

A famous CSS challenge — perfectly centering content — becomes trivial with flex:

```css
.center {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;  /* full viewport height */
}
```

## position: take elements out of normal flow

Five values:

- **`static`** — default. The element sits in normal flow. `top`/`left`/`right`/`bottom` are ignored.
- **`relative`** — sits in normal flow, but you can offset it with `top`/`left`/etc. Other elements behave as if it's still in its original spot.
- **`absolute`** — taken out of normal flow. Positions relative to the nearest `relative`-positioned ancestor. Often used for tooltips, badges, overlays.
- **`fixed`** — pinned to the viewport. Doesn't move when you scroll. Used for sticky headers, chat widgets.
- **`sticky`** — hybrid. Acts like `relative` until it hits a scroll threshold, then "sticks" like `fixed`. Used for sticky headers within a container.

```css
.badge {
  position: absolute;
  top: -8px;
  right: -8px;
  background: red;
  color: white;
  border-radius: 999px;
  padding: 2px 8px;
}

/* Parent needs position: relative so the badge anchors to it */
.icon-wrapper {
  position: relative;
}
```

> **Rule of thumb:** start with normal flow and Flexbox. Only reach for `position: absolute` / `fixed` when you actually need to overlap things or pin to the viewport.

## A practical layout

Here's a header + main + sidebar layout, fully done with Flexbox:

```html
<header>HGP Portfolio</header>
<div class="page">
  <main>Main content</main>
  <aside>Sidebar</aside>
</div>
<footer>© 2026</footer>
```

```css
header, footer {
  background: #1a1a1a;
  color: #ffe000;
  padding: 16px 24px;
}

.page {
  display: flex;
  gap: 24px;
  padding: 24px;
}

main {
  flex: 1;  /* take all available space */
}

aside {
  width: 240px;
  background: #f5f5f5;
  padding: 16px;
}
```

`flex: 1` is a useful shortcut — it tells a flex item "grow to fill the leftover space."

## Knowledge check

1. What does `display: flex` do?
   - [ ] Floats the element to the left
   - [x] Turns the element into a flex container — its direct children line up in a row by default
   - [ ] Adds Flexbox to the whole page
   - [ ] Centers the element
   > display: flex makes the element a flex container. Its direct children become flex items, arranged in a row (by default).

2. On a flex container with the default flex-direction, `justify-content` controls alignment along which axis?
   - [ ] The vertical (cross) axis
   - [x] The horizontal (main) axis
   - [ ] Both axes equally
   - [ ] No axis — it controls colors
   > Default flex-direction is row, so the main axis is horizontal. justify-content distributes items along the main axis. align-items handles the cross (vertical) axis.

3. Which `justify-content` value pushes one item to the left and one to the right with maximum space between?
   - [ ] center
   - [ ] flex-start
   - [x] space-between
   - [ ] space-around
   > space-between puts the first item against the start, the last against the end, and distributes any remaining items evenly in between.

4. What's the difference between `position: relative` and `position: absolute`?
   - [ ] They're the same
   - [x] relative stays in the normal flow (can offset); absolute is taken out of flow and anchors to the nearest positioned ancestor
   - [ ] absolute is older syntax
   - [ ] Only relative works with top/left/right/bottom
   > relative = "stays where it would be, can nudge from there." absolute = "taken out of flow entirely, positioned against the nearest positioned ancestor (any non-static ancestor)."

5. For a tooltip or badge that floats over another element, the parent typically needs…
   - [ ] position: absolute
   - [x] position: relative (so the absolutely-positioned child anchors to it)
   - [ ] display: flex
   - [ ] overflow: hidden
   > An absolute child anchors to its nearest positioned ancestor. Setting position: relative on the parent makes the parent that anchor — the child positions relative to it.

6. What does `position: sticky; top: 0;` do?
   - [ ] The element disappears when you scroll
   - [x] The element acts like relative until it hits the top of its scroll container, then it pins
   - [ ] The element is fixed to the bottom of the page
   - [ ] It centers the element
   > sticky is a hybrid: it sits in normal flow until the scroll position would push it past `top: 0`, then it "sticks" to that offset. Great for sticky table headers and navbars.

7. In flex, `flex: 1` on a child means…
   - [ ] It has 1px width
   - [x] It grows to fill all available space in the container
   - [ ] It centers itself
   - [ ] It becomes invisible
   > flex: 1 is shorthand for "grow to take up remaining space." Multiple children with flex: 1 share the leftover space equally.

8. You want a div centered both horizontally AND vertically inside its parent. The simplest modern way is…
   - [ ] position: absolute with top/left math
   - [x] display: flex on the parent + justify-content: center + align-items: center
   - [ ] margin: auto auto
   - [ ] CSS doesn't support that
   > Flexbox makes centering trivial: set the parent to display: flex, then justify-content: center (horizontal) and align-items: center (vertical).

9. What does `flex-wrap: wrap` do?
   - [ ] Wraps text inside each flex item
   - [x] Allows items to flow onto a new line when they don't fit, instead of squishing
   - [ ] Adds gift wrap CSS
   - [ ] Reverses the flex direction
   > flex-wrap: wrap lets items move onto a new line when there's not enough room. Without it (the default `nowrap`), items squish or overflow.

10. Which `position` value is the default?
   - [x] static
   - [ ] relative
   - [ ] absolute
   - [ ] fixed
   > Every element starts as position: static. top/left/right/bottom have no effect on static elements. You change to relative/absolute/fixed/sticky when you need to move things.

