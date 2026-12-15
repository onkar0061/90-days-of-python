# Python Day 51 – Revision Notes

## 1. What is an API?
API allows two applications to communicate and exchange data.

Example: A weather application gets weather information from a weather API.

## 2. What is JSON?
JSON is a data format used to exchange information between applications.

Example:
```json
{
    "name": "Onkar",
    "age": 23
}
```

## 3. What is API Parsing?
Parsing means converting JSON responses into Python data structures.

```python
data = response.json()
```

## 4. Accessing JSON Data

```python
print(data["name"])
```

For nested data:

```python
print(data["address"]["city"])
```

## 5. Handling Missing Fields

Using dictionary keys directly can raise KeyError.

```python
data.get("phone")
```

Returns None if the key is missing.

```python
data.get("phone", "Not Available")
```

Returns the default value if the key is missing.

## 6. HTTP Status Codes

- 200 – Successful
- 201 – Created
- 400 – Bad Request
- 401 – Unauthorized
- 403 – Forbidden
- 404 – Not Found
- 500 – Internal Server Error

## 7. raise_for_status()

Checks HTTP response errors.

```python
response.raise_for_status()
```

Raises HTTPError for 4xx and 5xx responses.

## 8. Exception Handling

HTTP Error:
```python
except requests.exceptions.HTTPError:
    print("HTTP Error")
```

Connection Error:
```python
except requests.exceptions.ConnectionError:
    print("Connection Error")
```

Timeout:
```python
except requests.exceptions.Timeout:
    print("Request timed out")
```

## 9. Setting Timeout

```python
requests.get(url, timeout=5)
```

Allows the request to wait up to 5 seconds.

## 10. Important Methods

| Method | Purpose |
|---|---|
| requests.get() | Send GET request |
| response.json() | Parse JSON |
| data.get() | Safely access fields |
| response.status_code | Get HTTP status |
| response.raise_for_status() | Raise HTTP errors |
| timeout=5 | Set timeout |

## Day 51 Completed