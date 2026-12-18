import requests

api_key = "my_secret_api_key_123"
token = "access_token"

headers = {
    "X-API-Key": api_key ,
    "Authorization": f"Bearer {token}"
}

url = "https://httpbin.org/headers"

response = requests.get(url, headers = headers)

print("Status Code:", response.status_code)
print(response.json())