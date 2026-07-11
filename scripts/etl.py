import json
import pandas as pd

with open("raw/trending.json", "r") as file:
    data = json.load(file)

rows = []

for item in data["items"]:
    rows.append({
        "video_id": item["id"],
        "title": item["snippet"]["title"],
        "channel": item["snippet"]["channelTitle"],
        "published_at": item["snippet"]["publishedAt"],
        "views": item["statistics"].get("viewCount", 0),
        "likes": item["statistics"].get("likeCount", 0),
        "comments": item["statistics"].get("commentCount", 0)
    })

df = pd.DataFrame(rows)

df.to_csv("processed/trending.csv", index=False)

print(df.head())
print("CSV file created successfully!")