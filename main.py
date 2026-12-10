"""
Week 10 — Core Program + CLI Tool (revised)

Phase 1: Core Program
    - Fetch data from a public API using requests
    - Parse the JSON response into a list of dictionaries
    - Handle errors with try/except blocks
    - Organize all logic into clean, reusable functions

Phase 2: CLI Tool
    - Interactive menu using input()
    - Search by name, filter by region, compare two countries
"""

import os
import sys
import requests


URL = "https://api.restcountries.com/countries/v5"
FIELDS = "names.common,capitals,region,population"


# ---------- Phase 1: core program ----------

def fetch_all_countries():
    """Fetch every country from the API, following pagination.

    Raises RuntimeError on any problem so callers decide how to handle it.
    """
    api_key = os.environ.get("RESTCOUNTRIES_API_KEY")
    if not api_key:
        raise RuntimeError("No API key found. Set RESTCOUNTRIES_API_KEY and try again.")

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
            raise RuntimeError(f"Error fetching countries: {e}") from e

        if response.status_code != 200:
            raise RuntimeError(
                f"API returned status {response.status_code}: {response.text[:200]}"
            )

        try:
            data = response.json()["data"]
            objects = data["objects"]
            meta = data["meta"]
        except (ValueError, KeyError, TypeError) as e:
            raise RuntimeError("Unexpected response format from the API.") from e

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


# ---------- Phase 2: CLI tool ----------

def format_country(c):
    capital = c["capital"] or "N/A"
    region = c["region"] or "N/A"
    pop = f"{c['population']:,}" if c["population"] is not None else "N/A"
    return f"{c['name']} — Capital: {capital} | Region: {region} | Population: {pop}"


def find_exact(countries, name):
    """Return the country whose name matches exactly (case-insensitive), or None."""
    name = name.strip().lower()
    for c in countries:
        if c["name"].lower() == name:
            return c
    return None


def search_by_name(countries):
    term = input("Search: ").strip().lower()
    if not term:
        print("Please enter a search term.")
        return
    matches = [c for c in countries if term in c["name"].lower()]
    if not matches:
        print("No countries found.")
        return
    for c in matches:
        print(format_country(c))


def filter_by_region(countries):
    region = input("Region (e.g. Africa, Asia, Europe): ").strip().lower()
    if not region:
        print("Please enter a region.")
        return
    matches = [c for c in countries if (c["region"] or "").lower() == region]
    if not matches:
        print("No countries found in that region.")
        return
    matches.sort(key=lambda c: c["population"] or 0, reverse=True)
    for c in matches:
        print(format_country(c))


def compare_countries(countries):
    a = find_exact(countries, input("First country: "))
    b = find_exact(countries, input("Second country: "))
    if not a or not b:
        print("Couldn't find both countries. Use the full common name, e.g. 'Japan'.")
        return

    print(format_country(a))
    print(format_country(b))

    pop_a = a["population"] or 0
    pop_b = b["population"] or 0
    if pop_a == pop_b:
        print("Both countries have the same population.")
    else:
        bigger, smaller = (a, b) if pop_a > pop_b else (b, a)
        diff = abs(pop_a - pop_b)
        print(f"{bigger['name']} has the larger population, by {diff:,} people "
              f"over {smaller['name']}.")


def run_menu(countries):
    while True:
        print("\n=== Country Explorer ===")
        print("1. Search by name")
        print("2. Filter by region")
        print("3. Compare two countries")
        print("4. Quit")
        choice = input("Choose an option (1-4): ").strip()

        if choice == "1":
            search_by_name(countries)
        elif choice == "2":
            filter_by_region(countries)
        elif choice == "3":
            compare_countries(countries)
        elif choice == "4":
            break
        else:
            print("Please enter 1, 2, 3, or 4.")


def main():
    try:
        countries = parse_countries(fetch_all_countries())
    except RuntimeError as e:
        sys.exit(str(e))

    try:
        run_menu(countries)
    except (KeyboardInterrupt, EOFError):
        print()  # move to a fresh line after ^C / ^D
    print("Goodbye!")


if __name__ == "__main__":
    main()
