# Task 1: Fetch trending stories from HackerNews and store in JSON

import requests
import os
import json
import time
from datetime import datetime

# API URLs
TOP_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"

# header to identify our program
headers = {"User-Agent": "TrendPulse/1.0"}

# categories with keywords (converted to lowercase for easy matching)
categories = {
    "technology": ["ai","software","tech","code","computer","data","cloud","api","gpu","llm"],
    "worldnews": ["war","government","country","president","election","climate","attack","global"],
    "sports": ["nfl","nba","fifa","sport","game","team","player","league","championship"],
    "science": ["research","study","space","physics","biology","discovery","nasa","genome"],
    "entertainment": ["movie","film","music","netflix","game","book","show","award","streaming"]
}

# function to assign category based on title keywords
def get_category(title):
    if not title:
        return None
    title = title.lower()

    for cat, words in categories.items():
        for w in words:
            if w in title:
                return cat
    return None


def main():
    print("Fetching top stories...")

    # get top story ids
    try:
        res = requests.get(TOP_URL, headers=headers)
        res.raise_for_status()
        story_ids = res.json()[:500]
    except Exception as e:
        print("Error fetching IDs:", e)
        return

    collected_data = []
    category_count = {c: 0 for c in categories}

    # loop through stories
    for sid in story_ids:
        try:
            res = requests.get(ITEM_URL.format(sid), headers=headers)
            res.raise_for_status()
            story = res.json()
        except:
            print("Failed:", sid)
            continue

        if not story:
            continue

        title = story.get("title", "")
        category = get_category(title)

        # skip if no category
        if not category:
            continue

        # allow more flexibility (max 30 per category)
        if category_count[category] >= 30:
            continue

        # create record
        record = {
            "post_id": story.get("id"),
            "title": title,
            "category": category,
            "score": story.get("score", 0),
            "num_comments": story.get("descendants", 0),
            "author": story.get("by"),
            "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }

        collected_data.append(record)
        category_count[category] += 1

        # sleep after finishing a category
        if category_count[category] == 30:
            time.sleep(2)

        # stop after collecting enough stories (guarantee >100)
        if sum(category_count.values()) >= 110:
            break

    # create data folder
    os.makedirs("data", exist_ok=True)

    # save JSON file
    filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"
    with open(filename, "w") as f:
        json.dump(collected_data, f, indent=4)

    print(f"Collected {len(collected_data)} stories. Saved to {filename}")


if __name__ == "__main__":
    main()