
import pandas as pd
import matplotlib.pyplot as plt

# 1. Load cleaned dataset
df = pd.read_csv("data/raw/videos_cleaned.csv")

# Convert columns into numeric values
for col in ["views", "likes", "comments_count"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)
print(df.head())


# 2. Average Views by Brand
average_views = df.groupby("brand")["views"].mean()

average_views.plot(kind="bar")
plt.title("Average Views by Brand")
plt.xlabel("Brand")
plt.ylabel("Average Views")
plt.tight_layout()
plt.show()


# 3. Total Views by Brand
total_views = df.groupby("brand")["views"].sum()

total_views.plot(kind="bar")
plt.title("Total Views by Brand")
plt.xlabel("Brand")
plt.ylabel("Total Views")
plt.tight_layout()
plt.show()


# 4. Number of Videos by Brand
video_count = df["brand"].value_counts()

video_count.plot(kind="bar")
plt.title("Number of Videos by Brand")
plt.xlabel("Brand")
plt.ylabel("Number of Videos")
plt.tight_layout()
plt.show()


# 5. Average Likes by Brand
average_likes = df.groupby("brand")["likes"].mean()

average_likes.plot(kind="bar")
plt.title("Average Likes by Brand")
plt.xlabel("Brand")
plt.ylabel("Average Likes")
plt.tight_layout()
plt.show()


# 6. Average Comments by Brand
average_comments = df.groupby("brand")["comments_count"].mean()

average_comments.plot(kind="bar")
plt.title("Average Comments by Brand")
plt.xlabel("Brand")
plt.ylabel("Average Comments")
plt.tight_layout()
plt.show()


# 7. Views vs Likes (Scatter Plot)
scatter_data = df.dropna(subset=["views", "likes"])

plt.scatter(scatter_data["views"], scatter_data["likes"])
plt.title("Views vs Likes")
plt.xlabel("Views")
plt.ylabel("Likes")
plt.tight_layout()
plt.show()


# 8. Views Distribution by Brand (Box Plot)
box_data = df.dropna(subset=["views"])

box_data.boxplot(column="views", by="brand", figsize=(10, 6))
plt.title("Views Distribution by Brand")
plt.suptitle("")
plt.xlabel("Brand")
plt.ylabel("Views")
plt.tight_layout()
plt.show()


print("All 7 EDA visualizations completed!")
