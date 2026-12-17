import pandas as pd

df = pd.read_csv("data/raw/videos.csv")

print(df.head())
print(df["brand"])
print(df[["brand", "title", "views", "likes"]])
sorted_videos = df.sort_values(
    by="views",
    ascending=False
)

print(sorted_videos[["brand", "title", "views"]].head())
nike_videos = df[df["brand"] == "Nike"]

print(nike_videos)
adidas_videos = df[df["brand"] == "Adidas"]

print(adidas_videos)
popular_videos = df[df["views"] > 10000]

print(popular_videos)
result = df[
    (df["brand"] == "Nike") &
    (df["views"] > 10000)
]

print(result)
print("Total matching videos:", len(result))
import pandas as pd

df = pd.read_csv("data/raw/videos.csv")

result = df[
    (df["brand"] == "Nike") &
    (df["views"] > 10000)
]

print(result)
(df["brand"] == "Nike") & (df["views"] > 10000)
print("Total matching videos:", len(result))
brand_count = df.groupby("brand").size()

print(brand_count)
average_views = df.groupby("brand")["views"].mean()

print(average_views)
total_views = df.groupby("brand")["views"].sum()

print(total_views)
print(df.isnull())
print(df.isnull().sum())
print("Total missing values:", df.isnull().sum().sum())
clean_df = df.dropna()
df["brand"] = df["brand"].str.strip()
df["brand"] = df["brand"].str.title()
df["title"] = df["title"].str.strip()
print(df["views"].isnull().sum())
df.to_csv("data/raw/videos_cleaned.csv", index=False)
print("Missing values in all columns:")
print(df.isnull().sum())
missing_likes = df[df["likes"].isnull()]

print("Videos with missing likes:")
print(missing_likes[["video_id", "brand", "title", "likes"]])
df["description"] = df["description"].fillna("No description available")
df["description"] = df["description"].fillna("No description available")

print("Missing descriptions:", df["description"].isnull().sum())
import pandas as pd

df = pd.read_csv("data/raw/videos.csv")

print("Rows before cleaning:", len(df))

df = df.drop_duplicates(subset=["video_id"])

print("Rows after cleaning:", len(df))
print("\nColumn data types:")
print(df.dtypes)
import pandas as pd

df = pd.read_csv("data/raw/videos.csv")

brand_counts = df["brand"].value_counts()

print("Videos per brand:")
print(brand_counts)
import pandas as pd

df = pd.read_csv("data/raw/videos.csv")

average_views = df.groupby("brand")["views"].mean()

print("Average views by brand:")
print(average_views)
import pandas as pd

df = pd.read_csv("data/raw/videos.csv")

total_views = df.groupby("brand")["views"].sum()

print("Total views by brand:")
print(total_views)
import pandas as pd

df = pd.read_csv("data/raw/videos.csv")

average_views = df.groupby("brand")["views"].mean()

ranking = average_views.sort_values(ascending=False)

print("Brand ranking by average views:")
print(ranking)
import pandas as pd

# Step 1: Load raw dataset
df = pd.read_csv("data/raw/videos.csv")

# Step 2: Check rows before cleaning
print("Before cleaning:", len(df))

# Step 3: Remove duplicate video IDs
df = df.drop_duplicates(subset=["video_id"])

# Step 4: Check rows after cleaning
print("After cleaning:", len(df))

# Step 5: Check column data types
print("\nData types:")
print(df.dtypes)
import pandas as pd

df = pd.read_csv("data/raw/videos.csv")

print("Column data types:")
print(df.dtypes)

print("\nViews data type:")
print(df["views"].dtype)
import pandas as pd

df = pd.read_csv("data/raw/videos.csv")

# Check original data type
print("Before conversion:")
print(df["views"].dtype)

# Convert views into numeric values
df["views"] = pd.to_numeric(df["views"], errors="coerce")

# Check new data type
print("\nAfter conversion:")
print(df["views"].dtype)
import pandas as pd

df = pd.read_csv("data/raw/videos.csv")

# Remove extra spaces from brand names
df["brand"] = df["brand"].str.strip()

# Remove extra spaces from video titles
df["title"] = df["title"].str.strip()

print("Available brands:")
print(df["brand"].unique())

print("\nFirst five video titles:")
print(df["title"].head())
import pandas as pd

df = pd.read_csv("data/raw/videos.csv")

# Remove extra spaces
df["brand"] = df["brand"].str.strip()

# Convert brand names to lowercase
df["brand"] = df["brand"].str.lower()

print("Standardized brand names:")
print(df["brand"].unique())

print("\nBrand counts:")
print(df["brand"].value_counts())
import pandas as pd

# Step 1: Load raw dataset
df = pd.read_csv("data/raw/videos.csv")

# Step 2: Remove duplicate video IDs
df = df.drop_duplicates(subset=["video_id"])

# Step 3: Clean brand names
df["brand"] = df["brand"].str.strip().str.lower()

# Step 4: Clean video titles
df["title"] = df["title"].str.strip()

# Step 5: Convert views into numeric values
df["views"] = pd.to_numeric(df["views"], errors="coerce")

# Step 6: Save cleaned dataset
df.to_csv("data/raw/videos_cleaned.csv", index=False)

print("Cleaned dataset saved successfully!")
print("Total records:", len(df))
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/raw/videos_cleaned.csv")

# Display first five records
print(df.head())

# Check dataset size
print("\nDataset shape:")
print(df.shape)
print("\nVideos per brand:")
print(df["brand"].value_counts())
print("\nAverage views by brand:")
print(df.groupby("brand")["views"].mean())
print("\nTotal views by brand:")
print(df.groupby("brand")["views"].sum())
import pandas as pd

df = pd.read_csv("data/raw/videos_cleaned.csv")

# Sort videos by views (highest first)
top_videos = df.sort_values(
    by="views",
    ascending=False
)

# Display top 5 videos
print("Top 5 most viewed videos:")
print(top_videos[["brand", "title", "views"]].head())
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("data/raw/videos_cleaned.csv")

# Calculate average views
average_views = df.groupby("brand")["views"].mean()

# Create bar chart
average_views.plot(kind="bar")

# Add title and labels
plt.title("Average Views by Brand")
plt.xlabel("Brand")
plt.ylabel("Average Views")

# Display chart
plt.show()
import pandas as pd
import matplotlib.pyplot as plt

# Load cleaned dataset
df = pd.read_csv("data/raw/videos_cleaned.csv")

# Calculate total views by brand
total_views = df.groupby("brand")["views"].sum()

# Create bar chart
total_views.plot(kind="bar")

# Add title and labels
plt.title("Total Views by Brand")
plt.xlabel("Brand")
plt.ylabel("Total Views")

# Display chart
plt.tight_layout()
plt.show()
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/raw/videos_cleaned.csv")

video_count = df["brand"].value_counts()

video_count.plot(kind="bar")

plt.title("Number of Videos by Brand")
plt.xlabel("Brand")
plt.ylabel("Number of Videos")

plt.tight_layout()
plt.show()