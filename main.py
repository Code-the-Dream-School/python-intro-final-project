import requests
import os

api_url = "https://api.restcountries.com/countries/v5"
api_key = os.environ.get("rcs_key")

"""Fetch country data from the REST Countries API."""

def fetch_data():
    response = requests.get(api_url, headers = {
    "Authorization": f"Bearer {api_key}"
})
    response.raise_for_status()
    return response.json()

def main():
    data = fetch_data()
    print(data)
if __name__ == "__main__":
    main()