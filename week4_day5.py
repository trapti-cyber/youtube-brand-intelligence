
import pandas as pd
import re
import os

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.pipeline import Pipeline

# Step 1: Load sentiment-labeled comments
df = pd.read_csv("data/raw/comments_with_sentiment.csv")

# Step 2: Remove missing values
df = df.dropna(subset=["comment_text", "sentiment"])

# Step 3: Basic text cleaning
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r"http\S+|www\S+", "", text)
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()

df["cleaned_comment"] = df["comment_text"].apply(clean_text)

# Remove empty comments
df = df[df["cleaned_comment"] != ""]

# Step 4: Separate input and output
X = df["cleaned_comment"]
y = df["sentiment"]

# Step 5: Split training and testing data
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Training comments:", len(X_train))
print("Testing comments:", len(X_test))

# Step 6: Create Machine Learning pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer(max_features=500)),
    ("classifier", LogisticRegression(max_iter=1000))
])

# Step 7: Train model
model.fit(X_train, y_train)

# Step 8: Make predictions
predictions = model.predict(X_test)

# Step 9: Evaluate model
accuracy = accuracy_score(y_test, predictions)

print("\nMODEL ACCURACY:")
print(round(accuracy * 100, 2), "%")

print("\nCLASSIFICATION REPORT:")
print(classification_report(y_test, predictions, zero_division=0))

# Step 10: Save trained model
os.makedirs("models", exist_ok=True)

import joblib
joblib.dump(model, "models/sentiment_model.pkl")

print("\nModel trained and saved successfully!")
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay
import matplotlib.pyplot as plt

# Create confusion matrix
cm = confusion_matrix(
    y_test,
    predictions,
    labels=["Negative", "Neutral", "Positive"]
)

print("\nCONFUSION MATRIX")
print(cm)

# Visualize confusion matrix
display = ConfusionMatrixDisplay(
    confusion_matrix=cm,
    display_labels=["Negative", "Neutral", "Positive"]
)

display.plot(cmap="Blues")
plt.title("Sentiment Model Confusion Matrix")
plt.tight_layout()
plt.show()