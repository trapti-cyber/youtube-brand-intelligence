
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer

# Load cleaned comments
df = pd.read_csv("data/raw/cleaned_comments.csv")

# Remove empty comments
df = df.dropna(subset=["cleaned_comment"])

# Create TF-IDF vectorizer
vectorizer = TfidfVectorizer(max_features=100)

# Convert comments into numerical features
tfidf_matrix = vectorizer.fit_transform(
    df["cleaned_comment"].astype(str)
)

# Get vocabulary
words = vectorizer.get_feature_names_out()

print("\nIMPORTANT WORDS")
print(words)

print("\nTF-IDF MATRIX SHAPE")
print(tfidf_matrix.shape)

# Display first 5 comments as numerical features
tfidf_df = pd.DataFrame(
    tfidf_matrix[:5].toarray(),
    columns=words
)

print("\nTF-IDF NUMERICAL DATA")
print(tfidf_df)

# Save numerical data
tfidf_df.to_csv(
    "data/processed/tfidf_sample.csv",
    index=False
)

print("\nTF-IDF completed successfully!")
