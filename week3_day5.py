
import pandas as pd
import os

# STEP 1: Load data
df = pd.read_csv("data/processed/weighted_video_scores.csv")

# Convert numeric columns
columns = [
    "views",
    "likes",
    "comments_count",
    "engagement_rate",
    "weighted_engagement_score"
]

for col in columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove rows without required values
df = df.dropna(subset=["views", "engagement_rate",
                       "weighted_engagement_score"])

# STEP 2: Top 10 videos by views
top_views = df.sort_values(
    by="views",
    ascending=False
).head(10)

print("\nTOP 10 VIDEOS BY VIEWS")
print(top_views[["brand", "title", "views"]])

# STEP 3: Top 3 videos from each brand
sorted_videos = df.sort_values(
    by=["brand", "views"],
    ascending=[True, False]
)

top_3_by_brand = sorted_videos.groupby("brand").head(3)

print("\nTOP 3 VIDEOS BY EACH BRAND")
print(top_3_by_brand[["brand", "title", "views"]])

# STEP 4: Top 10 videos by engagement rate
top_engagement = df.sort_values(
    by="engagement_rate",
    ascending=False
).head(10)

print("\nTOP 10 VIDEOS BY ENGAGEMENT RATE")
print(top_engagement[["brand", "title", "engagement_rate"]])

# STEP 5: Top 10 videos by weighted score
top_weighted = df.sort_values(
    by="weighted_engagement_score",
    ascending=False
).head(10)

print("\nTOP 10 VIDEOS BY WEIGHTED SCORE")
print(top_weighted[
    ["brand", "title", "weighted_engagement_score"]
])

# STEP 6: Save results
os.makedirs("data/processed", exist_ok=True)

top_views.to_csv(
    "data/processed/top_10_videos_by_views.csv",
    index=False
)

top_3_by_brand.to_csv(
    "data/processed/top_3_videos_by_brand.csv",
    index=False
)

top_engagement.to_csv(
    "data/processed/top_10_by_engagement.csv",
    index=False
)

top_weighted.to_csv(
    "data/processed/top_10_by_weighted_score.csv",
    index=False
)

print("\nWEEK 3 DAY 5 COMPLETED SUCCESSFULLY!")
