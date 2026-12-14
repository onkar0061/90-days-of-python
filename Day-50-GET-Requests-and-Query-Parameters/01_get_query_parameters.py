import requests

# =========================
# Task 1: Single Parameter
# =========================

url = "https://jsonplaceholder.typicode.com/posts"  # Stores the API URL

params = {"userId": 2}  # Creates query parameters

response = requests.get(url, params=params)  # Sends GET request to the API
print("URL:", response.url)  # Displays generated URL
print("Status Code:", response.status_code)  # Displays HTTP status code or response

data = response.json()  # Converts JSON into Python data
print("Response:", data)


print("\nMultiple query parameters:")
# =========================
# Task 2: Multiple query parameters
# =========================

url = "https://jsonplaceholder.typicode.com/posts"

params = {"userId": 2, "id": 12}

response = requests.get(url, params=params)
print("URL:", response.url)
print("Status Code:", response.status_code)

data = response.json()

print("Response:", data)

# =========================
# Task 3: Filtering API Data
# =========================

url = "https://jsonplaceholder.typicode.com/posts"

params = {"userId": 3, "id": 23}

response = requests.get(url, params=params)

print("URL:", response.url)
print("Status Code:", response.status_code)

data = response.json()
print("Response:", data)

# =========================
# Task 4
# =========================
url = "https://jsonplaceholder.typicode.com/comments"

params = {"postId": 1}

response = requests.get(url, params=params)

print("URL:", response.url)
print("Status Code:", response.status_code)

data = response.json()
print("Response:", data)
