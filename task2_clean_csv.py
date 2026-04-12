# Task 2: Convert JSON file into CSV format

import json
import csv
import os

# find latest json file automatically
folder = "data"
files = [f for f in os.listdir(folder) if f.endswith(".json")]
latest_file = sorted(files)[-1]

json_path = os.path.join(folder, latest_file)
csv_path = json_path.replace(".json", ".csv")

# load json
with open(json_path, "r") as f:
    data = json.load(f)

# define columns
columns = ["post_id", "title", "category", "score", "num_comments", "author", "collected_at"]

# write csv
with open(csv_path, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=columns)
    writer.writeheader()

    for item in data:
        writer.writerow({
            "post_id": item.get("post_id"),
            "title": item.get("title", "").strip(),
            "category": item.get("category"),
            "score": int(item.get("score", 0)),
            "num_comments": int(item.get("num_comments", 0)),
            "author": item.get("author"),
            "collected_at": item.get("collected_at")
        })

print("CSV file created:", csv_path)