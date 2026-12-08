"""import the necessary libraries"""

import requests
import os

api_url = "https://api.restcountries.com/countries/v5"
api_key = os.environ.get("rcs_key")

"""Fetch country data from the REST Countries API."""

def fetch_data():
    headers = {"Authorization": f"Bearer {api_key}"}
    params = {
        "response_fields": "names.common,capitals,region,population,area",
        "limit": 100,
    }
    try: 
        response = requests.get(api_url, headers=headers, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as e:
        print(f"Error fetching data: {e}")
        return {"data": {"objects": []}}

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
    country_list = data["data"]["objects"]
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

"""Main function to fetch and process country data."""
def main():
    raw_data = fetch_data()
    cleaned_countries = process_data(raw_data)
    return cleaned_countries

if __name__ == "__main__":
    cleaned_countries = main()


#test the code
    print(len(cleaned_countries))
    print(type(cleaned_countries))
    for country in cleaned_countries:
        print(f"Country: {country['name']}")
        print(f"  Capital: {country['capital']}")
        print(f"  Region: {country['region']}")
        print(f"  Population: {country['population']}")
        print(f"  Area: {country['area']['miles']} miles")
        print("-" * 30)