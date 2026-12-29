# Day 58 – CSS Revision Notes

## 1. CSS Selectors

CSS selectors are used to select HTML elements and apply styles.

### Element Selector
Selects all elements of a particular type.

```css
p {
    color: blue;
}
```

### Class Selector
Selects elements using a class name. Class selectors use a dot (`.`).

```css
.heading {
    color: green;
}
```

### ID Selector
Selects an element using its ID. ID selectors use a hash (`#`).

```css
#title {
    color: red;
}
```

### Universal Selector
Selects all HTML elements.

```css
* {
    box-sizing: border-box;
}
```

### Group Selector
Applies the same styling to multiple selectors.

```css
h1, h2 {
    text-align: center;
}
```

---

## 2. CSS Colors

CSS colors control the appearance of text, backgrounds and other elements.

### Named Colors

```css
p {
    color: blue;
}
```

### HEX Colors

HEX represents colors using hexadecimal values.

```css
p {
    color: #008000;
}
```

### RGB Colors

RGB stands for Red, Green and Blue.

```css
p {
    color: rgb(255, 0, 0);
}
```

### RGBA Colors

RGBA stands for Red, Green, Blue and Alpha.

Alpha controls transparency.

```css
p {
    color: rgba(0, 0, 0, 0.5);
}
```

Alpha values range from 0 to 1:
- 0 = Fully transparent
- 0.5 = 50% opacity
- 1 = Fully opaque

---

## 3. CSS Fonts

CSS font properties control the appearance of text.

### font-family

Changes the font family.

```css
h1 {
    font-family: Arial, sans-serif;
}
```

### font-size

Changes the size of text.

```css
p {
    font-size: 24px;
}
```

### font-weight

Controls text thickness.

```css
h1 {
    font-weight: bold;
}
```

Common values:
- normal
- bold
- 100 to 900

### font-style

Changes the text style.

```css
p {
    font-style: italic;
}
```

Common values:
- normal
- italic
- oblique

---

## 4. CSS Spacing

CSS spacing controls the space around and inside HTML elements.

### Margin

Margin creates space outside an element's border.

```css
.box {
    margin: 30px;
}
```

### Padding

Padding creates space between content and border.

```css
.box {
    padding: 20px;
}
```

### Width

Sets the width of an element.

```css
.box {
    width: 300px;
}
```

### Background Color

Changes the background color.

```css
.box {
    background-color: lightblue;
}
```

---

## 5. CSS Box Model

The CSS Box Model describes how space is calculated around an HTML element.

It consists of four parts:

1. Content – Actual text, image or other content.
2. Padding – Space between content and border.
3. Border – Surrounds the padding and content.
4. Margin – Space outside the border.

### Example

```css
.box {
    width: 300px;
    padding: 20px;
    border: 5px solid black;
    margin: 30px;
    background-color: lightblue;
}
```

### Box Model Calculation

By default, CSS uses `content-box`.

Total width:

300px + 20px + 20px + 5px + 5px = 350px.

Therefore, total element width is 350px, excluding margins.

### box-sizing: content-box

The width property applies only to the content.

```css
.box {
    box-sizing: content-box;
}
```

### box-sizing: border-box

The width property includes content, padding and border.

```css
.box {
    box-sizing: border-box;
}
```

The total width remains 300px.

---

## 6. Important Differences

| Property | Purpose |
|---|---|
| Margin | Space outside border |
| Padding | Space inside border |
| Border | Surrounds content and padding |
| Width | Sets content width by default |
| Color | Changes text color |
| Background-color | Changes background |
| Font-size | Changes text size |
| Font-weight | Controls text thickness |

---

## 7. Common Mistakes

1. Using `.p` instead of `p` for an element selector.
2. Using `#heading` instead of `.heading` for a class.
3. Confusing margin with padding.
4. Confusing `align-items` with `text-align`.
5. Forgetting that RGBA alpha controls transparency.
6. Forgetting that default `content-box` adds padding and border to the declared width.

---

## 8. Interview Questions and Answers

**Q1. What is CSS?**

CSS stands for Cascading Style Sheets. It is used to style HTML elements.

**Q2. What is a CSS selector?**

A selector identifies HTML elements to which CSS styles are applied.

**Q3. Difference between class and ID selectors?**

Class uses a dot (`.`) and can be reused. ID uses a hash (`#`) and should uniquely identify an element.

**Q4. What is the universal selector?**

The universal selector (`*`) selects all HTML elements.

**Q5. What is the difference between RGB and RGBA?**

RGB uses red, green and blue values. RGBA adds an alpha value for transparency.

**Q6. What does font-weight do?**

It controls the thickness or boldness of text.

**Q7. What is margin?**

Margin is the space outside an element's border.

**Q8. What is padding?**

Padding is the space between an element's content and border.

**Q9. What are the four parts of the CSS Box Model?**

Content, padding, border and margin.

**Q10. Difference between content-box and border-box?**

Content-box excludes padding and border from the declared width. Border-box includes them.

---

## 9. Quick Revision Test

1. Which symbol is used for a class selector?
2. Which symbol is used for an ID selector?
3. What does the universal selector select?
4. What is the full form of RGB?
5. What does the alpha value represent in RGBA?
6. Which CSS property changes font thickness?
7. What is the difference between margin and padding?
8. Name the four parts of the Box Model.
9. What is the default box-sizing value?
10. What does `box-sizing: border-box` do?

---

## 10. Day 58 Summary

Today I learned:

- CSS Selectors
- CSS Colors
- CSS Fonts
- CSS Spacing
- CSS Box Model
- Margin and Padding
- Content-box and Border-box

**Day 58 Status: Completed Successfully.**

**Next Day:** Day 59 – CSS Layout: Display, Flexbox and Responsive Basics.