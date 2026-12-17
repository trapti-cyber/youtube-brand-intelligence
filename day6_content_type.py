import pandas as pd
import matplotlib.pyplot as plt
import os

# Load dataset
df = pd.read_csv("data/raw/videos_cleaned.csv")

# Check available video types
print("VIDEO TYPES IN DATASET:")
print(df["content_type"].value_counts())

# Compare video types by brand
content_comparison = pd.crosstab(
    df["brand"],
    df["content_type"]
)

print("\nVIDEO TYPE COMPARISON BY BRAND:")
print(content_comparison)

# Create output folder
os.makedirs("data/processed", exist_ok=True)

# Save comparison table
content_comparison.to_csv(
    "data/processed/content_type_comparison.csv"
)

# Create chart
content_comparison.plot(kind="bar", figsize=(9, 5))

plt.title("Video Type Comparison by Brand")
plt.xlabel("Brand")
plt.ylabel("Number of Videos")
plt.xticks(rotation=0)
plt.tight_layout()

plt.savefig(
    "data/processed/content_type_comparison.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
