
import pandas as pd
import os

# STEP 1: Load data
df = pd.read_csv("data/processed/weighted_video_scores.csv")

# STEP 2: Convert numeric columns
columns = [
    "views",
    "likes",
    "comments_count",
    "engagement_rate",
    "weighted_engagement_score"
]

for col in columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove rows with missing values
df = df.dropna(subset=columns)

# STEP 3: Compare brands
brand_comparison = df.groupby("brand").agg(
    total_videos=("video_id", "count"),
    total_views=("views", "sum"),
    average_views=("views", "mean"),
    total_likes=("likes", "sum"),
    total_comments=("comments_count", "sum"),
    average_engagement_rate=("engagement_rate", "mean"),
    average_weighted_score=("weighted_engagement_score", "mean")
)

print("\nBRAND COMPARISON")
print("=" * 60)
print(brand_comparison.round(2))

# STEP 4: Find the best brand in each metric
print("\nBUSINESS INSIGHTS")
print("=" * 60)

print(
    "Highest total views:",
    brand_comparison["total_views"].idxmax()
)

print(
    "Highest average views:",
    brand_comparison["average_views"].idxmax()
)

print(
    "Highest engagement rate:",
    brand_comparison["average_engagement_rate"].idxmax()
)

print(
    "Highest weighted score:",
    brand_comparison["average_weighted_score"].idxmax()
)

print(
    "Highest total comments:",
    brand_comparison["total_comments"].idxmax()
)

# STEP 5: Rank brands by engagement rate
engagement_ranking = brand_comparison.sort_values(
    by="average_engagement_rate",
    ascending=False
)

print("\nENGAGEMENT RANKING")
print(engagement_ranking[["average_engagement_rate"]].round(2))

# STEP 6: Save reports
os.makedirs("data/processed", exist_ok=True)

brand_comparison.to_csv(
    "data/processed/week3_brand_comparison.csv"
)

engagement_ranking.to_csv(
    "data/processed/week3_engagement_ranking.csv"
)

print("\nWEEK 3 DAY 6 COMPLETED SUCCESSFULLY!")
