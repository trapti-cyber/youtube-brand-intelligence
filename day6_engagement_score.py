
import pandas as pd
import os

# Load dataset
df = pd.read_csv("data/raw/videos_cleaned.csv")

# Convert columns to numeric
columns = ["views", "likes", "comments_count"]

for col in columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Calculate brand metrics
brand_score = df.groupby("brand").agg(
    total_views=("views", "sum"),
    total_likes=("likes", "sum"),
    total_comments=("comments_count", "sum")
)

# Calculate engagement score
brand_score["engagement_score"] = (
    brand_score["total_likes"] +
    brand_score["total_comments"]
)

# Rank brands
brand_score = brand_score.sort_values(
    by="engagement_score",
    ascending=False
)

print("BRAND ENGAGEMENT SCORE")
print(brand_score)

# Save result
os.makedirs("data/processed", exist_ok=True)

brand_score.to_csv(
    "data/processed/brand_engagement_score.csv"
)

print("\nEngagement score saved successfully!")
