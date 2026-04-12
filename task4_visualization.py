# Task 4: Visualize category distribution

import pandas as pd
import matplotlib.pyplot as plt
import os

# load latest csv
folder = "data"
files = [f for f in os.listdir(folder) if f.endswith(".csv")]
latest_file = sorted(files)[-1]

df = pd.read_csv(os.path.join(folder, latest_file))

# count categories
counts = df["category"].value_counts()

# plot
counts.plot(kind="bar")

plt.title("Number of Stories per Category")
plt.xlabel("Category")
plt.ylabel("Count")

plt.tight_layout()
plt.show()