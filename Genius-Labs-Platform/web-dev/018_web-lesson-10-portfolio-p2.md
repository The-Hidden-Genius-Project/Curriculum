# Lesson 10: Portfolio — Part 2: NavBar

**Section:** Capstone — Personal Portfolio

Lay out the portfolio navbar with Flexbox — logo on the left, links on the right, sticky to the top, with hover effects.

- **Difficulty:** beginner
- **Estimated time:** 50 min
- **Labs lesson id:** `web-lesson-10-portfolio-p2`

---

## What we're building

We're styling the `<header>` from Lesson 9 into a real navbar:

- Logo on the **left**, navigation links on the **right** (Flexbox `space-between`)
- **Sticky** to the top of the viewport when the user scrolls
- Dark background, **Electric Yellow** text (`var(--clr-accent)`)
- The link list is **horizontal** (overriding the default vertical `<ul>` stacking)
- **Hover + focus** effects so users see what's interactive

Each one of those is a recipe you'll reuse across every project.

## Step 1: Lay out the header with Flexbox

Open the `<header>` and turn it into a flex container:

```css
header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 1em;
  background: var(--clr-dark);
  position: sticky;
  top: 0;
  z-index: 100;
}
```

What each line does:

- `display: flex` — makes the header a flex container. Its two direct children (`.logo` and `.nav`) become flex items.
- `justify-content: space-between` — pushes the logo to the left and the nav to the right with all the empty space in between.
- `align-items: center` — vertically centers them.
- `padding: 1em` — gives the navbar breathing room.
- `background: var(--clr-dark)` — dark background.
- `position: sticky; top: 0;` — pins the navbar to the top of the viewport when the user scrolls past it.
- `z-index: 100` — keeps the navbar **above** the page content so nothing scrolls on top of it. The `z-index` is like a stacking order — higher numbers sit on top.

## Step 2: Style the logo

The logo is just text for now:

```css
.logo h1 {
  margin: 0;
  font-size: 1.5rem;
  color: var(--clr-accent);
}
```

`margin: 0` removes the default browser margin around `<h1>`. Always reset the heading margin when you put an h1 inside a navbar — otherwise the navbar grows unexpectedly tall.

## Step 3: Make the link list horizontal

By default, `<ul>` has bullet points and stacks its `<li>`s vertically. To get a horizontal navbar, two things:

```css
.nav__list {
  list-style: none;       /* remove the bullet points */
  display: flex;          /* lay items horizontally */
  gap: 1.5em;             /* space between links */
  margin: 0;
  padding: 0;             /* remove default <ul> indentation */
}
```

`list-style: none` removes the bullets. `display: flex` makes the items sit side by side. `gap: 1.5em` adds breathing room. The `margin` and `padding` resets remove the browser's default `<ul>` spacing.

## Step 4: Style the links

```css
.nav__link {
  color: var(--clr-accent);
  text-decoration: none;        /* remove the default underline */
  font-weight: var(--fw-bold);
  font-size: 1rem;
  text-transform: uppercase;    /* HOME, MY SERVICES, etc. */
  letter-spacing: 1px;
  transition: color 200ms ease-in-out;
}
```

`text-decoration: none` removes the default underline. `text-transform: uppercase` displays the text in caps (your HTML stays in normal case). `letter-spacing: 1px` adds a touch of space between letters — gives the navbar that polished feel.

The `transition` line is the magic that makes hover effects animate instead of snap. Read it as: "Any time the `color` property changes, take 200 milliseconds to ease in and out."

## Step 5: Hover and focus effects

Add interactivity with **pseudo-classes** — selectors that target an element in a particular state:

```css
.nav__link:hover,
.nav__link:focus {
  color: var(--clr-light);   /* lighten on hover */
}
```

- `:hover` — when the user's pointer is over the link
- `:focus` — when the link is focused via keyboard (Tab) or activated by mouse

Always target **both** `:hover` and `:focus`. Users who navigate with the keyboard (everyone, occasionally, but especially people using assistive tech) need to see the same state.

Thanks to the `transition` we set on `.nav__link`, the color change animates smoothly.

## Why z-index matters here

