import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ── 1. Load dataset ──────────────────────────────────────────────
df = pd.read_csv("Dataset_.csv")
total_restaurants = len(df)
print(f"Total Restaurants : {total_restaurants}\n")

# ── 2. Highest and lowest votes ───────────────────────────────────
top10_votes = df.nlargest(10, "Votes")[["Restaurant Name", "City", "Votes", "Aggregate rating"]]
bottom10_votes = df[df["Votes"] > 0].nsmallest(10, "Votes")[["Restaurant Name", "City", "Votes", "Aggregate rating"]]

print("=" * 65)
print("   TOP 10 RESTAURANTS BY VOTES")
print("=" * 65)
for _, row in top10_votes.iterrows():
    print(f"  {row['Restaurant Name']:<30} | Votes: {int(row['Votes']):>6} | Rating: {row['Aggregate rating']}")

print()
print("=" * 65)
print("   BOTTOM 10 RESTAURANTS BY VOTES (excluding 0)")
print("=" * 65)
for _, row in bottom10_votes.iterrows():
    print(f"  {row['Restaurant Name']:<30} | Votes: {int(row['Votes']):>6} | Rating: {row['Aggregate rating']}")

# ── 3. Correlation between votes and rating ───────────────────────
rated_df = df[df["Aggregate rating"] > 0]
correlation = rated_df["Votes"].corr(rated_df["Aggregate rating"]).round(4)

print()
print("=" * 55)
print("   CORRELATION: VOTES vs AGGREGATE RATING")
print("=" * 55)
print(f"  Pearson Correlation Coefficient : {correlation}")
if correlation > 0.5:
    strength = "Strong positive"
elif correlation > 0.3:
    strength = "Moderate positive"
elif correlation > 0:
    strength = "Weak positive"
else:
    strength = "Negative / No"
print(f"  Interpretation                  : {strength} correlation")
print(f"  → Restaurants with more votes tend to have "
      f"{'higher' if correlation > 0 else 'lower'} ratings.")
print("=" * 55)

# ── 4. Avg votes per rating range ────────────────────────────────
bins   = [0, 2, 3, 3.5, 4, 4.5, 5]
labels = ["1-2", "2-3", "3-3.5", "3.5-4", "4-4.5", "4.5-5"]
rated_df = rated_df.copy()
rated_df["Rating Range"] = pd.cut(rated_df["Aggregate rating"], bins=bins, labels=labels)
avg_votes_range = rated_df.groupby("Rating Range", observed=True)["Votes"].mean().round(0)

print()
print("=" * 45)
print("  AVG VOTES PER RATING RANGE")
print("=" * 45)
for rng, avg in avg_votes_range.items():
    print(f"  Rating {rng:<8} → Avg Votes: {int(avg):>5}")
print("=" * 45)

# ── 5. Visualization ──────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle("Level 3 – Task 2: Votes Analysis", fontsize=14, fontweight="bold", y=1.02)

# Chart 1: Scatter plot — Votes vs Rating
axes[0].scatter(rated_df["Votes"], rated_df["Aggregate rating"],
                alpha=0.3, s=8, color="#2a78d6")
z = np.polyfit(rated_df["Votes"], rated_df["Aggregate rating"], 1)
p = np.poly1d(z)
x_line = np.linspace(0, rated_df["Votes"].max(), 300)
axes[0].plot(x_line, p(x_line), color="#e63946", linewidth=2,
             label=f"Trend line (r = {correlation})")
axes[0].set_title("Votes vs Aggregate Rating (Correlation)", fontsize=12, fontweight="bold")
axes[0].set_xlabel("Number of Votes", fontsize=10)
axes[0].set_ylabel("Aggregate Rating", fontsize=10)
axes[0].set_xlim(0, 5000)  # zoom in — a few outliers go to 10934
axes[0].spines[["top", "right"]].set_visible(False)
axes[0].legend(fontsize=9)

# Chart 2: Avg votes per rating range (bar)
colors = plt.cm.RdYlGn([i / (len(avg_votes_range) - 1) for i in range(len(avg_votes_range))])
bars = axes[1].bar(avg_votes_range.index.astype(str), avg_votes_range.values,
                    color=colors, edgecolor="white")
axes[1].set_title("Average Votes per Rating Range", fontsize=12, fontweight="bold")
axes[1].set_xlabel("Rating Range", fontsize=10)
axes[1].set_ylabel("Average Votes", fontsize=10)
axes[1].spines[["top", "right"]].set_visible(False)
for bar in bars:
    axes[1].text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 10,
                 f"{int(bar.get_height())}", ha="center", va="bottom",
                 fontsize=9, fontweight="bold")

plt.tight_layout()
plt.savefig("level3_task2_votes_analysis.png", dpi=150, bbox_inches="tight")
plt.show()
print("\nChart saved → level3_task2_votes_analysis.png")
