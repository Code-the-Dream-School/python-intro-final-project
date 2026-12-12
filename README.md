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
   certifi==2026.11.20
charset-normalizer==3.5.3
contourpy==1.4.0
cycler==0.12.1
fonttools==4.69.1
idna==3.21
kiwisolver==1.5.1
matplotlib==3.11.2
numpy==2.5.5
packaging==26.4
pillow==13.0.0
pyparsing==3.3.3
python-dateutil==4.0.0
requests==2.34.2
tzdata==2026.6
urllib3==2.8.0

   ```

## Usage

```bash
python main.py
```

When the program runs, the user sees a title header for the program and is prompted to make a selection. User can select from four options. The fifth option exits the program. The first two options require further user input. Options 3 and 4 provide real-time data as specified when selected. 
## CLI Interactions

Describe each interaction your CLI supports.

Search for country by name: User types a name and gets details for all matching countries. Partial matches are returned. Spelling mistakes can retrieve matches up til specified limit. 
Explore a region: user is provided with the names of the regions available to search from. User types in the name and the api retrieves all countries + data for that region. 
View 5 top largest countries: this selection retrieves the 5 largest countries in the world sorted by area in descending order 
View top 5 most populated countries: this selection retrieves the top 5 countries with the world's largest population, sorted in descending order.
Option 5 exits the program 

Options 1-4 will return to the main menu for the next selection until user types "5"

## Visualization

Created a bar chart which depicts the populations by regions of the world. Created two dictionaries. One to store 
numeric value of total populations by regions of the world, the second to store the number of countries and/or territories of the regions. Population is depicted by the bllion. Chart is easy to interpret and gives a clear visualization of the variance in populatioms. 