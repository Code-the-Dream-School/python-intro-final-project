import matplotlib.pyplot as plt

def visualize_population(countries):
    labels = ["Africa", "Americas", "Asia", "Europe", "Oceania", "Antarctic"]
    values = []

    for region in labels:
        total = 0

        for country in countries:
            if country["region"] == region:
                total += country["population"]

        values.append(total / 1_000_000)

    plt.bar(labels, values)
    plt.xlabel("Region")
    plt.ylabel("Total Population (Millions)")
    plt.title("Total Population by Region")
    plt.savefig("population_by_region.png")
    plt.show()