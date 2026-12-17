
import pandas as pd

# Load sentiment results
df = pd.read_csv("data/raw/comments_with_sentiment.csv")

# Count sentiment by brand
sentiment_count = pd.crosstab(
    df["brand"],
    df["sentiment"]
)

print("\nSENTIMENT COUNT BY BRAND")
print(sentiment_count)

# Calculate sentiment percentage by brand
sentiment_percentage = pd.crosstab(
    df["brand"],
    df["sentiment"],
    normalize="index"
) * 100

print("\nSENTIMENT PERCENTAGE BY BRAND")
print(sentiment_percentage.round(2))

# Find positive comments by brand
positive_comments = sentiment_count["Positive"]

print("\nPOSITIVE COMMENTS BY BRAND")
print(positive_comments)

# Find brand with highest positive comments
best_brand = positive_comments.idxmax()

print("\nBrand with highest positive comments:", best_brand)

# Save results
sentiment_count.to_csv(
    "data/processed/sentiment_count_by_brand.csv"
)

sentiment_percentage.to_csv(
    "data/processed/sentiment_percentage_by_brand.csv"
)

print("\nDay 3 analysis completed!")
