# Day 53 – Public API Data Explorer

## 1. What is an API?

API stands for Application Programming Interface.

An API allows two software applications to communicate and exchange data.

**Example:** A Python application can use an API to retrieve weather information, posts, user details, and other data.

## 2. What is a REST API?

REST stands for Representational State Transfer.

A REST API allows applications to communicate over HTTP using methods such as:

- GET – Retrieve data.
- POST – Create data.
- PUT – Replace data.
- PATCH – Update data.
- DELETE – Delete data.

## 3. What is JSON?

JSON stands for JavaScript Object Notation.

It is a lightweight format used to exchange data between applications.

Example:

```json
{
    "id": 1,
    "title": "My First Post",
    "body": "Learning Python API"
}
```

Python converts JSON responses into dictionaries and lists using the Requests library.

## 4. Requests Library

The Requests library allows Python to send HTTP requests.

Installation:

```bash
pip install requests
```

Import:

```python
import requests
```

GET request:

```python
response = requests.get(
    "https://jsonplaceholder.typicode.com/posts",
    timeout=10
)
```

Important attributes and methods:

| Method / Attribute | Purpose |
|---|---|
| `requests.get()` | Sends a GET request |
| `response.status_code` | Returns HTTP status code |
| `response.json()` | Converts JSON response into Python data |
| `response.raise_for_status()` | Raises an HTTP error for unsuccessful responses |
| `response.text` | Returns response content as text |

## 5. HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 200 | OK – Request successful |
| 201 | Created – Resource created |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 500 | Internal Server Error |

## 6. Working with API Data

Example:

```python
response = requests.get(
    "https://jsonplaceholder.typicode.com/posts"
)

posts = response.json()

for post in posts:
    print(post["id"], post["title"])
```

Explanation:

- `response.json()` converts the JSON response into Python data.
- `posts` stores the returned list of dictionaries.
- The `for` loop accesses each post.
- Dictionary keys retrieve individual values.

## 7. Dynamic API URLs

We can use f-strings to create URLs dynamically.

Example:

```python
url = "https://jsonplaceholder.typicode.com/posts"

post_id = 5

post_url = f"{url}/{post_id}"

response = requests.get(post_url)
```

This retrieves the post with ID 5.

## 8. Searching API Data

Example:

```python
keyword = "sunt"

results = []

for post in posts:
    if keyword.lower() in post["title"].lower():
        results.append(post)
```

Explanation:

- `lower()` converts text into lowercase.
- `in` checks whether the keyword exists in the title.
- `append()` adds matching posts to the results list.

## 9. Counting Records

Python's `len()` function counts the number of elements in a list.

Example:

```python
posts = response.json()

print("Total Posts:", len(posts))
```

Output:

```text
Total Posts: 100
```

## 10. Exception Handling

Exception handling prevents a program from terminating unexpectedly when an error occurs.

Syntax:

```python
try:
    # Risky code

except ValueError:
    # Handle invalid value

except requests.exceptions.RequestException:
    # Handle Requests-related errors
```

### Important Exceptions

**ValueError**

Occurs when a value cannot be converted into the expected type.

```python
post_id = int("abc")
```

**HTTPError**

Occurs when `raise_for_status()` detects an unsuccessful HTTP response.

```python
response.raise_for_status()
```

**RequestException**

Base exception class for Requests-related errors, including connection and timeout errors.

```python
except requests.exceptions.RequestException:
    print("API request failed!")
```

## 11. Reusable Functions and Modules

Functions help organize reusable code.

Example:

```python
def get_all_posts():
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    return response.json()
```

We can import functions from another Python file.

Example:

```python
from api_handler import get_all_posts
```

This allows us to separate API operations from the main application.

## 12. Common Mistakes

1. Forgetting to import the Requests library.
2. Forgetting to call `response.json()`.
3. Using incorrect dictionary keys.
4. Placing `return` inside a loop unintentionally.
5. Forgetting `response.raise_for_status()`.
6. Forgetting to handle invalid user input.
7. Writing test code outside functions in an imported module.
8. Forgetting to set a request timeout.

## 13. Interview Questions and Answers

**Q1. What is an API?**

An API allows two applications to communicate and exchange information.

**Q2. What is a REST API?**

A REST API is an API architecture that uses HTTP methods to interact with resources.

**Q3. What is the Requests library?**

It is a Python library used to send HTTP requests and communicate with web APIs.

**Q4. What does `response.json()` do?**

It converts a JSON response into Python data such as dictionaries and lists.

**Q5. What is the purpose of `raise_for_status()`?**

It raises an HTTPError when the HTTP response indicates an unsuccessful request.

**Q6. What is the difference between HTTPError and RequestException?**

HTTPError handles unsuccessful HTTP responses. RequestException is the broader base exception for Requests-related errors.

**Q7. Why do we use `timeout` in requests?**

It prevents a request from waiting indefinitely for a response.

**Q8. What is JSON?**

JSON is a lightweight data-interchange format used to exchange information between applications.

**Q9. What is the purpose of `len()`?**

It returns the number of elements in a collection.

**Q10. Why do we use modules in Python?**

Modules help organize code into separate reusable files.

## 14. Quick Revision Test

1. What is the full form of API?
2. Which HTTP method is used to retrieve data?
3. Which method converts JSON into Python data?
4. What does status code 404 mean?
5. Why is `raise_for_status()` used?
6. What is the purpose of `timeout`?
7. Which exception handles invalid integer conversion?
8. What does `len(posts)` return?
9. How do you import a function from another Python file?
10. Why should we avoid standalone test calls in an imported module?

## 15. Summary

In Day 53, I learned how to:

- Connect Python to a public REST API.
- Retrieve and process JSON data.
- Search API records using keywords.
- Retrieve individual records using IDs.
- Count API records.
- Handle HTTP and connection errors.
- Organize a project using multiple Python modules.
- Build an interactive menu-driven API application.

**Project Completed:** Public API Data Explorer

**Day 53 – Python Learning Journey**