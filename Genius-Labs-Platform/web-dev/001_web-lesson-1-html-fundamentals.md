# Lesson 1: Web Pages & HTML Fundamentals

**Section:** HTML

Understand what HTML is, how a web page is structured, and the anatomy of an HTML element.

- **Difficulty:** beginner
- **Estimated time:** 60 min
- **Labs lesson id:** `web-lesson-1-html-fundamentals`

---

## What is HTML?

**HTML** stands for **H**yper**T**ext **M**arkup **L**anguage. It is the language that gives a web page its structure — the headings, paragraphs, images, links, and forms you see when you open a website.

- **Hypertext** refers to the links embedded in text that take you to another page or website.
- **Markup** is the system of tags that wraps your content and tells the browser how to *render* it (display it on the page).

Every page you visit — YouTube, Instagram, your school's website — starts with HTML. CSS (which we'll learn later) handles the *styling* (colors, fonts, layout). JavaScript handles the *behavior* (interactive features). HTML is the foundation of all three.

## The Structure of a Web Page

Web pages are made of two big ideas: **content** and **media**.

- **Content** is the text — headings, paragraphs, lists, links.
- **Media** is the rich stuff — images (`.png`, `.jpg`, `.gif`), audio (`.mp3`), and video (`.mp4`).

A well-structured page groups related content and media together so the user's eye knows where to look. Big sites like YouTube use sections (a navigation bar at the top, a video player in the middle, comments below) to make the page feel organized.

Common parts of a page:

- **Navigation** — links to other parts of the site (usually at the top)
- **Header** — the site's title or logo
- **Main content** — the part the user came for
- **Footer** — contact info, copyright, extra links (usually at the bottom)

## The Anatomy of an HTML Element

Most HTML is made of **elements**. An element has three parts:

1. **Opening tag** — `<tagname>`
2. **Content** — the text or other elements inside
3. **Closing tag** — `</tagname>` (note the forward slash)

```html
<h1>Hello, world!</h1>
```

In this example: `<h1>` is the opening tag, `Hello, world!` is the content, and `</h1>` is the closing tag. Together they form an **h1 element** — a top-level heading.

### Self-closing (empty) elements

Some elements don't have content or a closing tag. These are called **self-closing** or **empty** elements. Common examples:

- `<br>` — a line break
- `<img src="cat.jpg" alt="A cat">` — an image
- `<hr>` — a horizontal rule

You can write them as `<br>` or `<br />` — both are valid in HTML5.

## A Minimal HTML Page

Every HTML page starts with the same skeleton:

```html
<!doctype html>
<html>
  <head>
    <title>My First Page</title>
  </head>
  <body>
    <h1>Hello!</h1>
    <p>This is my first web page.</p>
  </body>
</html>
```

What each piece does:

- `<!doctype html>` — tells the browser "this is an HTML5 document." Always the very first line.
- `<html>` — the root element. Everything else lives inside it.
- `<head>` — metadata the browser uses but doesn't display: page title, character set, links to stylesheets.
- `<title>` — what shows up in the browser tab.
- `<body>` — everything the user actually sees on the page.

## Key Terms

- **Tag** — the angle-bracket markers like `<p>` or `</p>`
- **Element** — the opening tag + content + closing tag, together
- **Attribute** — extra information on a tag, like `href="..."` on a link
- **Render** — what the browser does when it reads your HTML and draws the page
- **Syntax** — the rules for how to write valid HTML

> **Go-Fish Tip:** When you forget a tag or want to look something up, three free resources are your best friends: [MDN Web Docs](https://developer.mozilla.org), [W3Schools](https://www.w3schools.com), and [DevDocs](https://devdocs.io). Bookmark them.

## Knowledge check

1. What does HTML stand for?
   - [ ] Hyperlink and Text Markup Language
   - [x] HyperText Markup Language
   - [ ] Home Tool Markup Language
   - [ ] Hyperlinks Through Multiple Layers
   > HTML = HyperText Markup Language. "Hypertext" refers to clickable links between pages; "Markup" refers to the tag system used to structure content.

2. Which tag holds the part of the page that the user actually sees?
   - [ ] <head>
   - [ ] <title>
   - [x] <body>
   - [ ] <meta>
   > <body> contains the visible content. <head> holds metadata (like the title and links to stylesheets) that the browser uses but does not display.

3. Which line MUST be the first line of every HTML5 page?
   - [ ] <html>
   - [ ] <head>
   - [x] <!doctype html>
   - [ ] <meta charset="utf-8">
   > <!doctype html> tells the browser the document is using HTML5. It must appear before everything else.

4. A complete HTML element is usually made of:
   - [ ] Just an opening tag
   - [x] Opening tag + content + closing tag
   - [ ] Two opening tags wrapped around content
   - [ ] A doctype declaration only
   > A regular element has three parts: an opening tag, the content, and a closing tag — for example: <p>Hello</p>.

5. Which of these is a self-closing (empty) element?
   - [ ] <p>
   - [ ] <div>
   - [x] <br>
   - [ ] <h1>
   > <br> is self-closing — it has no content and no separate closing tag. Other examples: <img>, <hr>, <input>.

6. What does the browser do when it "renders" a page?
   - [ ] Saves the HTML to disk
   - [x] Reads the HTML and draws the page on the screen
   - [ ] Sends the HTML to a search engine
   - [ ] Removes all the tags from the file
   > Rendering is the browser's process of reading HTML (plus CSS and JS) and turning it into the visual page you see.

7. What lives inside the <head> element?
   - [ ] The visible page content
   - [x] Metadata like the page title and links to stylesheets
   - [ ] Only images
   - [ ] Only JavaScript
   > <head> holds metadata: the <title>, links to CSS files, character set, viewport settings — things the browser needs but the user does not see on the page.

8. Which file extension is NOT a typical image format used in HTML?
   - [ ] .png
   - [ ] .jpg
   - [ ] .gif
   - [x] .mp3
   > .mp3 is an audio format. Common image formats are .png, .jpg/.jpeg, .gif, .svg, and .webp.

9. What is the role of CSS compared to HTML?
   - [ ] CSS is the structure of the page; HTML is the styling
   - [x] CSS handles styling (colors, fonts, layout); HTML handles structure
   - [ ] CSS and HTML do the same thing
   - [ ] CSS replaces HTML completely
   > HTML gives the page structure and content; CSS controls how it looks (colors, fonts, spacing, layout). We'll dig into CSS starting in Lesson 6.

10. You forget the exact syntax for an HTML element. What's the smartest first move?
   - [ ] Give up and use a different element
   - [ ] Ask the person next to you immediately
   - [x] "Go-Fish" — search a trusted resource like MDN, W3Schools, or DevDocs
   - [ ] Rewrite the whole page from scratch
   > "Go-Fish" means going to look up the answer yourself first. MDN, W3Schools, and DevDocs are bookmark-worthy references every web developer uses.

