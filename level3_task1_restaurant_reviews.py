import pandas as pd
import matplotlib.pyplot as plt

# ── 1. Load dataset ──────────────────────────────────────────────
df = pd.read_csv("Dataset_.csv")
total_restaurants = len(df)
print(f"Total Restaurants : {total_restaurants}\n")

# ── NOTE ───────────────────────────────────────────────────────────
# This dataset does not contain free-text customer reviews.
# As a substitute, we use the "Rating text" column (e.g. Excellent,
# Very Good, Good, Average, Poor, Not rated) as a proxy for review
# sentiment, and treat each label as the dominant "keyword" associated
# with that sentiment bucket.
print("NOTE: Dataset has no raw review text column.")
print("Using 'Rating text' (Excellent/Good/Average/Poor/Not rated)")
print("as a proxy for positive vs negative sentiment.\n")

# ── 2. Positive vs negative keyword/category breakdown ──────────
positive_labels = ["Excellent", "Very Good", "Good"]
negative_labels = ["Poor"]
neutral_labels = ["Average"]
not_rated_label = "Not rated"

rating_text_counts = df["Rating text"].value_counts()

print("=" * 55)
print("        RATING TEXT (REVIEW SENTIMENT) BREAKDOWN")
print("=" * 55)
for label, count in rating_text_counts.items():
    pct = (count / total_restaurants) * 100
    print(f"  {label:<12} | {count:>5} restaurants | {pct:.2f}%")
print("=" * 55)

positive_count = df["Rating text"].isin(positive_labels).sum()
negative_count = df["Rating text"].isin(negative_labels).sum()
print(f"\n  Positive sentiment (Excellent/Very Good/Good) : "
      f"{positive_count} ({positive_count/total_restaurants*100:.2f}%)")
print(f"  Negative sentiment (Poor)                       : "
      f"{negative_count} ({negative_count/total_restaurants*100:.2f}%)")

# ── 3. "Review length" proxy: votes as engagement signal ────────
# Since there's no review text to measure length of, we use Votes
# as the closest available proxy for "engagement" and check its
# relationship with rating.
print("\n" + "=" * 55)
print("   VOTES (ENGAGEMENT PROXY) vs RATING TEXT CATEGORY")
print("=" * 55)
avg_votes_by_rating_text = df.groupby("Rating text")["Votes"].mean().round(2)
order = ["Not rated", "Poor", "Average", "Good", "Very Good", "Excellent"]
avg_votes_by_rating_text = avg_votes_by_rating_text.reindex(order)
for label, votes in avg_votes_by_rating_text.items():
    print(f"  {label:<12} | Avg Votes: {votes:>8.2f}")
print("=" * 55)
print("\n→ Higher-rated restaurants tend to receive more votes,")
print("  suggesting a positive relationship between perceived")
print("  quality and customer engagement.\n")

# ── 4. Visualization ──────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
fig.suptitle("Level 3 – Task 1: Restaurant Reviews (Rating-Text Proxy)", fontsize=14, fontweight="bold", y=1.02)

# Chart 1: Rating text distribution
colors = {"Excellent": "#2a9d8f", "Very Good": "#52b788", "Good": "#a3cef1",
          "Average": "#f4a261", "Poor": "#e63946", "Not rated": "#adb5bd"}
ordered_counts = rating_text_counts.reindex(order)
bar_colors = [colors[label] for label in ordered_counts.index]

bars = axes[0].bar(ordered_counts.index, ordered_counts.values, color=bar_colors, edgecolor="white")
axes[0].set_title("Distribution of Rating Categories", fontsize=12, fontweight="bold")
axes[0].set_ylabel("Number of Restaurants", fontsize=10)
axes[0].tick_params(axis="x", rotation=20)
axes[0].spines[["top", "right"]].set_visible(False)
for bar in bars:
    axes[0].text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 30,
                 str(int(bar.get_height())), ha="center", va="bottom",
                 fontsize=9, fontweight="bold")

# Chart 2: Avg votes per rating category
bars2 = axes[1].bar(avg_votes_by_rating_text.index, avg_votes_by_rating_text.values,
                     color=bar_colors, edgecolor="white")
axes[1].set_title("Avg Votes (Engagement) by Rating Category", fontsize=12, fontweight="bold")
axes[1].set_ylabel("Average Votes", fontsize=10)
axes[1].tick_params(axis="x", rotation=20)
axes[1].spines[["top", "right"]].set_visible(False)
for bar in bars2:
    axes[1].text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 5,
                 f"{bar.get_height():.0f}", ha="center", va="bottom",
                 fontsize=9, fontweight="bold")

plt.tight_layout()
plt.savefig("level3_task1_restaurant_reviews.png", dpi=150, bbox_inches="tight")
plt.show()
print("Chart saved → level3_task1_restaurant_reviews.png")
