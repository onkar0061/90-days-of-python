import requests

url = "https://jsonplaceholder.typicode.com/users/1"
try:
    response = requests.get(url, timeout=5)

    response.raise_for_status()

    data = response.json()

    print(data["name"])

except requests.exceptions.HTTPError as e:
    print("HTTP Error:", e)
except requests.exceptions.ConnectionError as e:
    print("Connection Error:", e)
except requests.exceptions.Timeout:
    print("Request timed out!")
