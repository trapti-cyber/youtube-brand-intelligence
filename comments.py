
import requests
import os
import csv
import json
from dotenv import load_dotenv

# Load API key
load_dotenv()
API_KEY = os.getenv("YOUTUBE_API_KEY")

if not API_KEY:
    print("API key not found. Check your .env file.")
    exit()

# File paths
videos_csv = "data/raw/videos.csv"
comments_csv = "data/raw/comments.csv"
json_folder = "data/raw/api_responses/comments"

os.makedirs(json_folder, exist_ok=True)

# Check videos.csv
if not os.path.exists(videos_csv):
    print("videos.csv not found. Run main.py first.")
    exit()

# Read video information
with open(videos_csv, "r", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)
    videos = list(reader)

if not videos:
    print("No videos found.")
    exit()

# YouTube Comments API
url = "https://www.googleapis.com/youtube/v3/commentThreads"

all_comments = []
seen_comment_ids = set()

# Process every video
for video_number, video in enumerate(videos, start=1):

    video_id = video["video_id"]
    brand = video["brand"]

    print(f"\nVideo {video_number}/{len(videos)}")
    print(f"Brand: {brand}")
    print(f"Video ID: {video_id}")

    next_page_token = None
    page_number = 1

    while True:

        params = {
            "part": "snippet",
            "videoId": video_id,
            "maxResults": 100,
            "textFormat": "plainText",
            "key": API_KEY
        }

        if next_page_token:
            params["pageToken"] = next_page_token

        try:
            response = requests.get(
                url,
                params=params,
                timeout=30
            )

            response.raise_for_status()
            data = response.json()

            # Save original JSON response
            json_path = (
                f"{json_folder}/{video_id}_page_{page_number}.json"
            )

            with open(json_path, "w", encoding="utf-8") as file:
                json.dump(data, file, indent=4, ensure_ascii=False)

            print(f"JSON page {page_number} saved!")

            # Extract comments
            for item in data.get("items", []):

                comment_data = item["snippet"]["topLevelComment"]
                comment_snippet = comment_data["snippet"]

                comment_id = comment_data["id"]

                # Avoid duplicate comments
                if comment_id in seen_comment_ids:
                    continue

                seen_comment_ids.add(comment_id)

                comment = {
                    "comment_id": comment_id,
                    "video_id": video_id,
                    "brand": brand,
                    "comment_text": comment_snippet.get("textDisplay", ""),
                    "published_at": comment_snippet.get("publishedAt", ""),
                    "like_count": comment_snippet.get("likeCount", 0),
                    "sentiment": "",
                    "sentiment_score": "",
                    "product_topic": ""
                }

                all_comments.append(comment)

            print(f"Page {page_number} extracted!")

            # Check for another page
            next_page_token = data.get("nextPageToken")

            if not next_page_token:
                break

            page_number += 1

        except requests.exceptions.RequestException as error:
            print(f"Could not collect comments for {video_id}: {error}")
            break

        except ValueError as error:
            print(f"JSON error for {video_id}: {error}")
            break

    print(f"Comments collected for {video_id} so far: {len(all_comments)}")


# Save all comments into one CSV
if all_comments:

    fieldnames = [
        "comment_id",
        "video_id",
        "brand",
        "comment_text",
        "published_at",
        "like_count",
        "sentiment",
        "sentiment_score",
        "product_topic"
    ]

    with open(
        comments_csv,
        "w",
        newline="",
        encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(all_comments)

    print("\nAll comments saved successfully!")
    print("Total videos processed:", len(videos))
    print("Total comments collected:", len(all_comments))
    print("CSV location:", comments_csv)

else:
    print("\nNo comments were collected.")

