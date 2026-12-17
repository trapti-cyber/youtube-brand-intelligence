
import pandas as pd
import os

# STEP 1: Load project data
df = pd.read_csv("data/processed/video_engagement.csv")

# STEP 2: Calculate weighted engagement score
df["weighted_engagement_score"] = (
    (df["likes"] + (df["comments_count"] * 2))
    / df["views"]
) * 100

# STEP 3: Display video-level scores
print("\nWEIGHTED ENGAGEMENT SCORE BY VIDEO")
print(
    df[["brand", "title", "views", "likes",
        "comments_count", "weighted_engagement_score"]].head(10)
)

# STEP 4: Calculate average weighted score by brand
brand_scores = df.groupby("brand")[
    "weighted_engagement_score"
].mean()

print("\nAVERAGE WEIGHTED SCORE BY BRAND")
print(brand_scores.round(2))

# STEP 5: Rank brands
brand_ranking = brand_scores.sort_values(
    ascending=False
)

print("\nWEIGHTED BRAND RANKING")
print(brand_ranking.round(2))

# STEP 6: Find the highest scoring brand
best_brand = brand_ranking.idxmax()

print("\nTOP BRAND:", best_brand)

# STEP 7: Save results
os.makedirs("data/processed", exist_ok=True)

df.to_csv(
    "data/processed/weighted_video_scores.csv",
    index=False
)

brand_ranking.to_csv(
    "data/processed/weighted_brand_ranking.csv"
)

print("\nDay 4 completed successfully!")
