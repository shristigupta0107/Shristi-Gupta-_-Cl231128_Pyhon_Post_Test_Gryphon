# API Task

import requests
import json

try:
    url = "https://jsonplaceholder.typicode.com/users"

    response = requests.get(url)

    if response.status_code == 200:

        users = response.json()

        for user in users:
            print("Name :", user["name"])
            print("Email:", user["email"])
            print("Phone:", user["phone"])
            print("-" * 30)

        with open("users.json", "w") as file:
            json.dump(users, file, indent=4)

        print("Total Users Fetched:", len(users))

    else:
        print("Request Failed:", response.status_code)

except Exception as e:
    print("Error:", e)