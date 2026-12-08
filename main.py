

import requests
import os
import json 

api_url = "https://api.restcountries.com/countries/v5"
api_key = os.environ.get("rcs_key")

"""Fetch country data from the REST Countries API."""

def fetch_data():
    headers = {"Authorization": f"Bearer {api_key}"}
    params = {
        "response_fields": "names.common,capitals,region,population,area",
        "limit": 100,
    }
    response = requests.get(api_url, headers=headers, params=params)
    response.raise_for_status()
    return response.json()

def main():
    data = fetch_data()
    print(data)
    return data 
if __name__ == "__main__":
    countries= main()

    country_list = countries["data"]["objects"]
    for c in country_list: 
        print(c["names"]["common"])