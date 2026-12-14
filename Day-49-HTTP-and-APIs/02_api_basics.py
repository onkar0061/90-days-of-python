import requests

# API URL
url = "https://jsonplaceholder.typicode.com/posts/2"

# Send GET request
response = requests.get(url)

# Display status code
print("Status Code:", response.status_code)

# Display response
data = response.json()
print("Response:", data)
print("Post ID:", data["id"])
print("Title:", data["title"])
print("Body:", data["body"])
