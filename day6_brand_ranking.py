
import pandas as pd
import os

# Load dataset
df = pd.read_csv("data/raw/videos_cleaned.csv")

# Convert columns to numeric
columns = ["views", "likes", "comments_count"]

for col in columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Calculate brand performance
brand_ranking = df.groupby("brand").agg(
    total_views=("views", "sum"),
    total_likes=("likes", "sum"),
    total_comments=("comments_count", "sum"),
    total_videos=("video_id", "count")
)

# Rank brands by total views
brand_ranking = brand_ranking.sort_values(
    by="total_views",
    ascending=False
)

print("BRAND POPULARITY RANKING")
print(brand_ranking)

# Save report
os.makedirs("data/processed", exist_ok=True)

brand_ranking.to_csv(
    "data/processed/brand_popularity_ranking.csv"
)

print("\nRanking saved successfully!")
