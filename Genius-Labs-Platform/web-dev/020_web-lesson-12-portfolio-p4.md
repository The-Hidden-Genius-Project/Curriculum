# Lesson 12: Portfolio — Part 4: Services, Buttons & Footer (Capstone)

**Section:** Capstone — Personal Portfolio

Capstone — lay out a "What I Do" services grid with Flexbox, style a polished button with hover + transition, and finish with a styled footer.

- **Difficulty:** beginner
- **Estimated time:** 70 min
- **Labs lesson id:** `web-lesson-12-portfolio-p4`

---

## The capstone

Last lesson. We're bringing the portfolio home with three pieces that practice everything from the last 11 lessons:

1. A **three-card services grid** using Flexbox.
2. A **call-to-action button** with hover + transition + transform — the "polish" stack.
3. A **styled footer** with contact info.

By the end of this lesson, your portfolio is something you'd actually share.

## The Services grid with Flexbox

The HTML from Lesson 9:

```html
<section class="my-services" id="services">
  <h2 class="section__title section__title--services">What I do</h2>
  <div class="services">
    <div class="service"><h3>HTML</h3><p>...</p></div>
    <div class="service"><h3>CSS</h3><p>...</p></div>
    <div class="service"><h3>JavaScript</h3><p>...</p></div>
  </div>
  <a href="#work" class="btn">My Work</a>
</section>
```

The CSS:

```css
.my-services {
  background: var(--clr-dark);
  color: var(--clr-light);
  text-align: center;
}

.section__title--services {
  color: var(--clr-accent);
  position: relative;
}

/* A short Electric Yellow line under the heading */
.section__title--services::after {
  content: '';
  display: block;
  width: 2em;
  height: 1px;
  margin: 0.5em auto 1em;
  background: var(--clr-accent);
  opacity: 0.25;
}

.services {
  display: flex;
  gap: 2em;
  max-width: 1000px;
  margin: 0 auto;
}

.service {
  flex: 1;
  padding: 1em;
}
```

What's new:

### `::after` pseudo-element

The `::after` pseudo-element lets you insert a small decorative element directly via CSS — no extra HTML needed. `content: ''` is required (even if empty). Here we use it to draw a thin line under the heading.

### `flex: 1` on the service cards

`flex: 1` tells each card "grow to take an equal share of the remaining space." Three cards → three equal columns.

### Stacking on mobile

On a phone, side-by-side cards get cramped. Add a media query so they stack vertically below a certain width:

```css
@media (max-width: 800px) {
  .services {
    flex-direction: column;
  }
}
```

`max-width: 800px` reads as: "if the viewport is at most 800px wide." Switch direction to column and the cards stack.

## The polished button

Buttons are where designers really show their craft. The recipe:

```css
.btn {
  display: inline-block;
  padding: 0.5em 2.5em;
  background: var(--clr-accent);
  color: var(--clr-dark);
  text-decoration: none;
  cursor: pointer;
  font-size: 0.8rem;
  font-weight: var(--fw-bold);
  text-transform: uppercase;
  letter-spacing: 2px;
  border-radius: 4px;
  transition: transform 200ms ease-in-out;
}

.btn:hover {
  transform: scale(1.1);
}
```

Stepping through it:

- **`display: inline-block`** — the `<a>` is inline by default, which means `padding`, `width`, `margin-top/bottom` are ignored. Switch to inline-block to get the full box model back.
- **`cursor: pointer`** — makes the mouse pointer become a hand on hover. Default for `<button>`, but `<a>` styled as a button needs it.
- **`text-transform: uppercase`** + **`letter-spacing: 2px`** — the polished "all caps with breathing room" look.
- **`border-radius: 4px`** — slightly rounded corners.
- **`transition: transform 200ms ease-in-out`** — when the `transform` property changes, animate it over 200ms.
- **`.btn:hover { transform: scale(1.1); }`** — on hover, scale the button up 10%. With the transition above, the scaling animates smoothly.

`transform` is one of the most fun CSS properties. It can rotate, scale, translate (move), or skew elements without affecting other elements' layout. The browser is fast at animating transforms — way faster than animating `width` or `top`.

## The footer

```css
.footer {
  background: #111;
  color: var(--clr-accent);
  text-align: center;
  padding: 2.5em 0;
  font-size: var(--fs-h3);
}

.footer a {
  color: inherit;       /* inherit the footer's --clr-accent */
  text-decoration: none;
  font-weight: var(--fw-bold);
}

.footer__link:hover {
  text-decoration: underline;
}
```

`color: inherit` is a useful trick — it tells the link to use whatever color its parent has, instead of the default link blue. Saves you from re-specifying the same color in two places.

