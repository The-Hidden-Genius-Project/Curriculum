# Lesson 13: Portfolio — Part 5: Interactive NavBar (JavaScript)

**Section:** Capstone — Personal Portfolio

Wire JavaScript into the portfolio nav: smooth scroll on link clicks + a mobile hamburger toggle that opens and closes the menu.

- **Difficulty:** beginner
- **Estimated time:** 55 min
- **Labs lesson id:** `web-lesson-13-portfolio-p5-js-nav`

---

## Bringing the portfolio to life

Your portfolio currently looks great but it's *static* — the nav links jump abruptly between sections, and on mobile the hamburger button does nothing. This lesson adds the two JavaScript behaviours every portfolio needs.

You'll write two small scripts:

1. **Smooth scroll** — when a learner clicks "Services" in the nav, the page glides down to the Services section instead of snapping.
2. **Mobile nav toggle** — on small screens, the hamburger icon opens and closes the nav menu.

Both use the same three building blocks from the JavaScript section: selecting DOM elements, listening for events, and changing element classes.

## 1. Smooth scroll on nav-link clicks

The HTML you already have looks something like:

```html
<nav>
  <ul class="nav__list">
    <li><a class="nav__link" href="#services">Services</a></li>
    <li><a class="nav__link" href="#about">About</a></li>
    <li><a class="nav__link" href="#work">Work</a></li>
  </ul>
</nav>

<section id="services">...</section>
<section id="about">...</section>
<section id="work">...</section>
```

By default `href="#services"` jumps instantly to the section. To make the page scroll smoothly, we hijack the click:

```javascript
const navLinks = document.querySelectorAll('.nav__link');

navLinks.forEach((link) => {
  link.addEventListener('click', (event) => {
    event.preventDefault();
    const targetId = link.getAttribute('href');
    const target = document.querySelector(targetId);
    target.scrollIntoView({ behavior: 'smooth' });
  });
});
```

Walking through it:

- **`document.querySelectorAll('.nav__link')`** — grabs every link in the nav as a NodeList (similar to an array).
- **`forEach`** — runs our handler once per link.
- **`event.preventDefault()`** — stops the browser's default "snap to anchor" behavior. Without this, the smooth scroll fights with the jump.
- **`link.getAttribute('href')`** — reads the link's destination (e.g. `"#services"`).
- **`document.querySelector(targetId)`** — finds the matching section element.
- **`target.scrollIntoView({ behavior: 'smooth' })`** — the modern way to animate scrolling to an element. Pure browser API — no library needed.

> CSS-only alternative: `html { scroll-behavior: smooth; }`. That works for in-page anchor links and is one line of CSS. The JavaScript version is here because you need it for things CSS can't do — like closing the mobile nav after the link is clicked.

## 2. Mobile nav toggle (hamburger)

For the hamburger button, the pattern is:

- A button (the hamburger) lives in the nav.
- Tapping it toggles a class on the nav (`nav-open`).
- CSS handles the visual — when `.nav-open` is set, the menu slides in.

HTML:

```html
<button class="nav-toggle" aria-label="toggle navigation">
  <span class="hamburger"></span>
</button>
```

CSS (already in place from Lesson 10):

```css
.nav { transform: translateX(100%); transition: transform 250ms ease-in-out; }
.nav-open .nav { transform: translateX(0); }
.nav-open .hamburger { transform: rotate(0.625turn); }
```

JavaScript:

```javascript
const navToggle = document.querySelector('.nav-toggle');

navToggle.addEventListener('click', () => {
  document.body.classList.toggle('nav-open');
});
```

That's it. `classList.toggle('nav-open')` adds the class if it's missing and removes it if it's there — one method, both states.

## 3. Close the menu when a link is tapped

If a learner taps a link inside the mobile menu, the menu should close before the smooth-scroll starts. We can do that in the same handler we already wrote:

```javascript
navLinks.forEach((link) => {
  link.addEventListener('click', (event) => {
    event.preventDefault();
    const targetId = link.getAttribute('href');
    const target = document.querySelector(targetId);
    target.scrollIntoView({ behavior: 'smooth' });
    document.body.classList.remove('nav-open');  // <-- new line
  });
});
```

