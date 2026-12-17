
import pandas as pd
import os

# Step 1: Load sentiment dataset
df = pd.read_csv("data/raw/comments_with_sentiment.csv")

# Step 2: Create output folder
os.makedirs("data/processed", exist_ok=True)

# Step 3: Overall sentiment count
sentiment_count = df["sentiment"].value_counts()

print("\n================================")
print("WEEK 4 - FINAL SENTIMENT REPORT")
print("================================")

print("\nTOTAL COMMENTS:", len(df))

print("\nOVERALL SENTIMENT COUNT")
print(sentiment_count)

# Step 4: Sentiment percentage
sentiment_percentage = (
    df["sentiment"].value_counts(normalize=True) * 100
)

print("\nOVERALL SENTIMENT PERCENTAGE")
print(sentiment_percentage.round(2))

# Step 5: Brand-wise sentiment
brand_sentiment = pd.crosstab(
    df["brand"],
    df["sentiment"]
)

print("\nBRAND-WISE SENTIMENT")
print(brand_sentiment)

# Step 6: Brand-wise sentiment percentage
brand_percentage = pd.crosstab(
    df["brand"],
    df["sentiment"],
    normalize="index"
) * 100

print("\nBRAND-WISE SENTIMENT PERCENTAGE")
print(brand_percentage.round(2))

# Step 7: Find highest positive brand
if "Positive" in brand_sentiment.columns:
    positive_brand = brand_sentiment["Positive"].idxmax()
    print("\nHighest positive comment count:", positive_brand)

# Step 8: Save reports
sentiment_count.to_csv(
    "data/processed/overall_sentiment_count.csv"
)

brand_sentiment.to_csv(
    "data/processed/brand_sentiment_report.csv"
)

brand_percentage.to_csv(
    "data/processed/brand_sentiment_percentage.csv"
)

# Save complete dataset
df.to_csv(
    "data/processed/final_sentiment_dataset.csv",
    index=False
)

print("\n================================")
print("WEEK 4 COMPLETED SUCCESSFULLY!")
print("Reports saved in data/processed/")
print("================================")
