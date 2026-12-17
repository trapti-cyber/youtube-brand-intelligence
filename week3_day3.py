
import pandas as pd
import os

# STEP 1: Load engagement data
df = pd.read_csv("data/processed/video_engagement.csv")

# STEP 2: Calculate engagement score
df["engagement_score"] = (
    df["likes"] + (df["comments_count"] * 2)
)

# STEP 3: Create brand performance report
brand_report = df.groupby("brand").agg(
    total_videos=("video_id", "count"),
    total_views=("views", "sum"),
    average_views=("views", "mean"),
    total_likes=("likes", "sum"),
    total_comments=("comments_count", "sum"),
    average_engagement_rate=("engagement_rate", "mean"),
    average_engagement_score=("engagement_score", "mean")
)

# STEP 4: Sort brands by total views
brand_report = brand_report.sort_values(
    by="total_views",
    ascending=False
)

# STEP 5: Display report
print("\nBRAND PERFORMANCE REPORT")
print("=" * 60)
print(brand_report.round(2))

# STEP 6: Find top brand by total views
best_brand = brand_report["total_views"].idxmax()

print("\nBrand with highest total views:", best_brand)

# STEP 7: Save report
os.makedirs("data/processed", exist_ok=True)

brand_report.to_csv(
    "data/processed/brand_performance_week3.csv"
)

print("\nBrand performance report saved successfully!")
