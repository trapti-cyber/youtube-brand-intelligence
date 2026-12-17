
import pandas as pd

# Load YouTube comments
df = pd.read_csv("data/raw/comments.csv")

# Display first 5 comments
print("\nFIRST 5 COMMENTS")
print(df.head())

# Check dataset size
print("\nDATASET SHAPE")
print(df.shape)

# Check column names
print("\nCOLUMN NAMES")
print(df.columns)

# Check missing values
print("\nMISSING VALUES")
print(df.isnull().sum())

# Check data information
print("\nDATASET INFORMATION")
print(df.info())
import pandas as pd

df = pd.read_csv("data/raw/comments.csv")

print("COLUMNS:")
print(df.columns.tolist())

print("\nFIRST 5 COMMENTS:")
print(df.head())
import pandas as pd
import re

df = pd.read_csv("data/raw/comments.csv")

# Find the comment text column
possible_columns = ["comment_text", "text", "comment", "comments"]

text_column = next(
    (col for col in possible_columns if col in df.columns),
    None
)

if text_column is None:
    print("Comment column not found.")
    print("Available columns:", df.columns.tolist())

else:
    # Function to clean comments
    def clean_text(text):

        text = str(text)

        # Remove URLs
        text = re.sub(r"http\S+|www\S+", "", text)

        # Remove special characters and numbers
        text = re.sub(r"[^a-zA-Z\s]", "", text)

        # Remove extra spaces
        text = re.sub(r"\s+", " ", text)

        return text.strip().lower()

    # Apply cleaning
    df["cleaned_comment"] = df[text_column].apply(clean_text)

    print("\nORIGINAL COMMENTS:")
    print(df[text_column].head())

    print("\nCLEANED COMMENTS:")
    print(df["cleaned_comment"].head())

    # Save cleaned data
    df.to_csv("data/raw/cleaned_comments.csv", index=False)

    print("\nCleaned comments saved successfully!")
    import re

text = "NIKE    SHOES!!!"

text = text.lower()
text = re.sub(r"[^a-zA-Z\s]", "", text)
text = re.sub(r"\s+", " ", text).strip()

print(text)