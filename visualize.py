"""Option A: chart the answer to "Which world region has the most people?" """

import sys

import matplotlib
matplotlib.use("Agg")  # draw straight to a file, no window needed
import matplotlib.pyplot as plt

from main import fetch_all_countries, parse_countries

OUTPUT_FILE = "population_by_region.png"


def population_by_region(countries):
    """Total population per region, skipping entries missing either value."""
    totals = {}
    for c in countries:
        if c["region"] and c["population"] is not None:
            totals[c["region"]] = totals.get(c["region"], 0) + c["population"]
    return totals


def save_chart(totals, path=OUTPUT_FILE):
    """Save a horizontal bar chart, largest region on top."""
    # barh draws from the bottom up, so sort smallest first
    regions = sorted(totals, key=totals.get)
    millions = [totals[r] / 1_000_000 for r in regions]

    fig, ax = plt.subplots(figsize=(9, 5))
    bars = ax.barh(regions, millions, color="#2a78d6", height=0.6)
    ax.bar_label(bars, labels=[f"{m:,.0f}" if m >= 0.5 else "<1" for m in millions], padding=4)

    ax.set_title("Which world region has the most people?")
    ax.set_xlabel("Total population (millions)")
    ax.set_ylabel("Region")
    ax.xaxis.set_major_formatter("{x:,.0f}")
    ax.margins(x=0.1)  # room for the value labels
    ax.spines[["top", "right"]].set_visible(False)

    fig.tight_layout()
    fig.savefig(path, dpi=150)
    plt.close(fig)


def main():
    try:
        countries = parse_countries(fetch_all_countries())
    except RuntimeError as e:
        sys.exit(str(e))

    totals = population_by_region(countries)
    if not totals:
        sys.exit("No population data to chart.")

    save_chart(totals)

    # Print the numbers so the README's takeaway can be checked against them
    world = sum(totals.values())
    for region in sorted(totals, key=totals.get, reverse=True):
        share = totals[region] / world if world else 0
        print(f"{region}: {totals[region]:,} ({share:.1%})")
    print(f"Chart saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
