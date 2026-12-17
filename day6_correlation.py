
import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("data/raw/videos_cleaned.csv")

# Select numerical columns
columns = ["views", "likes", "comments_count"]

for col in columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Calculate correlation
correlation = df[columns].corr()

print("CORRELATION BETWEEN METRICS:")
print(correlation.round(2))

# Visualize correlation
plt.figure(figsize=(7, 5))

plt.imshow(correlation, cmap="coolwarm", vmin=-1, vmax=1)

plt.colorbar(label="Correlation")

plt.xticks(range(len(columns)), columns, rotation=20)
plt.yticks(range(len(columns)), columns)

# Display values inside chart
for i in range(len(columns)):
    for j in range(len(columns)):
        plt.text(
            j, i,
            round(correlation.iloc[i, j], 2),
            ha="center",
            va="center"
        )

plt.title("Correlation Between YouTube Metrics")
plt.tight_layout()
plt.savefig(
    "data/processed/correlation_analysis.png",
    dpi=300,
    bbox_inches="tight"
)
plt.show()
