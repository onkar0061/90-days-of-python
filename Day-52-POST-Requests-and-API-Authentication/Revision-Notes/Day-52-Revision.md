# Python Day 52 – Revision Notes

## 1. POST Requests

**Definition:** POST is an HTTP method used to send data to a server.

Syntax:

```python
requests.post(url, data=payload)
```

## 2. Sending Form Data

```python
data = {
    "name": "Onkar",
    "age": 23
}

response = requests.post(url, data=data)
```

Form data is generally sent using `application/x-www-form-urlencoded`.

## 3. Sending JSON Data

JSON stands for JavaScript Object Notation.

```python
student = {
    "name": "Onkar",
    "course": "Python"
}

response = requests.post(url, json=student)
```

The Requests library automatically serializes the dictionary into JSON.

## 4. Difference Between data= and json=

- `data=`: Sends form-encoded data by default.
- `json=`: Sends JSON data with the appropriate Content-Type header.

## 5. API Authentication

API authentication verifies the identity or permissions of an application or user.

Common methods:

- API Key
- Bearer Token
- Basic Authentication
- OAuth 2.0

## 6. API Key

An API key identifies an application or provides access according to the API provider's rules.

```python
headers = {
    "X-API-Key": api_key
}
```

## 7. Bearer Token

A Bearer Token is sent through the Authorization header.

```python
headers = {
    "Authorization": f"Bearer {token}"
}
```

## 8. Sending Headers

```python
response = requests.get(
    url,
    headers=headers
)
```

## 9. HTTP Status Codes

| Code | Meaning |
|---|---|
| 200 | OK |
| 201 | Created |
| 400 | Bad Request |
| 401 | Unauthorized |
| 403 | Forbidden |
| 404 | Not Found |
| 500 | Internal Server Error |

## 10. Important Response Methods

```python
response.status_code
response.json()
response.text
response.headers
```

## 11. Common Mistakes

1. Using `data=` instead of `json=` when JSON is required.
2. Missing the space after `Bearer`.
3. Forgetting to pass request headers.
4. Printing the complete response instead of accessing a particular JSON key.
5. Publishing API credentials on GitHub.

## 12. Interview Questions and Answers

**Q1. What is a POST request?**

A: POST is an HTTP method used to send data to a server.

**Q2. What is JSON?**

A: JSON is a lightweight data-interchange format.

**Q3. What is the difference between GET and POST?**

A: GET retrieves data, whereas POST sends data to a server.

**Q4. What is the difference between data= and json=?**

A: `data=` sends form-encoded data by default, whereas `json=` sends JSON data.

**Q5. What is API authentication?**

A: It verifies the identity or permissions of an application or user.

**Q6. What is an API Key?**

A: It is a unique credential used to identify an application or authorize API access.

**Q7. What is a Bearer Token?**

A: It is a credential sent in the Authorization header to access protected resources.

**Q8. What does HTTP 401 mean?**

A: Unauthorized.

**Q9. What does HTTP 403 mean?**

A: Forbidden.

**Q10. Why should API keys be kept secret?**

A: To prevent unauthorized use of API services.

## 13. Quick Revision Test

1. Which method is used to send data to an API?
2. Which parameter sends JSON data?
3. What does API stand for?
4. What is a Bearer Token?
5. Which HTTP status code means Created?
6. Which status code means Not Found?
7. Which header is commonly used for Bearer Token authentication?
8. Why should `.env` be included in `.gitignore`?

## 14. Summary

Day 52 covered POST requests, form data, JSON data, API authentication, API keys, Bearer Tokens, request headers and HTTP status codes.
