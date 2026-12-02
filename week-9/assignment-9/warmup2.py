import requests

url = "https://api.agify.io/"
params = {"name": "michael"}
response = requests.get(url, params=params)
data = response.json()
print(f"Name: {data['name']}")
print(f"Predicted age: {data['age']}")
birthday = data.get("birthday", "Not available")
print(f"Birthday: {birthday}")
