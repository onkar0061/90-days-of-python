import requests

user = {
    "id": 101,
    "name": "Onkar",
    "email": "onkar@example.com",
    "city": "Pune"
}

# Task 1: Print user's name
print(user.get("name"))

# Task 2: Print user's email
print(user.get("email"))

# Task 3: Access missing phone field
print(user.get("phone"))

# Task 4: Display default message
print(user.get("phone","Phone number not available"))


# Task 5: Access age with default value 0
print(user.get("age", 0))
