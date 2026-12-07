# [Countries and their populations]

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


## API

This project uses the [REST Countries](https://api.restcountries.com/countries/v5) API.

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/zhangmike99/python-intro-final-project.git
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

Describe what happens when the program runs — what prompt(s) appear and what the user can do.

This is the menu that you will see.

=== Country Explorer ===
1. Search by name
2. Filter by region
3. Compare two countries
4. Quit

## CLI Interactions

Describe each interaction your CLI supports. For example:

- **Look up by name** — enter a name to see details for one specific record
- **Filter by region** — enter a region name to see all matching records
- **Compare two country** — enter two countries to see which country has the larger population and by how many people.
