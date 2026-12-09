# REST Countries API

This program uses the data from REST Countries API to retrieve country information, such as, country name, capital, region, and population. The program processes the API response into a list of dictionaries and displays the information in a digestable format.

## API

This project uses the [REST Countries API](https://api.restcountries.com/countries/v5) API.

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
   ```

## Usage

```bash
python main.py
```

Describe what happens when the program runs — what prompt(s) appear and what the user can do.

The program asks the user which exploration route they'd like: 
1. View all countries
2. View all countries from maximum population to minimum population
3. Filter countries by region
4. Quit

## CLI Interactions

Describe each interaction your CLI supports. For example:

1. View all countries- the user can see all the countries and their data
2. View all countries from maximum population to minimum population- the user can view which countries are most populated to least
3. Filter countries by region- the user name see which countries are in the following region: Africa, Americas, Asia, Europe, Oceania, or Antarctic
