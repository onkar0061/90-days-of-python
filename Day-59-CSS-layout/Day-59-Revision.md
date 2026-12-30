# Day 59 – Revision Notes
## CSS Layout: Display, Flexbox and Responsive Basics

---

## 1. CSS Display Property

The CSS `display` property controls how an HTML element appears in the layout.

### Block
- Starts on a new line.
- Takes the available width by default.
- Examples: `div`, `p`, `h1`.

```css
.box {
    display: block;
}
```

### Inline
- Does not start on a new line.
- Takes only the required width.
- Normal inline elements do not accept width and height in the usual inline flow.

```css
.text {
    display: inline;
}
```

### Inline-block
- Does not start on a new line.
- Allows width and height.
- Combines features of inline and block.

```css
.box {
    display: inline-block;
    width: 150px;
    height: 100px;
}
```

### None
- Hides the element.
- The element does not occupy space in the layout.

```css
.hidden {
    display: none;
}
```

---

## 2. CSS Flexbox

Flexbox is a CSS layout system used to arrange elements inside a container.

### Enable Flexbox

```css
.container {
    display: flex;
}
```

### Flex Direction

Controls the direction of flex items.

```css
.container {
    display: flex;
    flex-direction: row;
}
```

- `row` – Items appear horizontally.
- `column` – Items appear vertically.

### Justify Content

Controls alignment along the main axis.

```css
.container {
    display: flex;
    justify-content: space-between;
}
```

Common values:
- `flex-start`
- `center`
- `flex-end`
- `space-between`
- `space-around`
- `space-evenly`

### Align Items

Controls alignment along the cross axis.

```css
.container {
    display: flex;
    align-items: center;
}
```

Common values:
- `stretch`
- `flex-start`
- `center`
- `flex-end`

### Flexbox Example

```css
.container {
    display: flex;
    flex-direction: row;
    justify-content: space-between;
    align-items: center;
    height: 200px;
}

.box {
    width: 100px;
    height: 100px;
    background-color: lightblue;
}
```

---

## 3. Responsive Design Basics

Responsive design means creating websites that adjust to different screen sizes, such as mobile, tablet and desktop.

### Viewport Meta Tag

Add this inside the HTML `head` section:

```html
<meta name="viewport" content="width=device-width, initial-scale=1.0">
```

It helps the webpage use the device's actual screen width.

### CSS Media Query

A media query applies CSS rules based on screen conditions.

```css
@media (max-width: 600px) {
    .container {
        flex-direction: column;
    }
}
```

This changes the container to a vertical layout when the viewport width is 600px or less.

### Responsive Container

```css
.container {
    width: 100%;
    max-width: 1000px;
    margin: auto;
    display: flex;
    gap: 20px;
}
```

Explanation:
- `width: 100%` – Allows the container to use the available width.
- `max-width: 1000px` – Limits the maximum width.
- `margin: auto` – Horizontally centers the container when space is available.
- `gap: 20px` – Adds space between flex items.

### Flex Property

```css
.box {
    flex: 1;
}
```

`flex: 1` allows flex items to grow and share the available space.

### Complete Responsive Example

```css
body {
    font-family: Arial, sans-serif;
}

.container {
    width: 100%;
    max-width: 1000px;
    margin: auto;
    display: flex;
    gap: 20px;
}

.box {
    flex: 1;
    background-color: lightblue;
}

@media (max-width: 600px) {
    .container {
        flex-direction: column;
    }
}
```

---

## 4. Important Differences

| Property | Purpose |
|---|---|
| `block` | Starts on a new line |
| `inline` | Stays within the same line |
| `inline-block` | Inline layout with width and height |
| `none` | Hides the element and removes its layout space |
| `display: flex` | Enables Flexbox |
| `justify-content` | Aligns items along the main axis |
| `align-items` | Aligns items along the cross axis |
| `flex-direction` | Controls item direction |
| `@media` | Applies CSS based on conditions |

---

## 5. Common Mistakes

1. Using `width` and `height` on normal inline elements and expecting them to work.
2. Forgetting `display: flex` on the parent container.
3. Confusing `justify-content` with `align-items`.
4. Forgetting the viewport meta tag.
5. Writing a media query with incorrect syntax.
6. Forgetting to test the layout at smaller screen sizes.

---

## 6. Interview Questions and Answers

**Q1. What is the CSS display property?**

It controls how an HTML element is displayed in the webpage layout.

**Q2. What is the difference between block and inline elements?**

Block elements start on a new line and generally take the available width. Inline elements remain in the same line and take the required width.

**Q3. What is inline-block?**

It displays an element inline while allowing width and height to be set.

**Q4. What is display: none?**

It hides an element and removes the space it would normally occupy.

**Q5. What is Flexbox?**

Flexbox is a CSS layout system used to arrange and align elements inside a container.

**Q6. What is the difference between justify-content and align-items?**

`justify-content` aligns items along the main axis, while `align-items` aligns items along the cross axis.

**Q7. What is a media query?**

A media query applies CSS styles depending on conditions such as screen width.

**Q8. What is responsive design?**

Responsive design makes a website adjust its layout to different screen sizes and devices.

**Q9. What does flex-direction: column do?**

It arranges flex items vertically.

**Q10. What is the purpose of max-width?**

It limits the maximum width an element can reach.

---

## 7. Quick Revision Test

1. What is the difference between `block` and `inline`?
2. What does `display: none` do?
3. What is Flexbox?
4. What is the purpose of `justify-content`?
5. What is the purpose of `align-items`?
6. What does `flex-direction: column` do?
7. What is a CSS media query?
8. What does `max-width: 1000px` mean?
9. Why do we use the viewport meta tag?
10. What does `flex: 1` do?

---

## 8. Day 59 Summary

Today I learned:

- CSS display properties.
- Block, inline, inline-block and none.
- Flexbox layout.
- Flex direction and alignment.
- Responsive design basics.
- CSS media queries.
- Responsive containers.

**Status: Day 59 Completed**

**Next: Day 60 – JavaScript Fundamentals: Variables, Data Types, Operators and Conditions.**