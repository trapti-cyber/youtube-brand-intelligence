import pandas as pd
import matplotlib.pyplot as plt
import os

# Load dataset
df = pd.read_csv("data/raw/videos_cleaned.csv")

# Convert views to numbers
df["views"] = pd.to_numeric(df["views"], errors="coerce")
df = df.dropna(subset=["views"])

# Calculate total views by brand
total_views = df.groupby("brand")["views"].sum()

print("TOTAL VIEWS BY BRAND")
print(total_views)

# Create folder
os.makedirs("data/processed", exist_ok=True)

# Create chart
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

