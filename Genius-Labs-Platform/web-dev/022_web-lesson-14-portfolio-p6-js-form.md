# Lesson 14: Portfolio — Part 6: Contact Form Validation (Capstone)

**Section:** Capstone — Personal Portfolio

Final capstone lesson. Add a contact form to the portfolio and validate it with JavaScript — required fields, valid email, inline errors, and a "thanks" message on submit.

- **Difficulty:** beginner
- **Estimated time:** 70 min
- **Labs lesson id:** `web-lesson-14-portfolio-p6-js-form`

---

## The last piece

Your portfolio has structure (HTML), style (CSS), and now interactivity (JS smooth scroll + mobile nav). The very last piece — and the one most "real" portfolios get wrong — is a working **contact form**.

In this capstone lesson you'll:

1. Add a contact form to the portfolio
2. Validate the input with JavaScript (required fields, valid email)
3. Show inline error messages right next to the broken field
4. On a successful submit, replace the form with a "Thanks — I'll be in touch" message

We're stopping short of actually *sending* the message, because that requires a backend (which is its own course). Everything up to and including the submit handler is real production code you could ship today.

## The HTML

```html
<form class="contact-form" novalidate>
  <label>
    Name
    <input type="text" name="name" required>
  </label>
  <p class="error" data-error-for="name"></p>

  <label>
    Email
    <input type="email" name="email" required>
  </label>
  <p class="error" data-error-for="email"></p>

  <label>
    Message
    <textarea name="message" rows="4" required></textarea>
  </label>
  <p class="error" data-error-for="message"></p>

  <button type="submit" class="btn">Send</button>
</form>
```

Two things worth pointing out:

- **`novalidate`** on the form — tells the browser to skip its built-in validation. We want our JavaScript to handle it so we can style the errors ourselves.
- **`data-error-for="name"`** — a custom data attribute that pairs each error `<p>` with the input it belongs to. JavaScript will set the error text into the matching paragraph.

## The JavaScript

```javascript
const form = document.querySelector('.contact-form');

form.addEventListener('submit', (event) => {
  event.preventDefault();

  // Read values
  const name = form.elements.name.value.trim();
  const email = form.elements.email.value.trim();
  const message = form.elements.message.value.trim();

  // Validate
  const errors = {};
  if (!name) errors.name = 'Please enter your name.';
  if (!email) {
    errors.email = 'Please enter your email.';
  } else if (!isValidEmail(email)) {
    errors.email = 'That doesn\'t look like a valid email.';
  }
  if (!message) errors.message = 'Please add a short message.';

  // Show errors next to each field
  showErrors(errors);

  // If no errors, "send" and swap in a thank-you
  if (Object.keys(errors).length === 0) {
    form.innerHTML = '<p class="thanks">Thanks — I\'ll be in touch.</p>';
  }
});

function isValidEmail(value) {
  // Pragmatic regex — "something@something.something"
  return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value);
}

function showErrors(errors) {
  document.querySelectorAll('.error').forEach((el) => {
    const field = el.dataset.errorFor;
    el.textContent = errors[field] || '';
  });
}
```

### Walking through it

**`event.preventDefault()`** — stops the form's default submit (which would reload the page). We're handling everything ourselves.

**`form.elements.name.value`** — every form has an `elements` collection keyed by the `name` attribute. `form.elements.name` is the input named "name"; `.value` is what the user typed.

**`.trim()`** — strips leading/trailing whitespace. Otherwise " " counts as a valid name.

**Building an errors object** — collect every problem before showing any. That way you don't make the user fix errors one at a time.

**`isValidEmail`** — a pragmatic regex. The "correct" email regex is hundreds of characters long; `something@something.something` catches 99% of typos.

**`showErrors`** — walks every error paragraph and either sets the message or clears it. Clearing is important — when a user fixes one error and resubmits, the old error message should disappear.

**`form.innerHTML = ...`** — on success, we replace the entire form with a thank-you. Quick and effective for a portfolio.

## The matching CSS (tiny)

```css
.contact-form { display: grid; gap: 0.75em; max-width: 32em; margin: 0 auto; }
.contact-form label { display: grid; gap: 0.25em; font-weight: bold; }
.contact-form input, .contact-form textarea {
  padding: 0.5em; font: inherit; border: 1px solid #999; border-radius: 4px;
}
.error { color: #c0392b; min-height: 1em; margin: 0; font-size: 0.9rem; }
.thanks { text-align: center; padding: 2em; font-size: 1.25rem; color: var(--clr-accent); }
```

That's the whole feature. About 35 lines of JavaScript and 8 lines of CSS gives you a real, polished contact form.

## What this exercise teaches

