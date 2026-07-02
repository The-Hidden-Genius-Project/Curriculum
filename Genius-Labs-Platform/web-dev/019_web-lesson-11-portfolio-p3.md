# Lesson 11: Portfolio — Part 3: Body, Sections, Images & Focus

**Section:** Capstone — Personal Portfolio

Apply the custom properties to the body, give sections breathing room, make images responsive, and add a clear keyboard-focus outline.

- **Difficulty:** beginner
- **Estimated time:** 50 min
- **Labs lesson id:** `web-lesson-11-portfolio-p3`

---

## What we're styling

This lesson does **four small but important things** that turn raw HTML into a usable page:

1. Style the **`<body>`** with our custom properties.
2. Give every `<section>` consistent **padding** so the content has breathing room.
3. Make **images** responsive (so they shrink with the page on mobile).
4. Add a visible **:focus outline** so keyboard users can see what's selected.

None of these is showy on its own. Together they're the difference between "looks fine" and "feels broken."

## Step 1: Body styles

Pull in the custom properties from Lesson 9:

```css
body {
  background: var(--clr-light);
  color: var(--clr-dark);
  margin: 0;
  font-family: var(--ff-primary);
  font-size: var(--fs-body);
  line-height: 1.6;
}
```

Why this is a big deal:

- `margin: 0` removes the default 8px the browser puts around `<body>`. Without this you get an unwanted white border around your page.
- Using `var(--ff-primary)` etc. means changing one variable at `:root` restyles the whole site.
- `line-height: 1.6` is comfortable for reading. Anything below 1.2 looks cramped.

## Step 2: Section padding

Every `<section>` should have vertical room above and below. Set it once:

```css
section {
  padding: 5em 2em;
}
```

Reading shorthand: **5em top + bottom, 2em left + right**. The big vertical padding gives each section visual separation; the smaller horizontal padding keeps the content from running into the edge of the screen.

