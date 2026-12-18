import requests

url = "https://httpbin.org/post"

# POST Form Data
employee = {"name": "Amit", "age": 24, "department": "Development"}

response = requests.post(url, data=employee)

print("Status Code:", response.status_code)
print("Submitted Form Data:")
print(response.json()["form"])

# POST JSON Data
url = "https://httpbin.org/post"

product = {"product_name": "Laptop", "price": 55000, "brand": "Dell"}

response = requests.post(url, json=product)

print("Status Code:", response.status_code)
print("Submitted JSON Data:")
print(response.json()["json"])

# API Authentication
api_key = "access-api-key"
token = "acces-token"

url = "https://httpbin.org/headers"

headers = {"X-API-Key": api_key, "Authorization": f"Bearer {token}"}

response = requests.get(url, headers=headers)

print("Status Code:", response.status_code)
print(response.json())
