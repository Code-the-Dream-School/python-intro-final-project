"""
Week 10 — Core Program + CLI Tool

Everyone builds the same foundation this week.

Phase 1: Core Program

    Fetch data from a public API using requests
    Parse the JSON response into a list of dictionaries
    Handle errors with try/except blocks
    Organize all logic into clean, reusable functions

Phase 2: CLI Tool

Add a command-line interface that lets users interact with the data in real time:

    Accept user input (via input() prompts or command-line arguments)
    Display results in a readable, formatted way
    Include at least one meaningful interaction — for example, filter by a field, look up a specific record, or compare two results
"""



import os
import sys
import requests


URL = "https://api.restcountries.com/countries/v5"
FIELDS = "names.common,capitals,region,population"


def fetch_all_countries():
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")
    if not api_key:
        sys.exit("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")

    headers = {"Authorization": f"Bearer {api_key}"}
    all_objects = []
    offset = 0

    while True:
        try:
            response = requests.get(
                URL,
                headers=headers,
                params={"response_fields": FIELDS, "limit": 100, "offset": offset},
                timeout=10,
            )
        except requests.exceptions.RequestException as e:
            sys.exit(f"Error fetching countries: {e}")

        if response.status_code != 200:
            sys.exit(f"API returned status {response.status_code}: {response.text[:200]}")

        try:
            data = response.json()["data"]
            objects = data["objects"]
            meta = data["meta"]
        except (ValueError, KeyError, TypeError):
            sys.exit("Unexpected response format from the API.")

        all_objects.extend(objects)

        if not meta.get("more") or not objects:
            break
        offset += len(objects)

    return all_objects


def parse_countries(raw):
    """Turn the raw API objects into flat dicts: name, capital, region, population."""
    countries = []
    for item in raw:
        names = item.get("names", {})
        capitals = item.get("capitals") or []

        # Prefer the capital marked primary; otherwise use the first one
        capital = None
        for cap in capitals:
            if cap.get("attributes", {}).get("primary"):
                capital = cap.get("name")
                break
        if capital is None and capitals:
            capital = capitals[0].get("name")

        countries.append({
            "name": names.get("common") or names.get("official") or "Unknown",
            "capital": capital,
            "region": item.get("region"),
            "population": item.get("population"),
        })
    return countries


def format_country(c):
    capital = c["capital"] or "N/A"
    region = c["region"] or "N/A"
    pop = f"{c['population']:,}" if c["population"] is not None else "N/A"
    return f"{c['name']} — Capital: {capital} | Region: {region} | Population: {pop}"


def search_by_name(countries):
    term = input("Search: ").strip().lower()
    matches = [c for c in countries if term in c["name"].lower()]
    if not matches:
        print("No countries found.")
        return
    for c in matches:
        print(format_country(c))


def filter_by_region(countries):
    region = input("Region (e.g. Africa, Asia, Europe): ").strip().lower()
    matches = [c for c in countries if (c["region"] or "").lower() == region]
    if not matches:
        print("No countries found in that region.")
        return
    matches.sort(key=lambda c: c["population"] or 0, reverse=True)
    for c in matches:
        print(format_country(c))


def main():
    countries = parse_countries(fetch_all_countries())
    

    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Quit")
        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            search_by_name(countries)
        elif choice == "2":
            filter_by_region(countries)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()