import requests

url = "https://httpbin.org/post"

data = {"name": "Rahul", "age": 25, "department": "IT", "salary": 30000}

response = requests.post(url, data=data)

print("Status Code:", response.status_code)

print("Response:")
print(response.json())
