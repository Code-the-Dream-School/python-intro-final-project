"""import the necessary libraries"""

import requests
import os

api_url = "https://api.restcountries.com/countries/v5"
api_key = os.environ.get("rcs_key")

"""Fetch country data from the REST Countries API."""

def fetch_data():
    headers = {"Authorization": f"Bearer {api_key}"}
    records = []
    offset = 0
    more = True

    try:
        while more:
            params = {
                "response_fields": "names.common,capitals,region,population,area",
                "limit": 100,
                "offset": offset,
            }
            response = requests.get(api_url, headers=headers, params=params, timeout=10)
            response.raise_for_status()
            page = response.json()["data"]
            records.extend(page["objects"])
            more = page["meta"]["more"]
            offset += 100
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return []

    return records

"""check the value and return a default message if it's None or empty."""
def check_value(value):
    if value is None or value == "":
        return "Not available"

    elif isinstance(value, dict):
        return {
            key: check_value(nested_value)
            for key, nested_value in value.items()
        }
    elif isinstance(value, list):
        return [check_value(item) for item in value]

    else:
        return value

"""Process the raw data and extract relevant information."""
def process_data(data):
    country_list = data
    cleaned_countries = []

    keys = ["name", "capital", "region", "population", "area"]

    for c in country_list:
        if c.get("capitals"):
            capital = c["capitals"][0]["name"]
        else:
            capital = None

        values = [
            c.get("names", {}).get("common"),
            capital,
            c.get("region"),
            c.get("population"),
            c.get("area")
        ]
        values = [check_value(value) for value in values]

        cleaned_countries.append(dict(zip(keys, values)))

    return cleaned_countries

def select_regions(countries):
    regions = []

    for c in countries:
        region = c.get("region")

        if region is not None:
            regions.append(region)

    unique_regions = list(set(regions))
    unique_regions.sort()

    return unique_regions


def display_regions(regions):
    print("\nAvailable regions:")

    for index, region in enumerate(regions, start=1):
        print(f"{index}. {region}")

"""Main function to fetch and process country data."""
def main():
    raw_data = fetch_data()
    cleaned_countries = process_data(raw_data)
    return cleaned_countries

#This is a test of the main function to ensure that the data is being fetched and processed correctly.
#    print(len(cleaned_countries))
#   print(type(cleaned_countries))
#    for country in cleaned_countries:
#       print(f"Country: {country['name']}")
#        print(f"  Capital: {country['capital']}")
#        print(f"  Region: {country['region']}")
#        print(f"  Population: {country['population']}")
#        print(f"  Area: {country['area']['miles']} miles")
#        print("-" * 30)

    
# This is the actual code for Explore the World, which is a simple command-line interface for exploring country data.
def print_pretty_border(text):
    padding = 4
    width = len(text) + padding

    print("╔" + "═" * width + "╗")
    print("║  " + text + "  ║")
    print("╚" + "═" * width + "╝")


def explore(cleaned_countries):
    while True: 
        print_pretty_border("Explore the World")
        print("\nMake a selection to learn more:")
        print("\n1. Search for a country by name")
        print("2. Learn more about countries in a specific region")
        print("3. Top 5 largest countries by area")
        print("4. Top 5 most populated countries")
        print("5. Exit")

        choice = input("\nSelect your first exploration: ").strip()

        if choice == "1":
            search = input("Enter a country name: ").strip().lower()

            if search == "":
                print("Please enter a country name.")
            else:
                matches = []

                for country in cleaned_countries:
                    if search in country["name"].lower():
                        matches.append(country)

                if matches:
                    for country in matches:
                        print("\nCountry:", country["name"])
                        print("Capital:", country["capital"])
                        print("Region:", country["region"])
                        print("Population:", country["population"])
                else:
                    print("No matching countries found.")

        elif choice == "2":
            regions = select_regions(cleaned_countries)
            print("\nAvailable regions:")
            for index, region in enumerate(regions, start=1):
                print(f"{index}. {region}")

            region_choice = input("\nEnter a region name: ").strip().lower()
            selected_region = None 

            for region in regions: 
                if region_choice == region.lower():
                    selected_region = region

            if selected_region:
                 matches = []

                for country in cleaned_countries:
                    if country["region"] == selected_region:
                        matches.append(country)
                        
                 if matches:
                    for country in matches:
                    print("\nCountry:", country["name"])
                    print("Capital:", country["capital"])
                    print("Region:", country["region"])
                    print("Population:", country["population"])
                else:
                    print("Region not found. Try again.")

        elif choice == "3":
            top_five = [] 
            for country in cleaned_countries:
                if isinstance(country["area"], dict):
                    top_five.append((country["name"], country["area"]["miles"]))
            top_countries = sorted(top_five, key=lambda country: country[1], reverse=True)[:5]

            print("\nThe five largest countries in the world by area are: ")
            for country in top_countries:
                print(f"{country[0]}: {country[1]:,} square miles")
            
        elif choice == "4":
            top_populated = []
            for country in cleaned_countries:
                if isinstance(country["population"], int):
                    top_populated.append((country["name"], country["population"]))
            sorted_populated = sorted(top_populated, key=lambda country: country[1], reverse=True)[:5]

            print("\nThe five most populated countries in the world are: ")
            for country in sorted_populated:
                print(f"{country[0]}: {country[1]:,}")

        elif choice == "5":
            print("Thank you for exploring the world!")
            break

        else:
            print("That is not a valid choice. Try again.")

if __name__ == "__main__":
    cleaned_countries = main()
    explore(cleaned_countries)
