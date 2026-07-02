# Lesson 3: Links, Images & Media

**Section:** HTML

Add links to other pages, embed images, and play audio + video — the building blocks of a real website.

- **Difficulty:** beginner
- **Estimated time:** 60 min
- **Labs lesson id:** `web-lesson-3-links-images-media`

---

## Links: the "hyper" in HyperText

The whole point of HTML is **hypertext** — pages connected to other pages by links. Links are made with the **anchor** element `<a>`, and the destination goes in the `href` attribute:

```html
<a href="https://www.hiddengeniusproject.org">Visit HGP</a>
```

What the user sees is the text between the tags ("Visit HGP"). What they get when they click is whatever `href` points at.

### Three flavors of href

```html
<!-- Absolute URL — full address, goes anywhere on the web -->
<a href="https://www.youtube.com">YouTube</a>

<!-- Relative URL — to another page in YOUR site -->
<a href="about.html">About</a>

<!-- Anchor link — jump to an id on the SAME page -->
<a href="#contact">Skip to contact</a>
```

### Open in a new tab

Add `target="_blank"` to open the link in a new tab instead of replacing the current page. When you do, also add `rel="noopener"` for security:

```html
<a href="https://www.hiddengeniusproject.org" target="_blank" rel="noopener">HGP</a>
```

## Images

The `<img>` element loads an image. It's **self-closing** — no closing tag. Two attributes you always include:

```html
<img src="logo.png" alt="HGP logo, a yellow lightning bolt">
```

- **`src`** — the path to the image file
- **`alt`** — short text describing the image, for screen readers and for when the image fails to load

### Image formats (you'll see these everywhere)

| Format | Best for | Notes |
|---|---|---|
| **PNG** | logos, screenshots, anything with sharp edges | supports transparency |
| **JPG / JPEG** | photographs | smaller file size, no transparency |
| **GIF** | simple animations | limited colors, basically a meme format now |
| **SVG** | icons, logos that need to scale | vector — stays sharp at any size |
| **WebP** | modern replacement for JPG/PNG | smaller files, all modern browsers |

### Why `alt` text matters

`alt` is non-negotiable. Three reasons:

1. **Accessibility** — screen readers read it aloud for users who can't see the image.
2. **Loading failures** — if the image doesn't load, the browser shows the alt text instead.
3. **SEO** — search engines use alt text to understand what's on the page.

Write `alt` text like you're describing the image to a friend on the phone:

```html
<!-- ❌ Bad -->
<img src="kid.jpg" alt="image">

<!-- ✓ Good -->
<img src="kid.jpg" alt="A teen at a laptop writing JavaScript in HGP's Oakland classroom">
```

If the image is purely decorative (background pattern, divider), use `alt=""` (empty string) so screen readers skip it.

## Audio + Video

```html
<audio src="theme.mp3" controls></audio>

<video src="demo.mp4" controls width="640"></video>
```

`controls` adds the play/pause UI. Without it, the user has no way to start the media.

### Common audio + video formats

| Format | Type | Notes |
|---|---|---|
| **MP3** | audio | universal — every browser supports it |
| **WAV** | audio | larger files, uncompressed |
| **MP4** | video | the YouTube/web standard |
| **WebM** | video | open-source alternative; smaller files |

### Multiple sources (fallbacks)

Different browsers prefer different formats. You can provide multiple sources and the browser picks the first one it understands:

```html
<video controls width="640">
  <source src="demo.webm" type="video/webm">
  <source src="demo.mp4" type="video/mp4">
  Sorry, your browser can't play this video.
</video>
```

The text "Sorry, your browser can't play this video." is the fallback for very old browsers.

## Pulling it together

Here's an "About me" snippet with all three:

```html
<img src="me.jpg" alt="A portrait of Jordan smiling outside the HGP Oakland classroom">
<h2>About me</h2>
<p>I'm a Genius learning web development.</p>
<p>Check out my <a href="https://github.com/jordan">GitHub</a> or
   <a href="resume.pdf" target="_blank" rel="noopener">resume</a>.</p>
<video src="intro.mp4" controls width="480"></video>
```

## Knowledge check

1. Which attribute on the <a> element holds the URL the link points at?
   - [ ] link
   - [ ] src
   - [x] href
   - [ ] url
   > href = "hypertext reference." It is the destination URL of the link.

2. You want clicking a link to open the page in a NEW browser tab. What do you add?
   - [ ] newtab="yes"
   - [x] target="_blank"
   - [ ] open="new"
   - [ ] href="newtab:..."
   > target="_blank" opens the link in a new tab. Pair it with rel="noopener" for security.

3. Which attribute on <img> describes the image for screen readers and search engines?
   - [ ] src
   - [ ] title
   - [ ] description
   - [x] alt
   > alt = "alternative text." It is read aloud by screen readers and shown when the image fails to load. Every meaningful image needs one.

4. You're embedding a photograph of an Oakland sunset. Which file format is the best fit?
   - [ ] PNG
   - [x] JPG
   - [ ] GIF
   - [ ] SVG
   > JPG is designed for photographs — great color depth and small file size. PNG would work but the file would be much larger. SVG is for icons/logos that need to scale.

5. Without the controls attribute, what happens with <audio> or <video>?
   - [ ] They play immediately
   - [x] They show but the user has no way to play, pause, or seek
   - [ ] They show an error
   - [ ] Nothing — the element is required to have controls
   > No controls = no play/pause UI = the user is stuck. Always add controls unless you have a specific reason not to.

6. Which format is best for a logo or icon that needs to look sharp at any size?
   - [ ] JPG
   - [ ] PNG
   - [ ] GIF
   - [x] SVG
   > SVG = Scalable Vector Graphics. It is vector-based, so it stays sharp whether displayed at 16x16 or 1600x1600.

7. In the link `<a href="about.html">About</a>`, what is "about.html"?
   - [ ] An absolute URL
   - [x] A relative URL (another page in the same site)
   - [ ] An anchor link
   - [ ] An image source
   > A relative URL — no http://, no domain, just a filename. The browser interprets it relative to the current page.

8. For an image that is purely decorative (like a divider line), what should alt say?
   - [ ] alt="decoration"
   - [x] alt="" (empty)
   - [ ] You should not include alt at all
   - [ ] alt="image"
   > alt="" tells screen readers "skip this — it adds nothing." Omitting alt entirely makes some readers announce the filename instead, which is worse.

9. Why pair target="_blank" with rel="noopener"?
   - [ ] It is required for the link to work
   - [x] It is a security best practice — without it, the linked page can access the original page
   - [ ] It speeds up page loading
   - [ ] It hides the link from search engines
   > rel="noopener" prevents the new tab from getting a reference back to your page (a real security/performance issue without it).

10. Which is NOT a self-closing element?
   - [ ] <img>
   - [ ] <br>
   - [x] <a>
   - [ ] <hr>
   > <a> is a regular element — it wraps text content and needs a closing </a> tag. <img>, <br>, and <hr> are all self-closing.

