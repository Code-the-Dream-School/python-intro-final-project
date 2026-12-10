# Mike Zhang 

# Country Explorer

## Project Description

Country Explorer is a Python command-line program for looking up and comparing
countries. It fetches live country data from a public API, turns the JSON response
into a list of dictionaries (name, capital, region and population), and lets you
explore that list from an interactive menu. It can also save a chart of total
population by region. If the data can't be fetched (for example, a missing API key
or a network problem), it prints an error message and exits.

## API Used

[REST Countries](https://restcountries.com), version 5.

- **Endpoint:** `https://api.restcountries.com/countries/v5`
- **Authentication:** an API key, sent as a Bearer token and read from the
  `RESTCOUNTRIES_API_KEY` environment variable
- **Fields requested:** `names.common`, `capitals`, `region`, `population`
- **Pagination:** up to 100 countries per request, repeated until all are fetched

## Setup and Running

1. Install the libraries: `pip install requests matplotlib`
2. Set your API key:
   - macOS/Linux: `export RESTCOUNTRIES_API_KEY="your-key"`
   - Windows PowerShell: `$env:RESTCOUNTRIES_API_KEY="your-key"`
3. Run the program: `python main.py`

## CLI Interactions

The menu repeats until you quit. Searches ignore upper and lower case.

| Option | What you enter | What you get |
|---|---|---|
| 1. Search by name | All or part of a country name | Every matching country with its capital, region and population |
| 2. Filter by region | A region, such as `Africa`, `Asia` or `Europe` | The countries in that region, largest population first |
| 3. Compare two countries | Two full common names, such as `Japan` | Both countries' details, which has more people, and by how many |
| 4. Save population chart | Nothing | A PNG bar chart and the totals for each region |
| 5. Quit | Nothing | The program ends |

Invalid choices, empty entries and searches with no matches show a message
instead of crashing. Ctrl+C also exits cleanly.

## Extension Track

**Option A: Visualization**, using `matplotlib`.

## Visualization

**Question:** Which world region has the most people?

**How to create it:** Run the program and choose option 4. It saves
`population_by_region.png` and prints each region's total and share.

![Total population by world region](population_by_region.png)

**What it shows:** The total population of each region, found by adding up the
populations of the countries in it. Each bar is one region, sorted from largest
to smallest and labeled in millions.

**Main takeaway:** Asia has more than half of the world's population, far more
than any other region. Africa is a distant second, so the people in the world are
spread very unevenly across regions.

**Why a bar chart:** The goal is to compare one number across a few categories.
Bar lengths that start at zero make those differences easy to judge. The bars are
horizontal so the region names are easy to read. A pie chart would make the
smaller regions hard to compare, and a line chart would wrongly suggest a trend
over time.

## Video Demo

**Link:**  https://youtu.be/HFZjMx02QGc
