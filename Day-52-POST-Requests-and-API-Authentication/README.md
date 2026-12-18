# Day 52 – POST Requests, JSON Data and API Authentication

## Topics Covered

1. POST requests using Python Requests.
2. Sending form data using `data=`.
3. Sending JSON data using `json=`.
4. Understanding API authentication.
5. API Key authentication.
6. Bearer Token authentication.
7. Sending authentication headers.
8. HTTP status codes.

## Important Concepts

### POST Request

POST requests are used to send information to an API, commonly to create new resources.

```python
response = requests.post(url, data=data)
```

### Sending JSON Data

```python
response = requests.post(url, json=student)
```

The Requests library automatically converts the Python dictionary into JSON and sets the appropriate Content-Type header.

### API Authentication

API authentication verifies the identity or permissions of an application or user.

**API Key:**

```python
headers = {
    "X-API-Key": api_key
}
```

**Bearer Token:**

```python
headers = {
    "Authorization": f"Bearer {token}"
}
```

### Sending Headers

```python
response = requests.get(url, headers=headers)
```

## Difference Between data= and json=

| data= | json= |
|---|---|
| Sends form-encoded data by default | Sends JSON data |
| Commonly used for form submissions | Commonly used for REST APIs |

## HTTP Status Codes

| Code | Meaning |
|---|---|
| 200 | OK |
| 201 | Created |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 500 | Internal Server Error |

## Common Mistakes

- Confusing `data=` and `json=`.
- Forgetting the space after `Bearer`.
- Forgetting to print the returned data.
- Exposing API keys and tokens in public repositories.
- Forgetting to pass headers using `headers=`.

## Security Best Practices

- Store API keys and tokens in environment variables.
- Use `.env` files for local development.
- Add `.env` to `.gitignore`.
- Never publish real credentials on GitHub.
- Use HTTPS for API communication.

## Practice

- POST employee form data.
- POST product JSON data.
- Send API Key and Bearer Token headers.
- Understand HTTP status codes.

## Summary

Day 52 covered POST requests, sending JSON data, API authentication, API keys, Bearer tokens and HTTP status codes using Python Requests.
