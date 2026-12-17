import pandas as pd
import os

print("=" * 50)
print("WEEK 3 - DAY 1: ENGAGEMENT ANALYSIS")
print("=" * 50)

# STEP 1: Load cleaned YouTube data
df = pd.read_csv("data/raw/videos_cleaned.csv")

print("\nTotal videos:", len(df))

# STEP 2: Convert columns into numeric values
columns = ["views", "likes", "comments_count"]

for col in columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# STEP 3: Remove missing values
df = df.dropna(subset=columns)

# Remove videos with zero views
df = df[df["views"] > 0]

# STEP 4: Calculate engagement rate for every video
df["engagement_rate"] = (
    (df["likes"] + df["comments_count"])
    / df["views"]
) * 100

print("\n1. VIDEO ENGAGEMENT RATE")
print(
    df[["brand", "title", "views", "likes",
        "comments_count", "engagement_rate"]].head(10)
)

# STEP 5: Calculate average engagement rate by brand
brand_engagement = df.groupby("brand")["engagement_rate"].mean()

print("\n2. AVERAGE ENGAGEMENT BY BRAND")
print(brand_engagement.round(2))

# STEP 6: Rank brands from highest to lowest
brand_ranking = brand_engagement.sort_values(
    ascending=False
)

print("\n3. BRAND ENGAGEMENT RANKING")
print(brand_ranking.round(2))

# STEP 7: Find the highest engagement brand
best_brand = brand_ranking.idxmax()

print("\n4. HIGHEST ENGAGEMENT BRAND:", best_brand)

# STEP 8: Create processed folder
os.makedirs("data/processed", exist_ok=True)

# STEP 9: Save video engagement data
df.to_csv(
    "data/processed/video_engagement.csv",
    index=False
)

# STEP 10: Save brand ranking
brand_ranking.to_csv(
    "data/processed/brand_engagement_ranking.csv"
)

print("\n" + "=" * 50)
print("WEEK 3 DAY 1 COMPLETED SUCCESSFULLY!")
print("=" * 50)
print("Files saved successfully!")
