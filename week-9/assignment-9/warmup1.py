import requests

url = "https://api.agify.io/"
params = {"name": "michael"}
response = requests.get(url, params=params)
print(f"Status code: {response.status_code}")

data = response.json()
print(f"Response: {data}")
