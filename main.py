import requests
import csv
from datetime import datetime 

API_URL = "https://openlibrary.org/search.json"  

def fetch_books(search_type, search_text):
    """Fetch books from Open Library. Returns a list of book dicts, or an empty list on failure."""
    params = {"fields": "title,author_name,first_publish_year,number_of_pages_median","limit":30}
    params[search_type] = search_text
   
    try:
        response = requests.get(API_URL, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        return data.get("docs", [])
    except requests.exceptions.RequestException as e:
        print(f"Error: could not fetch data. {e}")
        return []


def clean_books(data):
    """Extract and transform the fields you need. Returns a list of dictionaries."""
    cleaned = []
    for book in data:
        authors = book.get("author_name", [])
        cleaned.append({
            "title": book.get("title") or "Untitled",
            "author": ", ".join(authors),
            "first_published": book.get("first_publish_year"),
            "book_length": book.get("number_of_pages_median")
        })
    return cleaned    


def show_books(results):
    """Print results to the terminal in a readable format."""
    print(f'\n{"Title":<30}   {"Author":<26}   {"First Published":<16}   {"Book Length":<16}')
    print("_" * 93)
    sorted_books = sorted(results, key=lambda book: book["book_length"] or 0, reverse=True)
    for book in sorted_books:
        year = book['first_published'] or 'Unknown'
        pages = book['book_length'] or 'Unknown'
        print(f"{book['title']:<30.30}   {book['author']:<26.26}   {year:<16}   {pages:<16}")

def is_valid(record):
    '''Returns True if the book has a valid title'''
    return record["title"] != "Untitled"


def remove_duplicates(records):
    '''New list with no duplicates'''      
    seen = set()
    unique = []
    for record in records:
        key = (" ".join(record["title"].lower().split()), " ".join(record["author"].lower().split()))
        if key not in seen:
            seen.add(key)
            unique.append(record)
    return unique  

def prepare_for_export(records):
    '''Return a new list with missing values replaced with Unknown'''
    prepared = []
    for record in records:
        new_record = {}
        for key, value in record.items():
            if value is None or value == "":
                new_record[key] = "Unknown"
            else:
                new_record[key] = value
        prepared.append(new_record)
    return prepared

def export_to_csv(records, filename):
    '''Write a list of book dictionaries to a CSV file'''
    with open(filename, 'w', newline='', encoding='utf-8') as file:
        writer = csv.DictWriter(file, fieldnames=['title', 'author','first_published','book_length'])
        writer.writeheader()
        writer.writerows(records)


def main():
    last_results = []
    while True:
        print()
        print('==== Open Library Search ====')
        print('1. Search by title')
        print('2. Search by author')
        print('3. Export last results to CSV')
        print('4. Exit')
        choice = input('Choose an option (1-4): ').strip()

        if choice == '1':
            search_type = 'title'
        elif choice == '2':
            search_type = 'author'
        elif choice == '3':
            if not last_results:
                print(f'Search for books first then export')
                continue
            timestamp = datetime.now().strftime('%Y-%m-%d_%H%M%S')
            filename = f'library_search_{timestamp}.csv'
            valid_books = [book for book in last_results if is_valid(book)]
            unique_books = remove_duplicates(valid_books)
            export_to_csv(prepare_for_export(unique_books), filename)
            print(f'Exported {len(unique_books)} books to {filename}')
            continue
        elif choice == '4':
            break
        else:
            print('Invalid choice. Please try again.')
            continue
        

        search_text = input('Search for: ').strip()
        if not search_text:
            print('Please enter something to search for. ')   
            continue 
            

        raw = fetch_books(search_type, search_text)
        if not raw:
            print("No books found")
            continue

    

        records = clean_books(raw)
        last_results = records
        show_books(records)


if __name__ == "__main__":
    main() 