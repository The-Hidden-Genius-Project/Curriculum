# Lesson 5: Forms & User Input

**Section:** HTML

Collect input from users with <form>, the right <input> types, labels, dropdowns, and basic validation.

- **Difficulty:** beginner
- **Estimated time:** 60 min
- **Labs lesson id:** `web-lesson-5-forms`

---

## Why forms

Forms are how a user **talks back** to your site. Sign up, log in, search, send a message, apply for a CPP, give feedback — all forms.

A form is a `<form>` element wrapped around some `<input>`s (and friends) and a submit button.

```html
<form action="/signup" method="post">
  <label for="email">Email address</label>
  <input id="email" name="email" type="email" required>

  <button type="submit">Sign up</button>
</form>
```

Two key attributes on `<form>`:

- **`action`** — the URL the form data is sent to
- **`method`** — `GET` (puts data in the URL, for searches) or `POST` (puts data in the request body, for submissions). POST is the default for "writing" things; GET is for "reading."

## Input types (the big list)

`<input>` is self-closing, and its **`type`** attribute changes its entire behavior. Pick the right type — the browser gives you free keyboards on phones, validation, and accessibility for picking right.

```html
<input type="text">        <!-- single-line text -->
<input type="email">       <!-- email (validates, mobile shows @ on keyboard) -->
<input type="password">    <!-- masks the characters -->
<input type="number">      <!-- numeric (mobile shows number pad) -->
<input type="tel">         <!-- phone number (mobile number pad) -->
<input type="url">         <!-- URL (validates http://...) -->
<input type="date">        <!-- date picker -->
<input type="time">        <!-- time picker -->
<input type="color">       <!-- color picker -->
<input type="checkbox">    <!-- check on/off -->
<input type="radio">       <!-- one-of-many choice (group by name) -->
<input type="file">        <!-- file upload -->
<input type="hidden">      <!-- not visible; sends data along with form -->
<input type="range">       <!-- slider -->
<input type="submit">      <!-- submit button (or use <button>) -->
```

### Common input attributes

- **`name`** — the key the form data is sent under. Without this, the input is ignored on submit.
- **`id`** — for hooking up a `<label>` (see below).
- **`value`** — the input's current value (or default).
- **`placeholder`** — gray hint text shown when empty. **Not** a replacement for a label.
- **`required`** — browser blocks submit if empty.
- **`type`** — drives validation + keyboard.

## Labels (critical for accessibility)

Every form input needs a `<label>`. Two ways to wire it up:

```html
<!-- Approach 1: for/id (recommended — works everywhere) -->
<label for="email">Email</label>
<input id="email" name="email" type="email">

<!-- Approach 2: wrap (no for/id needed) -->
<label>
  Email
  <input name="email" type="email">
</label>
```

The `for` attribute matches the input's `id`. When you click the label, focus jumps to the input. Screen readers announce the label when the input is focused. Both are free wins.

**Placeholder text is NOT a label.** Placeholders disappear when the user starts typing — if they were the only label, the user now has no idea what field they're in. Always pair an input with a real `<label>`.

## Dropdowns: select + option

```html
<label for="city">City</label>
<select id="city" name="city">
  <option value="">— pick one —</option>
  <option value="oakland">Oakland</option>
  <option value="detroit">Detroit</option>
  <option value="la">Los Angeles</option>
</select>
```

The user sees what's between the `<option>` tags; the server receives the `value`.

## Multi-line text: textarea

```html
<label for="bio">Bio</label>
<textarea id="bio" name="bio" rows="4" cols="40"></textarea>
```

`rows` and `cols` set initial size. CSS can override it.

## Buttons

```html
<button type="submit">Send</button>      <!-- submits the form -->
<button type="reset">Clear</button>      <!-- resets all fields -->
<button type="button">Help</button>      <!-- just a button (JS hooks here) -->
```

**Always set `type`.** Without it, buttons default to `type="submit"` — and accidentally submitting the form is a classic bug.

## Basic validation (free in the browser)

These attributes make the browser block invalid submissions:

```html
<input type="email" required>            <!-- must look like an email -->
<input type="number" min="0" max="100">  <!-- 0-100 only -->
<input type="text" minlength="3" maxlength="20">
<input type="text" pattern="[A-Za-z0-9]+"> <!-- regex match -->
```

You'll layer JavaScript validation on top of this later, but the HTML defaults catch the easy cases for free.

## Knowledge check

1. What does the form's `action` attribute specify?
   - [ ] What the form looks like
   - [x] The URL the form data is sent to
   - [ ] Which input is required
   - [ ] Whether the form is shown
   > action = the destination URL for the form submission. method controls whether the data goes in the URL (GET) or the request body (POST).

2. You ask the user for their email. Which type is best?
   - [ ] type="text"
   - [x] type="email"
   - [ ] type="string"
   - [ ] type="emailaddress"
   > type="email" gives you free browser validation AND brings up the @-key keyboard on mobile devices.

3. What does <label for="email"> need to match?
   - [ ] The name of the input
   - [x] The id of the input
   - [ ] The type of the input
   - [ ] The placeholder of the input
   > <label for="X"> matches the input with id="X". This makes clicking the label focus the input AND lets screen readers announce the label when the input is focused.

4. Why is placeholder text NOT a substitute for a label?
   - [ ] Placeholders show in the wrong color
   - [x] Placeholders disappear when the user starts typing — they no longer know what field they're in
   - [ ] Placeholders cost more to render
   - [ ] It is — placeholders ARE labels
   > Placeholders vanish on input. If they were your only label, the user is left without context. Always use a real <label>; placeholders are bonus hints.

5. Inputs without a `name` attribute are…
   - [ ] Submitted with their id as the key
   - [ ] Submitted with type as the key
   - [x] Not submitted at all — the browser ignores them
   - [ ] Submitted but with a random key
   > No name = not submitted. This is a classic "why isn't my form working" bug. Always add a name to inputs whose values you want.

6. You want a group of choices where the user can pick exactly one. Use…
   - [ ] Checkboxes
   - [x] Radio buttons (sharing the same name)
   - [ ] Multiple submit buttons
   - [ ] A textarea
   > Radio buttons with the same `name` attribute become a mutually-exclusive group — picking one deselects the others.

7. Why should you always set `type` on a <button> inside a <form>?
   - [ ] For accessibility only
   - [x] Buttons inside a form default to type="submit" — without an explicit type, your "Cancel" button might accidentally submit the form
   - [ ] It changes the button color
   - [ ] You don't need to set type
   > Default <button> type is "submit". If you have a helper button (e.g., a "Show password" toggle) without type="button", clicking it submits the form. Always set the type.

8. What does `required` do on an input?
   - [ ] Makes the input visible
   - [x] Makes the browser refuse to submit the form if the field is empty
   - [ ] Locks the field as read-only
   - [ ] Adds an asterisk next to the label
   > required blocks form submission until the field has a value. The browser shows a validation message.

9. For a multi-line text input (e.g., a bio or message), use…
   - [ ] <input type="text" big="yes">
   - [x] <textarea>
   - [ ] <input type="textarea">
   - [ ] <text>
   > <textarea> is the dedicated multi-line input element. <input> is always single-line.

10. In a <select>, what does the `value` attribute on each <option> control?
   - [ ] What the user sees in the dropdown
   - [x] What gets sent to the server when that option is picked
   - [ ] The width of the option
   - [ ] The color of the option text
   > The text between <option>...</option> is what the user sees. The value attribute is what the server actually receives in the form submission.