- **Form events** — `submit` on the form (not `click` on the button) is the right event. It fires whether the user clicks the button OR hits Enter inside an input.
- **Reading input values** — `form.elements.<name>.value` is the cleanest pattern. Avoid `getElementById` for every field.
- **Validation before submission** — collect all errors first, show them all at once.
- **Regex for email** — pragmatic over perfect.
- **`dataset`** — `element.dataset.errorFor` reads the `data-error-for` attribute. The browser auto-converts `data-error-for` → `errorFor` (camelCase).
- **Replacing UI on success** — `element.innerHTML = '...'` is a quick way to swap content. (For more complex apps you'd use a framework like React; for a portfolio, innerHTML is fine.)

## You did it 🎉

Lessons 1-14 — twelve lessons of HTML + CSS, eight of JavaScript, six of building a portfolio. The portfolio you finished here is something you can deploy today (push to GitHub Pages, Netlify, Vercel — free in 5 minutes) and link to from a résumé.

Web Development unlocked. Next steps when you're ready: Git/GitHub, deploying, and a JavaScript framework (React or Svelte). The Genius Labs JavaScript track has you covered for the framework side.

## Knowledge check

1. Which event should we listen for to validate a form before it submits?
   - [ ] click on the submit button
   - [x] submit on the <form> element — it fires for both button-click AND Enter-in-an-input
   - [ ] change on each input
   - [ ] load on the window
   > Listening for `submit` on the form catches every way a user can submit (button click, Enter key). Click on the button alone misses the Enter case.

2. Why does the `<form>` have the `novalidate` attribute?
   - [ ] It disables JavaScript
   - [x] It tells the browser to skip its built-in validation so our JavaScript can handle errors and style them ourselves
   - [ ] It makes the form invisible
   - [ ] It is required for forms with three or more inputs
   > `novalidate` turns off the browser-default bubbles so our JS handler runs and we can render errors with our own styling.

3. What does `form.elements.email.value` give you?
   - [ ] The form element itself
   - [x] The string the user typed into the input named "email"
   - [ ] The email of the form owner
   - [ ] undefined
   > Every form has an `elements` collection keyed by the `name` attribute. `.value` is the current text in that input.

4. Why call `.trim()` on the input values?
   - [ ] It is required by the regex engine
   - [x] It strips leading and trailing whitespace, so " " alone does not count as a valid name
   - [ ] It encodes the string for URL safety
   - [ ] It converts to lowercase
   > Without trim, a single space passes the truthiness check. Trim catches "user typed only spaces" as empty.

5. What does `element.dataset.errorFor` read?
   - [ ] The element's text content
   - [x] The value of the `data-error-for` attribute (camelCased automatically)
   - [ ] The element's style
   - [ ] A list of all data attributes
   > The `dataset` property exposes every `data-*` attribute. The browser converts `data-error-for` → `errorFor`.

6. Why collect all errors into an `errors` object before displaying them?
   - [ ] Object literal syntax is faster than if-statements
   - [x] So we can show every problem at once instead of forcing the user to fix one error at a time
   - [ ] It is required for `preventDefault` to work
   - [ ] It saves memory
   > Batching errors lets the user see and fix everything in one pass. Showing errors one at a time is a frustrating UX.

7. The regex `/^[^\s@]+@[^\s@]+\.[^\s@]+$/` checks for…
   - [ ] Any non-empty string
   - [x] Roughly "something@something.something" — pragmatic email validation that catches typos without being 100% RFC-correct
   - [ ] A valid URL
   - [ ] A phone number
   > It requires at least one non-whitespace/non-@ character, then `@`, then more characters, then `.`, then more characters. Catches obvious typos like missing `@`.

8. On a clean submit, why use `form.innerHTML = "<p class=\"thanks\">...</p>"` instead of just `alert("Thanks")`?
   - [ ] alert is deprecated
   - [x] Replacing the form with an in-page thank-you keeps the user inside your portfolio (no popup interrupting the experience) and signals the form was processed
   - [ ] innerHTML is required after preventDefault
   - [ ] alert blocks JavaScript permanently
   > Inline confirmation is the modern UX pattern — popups feel old and break the page flow. Replacing the form makes the success state obvious.

9. In the loop that displays errors, why set `el.textContent = errors[field] || ""` instead of just `el.textContent = errors[field]`?
   - [ ] They behave the same
   - [x] When there is no error for that field, `errors[field]` is undefined; the `|| ""` clears any stale error message from a previous submission
   - [ ] It is required for performance
   - [ ] || "" prevents XSS
   > Setting textContent to undefined would write the literal string "undefined". The `|| ""` ensures stale errors get cleared when the field is now valid.

10. This lesson stops short of actually SENDING the contact message. Why?
   - [ ] JavaScript cannot send messages
   - [x] Sending requires a backend (server endpoint or a service like Formspree) — that's a separate layer beyond this curriculum's scope
   - [ ] It would cost too much
   - [ ] Email is deprecated
   > Frontend validation is solved here. Actually transmitting the message requires a backend endpoint, which is the next layer to learn (Node + Express, or a service like Formspree / Netlify Forms).

