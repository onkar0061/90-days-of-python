
# Day 57 – HTML Revision Notes

## 1. HTML Forms

### Definition
An HTML form is used to collect information from users.

### Syntax
```html
<form>
    <!-- Form elements -->
</form>
```

### Examples
- Registration forms
- Login forms
- Contact forms
- Feedback forms

---

## 2. HTML Input Fields

### Definition
The `<input>` element allows users to enter information into a form.

### Syntax
```html
<input type="text">
```

### Important Attributes

**type:** Specifies the input field type.

**placeholder:** Displays temporary guidance inside an input field.

### Example
```html
<label>Name:</label>
<input type="text" placeholder="Enter Your Name">
```

---

## 3. Different HTML Input Types

HTML provides different input types for collecting different kinds of information.

| Input Type | Purpose |
|---|---|
| text | Enter text |
| email | Enter email |
| password | Enter password |
| number | Enter numbers |
| date | Select date |
| tel | Enter phone number |

### Examples

```html
<input type="text" placeholder="Enter Name">

<input type="email" placeholder="Enter Email">

<input type="password" placeholder="Enter Password">

<input type="number" placeholder="Enter Age">

<input type="date">

<input type="tel" placeholder="Enter Phone Number">
```

### Important Points
- `text` allows normal text input.
- `email` provides email-format validation.
- `password` hides entered characters.
- `number` is used for numerical input.
- `date` provides a date picker.
- `tel` is used for telephone numbers.

---

## 4. HTML Buttons

### Definition
The `<button>` element creates a clickable button on a webpage.

### Syntax
```html
<button>Click Me</button>
```

### Three Common Button Types

| Button Type | Purpose |
|---|---|
| submit | Submits a form |
| reset | Resets form fields |
| button | General clickable button |

### Examples

```html
<button type="submit">Submit</button>

<button type="reset">Reset</button>

<button type="button">Click Me</button>
```

### Important Points
- Submit sends form data according to the form configuration.
- Reset restores fields to their initial values.
- A general button does not perform an action automatically.

---

## 5. Semantic HTML Elements

### Definition
Semantic HTML elements describe the meaning and purpose of webpage content.

### Important Semantic Elements

| Element | Purpose |
|---|---|
| header | Header section |
| nav | Navigation links |
| main | Main page content |
| section | Groups related content |
| article | Independent content |
| footer | Footer section |

### Example

```html
<header>
    <h1>My Website</h1>
</header>

<nav>
    <a href="#">Home</a>
    <a href="#">About</a>
    <a href="#">Contact</a>
</nav>

<main>
    <section>
        <h2>About Me</h2>
        <p>I am learning HTML.</p>
    </section>

    <article>
        <h2>My Learning Journey</h2>
        <p>I want to become a Python Developer.</p>
    </article>
</main>

<footer>
    <p>Copyright 2026</p>
</footer>
```

---

## 6. Common Mistakes

1. Forgetting to close the `<form>` element.
2. Using an incorrect input type.
3. Forgetting quotation marks around attribute values.
4. Placing form buttons outside the form unintentionally.
5. Confusing `<section>` and `<article>`.
6. Forgetting to save the HTML file before testing.

---

## 7. Interview Questions and Answers

**Q1. What is an HTML form?**

An HTML form is used to collect information from users.

**Q2. What is the purpose of the input element?**

It allows users to enter information into a form.

**Q3. What is the difference between text and password input?**

Text displays entered characters normally, while password hides them.

**Q4. What is the purpose of placeholder?**

It displays temporary guidance inside an input field.

**Q5. What is the difference between submit and reset buttons?**

Submit sends form data according to the form configuration, while reset restores fields to their initial values.

**Q6. What are semantic HTML elements?**

They are HTML elements that describe the meaning and purpose of their content.

**Q7. What is the purpose of the nav element?**

It contains navigation links.

**Q8. What is the difference between main and footer?**

Main contains the primary content of a webpage, while footer contains footer information.

---

## 8. Quick Test

1. Which tag creates an HTML form?
2. Which input type is used for passwords?
3. Which input type is used for dates?
4. Which attribute displays temporary guidance?
5. Which tag creates a clickable button?
6. What does the reset button do?
7. Which element contains navigation links?
8. Which element represents the main content?
9. What is the purpose of article?
10. Which element is commonly used for copyright information?

---

## 9. Day 57 Summary

Today I learned:

- HTML Forms
- Input Fields
- Different Input Types
- HTML Buttons
- Semantic HTML Elements

**Day 57 Status: Completed Successfully.**
