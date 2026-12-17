import os
from dotenv import load_dotenv
from googleapiclient.discovery import build

load_dotenv()
api_key = os.getenv("YOUTUBE_API_KEY")

youtube = build("youtube", "v3", developerKey=api_key)

request = youtube.search().list(
    part="snippet",
    q="Nike running shoes review",
    type="video",
    maxResults=3
)
response = request.execute()

for item in response["items"]:
    print(item["snippet"]["title"])
    