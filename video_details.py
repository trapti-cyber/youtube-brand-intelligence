
import requests
import os
import csv
import json
from dotenv import load_dotenv

# Load API key
load_dotenv()
API_KEY = os.getenv("YOUTUBE_API_KEY")

# File paths
csv_path = "data/raw/videos.csv"
json_folder = "data/raw/api_responses"

os.makedirs(json_folder, exist_ok=True)

# Check whether videos.csv exists
if not os.path.exists(csv_path):
    print("videos.csv not found. Run main.py first.")
    exit()

# Read existing video data
with open(csv_path, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    videos = list(reader)
    fieldnames = reader.fieldnames

if not videos:
    print("No videos found in videos.csv.")
    exit()

# Extract video IDs
video_ids = [video["video_id"] for video in videos if video["video_id"]]

# YouTube Videos API URL
url = "https://www.googleapis.com/youtube/v3/videos"

# Store statistics
video_statistics = {}

# YouTube allows up to 50 IDs per request
for batch_number, start in enumerate(range(0, len(video_ids), 50), start=1):

    batch_ids = video_ids[start:start + 50]

    params = {
        "part": "statistics",
        "id": ",".join(batch_ids),
        "key": API_KEY
    }

    try:
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()

        data = response.json()

        # Save original JSON response
        json_path = f"{json_folder}/video_statistics_batch_{batch_number}.json"

        with open(json_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

        print(f"JSON batch {batch_number} saved!")

        # Extract statistics
        for item in data.get("items", []):

            video_id = item["id"]
            stats = item.get("statistics", {})

            video_statistics[video_id] = {
                "views": stats.get("viewCount", ""),
                "likes": stats.get("likeCount", ""),
                "comments_count": stats.get("commentCount", "")
            }

        print(f"Batch {batch_number} statistics extracted!")

    except requests.exceptions.RequestException as error:
        print("Request error:", error)

# Update existing CSV rows
for video in videos:

    video_id = video["video_id"]

    if video_id in video_statistics:
        video.update(video_statistics[video_id])

# Save updated CSV
with open(csv_path, "w", newline="", encoding="utf-8-sig") as file:

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(videos)

print("\nVideo statistics updated successfully!")
print("Total videos in CSV:", len(videos))
print("Videos with statistics:", len(video_statistics))
print("Updated CSV:", csv_path)
