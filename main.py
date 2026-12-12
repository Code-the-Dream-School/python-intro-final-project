"""import the necessary libraries"""
import difflib
import requests
import os
import matplotlib.pyplot as plt

api_url = "https://api.restcountries.com/countries/v5"
api_key = os.environ.get("rcs_key")

"""Fetch country data from the REST Countries API."""

def fetch_data():
    if not api_key:
        print("API key is missing. Check your environment variable.")
        return []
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

"""Check the value and return a default message if it's None or empty."""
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

"""Inserts the available regions into a list, removes duplicates, and sorts them alphabetically. 
Used in the main menu after user selects option 2. """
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

"""Display the results of the country search or selection."""
def display_results(results):
    if not results:
        print("No results found.")
        return

    for country in results:
        print("\nCountry:", country["name"])
        print("Capital:", country["capital"])
        print("Region:", country["region"])
        if isinstance(country["population"], int):
            print("Population:", f"{country['population']:,}")  
        else: 
            print("Population:", country["population"])

        if isinstance(country["area"], dict):
            print("Area:",f"{country['area']['miles']:,}", "square miles")

        else:
            print("Area:", country["area"])

"""Main function to fetch and process country data."""
def main():
    raw_data = fetch_data()
    cleaned_countries = process_data(raw_data)
    return cleaned_countries

      
""" This is the actual code for Explore the World, beginnig with a border. 
This is a simple command-line interface for exploring 
country data."""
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

        choice = input("\nChoose your exploration: ").strip()

        if choice == "1":
            search = input("Enter a country name: ").strip().lower()

            if search == "":
                print("Please enter a country name.")
            else:
                matches = []

                for country in cleaned_countries:
                    if isinstance(country["name"], str) and search in country["name"].lower():
                        matches.append(country)
                if not matches: 
                    country_name = [
                        country["name"].lower() for country in cleaned_countries 
                        if isinstance(country["name"], str)
                    ]
                    suggestions = difflib.get_close_matches(
                        search, 
                        country_name, 
                        n=3, 
                        cutoff=0.6
                        )
                    for country in cleaned_countries: 
                        if country["name"].lower() in suggestions: 
                            matches.append(country)
                if matches:
                    display_results(matches)
                else:
                    print("No matching countries found.")

        elif choice == "2":
            regions = select_regions(cleaned_countries)
            display_regions(regions)
            while True:
                region_choice = input("\nEnter a region name: ").strip().lower()
                selected_region = None 

                for region in regions: 
                    if region_choice == region.lower():
                        selected_region = region
                        break

                if selected_region:
                    matches = []

                    for country in cleaned_countries:
                        if isinstance(country["region"], str) and country["region"].lower() == selected_region.lower():
                            matches.append(country)
                    display_results(matches)
                    break
                else:
                    print("Region not found. Please try again.")


        elif choice == "3":
            top_five = [] 
            for country in cleaned_countries:
                if isinstance(country["area"], dict):
                    top_five.append(country)
            top_countries = sorted(top_five, key=lambda country: country["area"]["miles"], reverse=True)[:5]

            print("\nThe five largest countries in the world by area are: ")
            display_results(top_countries)
                
        elif choice == "4":
            top_populated = []
            for country in cleaned_countries:
                if isinstance(country["population"], int):
                    top_populated.append(country)
            sorted_populated = sorted(top_populated, key=lambda country: country["population"], reverse=True)[:5]

            print("\nThe five most populated countries in the world are: ")
            display_results(sorted_populated)

        elif choice == "5":
            print("Thank you for exploring the world!")
            break

        else:
            print("That is not a valid choice. Try again.")

if __name__ == "__main__":
    cleaned_countries = main()
    explore(cleaned_countries)

#Extenstion A Plotting the populations by regions of the world using matplotlib

region_population = {}
region_count = {}


for country in cleaned_countries:
    region = country["region"]
    population = country["population"]

    if isinstance(region, str) and region != "Not available" and isinstance(population, int):
        if region in region_population:
            region_population[region] += population
        else:
            region_population[region] = population
    if region in region_count:
        region_count[region] += 1
    else:
        region_count[region] = 1

labels = list(region_population.keys())
values = list(region_population.values())
counts = [region_count[region] for region in labels]

bars = plt.bar(labels, values, color='green')

for bar, count in zip(bars, counts):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height(), 
        str(count),
        ha='center',
        va='bottom',
        color='black',
        fontweight='bold'
    )
plt.xticks(rotation=45, ha="right")  # Rotate x-axis labels for better readability
plt.xlabel("Region")
plt.ylabel("Population")
plt.title("Populations by World Regions")
plt.figtext(
    0.5, 0.01,
    "Numbers above each bar = Number of countries in that region",
    ha="center",
    fontsize=9
)
plt.tight_layout()
plt.savefig("World_populations.png")  # Save the chart as a PNG file
plt.show()




