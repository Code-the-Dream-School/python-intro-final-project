
import requests
import os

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


def main():
    data = fetch_data(url, headers)

    if not data:
        return

    countries = process_data(data)

    print(f"Successfully processed {len(countries)} countries.")
    print(countries[0])


if __name__ == "__main__":
    main()
