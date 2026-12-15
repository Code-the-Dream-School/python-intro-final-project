# REST API Country Exploration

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

The program asks the user which exploration route they'd like: 
1. View all countries
2. View all countries from maximum population to minimum population
3. Filter countries by region
4. Quit

The program asks the user which exploration route they'd like: 
1. View all countries
2. View all countries from maximum population to minimum population
3. Filter countries by region
4. Quit

## CLI Interactions

1. View all countries- the user can see all the countries and their data
2. View all countries from maximum population to minimum population- the user can view which countries are most populated to least
3. Filter countries by region- the user name see which countries are in the following region: Africa, Americas, Asia, Europe, Oceania, or Antarctic

## Visualization

I chose option A. The bar graph is a visual of the most populated region out of the following: Africa, Americas, Asia, Europe, Oceania, or Antarctic.The data shows the population of Africa, Americas, Asia, Europe, Oceania, and Antarctic in millions. I chose to use a bar chart because I wanted to compare numeric values across regional categories. The key takeaway from the visualization is that Asia has the highest combined population among the regions in the dataset, while Antarctica has the lowest. This demonstrates the significant differences in population distribution across the six regions.

Demo Link: https://www.loom.com/share/6e85e5191b7548158e5d36f2e29acdcb