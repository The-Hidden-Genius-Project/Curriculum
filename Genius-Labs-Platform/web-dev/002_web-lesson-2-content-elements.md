# Lesson 2: Content Elements

**Section:** HTML

Use headings, paragraphs, lists, and text emphasis to give your page a clear hierarchy.

- **Difficulty:** beginner
- **Estimated time:** 60 min
- **Labs lesson id:** `web-lesson-2-content-elements`

---

## Why content elements matter

When someone lands on your page, their eye scans for *hierarchy* — what's the most important thing? What's a sub-point? What's a list of things vs. a flowing paragraph?

You give the page that hierarchy by picking the right element for each piece of content. Using a heading where you mean a heading (instead of just big text) is also what makes your page **accessible** to screen readers and **findable** by search engines.

## Headings

HTML has six heading levels, `<h1>` through `<h6>`.

```html
<h1>Main page title</h1>
<h2>Section heading</h2>
<h3>Subsection</h3>
<h4>Smaller subsection</h4>
```

**Rules of thumb:**
- Use exactly **one** `<h1>` per page — the page's title.
- Don't skip levels. Going from `<h1>` to `<h3>` confuses screen readers.
- Pick heading levels for **meaning**, not for **size**. (Size is a CSS job.)

## Paragraphs

`<p>` wraps a paragraph of text. The browser adds spacing above and below automatically.

```html
<p>HTML gives your page structure. CSS makes it look good.</p>
<p>JavaScript makes it interactive.</p>
```

## Emphasis: strong + em

When you want a word or phrase to stand out, use **`<strong>`** (high importance) or **`<em>`** (emphasis / stress).

```html
<p>The deadline is <strong>Friday at 5pm</strong>.</p>
<p>I <em>strongly</em> recommend reviewing the code first.</p>
```

Screen readers actually change their voice for `<strong>` and `<em>` — so they're not just visual. Use `<b>` and `<i>` only when you want bold/italic *appearance* with no extra meaning.

## Lists

Three kinds:

**Unordered list** — bullets. Order doesn't matter.

```html
<ul>
  <li>JavaScript</li>
  <li>Python</li>
  <li>HTML</li>
</ul>
```

**Ordered list** — numbered. Order matters (steps, rankings).

```html
<ol>
  <li>Open your editor</li>
  <li>Create a file</li>
  <li>Write your code</li>
</ol>
```

**Description list** — for terms + definitions.

```html
<dl>
  <dt>HTML</dt>
  <dd>HyperText Markup Language — the structure of the page.</dd>
  <dt>CSS</dt>
  <dd>Cascading Style Sheets — how the page looks.</dd>
</dl>
```

## HTML Attributes

Most elements accept **attributes** — extra info you put inside the opening tag, in the form `name="value"`:

```html
<p id="intro" class="lead">Welcome!</p>
```

Two flavors:

- **Global attributes** can go on any element. Common ones: `id`, `class`, `title`, `style`, `lang`.
- **Element-specific attributes** only work on certain elements. `href` only on `<a>`, `src` only on `<img>`, `type` only on `<input>` and a few others.

Think of attributes like a person's accessories — a hat, a backpack, glasses. They add information without changing *what* the person is. An `<h1>` with an `id` is still an `<h1>`.

## Nesting and the DOM

Elements inside other elements is called **nesting**. The browser builds your nested HTML into a tree called the **DOM** (Document Object Model). Family-tree terminology applies:

```html
<body>                       <!-- ancestor -->
  <article>                  <!-- parent of h1 and p -->
    <h1>Title</h1>           <!-- child + sibling of p -->
    <p>Body text.</p>        <!-- child + sibling of h1 -->
  </article>
</body>
```

**Two rules of clean nesting:**

1. **Indent consistently** — two spaces per nesting level is a common standard. Your editor probably has a "format document" shortcut that does this for you.
2. **Always close what you open** — a missing `</div>` can break the whole layout. Most editors color-match opening + closing tags so you can spot trouble fast.

## Knowledge check

1. How many <h1> elements should a typical page have?
   - [ ] Zero
   - [x] Exactly one
   - [ ] As many as you want
   - [ ] At least six
   > Exactly one <h1> per page. It is the page's top-level title. Use <h2> through <h6> for the sub-headings below it.

2. Which list type would you use for "Top 3 things to do before submitting"?
   - [ ] <ul>
   - [x] <ol>
   - [ ] <dl>
   - [ ] <li>
   > <ol> (ordered list) — because the order matters (1st, 2nd, 3rd). <ul> would give bullets with no implied order.

3. What's the right tag for marking something as critically important?
   - [ ] <b>
   - [x] <strong>
   - [ ] <big>
   - [ ] <important>
   > <strong> means "high importance" — screen readers actually change tone for it. <b> just makes text bold visually with no semantic meaning.

4. Inside <ul> and <ol>, each item is wrapped in what tag?
   - [ ] <item>
   - [x] <li>
   - [ ] <entry>
   - [ ] <p>
   > <li> = list item. Works the same way inside both <ul> and <ol>.

5. Where do attributes go on an HTML element?
   - [ ] Inside the closing tag
   - [ ] Between the opening and closing tags
   - [x] Inside the opening tag, after the tag name
   - [ ] In a separate file
   > Attributes go inside the OPENING tag, right after the tag name: <p class="warning">. Closing tags never have attributes.

6. Which is a global attribute (works on any element)?
   - [ ] href
   - [ ] src
   - [x] class
   - [ ] placeholder
   > class is a global attribute — usable on any element. href is only for <a>, src is for <img>/<script>/etc, placeholder is only for <input>.

7. In the snippet `<article><h1>Title</h1><p>Text</p></article>`, what is the relationship between <h1> and <p>?
   - [ ] Parent and child
   - [x] Siblings (both are children of <article>)
   - [ ] Ancestor and descendant
   - [ ] They have no relationship
   > <h1> and <p> are siblings because they share the same parent (<article>). <article> is their parent and they are its children.

8. What is the DOM?
   - [ ] A type of HTML file
   - [ ] A CSS framework
   - [x] The tree structure the browser builds from your HTML
   - [ ] A JavaScript library
   > DOM = Document Object Model. It is the tree that the browser builds when it reads your HTML. JavaScript uses the DOM to find and change elements on the page.

9. Which choice is the most common cause of a broken layout?
   - [ ] Using too many comments
   - [x] Forgetting a closing tag like </div>
   - [ ] Adding too many attributes
   - [ ] Indenting nested elements
   > A missing closing tag is the #1 layout killer. Every <div>, <p>, <section>, etc. needs its matching close. Self-closing tags like <br> and <img> are the exception.

10. You want to highlight a specific phrase in a paragraph AND mark it for screen readers as important. Which tag?
   - [ ] <b>
   - [ ] <i>
   - [x] <strong>
   - [ ] <big>
   > <strong> conveys importance semantically AND renders bold by default. <b> is purely visual with no meaning for assistive tech.

