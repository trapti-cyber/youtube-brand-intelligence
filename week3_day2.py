
import pandas as pd
import os

# STEP 1: Load video engagement data
df = pd.read_csv("data/processed/video_engagement.csv")

# STEP 2: Calculate engagement score
df["engagement_score"] = (
    df["likes"] + (df["comments_count"] * 2)
)

# STEP 3: Display video engagement scores
print("\nVIDEO ENGAGEMENT SCORES")
print(
    df[["brand", "title", "likes",
        "comments_count", "engagement_score"]].head(10)
)

# STEP 4: Calculate average score by brand
brand_scores = df.groupby("brand")["engagement_score"].mean()

print("\nAVERAGE ENGAGEMENT SCORE BY BRAND")
print(brand_scores.round(2))

# STEP 5: Rank brands
brand_ranking = brand_scores.sort_values(ascending=False)

print("\nBRAND SCORE RANKING")
print(brand_ranking.round(2))

# STEP 6: Save results
os.makedirs("data/processed", exist_ok=True)

df.to_csv(
    "data/processed/video_engagement_scores.csv",
    index=False
)

brand_ranking.to_csv(
    "data/processed/brand_score_ranking.csv"
)

print("\nDay 2 analysis completed successfully!")
