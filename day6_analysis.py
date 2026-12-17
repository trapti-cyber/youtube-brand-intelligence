
import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/raw/videos_cleaned.csv")

# Sort videos by views (highest first)
top_videos = df.sort_values(
    by="views",
    ascending=False
)

# Display top 5 videos
print("TOP 5 MOST VIEWED VIDEOS")

print(
    top_videos[
        ["brand", "title", "views"]
    ].head(5)
)
import pandas as pd

df = pd.read_csv("data/raw/videos_cleaned.csv")

# Convert views into numbers
df["views"] = pd.to_numeric(df["views"], errors="coerce")

# Remove rows with missing views
df = df.dropna(subset=["views"])

# Sort videos by brand and views
sorted_videos = df.sort_values(
    by=["brand", "views"],
    ascending=[True, False]
)

# Get top 3 videos for each brand
top_3_by_brand = sorted_videos.groupby("brand").head(3)

print("TOP 3 VIDEOS FOR EACH BRAND")

print(top_3_by_brand[
    ["brand", "title", "views"]
])
import pandas as pd

df = pd.read_csv("data/raw/videos_cleaned.csv")

df["views"] = pd.to_numeric(df["views"], errors="coerce")
df = df.dropna(subset=["views"])

# Rank videos within each brand
df["rank"] = df.groupby("brand")["views"].rank(
    method="dense",
    ascending=False
)

# Sort results
df = df.sort_values(by=["brand", "rank"])

print("BRAND-WISE VIDEO RANKING")

print(df[["brand", "title", "views", "rank"]])
import pandas as pd

df = pd.read_csv("data/raw/videos_cleaned.csv")

df["views"] = pd.to_numeric(df["views"], errors="coerce")
df = df.dropna(subset=["views"])

# Sort videos from highest to lowest views
df = df.sort_values(by="views", ascending=False)

# Get the most viewed video for each brand
top_video = df.groupby("brand").head(1)

print("MOST VIEWED VIDEO OF EACH BRAND")

print(top_video[["brand", "title", "views"]]) 
import pandas as pd
import os

df = pd.read_csv("data/raw/videos_cleaned.csv")

df["views"] = pd.to_numeric(df["views"], errors="coerce")
df = df.dropna(subset=["views"])

# Sort videos by views
df = df.sort_values(by="views", ascending=False)

# Select top 3 videos per brand
top_3_by_brand = df.groupby("brand").head(3)

# Create processed folder
os.makedirs("data/processed", exist_ok=True)

# Save results
top_3_by_brand.to_csv(
    "data/processed/top_videos_by_brand.csv",
    index=False
)

print("Top videos saved successfully!")
import pandas as pd

df = pd.read_csv("data/raw/videos_cleaned.csv")

df["views"] = pd.to_numeric(df["views"], errors="coerce")
df = df.dropna(subset=["views"])

# Sort videos from lowest to highest views
lowest_videos = df.sort_values(
    by="views",
    ascending=True
)

# Display bottom 5 videos
print("BOTTOM 5 VIDEOS")

print(
    lowest_videos[
        ["brand", "title", "views"]
    ].head(5)
)
import pandas as pd
import os

df = pd.read_csv("data/raw/videos_cleaned.csv")

df["views"] = pd.to_numeric(df["views"], errors="coerce")
df = df.dropna(subset=["views"])

# Find 5 lowest-viewed videos
lowest_videos = df.sort_values(
    by="views",
    ascending=True
).head(5)

# Create folder if it doesn't exist
os.makedirs("data/processed", exist_ok=True)

# Save results
lowest_videos.to_csv(
    "data/processed/lowest_videos.csv",
    index=False
)

print("Lowest-viewed videos saved successfully!")
print(lowest_videos[["brand", "title", "views"]])
import pandas as pd

df = pd.read_csv("data/raw/videos_cleaned.csv")

df["views"] = pd.to_numeric(df["views"], errors="coerce")
df = df.dropna(subset=["views"])

# Calculate average views
average_views = df["views"].mean()

print("Average views:", average_views)

# Find videos above average
above_average = df[df["views"] > average_views]

print("\nVideos with above-average views:")
print(above_average[["brand", "title", "views"]])

print("\nTotal above-average videos:", len(above_average))
import pandas as pd

df = pd.read_csv("data/raw/videos_cleaned.csv")

df["views"] = pd.to_numeric(df["views"], errors="coerce")
df = df.dropna(subset=["views"])

# Calculate total views for each brand
brand_views = df.groupby("brand")["views"].sum()

print("Total views by brand:")
print(brand_views)

# Find brand with highest total views
highest_brand = brand_views.idxmax()

print("\nBrand with highest total views:", highest_brand)
import pandas as pd

df = pd.read_csv("data/raw/videos_cleaned.csv")

df["views"] = pd.to_numeric(df["views"], errors="coerce")
df = df.dropna(subset=["views"])

