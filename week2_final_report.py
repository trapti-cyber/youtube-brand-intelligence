
import pandas as pd
import os

# Load cleaned dataset
df = pd.read_csv("data/raw/videos_cleaned.csv")

print("WEEK 2 PROJECT REPORT")
print("=" * 40)

print("Total videos:", len(df))

print("\nVideos collected by brand:")
print(df["brand"].value_counts())

# Calculate average views
df["views"] = pd.to_numeric(df["views"], errors="coerce")

print("\nAverage views by brand:")
print(df.groupby("brand")["views"].mean().round(2))

# Calculate total views
print("\nTotal views by brand:")
print(df.groupby("brand")["views"].sum())

# Save report
os.makedirs("data/processed", exist_ok=True)

with open("data/processed/week2_final_report.txt", "w") as file:
    file.write("WEEK 2 PROJECT REPORT\n")
    file.write(f"Total videos: {len(df)}\n")
    file.write("\nVideos collected by brand:\n")
    file.write(df["brand"].value_counts().to_string())
    file.write("\n\nAverage views by brand:\n")
    file.write(
        df.groupby("brand")["views"].mean().round(2).to_string()
    )

print("\nFinal report saved successfully!")