We use `em` here (relative to the section's font size) instead of `px`. That means if a user has bumped up their browser's text size, the padding scales with them.

## Step 3: Make images responsive

By default, an image displays at its native size — which is often too big for the page. The classic responsive-image one-two:

```css
img {
  display: block;
  max-width: 100%;
}
```

- **`display: block`** — an `<img>` is inline by default, which adds a weird sliver of space below it (legacy of inline-text descenders). `display: block` removes that.
- **`max-width: 100%`** — the image can never exceed the width of its container. Resize the browser, the image shrinks with it. This is the simplest responsive-image rule there is.

Note we use `max-width`, not `width: 100%`. With `max-width`, a small image stays at its natural size. With `width: 100%`, a small image gets stretched up.

## Step 4: Visible :focus outline

When a user **tabs** through the page with their keyboard, the browser draws a small outline around the focused element. That outline is **how keyboard users see where they are.**

A common (terrible) "design tweak" is to remove that outline with `outline: none`. Don't do that. Instead, **make the focus outline match your design**:

```css
:focus {
  outline: 3px solid var(--clr-accent);
  outline-offset: 3px;
}
```

The `:focus` pseudo-class targets any focused element — link, button, input, anything tab-reachable. `outline: 3px solid var(--clr-accent)` gives them a thick Electric Yellow ring. `outline-offset: 3px` pushes the ring slightly away from the element so it doesn't look cramped.

This is a **massive accessibility win** for almost no effort. Sighted keyboard users (which is everyone, sometimes) can always see where they are. Users with motor disabilities who rely on keyboard navigation can use your site.

## Bringing it all together

After this lesson your CSS file should look roughly like:

```css
*,
*::before,
*::after { box-sizing: border-box; }

:root {
  /* ... from Lesson 9 ... */
}

@media (min-width: 800px) {
  :root { /* bigger font sizes */ }
}

html { scroll-behavior: smooth; }

/* ─── this lesson ────────────────────────── */

body {
  background: var(--clr-light);
  color: var(--clr-dark);
  margin: 0;
  font-family: var(--ff-primary);
  font-size: var(--fs-body);
  line-height: 1.6;
}

section {
  padding: 5em 2em;
}

img {
  display: block;
  max-width: 100%;
}

:focus {
  outline: 3px solid var(--clr-accent);
  outline-offset: 3px;
}

/* ─── Lesson 10 navbar styles ────────────── */
header { /* ... */ }
.nav__list { /* ... */ }
.nav__link { /* ... */ }
```

Notice we keep our stylesheet **organized by section** — global resets and variables at the top, then body/sections/images/focus, then per-component styles (navbar, services, footer). This is how a real CSS file stays readable as it grows.

## Knowledge check

1. Why apply `margin: 0` to `body`?
   - [ ] It's required by HTML5
   - [x] Browsers add a default ~8px margin around <body> — without resetting, your page has a tell-tale white border
   - [ ] It makes text bold
   - [ ] It removes the page
   > Default body margin is ~8px in every browser. Reset it to 0 unless you want that white border around full-bleed designs.

2. In `section { padding: 5em 2em; }`, what do the two values mean?
   - [ ] 5em right, 2em left
   - [x] 5em top + bottom, 2em left + right
   - [ ] 5em top, 2em bottom
   - [ ] 5em on all sides, with 2em offset
   > Two-value shorthand = vertical horizontal. So 5em top + bottom, 2em left + right.

3. Why use `em` (instead of `px`) for section padding?
   - [ ] em is faster
   - [x] em scales with the element's font size, so the padding adjusts when font sizes change (e.g., on mobile or with user zoom)
   - [ ] em is older syntax
   - [ ] They're the same
   > em is relative to font size — your spacing scales with your text. px is fixed regardless of font size.

4. Why apply `display: block` to `img`?
   - [ ] To make the image bigger
   - [x] Default <img> is inline, which leaves a small awkward gap below it; display: block removes that
   - [ ] To center the image
   - [ ] It's required by HTML5
   > <img> is inline by default and inline elements baseline-align with text, creating ~3-4px of empty space below. display: block kills that.

5. Why prefer `max-width: 100%` over `width: 100%` on images?
   - [ ] max-width is faster
   - [x] max-width caps the image at 100% of the container BUT lets smaller images stay their natural size; width: 100% stretches small images up too
   - [ ] They're equivalent
   - [ ] width: 100% breaks in mobile browsers
   > max-width: 100% = "never bigger than the container, but smaller is fine." width: 100% = "exactly this width," which makes small images bloated.

6. What does the `:focus` pseudo-class target?
   - [ ] Any element being hovered
   - [x] Any element currently focused — usually via keyboard Tab or by clicking an input
   - [ ] The first element on the page
   - [ ] Only buttons
   > :focus matches whatever element currently has keyboard focus. Critical for accessibility — keyboard users need to see where they are.

7. Setting `outline: none` on `:focus` is BAD because…
   - [ ] It crashes the browser
   - [x] It removes the keyboard-focus indicator, leaving keyboard users unable to see where they are on the page
   - [ ] It triggers a security warning
   - [ ] It's actually fine to do
   > outline: none on :focus is a huge accessibility regression. If you want a different look, replace it with a styled outline — never remove it entirely.

8. What does `outline-offset: 3px` do?
   - [ ] Makes the outline thicker
   - [x] Pushes the outline 3px AWAY from the element, so it doesn't look cramped against the edge
   - [ ] Centers the outline
   - [ ] Hides the outline
   > outline-offset adds space between the element and its outline. A small offset (3-5px) usually looks nicer than the default flush style.

9. Using `var(--ff-primary)` in body styles (instead of `font-family: 'Lora', serif`) is better because…
   - [ ] It's faster
   - [x] Changing the variable once at :root restyles every element that uses it — no find-and-replace needed
   - [ ] It works in older browsers
   - [ ] It's shorter to type
   > The whole point of CSS custom properties: centralized control. Want to swap the whole site's font? Change one line at :root.

10. A comfortable `line-height` for body text is roughly…
   - [ ] 0.8
   - [ ] 1.0
   - [x] 1.6
   - [ ] 3.0
   > 1.4–1.6 is the sweet spot for readability. Below 1.2 the lines crowd each other; above 2.0 the text feels disconnected.

