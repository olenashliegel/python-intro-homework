import requests
import os

key = os.getenv("RESTCOUNTRIES_API_KEY")

if not key:
    print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
    exit()

response = requests.get(
    "https://api.restcountries.com/countries/v5/region/Europe",
    params={
        "response_fields": "names.common,population",
        "limit": 10,
        "pretty": 1,
    },
    headers={"Authorization": f"Bearer {key}"},
)

countries = response.json()["data"]["objects"]

for country in countries:
    print(country["names"]["common"])
