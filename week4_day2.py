
import pandas as pd
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

# Load original comments
df = pd.read_csv("data/raw/comments.csv")

# Create VADER analyzer
analyzer = SentimentIntensityAnalyzer()

# Calculate sentiment score
df["sentiment_score"] = df["comment_text"].apply(
    lambda text: analyzer.polarity_scores(str(text))["compound"]
)

# Classify sentiment
def classify_sentiment(score):

    if score >= 0.05:
        return "Positive"

    elif score <= -0.05:
        return "Negative"

    else:
        return "Neutral"

df["sentiment"] = df["sentiment_score"].apply(classify_sentiment)

# Display results
print("\nSENTIMENT ANALYSIS RESULTS")
print(df[["comment_text", "sentiment_score", "sentiment"]].head(10))

# Count each sentiment
print("\nSENTIMENT COUNTS")
print(df["sentiment"].value_counts())

# Save results
df.to_csv("data/raw/comments_with_sentiment.csv", index=False)

print("\nSentiment analysis completed!")
