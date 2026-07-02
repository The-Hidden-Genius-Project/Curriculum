# Lesson 4: Tables & Data

**Section:** HTML

Display rows-and-columns data with <table> — including headers, captions, and grouped sections.

- **Difficulty:** beginner
- **Estimated time:** 50 min
- **Labs lesson id:** `web-lesson-4-tables`

---

## When to use a table

A `<table>` is for **actual data in rows and columns** — a class roster, a schedule, a leaderboard, a price comparison.

`<table>` is **NOT** for arranging your page layout. Back in the early 2000s people did that and the web was terrible because of it. Modern layout uses CSS Flexbox and Grid, which we'll cover later. For now: if it's a spreadsheet, it's a table. If it's a page layout, it's not.

## Anatomy of a table

```html
<table>
  <tr>
    <th>Name</th>
    <th>Cohort</th>
    <th>City</th>
  </tr>
  <tr>
    <td>Jordan</td>
    <td>Summer '26</td>
    <td>Oakland</td>
  </tr>
  <tr>
    <td>Aisha</td>
    <td>Summer '26</td>
    <td>Detroit</td>
  </tr>
</table>
```

Three elements do almost all the work:

- **`<table>`** — the outer container
- **`<tr>`** — table **row** (one per horizontal line)
- **`<td>`** — table **d**ata (one per cell)

Plus one more:

- **`<th>`** — table **h**eader (use instead of `<td>` for label cells). The browser bolds and centers `<th>` content by default, and screen readers announce them as headers.

## Captions and structure

For real tables, add three more elements:

```html
<table>
  <caption>Summer 2026 cohort roster</caption>
  <thead>
    <tr>
      <th>Name</th>
      <th>Cohort</th>
      <th>City</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>Jordan</td>
      <td>Summer '26</td>
      <td>Oakland</td>
    </tr>
  </tbody>
</table>
```

- **`<caption>`** — a title that displays above the table. Improves accessibility — screen readers read it before announcing the table.
- **`<thead>`** — wraps the header rows.
- **`<tbody>`** — wraps the data rows.
- **`<tfoot>`** — wraps summary / total rows. Optional.

You can have a table without thead/tbody and it still works. But for anything other than a 2-row throwaway, group your rows. CSS will be easier to write later, and the structure is more meaningful.

## Spanning rows and columns

Sometimes a cell covers more than one row or column. Use **`colspan`** (cell stretches across columns) or **`rowspan`** (cell stretches across rows):

```html
<table>
  <tr>
    <th>Genius</th>
    <th colspan="2">Contact</th>     <!-- spans 2 columns -->
  </tr>
  <tr>
    <th>Name</th>
    <th>Email</th>
    <th>City</th>
  </tr>
  <tr>
    <td>Jordan</td>
    <td>jordan@example.com</td>
    <td>Oakland</td>
  </tr>
</table>
```

## Accessibility: the `scope` attribute

When your table has both row headers AND column headers, add `scope="col"` to column headers and `scope="row"` to row headers. This tells screen readers which cells a given header labels:

```html
<table>
  <caption>Final scores</caption>
  <thead>
    <tr>
      <td></td>
      <th scope="col">Round 1</th>
      <th scope="col">Round 2</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">Jordan</th>
      <td>87</td>
      <td>92</td>
    </tr>
    <tr>
      <th scope="row">Aisha</th>
      <td>91</td>
      <td>95</td>
    </tr>
  </tbody>
</table>
```

Now a screen reader can say "Jordan, Round 1: 87" instead of just "87" on its own.

## Knowledge check

1. When should you use a <table>?
   - [ ] To lay out the columns of your page
   - [x] To display rows-and-columns data (rosters, schedules, scores)
   - [ ] To wrap a paragraph
   - [ ] For any element that needs a border
   > Tables are for tabular data. Using them for page layout is a 2000s anti-pattern; modern layout uses CSS Flexbox and Grid.

2. What does <tr> stand for?
   - [ ] Table Reference
   - [x] Table Row
   - [ ] Table Render
   - [ ] Top Row
   > <tr> = Table Row. One <tr> per horizontal row in the table.

3. Inside a row, what's the difference between <th> and <td>?
   - [ ] No difference, they're aliases
   - [x] <th> is a header cell (bold/centered, announced as a header by screen readers); <td> is a regular data cell
   - [ ] <th> can only be in the first row; <td> can be anywhere
   - [ ] <th> is older syntax — always use <td>
   > <th> = table header. Use it for label cells. <td> = table data. Use it for regular cells. The distinction matters for accessibility, not just style.

4. What does <caption> do?
   - [ ] Hides the table from screen readers
   - [x] Provides a title for the table that displays above it and helps accessibility
   - [ ] Adds a footer to the table
   - [ ] Sets the table's background color
   > <caption> is a title for the table. It renders above the table by default and is read aloud by screen readers before the data.

5. You want a header cell that spans 3 columns. Which attribute do you use?
   - [ ] span="3"
   - [x] colspan="3"
   - [ ] width="3"
   - [ ] cols="3"
   > colspan="3" makes a single cell span 3 columns. rowspan does the same for rows.

6. For accessibility, what does scope="col" do on a <th>?
   - [ ] Centers the header text
   - [x] Tells screen readers this header labels the COLUMN below it
   - [ ] Increases the cell width
   - [ ] Makes the cell editable
   > scope="col" tells assistive tech that this <th> labels the column. scope="row" similarly labels the row. Both improve screen-reader announcements significantly.

7. Which is the correct order of elements inside a <table>?
   - [ ] <tbody> then <thead> then <tfoot>
   - [x] <thead> then <tbody> then <tfoot>
   - [ ] <tfoot> then <thead> then <tbody>
   - [ ] They can be in any order
   > Source order is <caption> → <thead> → <tbody> → <tfoot>. The browser renders <tfoot> at the bottom even though it appears in source after <thead>.

8. Why is using tables for page layout bad practice?
   - [ ] Tables are slow
   - [x] They hurt accessibility, are rigid on small screens, and entangle structure with presentation
   - [ ] Tables don't work in modern browsers
   - [ ] It's not bad — it's the best way to lay out a page
   > Layout via tables makes pages painful for screen readers, hard to make responsive, and ties your visual design to your HTML structure. CSS Flexbox/Grid solves all of this.

9. What's the purpose of <tbody>?
   - [ ] It is required for a table to render
   - [x] It groups the data rows separately from headers/footers, helping structure and styling
   - [ ] It makes the table sortable
   - [ ] It hides the table by default
   > <tbody> groups your data rows. Not strictly required, but makes the structure clearer and gives CSS a target. The browser inserts an implicit <tbody> if you don't write one.

10. What does rowspan="2" do?
   - [ ] Makes a cell 2 pixels tall
   - [x] Makes a single cell vertically span 2 rows
   - [ ] Makes a row 2x as wide
   - [ ] Repeats a row 2 times
   > rowspan="2" makes one cell stretch DOWN across 2 rows. Useful for things like "this same category label applies to both of these rows."

