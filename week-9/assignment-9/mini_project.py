import requests
import os


def fetch_countries(api_key):
    is_more = True
    limit = 100
    offset = 0
    all_countries = []
    while is_more:
        try:
            response = requests.get(
                "https://api.restcountries.com/countries/v5",
                params={
                    "response_fields": "names.common, capitals, region, population",
                    "limit": limit,
                    "pretty": 1,
                    "offset": offset,
                },
                headers={"Authorization": f"Bearer {api_key}"},
            )
            if response.status_code != 200:
                print(f"Request failed. HTTP status code: {response.status_code}")
                return None
            countries = response.json()
        except requests.exceptions.RequestException as e:
            print(f"Error fetching data: {e}")
            return None
        else:
            all_countries.extend(countries["data"]["objects"])
            offset = offset + limit
            is_more = countries["data"]["meta"]["more"]
    return all_countries


def normalize_countries(countries):
    cleaned_countries = []
    for country in countries:
        cleaned_countries.append(
            {
                "name": country["names"]["common"],
                "capital": (
                    country["capitals"][0]["name"] if country.get("capitals") else "N/A"
                ),
                "region": country["region"],
                "population": country["population"],
            }
        )
    return cleaned_countries


def display_main_menu():
    print("""=== Country Explorer ===
1. Search by name
2. Filter by region
3. Quit""")
    choice = input("Choose an option (1-3): ").strip()
    return choice


def search_by_name(countries, search_term):
    filtered_countries = []
    for country in countries:
        if search_term.lower() in country["name"].lower():
            filtered_countries.append(country)
    return filtered_countries


def display_results(filtered_countries):
    for country in filtered_countries:
        print(
            f"{country['name']} — Capital: {country['capital']} | Region: {country['region']} | Population: {country['population']:,}"
        )


def filter_by_region(countries, region):
    filtered_countries = []
    for country in countries:
        if region.lower() == country["region"].lower():
            filtered_countries.append(country)
    return filtered_countries


def get_population(country):
    return country["population"]


def get_regions(cleaned_data):
    regions_set = set()
    for country in cleaned_data:
        regions_set.add(country["region"])
    regions_text = ", ".join(sorted(regions_set))
    return regions_text


def main(cleaned_data):
    while True:
        choice = display_main_menu()
        if choice == "3":
            print("Goodbye!")
            break
        elif choice == "1":
            search_term = input("Enter a country name or search term: ").strip()
            if not search_term:
                print("Input cannot be empty.")
                continue
            filtered_countries = search_by_name(cleaned_data, search_term)
            if not filtered_countries:
                print("No matching countries found.")
            else:
                display_results(filtered_countries)
        elif choice == "2":
            regions = get_regions(cleaned_data)
            print(f"Available regions: {regions}")
            region = input("Enter a region: ").strip()
            if not region:
                print("Input cannot be empty.")
                continue
            filtered_countries = filter_by_region(cleaned_data, region)
            if not filtered_countries:
                print("No matching region found.")
            else:
                sorted_countries = sorted(
                    filtered_countries, key=get_population, reverse=True
                )
                display_results(sorted_countries)
        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    api_key = os.getenv("RESTCOUNTRIES_API_KEY")
    if not api_key:
        print("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")
        exit()
    else:
        print("Fetching country data...")
        data = fetch_countries(api_key)
        if data is not None:
            cleaned_data = normalize_countries(data)
            print("Country data loaded successfully.")
            main(cleaned_data)
