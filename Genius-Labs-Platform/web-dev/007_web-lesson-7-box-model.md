# Lesson 7: The CSS Box Model

**Section:** CSS

Every element is a box. Master content, padding, border, margin, and box-sizing.

- **Difficulty:** beginner
- **Estimated time:** 55 min
- **Labs lesson id:** `web-lesson-7-box-model`

---

## Every element is a box

Every HTML element the browser renders is a **box**. Even a sentence in a `<p>` is a box (just a tall, narrow one). The CSS **box model** describes the four layers that make up that box:

```
+-----------------------------+
|         margin              |  <- space OUTSIDE the element
|  +-----------------------+  |
|  |       border          |  |  <- the line drawn around the edge
|  |  +-----------------+  |  |
|  |  |    padding       |  |  |  <- space INSIDE, between content + border
|  |  |  +-----------+   |  |  |
|  |  |  | content   |   |  |  |  <- the actual text or image
|  |  |  +-----------+   |  |  |
|  |  +-----------------+  |  |
|  +-----------------------+  |
+-----------------------------+
```

From the inside out:

- **Content** — the text, image, or other elements
- **Padding** — space *inside* the element, between content and border
- **Border** — the line drawn around the element
- **Margin** — space *outside* the element, between this element and the next one

Padding pushes content **away from the edge** (more space inside the box). Margin pushes the box **away from other boxes** (more space around it).

## Padding and margin syntax

You can set them on individual sides or all at once:

```css
.card {
  padding-top: 16px;
  padding-right: 24px;
  padding-bottom: 16px;
  padding-left: 24px;
}

/* Shorthand — top right bottom left (clockwise from 12) */
.card {
  padding: 16px 24px 16px 24px;
}

/* Two values — vertical horizontal */
.card {
  padding: 16px 24px;
}

/* One value — all sides */
.card {
  padding: 16px;
}
```

`margin` works exactly the same way.

## Border

```css
.card {
  border: 1px solid #ccc;
}

/* Or break it apart */
.card {
  border-width: 1px;
  border-style: solid;
  border-color: #ccc;
}

/* Border on one side only */
.card {
  border-bottom: 2px solid #ffe000;
}

/* Rounded corners */
.card {
  border-radius: 8px;
}
```

Common `border-style` values: `solid`, `dashed`, `dotted`, `double`, `none`.

## Width, height, and the surprise

By default, `width` and `height` set the **content** size. Padding and border get *added on top*, making the element bigger than the number you wrote.

```css
.card {
  width: 200px;
  padding: 20px;
  border: 2px solid #000;
  /* Actual rendered width: 200 + 20 + 20 + 2 + 2 = 244px 😬 */
}
```

This trips up every new web developer. The fix:

```css
.card {
  width: 200px;
  padding: 20px;
  border: 2px solid #000;
  box-sizing: border-box;  /* now the element is exactly 200px wide */
}
```

`box-sizing: border-box` tells the browser to **include** padding and border in the width you set. The content area shrinks to fit. The rendered width matches what you wrote.

Pretty much every modern project does this on every element:

```css
*, *::before, *::after {
  box-sizing: border-box;
}
```

That universal selector (`*`) applies the rule to everything. It's the very first thing you'll write at the top of most stylesheets.

## display: block vs inline

Two big "shape" categories of element:

- **block** elements — `<div>`, `<p>`, `<h1>`, `<section>` — take up the full width of their container and start on a new line.
- **inline** elements — `<span>`, `<a>`, `<strong>` — only take the width of their content and sit next to other inline elements.

You can change it:

```css
a { display: block; }     /* make a link a full-width block */
li { display: inline; }   /* make list items sit side by side */
.btn { display: inline-block; }  /* hybrid: inline flow, but width/height work */
```

Important: **margin and width don't fully work on `inline` elements.** If you need an inline thing to have margins or a set width, use `inline-block` (or `block`).

## Margin collapsing (one weird thing)

