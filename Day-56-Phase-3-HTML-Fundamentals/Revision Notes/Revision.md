# Day 56 – HTML Fundamentals Revision

## 1. What is HTML?

HTML stands for HyperText Markup Language.

It is used to create the structure of web pages.

## 2. Basic HTML Structure

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My Website</title>
</head>
<body>

    <h1>Welcome to My Website</h1>
    <p>This is my first webpage.</p>

</body>
</html>
```

### Important Elements

- `<!DOCTYPE html>` – Declares an HTML5 document.
- `<html>` – Root element of the HTML page.
- `<head>` – Contains page metadata and title.
- `<title>` – Sets the browser tab title.
- `<body>` – Contains visible webpage content.

## 3. HTML Headings

HTML provides six heading levels.

```html
<h1>Main Heading</h1>
<h2>Second Heading</h2>
<h3>Third Heading</h3>
<h4>Fourth Heading</h4>
<h5>Fifth Heading</h5>
<h6>Sixth Heading</h6>
```

- `<h1>` – Main heading.
- `<h2>` – Section heading.
- `<h3>` to `<h6>` – Lower-level headings.

## 4. HTML Paragraphs

The `<p>` element is used to display paragraphs.

```html
<p>My name is Onkar.</p>
<p>I am learning HTML.</p>
```

## 5. HTML Links

The `<a>` element creates hyperlinks.

Syntax:

```html
<a href="URL">Link Text</a>
```

Example:

```html
<a href="https://google.com" target="_blank" rel="noopener noreferrer">
    Visit Google
</a>
```

Important attributes:

- `href` – Specifies the destination URL.
- `target="_blank"` – Opens the link in a new tab.
- `rel="noopener noreferrer"` – Adds security and privacy protection when opening a new tab.

## 6. HTML Images

The `<img>` element displays an image.

Syntax:

```html
<img src="image-url" alt="Image description" width="200">
```

Example:

```html
<img src="https://picsum.photos/200" alt="Nature Image" width="200">
```

Important attributes:

- `src` – Image location.
- `alt` – Alternative text.
- `width` – Image width.

Note: `<img>` is a void element and does not require a closing tag.

## 7. Ordered List

The `<ol>` element creates a numbered list.

Example:

```html
<ol>
    <li>Learn HTML</li>
    <li>Learn SQL</li>
    <li>Learn JavaScript</li>
    <li>Become a Python Developer</li>
</ol>
```

Output:

1. Learn HTML
2. Learn SQL
3. Learn JavaScript
4. Become a Python Developer

## 8. Unordered List

The `<ul>` element creates a bullet-point list.

Example:

```html
<ul>
    <li>Python</li>
    <li>SQL</li>
    <li>JavaScript</li>
    <li>CSS</li>
    <li>HTML</li>
</ul>
```

## 9. List Item

The `<li>` element defines an individual item inside an ordered or unordered list.

```html
<li>Python</li>
```

## 10. Difference Between Ordered and Unordered Lists

| Ordered List | Unordered List |
|---|---|
| Uses `<ol>` | Uses `<ul>` |
| Displays numbered items | Displays bullet points |
| Used when sequence matters | Used when sequence does not matter |

## 11. Common Mistakes

1. Forgetting to close HTML elements.
2. Writing an incorrect image URL.
3. Forgetting the `alt` attribute.
4. Using `<li>` outside a list.
5. Confusing `<ol>` and `<ul>`.
6. Forgetting to save the HTML file.

## 12. Interview Questions and Answers

**Q1. What is HTML?**

HTML stands for HyperText Markup Language. It is used to create the structure of web pages.

**Q2. What is the purpose of `<!DOCTYPE html>`?**

It tells the browser that the document uses HTML5.

**Q3. How many heading levels are available in HTML?**

There are six heading levels, from `<h1>` to `<h6>`.

**Q4. Which tag is used to create a hyperlink?**

The `<a>` tag.

**Q5. Which tag is used to display an image?**

The `<img>` tag.

**Q6. What is the purpose of the `alt` attribute?**

It provides alternative text if an image cannot be displayed and helps accessibility.

**Q7. What is the difference between `<ol>` and `<ul>`?**

`<ol>` creates a numbered list, while `<ul>` creates a bullet-point list.

**Q8. What is the purpose of `<li>`?**

It defines an individual list item.

**Q9. Which attribute opens a link in a new tab?**

`target="_blank"`.

**Q10. Does the `<img>` tag need a closing tag?**

No. It is a void element.

## 13. Quick Test

1. What does HTML stand for?
2. Which tag creates the main heading?
3. Which tag creates a paragraph?
4. Which tag creates a hyperlink?
5. Which attribute specifies an image URL?
6. What is the purpose of `alt`?
7. Which tag creates a numbered list?
8. Which tag creates a bullet-point list?
9. What is the purpose of `<li>`?
10. Which attribute opens a link in a new tab?

## 14. Day 56 Summary

Today I learned HTML fundamentals, including document structure, headings, paragraphs, hyperlinks, images, ordered lists and unordered lists.

**Day 56 – Completed**