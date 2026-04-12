# Task 3: Basic analysis using Pandas

import pandas as pd
import os

# load latest csv
folder = "data"
files = [f for f in os.listdir(folder) if f.endswith(".csv")]
latest_file = sorted(files)[-1]

df = pd.read_csv(os.path.join(folder, latest_file))

print("Data loaded successfully\n")

print("Total stories:", len(df))

print("\nStories per category:")
print(df["category"].value_counts())

print("\nAverage score per category:")
print(df.groupby("category")["score"].mean())

print("\nTop 5 stories:")
top = df.sort_values(by="score", ascending=False).head(5)
print(top[["title", "category", "score"]])