Now the menu closes, then the page scrolls. Small detail, big polish.

## Defensive coding: where to put the script

Put your `<script>` tag right before the closing `</body>` tag (or use `<script defer>` in the `<head>`). If the script runs before the DOM is parsed, `querySelector` returns `null` and you get a runtime error like *"Cannot read properties of null"*.

```html
<body>
  ...
  <script src="js/main.js"></script>
</body>
```

## What you'll build

By the end of this lesson your portfolio nav:

- Scrolls smoothly between sections when nav links are clicked
- Opens and closes the mobile menu when the hamburger is tapped
- Closes the mobile menu automatically after a link is selected

All in roughly 15 lines of JavaScript.

## Knowledge check

1. What does `event.preventDefault()` do inside a nav-link click handler?
   - [ ] Removes the link from the page
   - [x] Stops the browser's default behavior (the instant jump to the anchor) so our smooth scroll can take over
   - [ ] Prevents the event from firing
   - [ ] Refreshes the page
   > preventDefault stops the browser default. For an `<a href="#section">`, that default is to jump instantly to the section — which would race with our smooth scroll.

2. Which method scrolls the page smoothly to a target element?
   - [ ] element.scrollTo()
   - [x] element.scrollIntoView({ behavior: 'smooth' })
   - [ ] window.smoothScroll(element)
   - [ ] jQuery.scroll(element)
   > scrollIntoView is a native DOM method. Passing { behavior: "smooth" } animates the scroll. Pure browser API — no library required.

3. Why do we use `querySelectorAll(".nav__link")` and `forEach` instead of `querySelector(".nav__link")`?
   - [ ] querySelector is deprecated
   - [x] querySelector returns only the FIRST match; we need every nav link, so querySelectorAll + forEach lets us attach a listener to each one
   - [ ] forEach is faster
   - [ ] querySelectorAll is required when using preventDefault
   > querySelector returns one element. querySelectorAll returns a NodeList of all matches — perfect for "do this to every link in the nav."

4. What does `classList.toggle("nav-open")` do?
   - [ ] Always adds the class
   - [ ] Always removes the class
   - [x] Adds the class if it is missing, removes it if it is present — one method, both states
   - [ ] Renames the class
   > toggle is the on/off switch for classes. Perfect for a hamburger button where one tap should flip the state.

5. Why does adding `document.body.classList.remove("nav-open")` to the link click handler improve UX on mobile?
   - [ ] It blocks the smooth scroll
   - [x] It closes the slide-out menu before scrolling, so the user can actually see the section they jumped to
   - [ ] It prevents the menu from ever opening
   - [ ] It refreshes the page
   > On mobile the open menu covers the page. Without closing it, the user scrolls behind a curtain.

6. Where should your `<script>` tag go if you want `document.querySelector(".nav-toggle")` to find the button?
   - [ ] At the top of <head>, with no defer
   - [x] Right before the closing </body> tag, OR in <head> with the defer attribute — so the DOM is parsed before the script runs
   - [ ] Inside the button element
   - [ ] Anywhere — order does not matter
   > If the script runs before the DOM is parsed, querySelector returns null and any method call on it throws. Put scripts at the end of body, or use defer.

7. What does `link.getAttribute("href")` return for `<a class="nav__link" href="#services">`?
   - [ ] The text "Services"
   - [x] The string "#services"
   - [ ] The DOM element with id services
   - [ ] null
   > getAttribute returns the attribute value as a string. That string ("#services") is exactly what querySelector wants for an id selector.

8. How is the CSS-only `html { scroll-behavior: smooth; }` different from the JavaScript version?
   - [ ] They are identical
   - [x] CSS-only works for anchor links but cannot run additional logic (like closing the mobile menu) when the click happens
   - [ ] CSS-only is slower
   - [ ] CSS-only only works in Safari
   > The CSS one-liner is great for pure smooth scroll. The JS version is needed when the click should ALSO do something else — like closing the mobile nav.