If two block elements stack vertically and both have margins, the margins **collapse** — the actual gap is the *larger* of the two, not the sum.

```css
p { margin-bottom: 20px; }
h2 { margin-top: 30px; }
/* Gap between a <p> and an <h2> is 30px, not 50px */
```

This is mostly helpful — it prevents random extra-large gaps. But it's surprising the first time you hit it.

## Knowledge check

1. From the inside out, the four layers of the box model are…
   - [ ] margin → border → padding → content
   - [x] content → padding → border → margin
   - [ ] border → margin → padding → content
   - [ ] padding → content → margin → border
   > Content (innermost) → padding (inside the border) → border (the line) → margin (outside, between this and other elements).

2. What's the difference between padding and margin?
   - [ ] Padding is on the right; margin is on the left
   - [x] Padding is inside the border (pushes content from the edge); margin is outside the border (pushes the box from other boxes)
   - [ ] They're aliases — both do the same thing
   - [ ] Padding is for text; margin is for images
   > Padding = inside space, between content and border. Margin = outside space, between this element and others.

3. `padding: 16px 24px;` is shorthand for…
   - [ ] 16px on all four sides + 24px extra somewhere
   - [x] 16px top + 24px right + 16px bottom + 24px left (vertical 16, horizontal 24)
   - [ ] 16px top, 24px everywhere else
   - [ ] A typo — must use four values
   > Two values = vertical / horizontal. So 16px on top and bottom, 24px on left and right.

4. You set `width: 200px; padding: 20px; border: 2px solid;` on a box without setting box-sizing. How wide does it render?
   - [ ] 200px
   - [x] 244px
   - [ ] 224px
   - [ ] 180px
   > 200 (content) + 20 (left padding) + 20 (right padding) + 2 (left border) + 2 (right border) = 244px. Default box-sizing ADDS padding/border to width.

5. What does `box-sizing: border-box` do?
   - [ ] Removes the border
   - [ ] Adds a default border
   - [x] Makes width/height INCLUDE padding and border (so the rendered size matches what you set)
   - [ ] Shrinks everything by 50%
   > With border-box, padding and border are subtracted from the inside of your declared width/height — so a 200px-wide box stays 200px wide regardless of padding.

6. Why apply `box-sizing: border-box` with a universal selector (`*`)?
   - [ ] It's required by browsers
   - [x] It applies the saner sizing model to every element so your math is predictable
   - [ ] It speeds up the page
   - [ ] You shouldn't — it breaks layouts
   > Applying border-box globally means every element behaves the way you expect (declared width = rendered width). It's the de-facto default in modern CSS.

7. A `<div>` is a ___ element; a `<span>` is a ___ element.
   - [ ] inline / block
   - [x] block / inline
   - [ ] flex / grid
   - [ ] wrapped / unwrapped
   > <div> is block (full width, starts a new line). <span> is inline (only as wide as its content, sits next to other inlines).

8. You want inline elements (like icons) that also have width and padding. What display value?
   - [ ] block
   - [ ] inline
   - [x] inline-block
   - [ ] flex
   > inline-block sits inline with surrounding content but ALSO respects width, height, and full padding/margin. Best of both worlds.

9. `margin: 24px auto;` centers a fixed-width block horizontally. Why?
   - [ ] auto makes the element disappear on the sides
   - [x] auto on left/right margins distributes remaining space evenly, centering the box
   - [ ] It only works on flex items
   - [ ] It's a CSS bug
   > When a block has a fixed width and left/right margins are auto, the browser splits remaining horizontal space equally — centering it.

10. Two stacked block elements have `margin-bottom: 20px` and `margin-top: 30px` respectively. The gap between them is…
   - [ ] 10px
   - [ ] 20px
   - [x] 30px
   - [ ] 50px
   > Vertical margins between blocks COLLAPSE — the gap is the LARGER of the two, not the sum. So max(20, 30) = 30px.

