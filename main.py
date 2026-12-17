
import requests
import os
import csv
import json
from datetime import datetime
from dotenv import load_dotenv

# Load API key
load_dotenv()
API_KEY = os.getenv("YOUTUBE_API_KEY")

if not API_KEY:
    print("API key not found. Check your .env file.")
    exit()

# YouTube Search API
url = "https://www.googleapis.com/youtube/v3/search"

# Brands to search
brands = ["Nike", "Adidas", "Puma", "ASICS"]

# Create folders
os.makedirs("data/raw/api_responses", exist_ok=True)

all_videos = []

for brand in brands:

    print(f"\nSearching videos for {brand}...")

    params = {
        "part": "snippet",
        "q": f"{brand} running shoes review",
        "type": "video",
        "maxResults": 10,
        "key": API_KEY
    }

    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()

        data = response.json()

        # Save original JSON response
        json_path = f"data/raw/api_responses/{brand.lower()}_videos.json"

        with open(json_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

        print(f"{brand} JSON saved!")

        # Extract video information
        for item in data.get("items", []):

            snippet = item["snippet"]
            video_id = item["id"]["videoId"]

            video = {
                "video_id": video_id,
                "brand": brand,
                "content_type": "review",
                "title": snippet.get("title", ""),
                "description": snippet.get("description", ""),
                "channel_id": snippet.get("channelId", ""),
                "channel_name": snippet.get("channelTitle", ""),
                "published_at": snippet.get("publishedAt", ""),
                "views": "",
                "likes": "",
                "comments_count": "",
                "video_url": f"https://www.youtube.com/watch?v={video_id}",
                "collection_date": datetime.now().strftime("%Y-%m-%d")
            }

            all_videos.append(video)

        print(f"{brand}: {len(data.get('items', []))} videos extracted!")

    except requests.exceptions.RequestException as error:
        print(f"Request error for {brand}: {error}")

# Save all videos in one CSV
if all_videos:

    csv_path = "data/raw/videos.csv"

    fieldnames = [
        "video_id",
        "brand",
        "content_type",
        "title",
        "description",
        "channel_id",
        "channel_name",
        "published_at",
        "views",
        "likes",
        "comments_count",
        "video_url",
        "collection_date"
    ]

    with open(csv_path, "w", newline="", encoding="utf-8-sig") as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_videos)

    print("\nAll videos saved successfully!")
    print("Total videos:", len(all_videos))
    print("CSV location:", csv_path)

else:
    print("No videos were collected.")
