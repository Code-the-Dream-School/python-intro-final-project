import os
import requests

BASE_URL = "https://api.restcountries.com/countries/v5"


def fetch_countries(region):
    """
    Fetch countries from a region.
    Returns raw JSON data or None if an error occurs.
    """
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")

    headers = {
        "Authorization": f"Bearer {api_key}"
    }

    url = f"{BASE_URL}/region/{region}"

    try:
        response = requests.get(url, headers=headers, timeout=10)

        response.raise_for_status()

        return response.json()

    except requests.exceptions.HTTPError:
        print("Error: API returned a bad status code.")
    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the API.")
    except requests.exceptions.Timeout:
        print("Error: Request timed out.")
    except requests.exceptions.RequestException as e:
        print(f"Unexpected error: {e}")

    return None


def process_countries(data):
    """
    Convert API data into a list of dictionaries.
    """
    countries = []

    if not data:
        return countries

    objects = data.get("data", {}).get("objects", [])

    for country in objects:
        countries.append({
            "name": country.get("name"),
            "capital": country.get("capital"),
            "region": country.get("region"),
            "population": country.get("population"),
            "area": country.get("area")
        })

    return countries

def display_countries(countries):
    """
    Display countries in a readable format.
    """

    if not countries:
        print("No countries found.")
        return

    print("\nResults:\n")

    for country in countries:
        print(
            f"{country['name']} — "
                        f"Capital: {country['capital']} | "
                        f"Region: {country['region']} | "
                        f"Population: {country['population']:,}"
        )


def main():
    print("=== Country Lookup Tool ===")

    region = input(
        "Enter a region (Africa, Americas, Asia, Europe, Oceania): "
    ).strip()

    valid_regions = [
        "africa",
        "americas",
        "asia",
        "europe",
        "oceania"
    ]

    if region.lower() not in valid_regions:
        print("Invalid region entered.")
        return

    raw_data = fetch_countries(region)

    countries = process_countries(raw_data)

    display_countries(countries)


if __name__ == "__main__":
    main()