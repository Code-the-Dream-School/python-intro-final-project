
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


def main():
    data = fetch_data(url, headers)

    if not data:
        return

    print("Successfully connected to the REST Countries API!")
    print("API response received.")


if __name__ == "__main__":
    main()
