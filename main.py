import requests

#pt one core program and cli
def get_pokemon_data(limit=20):
  url = f"https://pokeapi.co/api/v2/pokemon/{limit}"

  try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json()
    pokemon_list = []

    for pokemon in data["results"]:
      pokemon_list.append({
          "name": pokemon["name"],
          "url": pokemon["url"]
      })

    return pokemon_list

  except requests.exceptions.RequestException as e:
    print(f"Error: {e}")
    return []


#display all pokemon
def display_all_pokemon(pokemon_list):
  print("\n=== Pokedex ===")

  for pokemon in pokemon_list:
    print(pokemon["name"].title())

  print()

  #search pokemon
  def search_pokemon(pokemon_list):
    search_term = input("Search Pokemon: ").lower()

    found = False

    for pokemon in pokemon_list:
      if pokemon["name"] == search_term:
        print("\nPokemon Found!")
        print(f"Name: {pokemon["name"].title()}")
        print(f"URL: {pokemon["url"]}")
        found = True

    if not found:
        print("\nPokemon not found")
#full pokedex
def count_pokemon(pokemon_list):
  print(f"\nTotal Pokemon Caught: {len(pokemon_list)}")


#display
def display_menu():
  print("\n=== Pokedex Menu ===")
  print("1. All Pokemon")
  print("2. Search Pokemon")
  print("3. Pokemon Caught")
  print("4. Exit")

def main():
  pokemon_list = get_pokemon_data()

  if not pokemon_list:
    print("Unable to fetch Pokemon data. Exiting...")
    return

  while True:
    display_menu()

    choice = input("Enter your choice: ")

    if choice == "1":
      display_all_pokemon(pokemon_list)

    elif choice == "2":
      search_pokemon(pokemon_list)

    elif choice == "3":
      count_pokemon(pokemon_list)

    elif choice == "4":
      print("Exiting Pokedex. Goodbye!")
      break

    else:
        print("Invalid choice. Please try again.")

if __name__ == "__main__":
  main()







'''
API_URL = "https://your-api-url-here.com"  # Replace with your chosen API endpoint


def fetch_data():
    """Fetch data from the API. Returns the raw JSON response, or an empty list on failure."""
    try:
        response = requests.get(API_URL)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return []


def process_data(data):
    """Extract and transform the fields you need. Returns a list of dictionaries."""
    pass


def display_results(results):
    """Print results to the terminal in a readable format."""
    pass


def main():
    data = fetch_data()
    if not data:
        return

    records = process_data(data)
    display_results(records)


if __name__ == "__main__":
    main()
'''