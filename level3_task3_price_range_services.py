import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# ── 1. Load dataset ──────────────────────────────────────────────
df = pd.read_csv("Dataset_.csv")
total_restaurants = len(df)
print(f"Total Restaurants : {total_restaurants}\n")

price_labels = {1: "1 (Cheap)", 2: "2 (Moderate)", 3: "3 (Expensive)", 4: "4 (Very Expensive)"}

# ── 2. Online Delivery vs Price Range ────────────────────────────
delivery_pct = (
    df.groupby("Price range")["Has Online delivery"]
    .apply(lambda x: (x == "Yes").sum() / len(x) * 100)
    .round(2)
)

print("=" * 60)
print("   ONLINE DELIVERY AVAILABILITY BY PRICE RANGE")
print("=" * 60)
for price, pct in delivery_pct.items():
    label = price_labels[price]
    bar = "█" * int(pct / 2)
    print(f"  Price {label:<22} | {pct:>6.2f}%  {bar}")
print("=" * 60)

# ── 3. Table Booking vs Price Range ──────────────────────────────
booking_pct = (
    df.groupby("Price range")["Has Table booking"]
    .apply(lambda x: (x == "Yes").sum() / len(x) * 100)
    .round(2)
)

print()
print("=" * 60)
print("   TABLE BOOKING AVAILABILITY BY PRICE RANGE")
print("=" * 60)
for price, pct in booking_pct.items():
    label = price_labels[price]
    bar = "█" * int(pct / 2)
    print(f"  Price {label:<22} | {pct:>6.2f}%  {bar}")
print("=" * 60)

# ── 4. Key insights ───────────────────────────────────────────────
print()
print("=" * 60)
print("   KEY INSIGHTS")
print("=" * 60)
max_delivery = delivery_pct.idxmax()
max_booking  = booking_pct.idxmax()
print(f"  Online Delivery   : Price range {max_delivery} has highest "
      f"adoption ({delivery_pct[max_delivery]:.2f}%)")
print(f"  Table Booking     : Price range {max_booking} has highest "
      f"adoption ({booking_pct[max_booking]:.2f}%)")
print()
print("  → Cheaper restaurants (Price 1 & 2) dominate online delivery")
print("  → Expensive restaurants (Price 3 & 4) prefer table bookings")
print("=" * 60)

# ── 5. Combined stats per price range ─────────────────────────────
print()
print("=" * 70)
print("   COMBINED STATS: ONLINE DELIVERY & TABLE BOOKING BY PRICE RANGE")
print("=" * 70)
for price in sorted(df["Price range"].unique()):
    sub = df[df["Price range"] == price]
    d_pct = (sub["Has Online delivery"] == "Yes").sum() / len(sub) * 100
    b_pct = (sub["Has Table booking"] == "Yes").sum() / len(sub) * 100
    label = price_labels[price]
    print(f"  Price {label:<22} | Online Delivery: {d_pct:>5.2f}% | Table Booking: {b_pct:>5.2f}%")
print("=" * 70)

# ── 6. Visualization ──────────────────────────────────────────────
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle("Level 3 – Task 3: Price Range vs Online Delivery & Table Booking",
             fontsize=13, fontweight="bold", y=1.02)

x = np.arange(len(delivery_pct))
width = 0.35
price_tick_labels = [price_labels[p] for p in sorted(df["Price range"].unique())]

# Chart 1: Grouped bar — delivery vs booking side by side
bars1 = axes[0].bar(x - width/2, delivery_pct.values, width,
                     label="Online Delivery", color="#2a78d6", edgecolor="white")
bars2 = axes[0].bar(x + width/2, booking_pct.values, width,
                     label="Table Booking", color="#f4a261", edgecolor="white")
axes[0].set_title("% Restaurants Offering Services by Price Range", fontsize=11, fontweight="bold")
axes[0].set_xlabel("Price Range", fontsize=10)
axes[0].set_ylabel("% of Restaurants", fontsize=10)
axes[0].set_xticks(x)
axes[0].set_xticklabels(price_tick_labels, rotation=15, fontsize=8)
axes[0].spines[["top", "right"]].set_visible(False)
axes[0].legend(fontsize=9)
for bar in list(bars1) + list(bars2):
    axes[0].text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.5,
                 f"{bar.get_height():.1f}%", ha="center", va="bottom", fontsize=8, fontweight="bold")

# Chart 2: Line chart — trend across price ranges
axes[1].plot(price_tick_labels, delivery_pct.values, marker="o", linewidth=2.5,
             color="#2a78d6", label="Online Delivery", markersize=8)
axes[1].plot(price_tick_labels, booking_pct.values, marker="s", linewidth=2.5,
             color="#f4a261", label="Table Booking", markersize=8)
axes[1].fill_between(price_tick_labels, delivery_pct.values, alpha=0.1, color="#2a78d6")
axes[1].fill_between(price_tick_labels, booking_pct.values, alpha=0.1, color="#f4a261")
axes[1].set_title("Trend: Service Availability vs Price Range", fontsize=11, fontweight="bold")
axes[1].set_xlabel("Price Range", fontsize=10)
axes[1].set_ylabel("% of Restaurants", fontsize=10)
axes[1].tick_params(axis="x", rotation=15, labelsize=8)
axes[1].spines[["top", "right"]].set_visible(False)
axes[1].legend(fontsize=9)
axes[1].grid(alpha=0.2)

plt.tight_layout()
plt.savefig("level3_task3_price_range_services.png", dpi=150, bbox_inches="tight")
plt.show()
print("\nChart saved → level3_task3_price_range_services.png")
