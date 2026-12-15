import requests

url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url)

data = response.json()

print(data["id"])
print(data["username"])
print(data["email"])
print(data["address"] ["city"])
print(type(data))