# Calculate average views for each brand
average_views = df.groupby("brand")["views"].mean()

print("Average views by brand:")
print(average_views)

# Find brand with highest average views
best_brand = average_views.idxmax()

print("\nBrand with highest average views:", best_brand)
import pandas as pd

df = pd.read_csv("data/raw/videos_cleaned.csv")

df["comments_count"] = pd.to_numeric(
    df["comments_count"],
    errors="coerce"
)

df = df.dropna(subset=["comments_count"])

# Sort videos by comments
most_commented = df.sort_values(
    by="comments_count",
    ascending=False
)

# Display top 5
print("TOP 5 MOST COMMENTED VIDEOS")

print(
    most_commented[
        ["brand", "title", "comments_count"]
    ].head(5)
)
import pandas as pd

df = pd.read_csv("data/raw/videos_cleaned.csv")

# Convert columns to numeric
df["likes"] = pd.to_numeric(df["likes"], errors="coerce")
df["comments_count"] = pd.to_numeric(
    df["comments_count"], errors="coerce"
)

# Calculate average engagement for each brand
brand_engagement = df.groupby("brand")[
    ["likes", "comments_count"]
].mean()

print("BRAND ENGAGEMENT COMPARISON")
print(brand_engagement.round(2))

# Find the brand with highest average likes
best_likes = brand_engagement["likes"].idxmax()

# Find the brand with highest average comments
best_comments = brand_engagement["comments_count"].idxmax()

print("\nHighest average likes:", best_likes)
print("Highest average comments:", best_comments)
import pandas as pd

df = pd.read_csv("data/raw/videos_cleaned.csv")

# Convert columns into numbers
columns = ["views", "likes", "comments_count"]

for col in columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove rows with missing values or zero views
df = df.dropna(subset=columns)
df = df[df["views"] > 0]

# Calculate engagement rate
df["engagement_rate"] = (
    (df["likes"] + df["comments_count"]) / df["views"]
) * 100

# Calculate average engagement rate by brand
brand_engagement = df.groupby("brand")["engagement_rate"].mean()

print("AVERAGE ENGAGEMENT RATE BY BRAND")
print(brand_engagement.round(2))

# Find the best-performing brand
best_brand = brand_engagement.idxmax()

print("\nHighest engagement rate:", best_brand)
import pandas as pd
import os

df = pd.read_csv("data/raw/videos_cleaned.csv")

# Convert columns to numeric
columns = ["views", "likes", "comments_count"]

for col in columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove rows with missing values and zero views
df = df.dropna(subset=columns)
df = df[df["views"] > 0]

# Calculate engagement rate
df["engagement_rate"] = (
    (df["likes"] + df["comments_count"]) / df["views"]
) * 100

# Create brand performance report
brand_report = df.groupby("brand").agg(
    total_videos=("video_id", "count"),
    total_views=("views", "sum"),
    average_views=("views", "mean"),
    average_likes=("likes", "mean"),
    average_comments=("comments_count", "mean"),
    average_engagement_rate=("engagement_rate", "mean")
)

# Round decimal values
brand_report = brand_report.round(2)

print("COMPLETE BRAND PERFORMANCE REPORT")
print(brand_report)

# Save report
os.makedirs("data/processed", exist_ok=True)

brand_report.to_csv(
    "data/processed/brand_performance_report.csv"
)

print("\nBrand report saved successfully!")
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/raw/videos_cleaned.csv")

# Convert columns to numeric
columns = ["views", "likes", "comments_count"]

for col in columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Remove missing values and zero views
df = df.dropna(subset=columns)
df = df[df["views"] > 0]

# Calculate engagement rate
df["engagement_rate"] = (
    (df["likes"] + df["comments_count"]) / df["views"]
) * 100

# Calculate average engagement rate by brand
brand_engagement = df.groupby("brand")["engagement_rate"].mean()

# Create bar chart
plt.figure(figsize=(8, 5))
brand_engagement.plot(kind="bar")

plt.title("Average Engagement Rate by Brand")
plt.xlabel("Brand")
plt.ylabel("Engagement Rate (%)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
import pandas as pd
import matplotlib.pyplot as plt
import os

df = pd.read_csv("data/raw/videos_cleaned.csv")

df["views"] = pd.to_numeric(df["views"], errors="coerce")
df = df.dropna(subset=["views"])

# Calculate total views for each brand
total_views = df.groupby("brand")["views"].sum()

print("TOTAL VIEWS BY BRAND")
print(total_views)

# Create processed folder
os.makedirs("data/processed", exist_ok=True)

# Create bar chart
plt.figure(figsize=(8, 5))

total_views.plot(kind="bar")

plt.title("Total YouTube Views by Brand")
plt.xlabel("Brand")
plt.ylabel("Total Views")
plt.xticks(rotation=0)
plt.tight_layout()

# Save chart
plt.savefig(
    "data/processed/total_views_comparison.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()