## You did it

If you've made it through Lessons 1-12 you now know:

- **HTML** — structure, content elements, links + images + media, tables, forms
- **CSS basics** — selectors, properties, colors, typography
- **CSS layout** — box model, display, position, Flexbox, media queries
- **CSS polish** — custom properties, pseudo-elements (`::after`), pseudo-classes (`:hover`, `:focus`), transitions, transforms

That's a real foundation. The next things to learn — once you're comfortable here — are **CSS Grid** (for 2-D layouts more complex than flex can handle), **JavaScript** (interactivity), and **Git/GitHub** (so you can deploy this portfolio for real). The Genius Labs JavaScript and Python tracks pick up where this ends.

Welcome to web development. Now go build something.

## Knowledge check

1. In `.services { display: flex; }`, what does setting `flex: 1` on each `.service` do?
   - [ ] Makes each card 1 pixel wide
   - [x] Each card grows to take an equal share of the remaining space
   - [ ] Disables Flexbox on the card
   - [ ] Sets the card to position: fixed
   > flex: 1 = "grow to fill remaining space, sharing equally with siblings." Three siblings with flex: 1 each = three equal columns.

2. For stacking the cards vertically on phones, the media query should use…
   - [ ] @media (min-width: 800px)
   - [x] @media (max-width: 800px)
   - [ ] @media (orientation: portrait)
   - [ ] @media (mobile)
   > max-width: 800px = "if viewport is AT MOST 800px wide." That triggers on phones; flip flex-direction to column there.

3. Why does an `<a>` styled as a button need `display: inline-block`?
   - [ ] It's required to use class names
   - [x] <a> is inline by default — width, margin-top/bottom, and most padding are ignored. inline-block restores the full box model.
   - [ ] It hides the link
   - [ ] Cosmetic only
   > Inline elements have a limited box model. inline-block lets you set width/height and apply padding in all directions while keeping the inline-flow behavior.

4. What does `cursor: pointer` do?
   - [ ] Makes the cursor invisible
   - [x] Changes the mouse pointer to the "hand" pointer on hover, signaling the element is clickable
   - [ ] Adds an arrow to the page
   - [ ] Sets the cursor to a custom image
   > cursor: pointer changes the cursor to the hand icon. <button> has this by default; <a> styled as a button needs you to add it manually.

5. `letter-spacing: 2px` does what?
   - [ ] Spaces words 2px apart
   - [x] Adds 2px of space between each letter, giving text a more spread-out look
   - [ ] Sets the font size to 2px
   - [ ] Removes spaces
   > letter-spacing adds horizontal space between individual letters. A common polish touch on UPPERCASE TITLES and buttons.

6. What does `transform: scale(1.1)` do?
   - [ ] Sets width to 110%
   - [x] Visually scales the element to 110% of its size (without affecting the layout of other elements)
   - [ ] Sets margin to 1.1em
   - [ ] Sets opacity to 1.1
   > transform: scale() resizes visually without affecting layout. Other elements don't shift to make room — the scaled element grows in place.

7. Why use `transition: transform 200ms ease-in-out` together with `.btn:hover { transform: scale(1.1) }`?
   - [ ] transition is required for transform
   - [x] Without transition, the scale change snaps instantly; with transition, it animates smoothly over 200ms
   - [ ] transition adds 200ms of delay before the page loads
   - [ ] They're unrelated
   > transition is what makes hover effects animate. Without it, the button snap-jumps to scale 1.1. With it, the change tweens smoothly.

8. `::after` is a…
   - [ ] Pseudo-class (matches an element state)
   - [x] Pseudo-element (inserts a virtual extra element you can style)
   - [ ] Combinator
   - [ ] Comment
   > ::after (and ::before) are pseudo-elements — they inject a virtual element into the DOM that you can style. content: '' is required (even if empty).

9. What does `color: inherit` on `.footer a` do?
   - [ ] Inherits color from the page <html> element
   - [x] Tells the link to use whatever color its parent (.footer) has, instead of the browser default blue
   - [ ] Removes the color
   - [ ] Sets color to black
   > inherit takes the value from the parent. Useful for links inside a colored container — you don't want them to revert to default blue.

10. Why is `transform` a great choice for hover animations (vs animating `width` or `top`)?
   - [ ] transform is the only animatable property
   - [x] transform animations are GPU-accelerated and don't trigger layout — they're much smoother and cheaper than animating dimensions or position
   - [ ] transform is required for accessibility
   - [ ] transform works only on buttons
   > transform changes are composited on the GPU and don't trigger layout recalculation, so they animate at 60fps. Animating width/top forces the browser to re-layout the page, which is slower and choppier.

