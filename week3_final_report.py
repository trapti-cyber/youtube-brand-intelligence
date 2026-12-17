
import pandas as pd
import os

print("=" * 60)
print("YOUTUBE BRAND INTELLIGENCE PLATFORM")
print("WEEK 3 - FINAL BRAND PERFORMANCE REPORT")
print("=" * 60)

# STEP 1: Load engagement data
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

# STEP 3: Clean missing values and zero views
df = df.dropna(subset=columns)
df = df[df["views"] > 0]

# STEP 4: Create final brand report
brand_report = df.groupby("brand").agg(
    total_videos=("video_id", "count"),
    total_views=("views", "sum"),
    average_views=("views", "mean"),
    total_likes=("likes", "sum"),
    average_likes=("likes", "mean"),
    total_comments=("comments_count", "sum"),
    average_comments=("comments_count", "mean"),
    average_engagement_rate=("engagement_rate", "mean"),
    average_weighted_score=("weighted_engagement_score", "mean")
)

# STEP 5: Rank brands by engagement rate
brand_report = brand_report.sort_values(
    by="average_engagement_rate",
    ascending=False
)

print("\nFINAL BRAND PERFORMANCE REPORT")
print(brand_report.round(2))

# STEP 6: Find top brands
top_engagement_brand = brand_report[
    "average_engagement_rate"
].idxmax()

top_views_brand = brand_report[
    "total_views"
].idxmax()

top_weighted_brand = brand_report[
    "average_weighted_score"
].idxmax()

print("\nBUSINESS INSIGHTS")
print("-" * 40)

print("Highest engagement brand:", top_engagement_brand)
print("Highest total views brand:", top_views_brand)
print("Highest weighted score brand:", top_weighted_brand)

# STEP 7: Save final reports
os.makedirs("data/processed", exist_ok=True)

brand_report.to_csv(
    "data/processed/week3_final_brand_report.csv"
)

with open(
    "data/processed/week3_final_report.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("YOUTUBE BRAND INTELLIGENCE PLATFORM\n")
    file.write("WEEK 3 FINAL REPORT\n\n")

    file.write("BRAND PERFORMANCE REPORT\n")
    file.write(brand_report.round(2).to_string())

    file.write("\n\nBUSINESS INSIGHTS\n")
    file.write(
        f"\nHighest engagement brand: {top_engagement_brand}"
    )
    file.write(
        f"\nHighest total views brand: {top_views_brand}"
    )
    file.write(
        f"\nHighest weighted score brand: {top_weighted_brand}"
    )

print("\n" + "=" * 60)
print("WEEK 3 COMPLETED SUCCESSFULLY!")
print("Final reports saved in data/processed/")
print("=" * 60)

