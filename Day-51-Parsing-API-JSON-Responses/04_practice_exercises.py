import requests

url = "https://jsonplaceholder.typicode.com/users/1"

try:

    response = requests.get(url, timeout=5)

    response.raise_for_status()

    data = response.json()

    print(data["id"])
    print(data["name"])
    print(data["email"])
    print(data["address"]["city"])
    print(data.get("phone", "Phone not available!"))
    

except requests.exceptions.HTTPError as e:
    print("HTTP Error", e)
except requests.exceptions.ConnectionError as e:
    print("Connection Error", e)
except requests.exceptions.Timeout:
    print("Timeout!")

print("User information fetched successfully!") 