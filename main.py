
import requests
import os


def fetch_countries():
    """Fetch country data from the REST Countries API."""

    api_key = os.environ.get("rcs_key")

    if not api_key:
        print("Error: API key not found.")
        return []

    url = "https://api.restcountries.com/countries/v5"

    headers = {
        "Authorization": f"Bearer {api_key}"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        data = response.json()

        return data["data"]["objects"]

    except requests.exceptions.RequestException as error:
        print(f"Connection error: {error}")
        return []

    except (ValueError, KeyError, TypeError) as error:
        print(f"Error processing data: {error}")
        return []
