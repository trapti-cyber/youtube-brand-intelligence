
import pandas as pd
import matplotlib.pyplot as plt
import os

# Load cleaned dataset
df = pd.read_csv("data/raw/videos_cleaned.csv")

# Convert views to numbers
df["views"] = pd.to_numeric(df["views"], errors="coerce")
df = df.dropna(subset=["views"])

# Calculate average views per brand
average_views = df.groupby("brand")["views"].mean()

print("AVERAGE VIEWS BY BRAND")
print(average_views.round(2))

# Find brand with highest average
best_brand = average_views.idxmax()
print("\nHighest average views:", best_brand)

# Create output folder
os.makedirs("data/processed", exist_ok=True)

# Create chart
plt.figure(figsize=(8, 5))
average_views.plot(kind="bar")

plt.title("Average YouTube Views per Video by Brand")
plt.xlabel("Brand")
plt.ylabel("Average Views")
plt.xticks(rotation=0)
plt.tight_layout()

# Save chart
plt.savefig(
    "data/processed/average_views_comparison.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
