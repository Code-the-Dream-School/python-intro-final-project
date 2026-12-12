import matplotlib.pyplot as plt
labels = ["Category A", "Category B", "Category C", "Category D"]
values = [42, 78, 31, 55]

plt.bar(labels, values)
plt.xlabel("Category")
plt.ylabel("Count")
plt.title("Sample Bar Chart")
plt.tight_layout()
plt.savefig("sample_bar_chart.png")  # Save the chart as a PNG file
plt.show()
