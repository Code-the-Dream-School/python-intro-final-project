 # Open Library Book Search

Search a library of books by title or author to return title, author, first year published, and number of pages. It is sorted from greatest
number of pages to smallest number of pages.

## API
This project uses the [Open Library Search](https://openlibrary.org/developers/api) API.

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/Sarai-Zarate/python-intro-final-project
   cd python-intro-final-project
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate      # macOS/Linux
   # .venv\Scripts\activate       # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

```bash
python main.py
```

User has four options, 1)search by title, 2)search by author, 3)export last results to CSV 4)quit. When user selects either 1 or 2, they are prompted
to type the title or author. A result of up to 30 books will populate. After the search populates, the user can choose 3 as the next command to create the CSV.
The CSV is saved as a library_search with the date and time.

## CLI Interactions

- **Search by book title** — type part of a title or in full to get the top 30 best matches.
- **Search by author** — type an author's name to see a list of that author's books.
- **Sorted books**  — the list of books reports the longest books first. Books with page numbers unknown appear last with the word Unknown
- **Export results to CSV** - after a search is complete, there is an option to export resutls to a CSV. CSV saved with date and time

# Extension track
Data pipeline. Export the cleaned data to a well-structured CSV using csv.DictWriter

## Data Cleaning Decisions

I exported four fields to the CSV: title, author, first published year, and book length (the median page count). These are the same fields the search tool shows on screen, and together they are enough to identify and compare books. The Open Library API has many other fields, but I left them out so the file stays simple.

For missing values, I replaced empty data with the text "Unknown" instead of leaving a blank or using 0. A blank cell doesn't say whether the data is missing or was forgotten, and a 0 would make a book look like it has no pages and pull down any average. The word "Unknown" in a column where numbers are expected is clear for human reading, but if someone wanted to use my file in a program they wrote, they would have to account for it, because "Unknown" is not a number. 

## Data Cleaning Decisions

I exported four fields to the CSV: title, author, first published year, and book length (the median page count). These are the same fields the search tool shows on screen, and together they are enough to identify and compare books. The Open Library API has many other fields, but I left them out so the file stays simple.

For missing values, I replaced empty data with the text "Unknown" instead of leaving a blank or using 0. A blank cell doesn't say whether the data is missing or was forgotten, and a 0 would make a book look like it has no pages and would pull down any average. The word "Unknown" in a column where numbers are expected is clear for human readers, but if someone wanted to use my file in a program they wrote, they would have to account for it, because "Unknown" is not a number.

Two kinds of records are left out of the CSV. Books with no title are skipped, because an entry without a title cannot be identified. Duplicates are also removed, keeping the first copy. I wrote the program to ignore capitalization and extra spaces when comparing books because one book appeared three times in my search results with inconsistent capitalization. Books with the same title but different authors are kept, because they are different books. Books with differently worded titles, such as the two "Planter's Guide" entries, are also kept, so a real, different book is never deleted by mistake.

The API returns each book's authors as a list, and my program turns that list into one string, with the names separated by commas, because a CSV cell and a screen column can each hold only one value. For a book with more than one author, the CSV writer puts quotation marks around that string so the commas are not read as column breaks. A book with no authors gets an empty string, which is replaced with "Unknown" at export. The joining happens during cleaning, so the screen shows it too. The results shown on screen are the unfiltered search results, so every book the search returned is displayed. The CSV is the cleaned version of those results: missing values are replaced with "Unknown," untitled books are skipped, and duplicates are removed. These steps are applied only at export, so the on-screen results are unaffected. The screen sorts books by page count, while the CSV keeps the order the search returned them in.
