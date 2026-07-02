# Lesson 9: Portfolio — Part 1: Scaffold + General Styling

**Section:** Capstone — Personal Portfolio

Set up the HTML scaffold for your personal portfolio + the foundation of your CSS: a reset, custom properties, and responsive font sizing.

- **Difficulty:** beginner
- **Estimated time:** 60 min
- **Labs lesson id:** `web-lesson-9-portfolio-p1`

---

## The capstone: a personal portfolio

Over the next four lessons we'll build a real **personal portfolio** page using everything you've learned. By Lesson 12 you'll have a styled site you can put on the web with your name, your photo, and links to your projects.

> **Bringing CS Fundamentals to life.** If you've taken *Computer Science Fundamentals*, the next four lessons are where those four cornerstones land in actual project work: **decomposition** (we split the build into scaffold → navbar → body → footer), **pattern recognition** (CSS resets, navbar layouts, card grids you'll reuse forever), **abstraction** (custom properties + semantic markup), and **algorithmic thinking** (the ordered build sequence we follow). If you haven't taken CSF yet, you don't need it to follow along — but it makes the structure click faster.

A portfolio site has a few standard sections:

1. **NavBar** at the top — your name/logo + links to other sections of the page
2. **Intro / hero** — a big headline ("Hi, I'm ___") + a short description
3. **My Services / What I do** — three or four cards describing what you offer
4. **About me** — longer bio
5. **My Work** — projects or examples (you'll add real ones over time)
6. **Footer** — contact info, social links, copyright

This lesson sets up the **HTML scaffold** for all those sections and the **CSS foundation** that everything else will build on.

## Step 1: Universal box-sizing reset

The very first CSS rule of any real project — give every element the saner sizing model from Lesson 7:

```css
*,
*::before,
*::after {
  box-sizing: border-box;
}
```

Now padding and border are included in any width you set. No surprise expanded boxes.

## Step 2: CSS Custom Properties (variables) on :root

CSS Custom Properties are **variables**. Define them once at the top of your stylesheet, use them everywhere. Change one value at `:root`, watch the whole site update.

`:root` is a pseudo-class that matches the document's root element (which is always `<html>` in HTML). Anything defined on `:root` is **global**.

Custom property names always start with two dashes:

```css
:root {
  /* Fonts */
  --ff-primary: 'Lora', serif;
  --ff-secondary: 'Roboto Slab', serif;
  --fw-reg: 400;
  --fw-bold: 700;

  /* Colors */
  --clr-light: #fff;
  --clr-dark: #303030;
  --clr-accent: #ffe000;   /* HGP Electric Yellow */

  /* Font sizes */
  --fs-h1: 3rem;
  --fs-h2: 2.25rem;
  --fs-h3: 1.25rem;
  --fs-body: 1rem;

  /* Box shadow (used on images) */
  --bs: 0.25em 0.25em 0.75em rgba(0, 0, 0, .25),
        0.125em 0.125em 0.25em rgba(0, 0, 0, .15);
}
```

To **use** a custom property anywhere in your CSS, wrap its name in `var()`:

```css
h1 {
  font-family: var(--ff-secondary);
  font-size: var(--fs-h1);
  color: var(--clr-accent);
}
```

Now if you ever want to recolor the whole site, just change `--clr-accent` at `:root` — every `var(--clr-accent)` updates automatically.

## Step 3: Responsive font sizing with a media query

On a phone you want smaller headings than on a desktop. The cleanest way: redefine the font-size variables inside a **media query** that triggers above a certain screen width.

```css
@media (min-width: 800px) {
  :root {
    --fs-h1: 4.5rem;
    --fs-h2: 3.75rem;
    --fs-h3: 1.5rem;
    --fs-body: 1.125rem;
  }
}
```

Read it as: "If the viewport is at least 800px wide, use these bigger sizes." Below 800px, the smaller default sizes apply. Every `h1` etc. that uses `var(--fs-h1)` automatically resizes — no element-specific media queries needed.

## Step 4: Smooth scrolling

When a user clicks an anchor link like `<a href="#about">`, the browser jumps instantly to that section by default. One CSS line gives you smooth scroll instead:

```css
html {
  scroll-behavior: smooth;
}
```

Tiny detail, big polish.

## The HTML scaffold

Here's the structure you'll style across the next four lessons:

```html
<header>
  <div class="logo">
    <h1>YourName</h1>
  </div>
  <nav class="nav">
    <ul class="nav__list">
      <li class="nav__item"><a href="#home" class="nav__link">Home</a></li>
      <li class="nav__item"><a href="#services" class="nav__link">My Services</a></li>
      <li class="nav__item"><a href="#about" class="nav__link">About me</a></li>
      <li class="nav__item"><a href="#work" class="nav__link">My Work</a></li>
    </ul>
  </nav>
</header>

<section class="intro" id="home">
  <h1 class="section__title section__title--intro">
    Hi, I am <strong>Your Name</strong>
  </h1>
  <p class="section__subtitle section__subtitle--intro">web developer</p>
</section>

<section class="my-services" id="services">
  <h2 class="section__title section__title--services">What I do</h2>
  <div class="services">
    <div class="service">
      <h3>HTML</h3>
      <p>Structure for the web.</p>
    </div>
    <div class="service">
      <h3>CSS</h3>
      <p>Styling, layout, and motion.</p>
    </div>
    <div class="service">
      <h3>JavaScript</h3>
      <p>Behavior and interactivity.</p>
    </div>
  </div>
  <a href="#work" class="btn">My Work</a>
</section>

<section class="about-me" id="about">
  <h2 class="section__title section__title--about">Who I am</h2>
</section>

<footer class="footer">
  <a href="mailto:you@example.com" class="footer__link">you@example.com</a>
</footer>
```

This is what your portfolio looks like as raw, unstyled HTML. Pretty ugly! Over the next three lessons we'll style each section into something you'd actually share.

## Knowledge check

1. Why apply `box-sizing: border-box` to `*, *::before, *::after`?
   - [ ] It is required by HTML5
   - [x] It applies the sensible sizing model (declared width = rendered width) to every element on the page
   - [ ] It speeds up the page
   - [ ] It removes default browser styles
   > Universal box-sizing reset gives you predictable sizing across all elements. It is the de-facto first rule of any modern stylesheet.

2. CSS Custom Property (variable) names must start with…
   - [ ] $
   - [ ] @
   - [x] --
   - [ ] #
   > CSS custom properties always start with two dashes: --primary-color, --fs-h1, etc. Case-sensitive.

3. To USE a custom property, you wrap it in…
   - [ ] call()
   - [x] var()
   - [ ] use()
   - [ ] css()
   > var(--my-property) reads the value of a custom property. Example: color: var(--clr-accent);

4. Why define custom properties on `:root` instead of `body`?
   - [ ] It looks cooler
   - [x] :root has higher specificity than body, so properties cascade everywhere correctly
   - [ ] body cannot have custom properties
   - [ ] They are equivalent — pick either
   > :root matches the <html> element and has slightly higher specificity than body. The common convention is to put global custom properties on :root.

5. What does `@media (min-width: 800px) { ... }` mean?
   - [ ] Apply these styles only on screens UNDER 800px
   - [x] Apply these styles only when the viewport is AT LEAST 800px wide
   - [ ] Set the viewport to 800px
   - [ ] It targets printers
   > min-width: 800px = "viewport at least 800px wide." Below that, the rules inside the @media block do not apply.

6. You redefine `--fs-h1: 4.5rem` inside a media query. What happens to all the elements using `font-size: var(--fs-h1)`?
   - [ ] They have to be updated individually
   - [x] They automatically get the new value when the media query is active
   - [ ] Only the next element to render uses the new value
   - [ ] Nothing — variables don't cascade through media queries
   > That is the power of custom properties + media queries: change the variable once, and everything using var(--fs-h1) updates automatically.

7. What does `html { scroll-behavior: smooth; }` do?
   - [ ] Makes the cursor smooth
   - [x] When the user clicks an anchor link, the page smoothly scrolls to the target instead of jumping
   - [ ] Disables scrolling
   - [ ] Speeds up page loading
   > scroll-behavior: smooth makes anchor-link navigation animate instead of instantly jumping. Small touch, big polish.

8. In our portfolio scaffold, why use IDs like `id="home"` and `id="services"` on the sections?
   - [ ] IDs are required for sections
   - [x] So the navbar's anchor links (href="#home", etc.) can jump to them
   - [ ] For SEO only
   - [ ] They control the section's color
   > Anchor links like href="#services" jump to the element with id="services". The IDs make the navbar functional.

9. What unit is `rem` (used in `--fs-h1: 3rem`)?
   - [ ] Pixels
   - [ ] Em — relative to the parent's font size
   - [x] Rem — relative to the ROOT element's font size (usually 16px)
   - [ ] Random
   > rem = "root em" = relative to the root font size. 1rem is usually 16px. Using rem keeps your sizing scalable + accessible.

10. The body rule includes `color: var(--clr-dark);`. If you later change `--clr-dark` from `#303030` to `#222222` on `:root`, the body text color…
   - [ ] Stays the same — you would also need to update the body rule
   - [x] Updates automatically to #222222
   - [ ] Becomes invisible
   - [ ] Throws a CSS error
   > That is the value of custom properties — change once at the source, everything that uses var() picks up the new value instantly.

