## Visualization

**Question:** Which world region has the most people?

**How to run:** `python visualize.py` (needs `matplotlib`, `requests` and the
`RESTCOUNTRIES_API_KEY` environment variable). It saves `population_by_region.png`.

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
