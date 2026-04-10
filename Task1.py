import json
from datetime import datetime
import requests
import os
import time

# API URLs
Topstory = "https://hacker-news.firebaseio.com/v0/topstories.json"
Indivisualstory = "https://hacker-news.firebaseio.com/v0/item/{id}.json"

# Header
headers = {"User-Agent": "TrendPulse/1.0"}

# Categories with keywords
category = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}

# store all stories
stories_collected = []

# function to assign category
def fetch_category(head):
    title = head.lower()
    for cat, keys in category.items():
        for key in keys:
            if key in title:
                return cat
    return None


# fetch top story ids
def fetch_story_id():
    try:
        response = requests.get(Topstory, headers=headers)
        response.raise_for_status()
        return response.json()[:500]
    except Exception as e:
        print("error fetching ids:", e)
        return []


# fetch single story
def story_detail(st_id):
    try:
        response = requests.get(Indivisualstory.format(id=st_id), headers=headers)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print("error in story:", st_id, e)
        return None


# ---------------- MAIN LOGIC ---------------- #

top_ids = fetch_story_id()

# count per category
count_cat = {}
for cat in category:
    count_cat[cat] = 0

# loop through categories
for cat in category:
    print("Collecting:", cat)

    for sid in top_ids:

        if count_cat[cat] == 25:
            break

        story = story_detail(sid)

        if story is None:
            continue

        title = story.get("title", "")
        cat_found = fetch_category(title)

        if cat_found == cat:

            data = {
                "post_id": story.get("id"),
                "title": title,
                "category": cat,
                "score": story.get("score", 0),
                "num_comments": story.get("descendants", 0),
                "author": story.get("by", "unknown"),
                "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            }

            stories_collected.append(data)
            count_cat[cat] += 1

    # sleep after each category
    time.sleep(2)


# create data folder
os.makedirs("data", exist_ok=True)

# filename with date
filename = "data/trends_" + datetime.now().strftime("%Y%m%d") + ".json"

# save file
with open(filename, "w", encoding="utf-8") as f:
    json.dump(stories_collected, f, indent=4)

# final output
print("Collected", len(stories_collected), "stories. Saved to", filename)