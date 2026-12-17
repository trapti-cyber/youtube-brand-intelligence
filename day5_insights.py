
import pandas as pd
import os

# STEP 1: Load cleaned dataset
df = pd.read_csv("data/raw/videos_cleaned.csv")

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)


# STEP 2: Convert columns into numeric values
numeric_columns = ["views", "likes", "comments_count"]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")


# STEP 3: Average views by brand
average_views = df.groupby("brand")["views"].mean()

print("\nAverage Views by Brand:")
print(average_views)

highest_brand = average_views.idxmax()

print("Brand with highest average views:", highest_brand)


# STEP 4: Total views by brand
total_views = df.groupby("brand")["views"].sum()

print("\nTotal Views by Brand:")
print(total_views)

popular_brand = total_views.idxmax()

print("Brand with highest total views:", popular_brand)


# STEP 5: Average engagement by brand
engagement = df.groupby("brand")[["likes", "comments_count"]].mean()

print("\nAverage Engagement by Brand:")
print(engagement)


# STEP 6: Highest average likes and comments
highest_likes = engagement["likes"].idxmax()
highest_comments = engagement["comments_count"].idxmax()

print("\nHighest average likes:", highest_likes)
print("Highest average comments:", highest_comments)


# STEP 7: Calculate engagement rate
df["engagement_rate"] = (
    (df["likes"] + df["comments_count"])
    / df["views"]
) * 100

print("\nEngagement Rate:")
print(df[["brand", "views", "likes",
          "comments_count", "engagement_rate"]].head())


# STEP 8: Average engagement rate by brand
brand_engagement = df.groupby("brand")["engagement_rate"].mean()

print("\nAverage Engagement Rate by Brand:")
print(brand_engagement)

best_brand = brand_engagement.idxmax()

print("Highest Engagement Brand:", best_brand)


# STEP 9: Brand performance summary
brand_summary = df.groupby("brand").agg({
    "views": "mean",
    "likes": "mean",
    "comments_count": "mean",
    "engagement_rate": "mean"
})

print("\nBrand Performance Summary:")
print(brand_summary.round(2))


# STEP 10: Create folder automatically
os.makedirs("data/processed", exist_ok=True)


# STEP 11: Save analysis results
brand_summary.to_csv("data/processed/brand_summary.csv")

print("\nBrand analysis saved successfully!")
print("All Day 5 analysis completed!")