When you make the navbar sticky, the rest of the page scrolls under it. Without `z-index`, the navbar might get *covered* by elements with their own positioning. `z-index: 100` sets the navbar's stacking order well above any normal content, so it always appears on top.

(z-index only works on positioned elements — `relative`, `absolute`, `fixed`, `sticky`. Static elements ignore z-index.)

## Knowledge check

1. Which Flexbox combination puts the logo on the left and links on the right of the header?
   - [ ] display: flex; justify-content: center;
   - [x] display: flex; justify-content: space-between; align-items: center;
   - [ ] display: block; float: right;
   - [ ] display: grid; grid-template-columns: 1fr 1fr;
   > space-between distributes the remaining space between flex items. align-items: center vertically centers them.

2. What does `position: sticky; top: 0;` on the header do?
   - [ ] Pins the header to the top permanently
   - [x] The header scrolls normally with the page until it reaches `top: 0`, then it pins
   - [ ] Pins the header to the bottom
   - [ ] Removes the header from the layout
   > sticky is hybrid — the element scrolls normally until it would scroll past `top: 0`, then it sticks. Great for navbars.

3. Why does the navbar need `z-index: 100`?
   - [ ] It sets the font weight
   - [x] It controls stacking order — keeps the sticky navbar ABOVE the page content scrolling under it
   - [ ] It adds 100px of padding
   - [ ] It speeds up rendering
   > z-index is the stacking order on the z-axis. A high z-index keeps the navbar on top of other content as the page scrolls underneath.

4. Why apply `margin: 0` to the `<h1>` inside `.logo`?
   - [ ] Headings always need margin: 0
   - [x] Browsers add default vertical margin to <h1> — without resetting, the navbar grows unexpectedly tall
   - [ ] It centers the text
   - [ ] It removes the underline
   > <h1> has a default top + bottom margin of about 0.67em. Inside a navbar, that puffs the header out. Reset to 0.

5. To remove the bullet points from a `<ul>` and lay the items horizontally, you need…
   - [ ] Just `list-style: none`
   - [ ] Just `display: flex` on the <ul>
   - [x] Both `list-style: none` AND `display: flex` on the <ul>, plus margin/padding reset
   - [ ] You can't make a <ul> horizontal
   > list-style: none removes the bullets; display: flex stacks the <li>s horizontally. The default <ul> margin + padding-left also need resetting to align cleanly.

6. Why style BOTH `:hover` AND `:focus` instead of just `:hover`?
   - [ ] :focus is for old browsers
   - [x] :hover only fires on mouse hover; :focus fires when users tab to the element with the keyboard. Both matter for accessibility.
   - [ ] They're aliases
   - [ ] :focus is decorative
   > Keyboard users (and assistive tech) navigate with Tab, which triggers :focus, not :hover. Always pair them so keyboard users see the same affordance.

7. What does `transition: color 200ms ease-in-out` do?
   - [ ] Makes the page load 200ms faster
   - [x] When the `color` property changes (e.g., on hover), animates the change over 200ms with an ease-in-out curve
   - [ ] Sets the color to ease-in-out
   - [ ] Removes the transition
   > transition animates property changes. Without it, hover effects snap instantly. 200ms ease-in-out gives a polished feel.

8. `text-transform: uppercase` does what?
   - [ ] Converts your HTML text to ALL CAPS
   - [x] Visually displays the text in uppercase (the underlying HTML/text stays normal case)
   - [ ] Increases the font size by 200%
   - [ ] Removes lowercase characters
   > It is purely visual — the HTML still says "Home" but the page displays "HOME". Screen readers, search engines, and your source still see "Home."

9. `text-decoration: none` on a link…
   - [ ] Hides the link
   - [x] Removes the default underline browsers add to <a>
   - [ ] Removes color
   - [ ] Disables the link
   > Browsers underline links by default. text-decoration: none removes that underline. The link still works — it just looks different.

10. On which `position` values does `z-index` have any effect?
   - [ ] Every element
   - [x] Only on positioned elements (relative, absolute, fixed, sticky) — not on static
   - [ ] Only on absolute
   - [ ] Only on static
   > z-index requires a non-static position to work. The default `position: static` ignores z-index entirely.

