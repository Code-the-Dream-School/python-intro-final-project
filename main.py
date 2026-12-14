import requests
import os
import visualization

url = "https://api.restcountries.com/countries/v5"

api_key = os.environ.get("RESTCOUNTRIES_API_KEY", "").strip()
headers = {"Authorization": f"Bearer {api_key}"}


def fetch_data(url, headers):
    """Fetch data from the API. Returns the raw JSON response, or None on failure."""
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()

        data = response.json()
        return data

    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return None


def process_data(data):
    """Extract and transform the fields you need. Returns a list of dictionaries."""
    countries = []
    country_records = data["data"]["objects"]

    for country in country_records:

        if len(country["capitals"]) == 0:
            capital = "N/A"
        else:
            capital = country["capitals"][0]["name"]

        country_info = {
            "name": country["names"]["common"],
            "capital": capital,
            "region": country["region"],
            "population": country["population"]
        }

        countries.append(country_info)

    return countries

def display_results(results):
    """Print results to the terminal in a readable format."""
    for country in results:

        print(f"Country: {country['name']}")
        print(f"Capital: {country['capital']}")
        print(f"Region: {country['region']}")
        print(f"Population: {country['population']:,}")
        print("-------------------------")

def sort_population(records):
    sorted_countries = sorted(
        records,
        key=lambda country: country["population"],
        reverse=True
    )
    display_results(sorted_countries)

def filter_region(records):
    region_input = input(
        "Select one of the following regions: Africa, Americas, Asia, Europe, Oceania, or Antarctic: "
    ).lower()

    filtered_countries = []

    for country in records:
        if country["region"].lower() == region_input:
            filtered_countries.append(country)

    if not filtered_countries:
        print("No countries found for that region.")

    display_results(filtered_countries)

def country_menu(records):

    while True:

        print("\nWelcome to the Country Information Exploration!")
        print("\nWhat would you like to do?")
        print("1. View all countries")
        print("2. View all countries from maximum population to minimum population")
        print("3. Filter countries by region")
        print("4. Quit")
        print("5. View population by region")

        choice = input("Enter your choice: ")

        if choice == "1":
            display_results(records)

        elif choice == "2":
            sort_population(records)

        elif choice == "3":
            filter_region(records)

        elif choice == "4":
            print("Goodbye! Thank you for exploring.")
            break
        
        elif choice == "5":
            visualization.visualize_population(records)

        else:
            print("Invalid choice. Please enter 1, 2, 3, 4, or 5.")

def main():
    data = fetch_data(url, headers)

    if not data:
        return

    countries = process_data(data)

    print(f"Successfully processed {len(countries)} countries.")

    country_menu(countries)

if __name__ == "__main__":
    main()
