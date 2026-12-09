# Title: EXPLORE THE WORLD

An interactive program using Rest Countries through which the user can either search for information through two choices, or retrieve real-time data from the given options.
## API

This project uses the API key as an environment variable named rcs_key in PowerShell via os.environment.get(“rcs_key”) in Python

## Installation

1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/python-intro-final-project.git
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
   use the following Python libs: 
   import difflib 
   import requests
   import os   
   ```

## Usage

```bash
python main.py
```

When the program runs, the user sees a title header for the program and is prompted to make a selection. User can select from four options. The fifth option exits the program. The first two options require further user input. Options 3 and 4 provide real-time data as specified when selected. 
## CLI Interactions

Describe each interaction your CLI supports. For example:

Search for country by name: User types a name and gets details for all matching countries. Partial matches are returned. Spelling mistakes will not retrieve possible matches
Explore a region: user is provided with the names of the regions available to search from. User types in the name and the api retrieves all countries + data for that region. 
View 5 top largest countries: this selection retrieves the 5 largest countries in the world sorted by area in descending order 
View top 5 most populated countries: this selection retrieves the top 5 countries with the world's largest population, sorted in descending order. 
Option 5 exits the program 

Options 1-4 will return to the main menu for the next selection until user types "5"