import requests

url = "https://httpbin.org/post"


student = {
    "name": "Onkar",
    "age": 23,
    "course": "Python",
    "city": "Pune" 
}

response = requests.post(url, json = student)

print("Status Code:", response.status_code)

result = response.json()
print("Submitted Student Data")
print("Response:", result["json"])

