import requests

try:
    response = requests.get("https://thisurldoesnotexist.example.com")
    if response.status_code != 200:
        print(f"Request failed: status {response.status_code}")
    else:
        data = response.json()
except requests.exceptions.RequestException:
    print("Error: Could not reach the server. Check your connection and try again.")
