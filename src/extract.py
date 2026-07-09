import requests
import json

url = "https://jsonplaceholder.typicode.com/users"

response = requests.get(url)

if response.status_code == 200:
    with open("data/raw/users.json", "w") as file:
        json.dump(response.json(), file, indent=4)

    print("Data saved successfully!")
else:
    print("Failed to fetch data.")