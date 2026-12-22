# Day 53 – Public API Data Explorer

## Project Overview

The **Public API Data Explorer** is a Python mini-project that uses a public REST API to retrieve, display, and search posts.

The project uses the JSONPlaceholder API and the Python `requests` library to fetch data from the internet.

It provides an interactive menu that allows users to view all posts, search for a specific post, search posts by title keyword, and count the total number of posts.

## Technologies Used

- Python
- Requests Library
- REST API
- JSON
- Exception Handling
- Functions and Modules

## API Used

**JSONPlaceholder API**

Base URL: https://jsonplaceholder.typicode.com/posts

No API key is required.

## Project Structure

```text
Day-53-Public-API-Mini-Project/
│
├── main.py
├── api_handler.py
└── README.md
```

## Features

1. **View All Posts** – Fetches and displays all posts from the API.
2. **Search Post by ID** – Retrieves an individual post using its ID.
3. **Search Posts by Title** – Finds posts containing a specific keyword in their title.
4. **View Total Posts** – Displays the total number of available posts.
5. **Exit** – Closes the application.

## Python Concepts Practiced

- Importing Python modules
- Creating and calling functions
- Making HTTP GET requests
- Working with JSON responses
- Accessing dictionaries and lists
- Using loops and conditional statements
- String methods such as `lower()`
- Handling exceptions with `try-except`
- Handling HTTP errors
- Handling API connection errors
- Separating code into multiple Python files

## Error Handling

The project handles the following errors:

- `ValueError` – Handles non-numeric Post ID input.
- `HTTPError` – Handles unsuccessful HTTP responses.
- `RequestException` – Handles network and other Requests-related errors.

## How to Run the Project

**Step 1:** Install the Requests library.

```bash
pip install requests
```

**Step 2:** Open the project folder in VS Code.

**Step 3:** Run the application.

```bash
python main.py
```

**Step 4:** Select an option from the interactive menu.

## Learning Outcome

Through this project, I learned how to work with public REST APIs using Python, retrieve JSON data, organize reusable functions into modules, build an interactive menu-driven application, and handle API-related errors.

## Author

Onkar Davare

**Python Learning Journey – Day 53**