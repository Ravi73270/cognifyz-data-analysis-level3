<div align="center">

# 🍽️ Cognifyz Technologies — Data Analysis Internship

### Level 3 — Restaurant Dataset Analysis

*Where Data Meets Intelligence*

![Python](https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557c)
![Status](https://img.shields.io/badge/Status-Completed-success)

</div>

---

## 📌 Overview

This repository contains my submission for **Level 3** of the **Cognifyz Technologies Data Analysis Internship**. All three tasks analyze a real-world restaurant dataset of **9,551 records across 141 cities and 15 countries**, covering reviews/sentiment, votes correlation, and the relationship between price range and services offered.

Each task is a standalone, runnable Python script that prints key findings to the console and generates a saved visualization (`.png`).

> 🔗 Level 1 submission: [cognifyz-data-analysis-level1](https://github.com/Ravi73270/cognifyz-data-analysis-level1)
> 🔗 Level 2 submission: [cognifyz-data-analysis-level2](https://github.com/Ravi73270/cognifyz-data-analysis-level2)

---

## 🗂️ Folder Structure

```
Cognifyz/Level3/Tasks/
│
├── Dataset_.csv                              # Source dataset (9,551 restaurants)
│
├── level3_task1_restaurant_reviews.py        # Task 1 — Restaurant Reviews
├── level3_task1_restaurant_reviews.png
│
├── level3_task2_votes_analysis.py            # Task 2 — Votes Analysis
├── level3_task2_votes_analysis.png
│
├── level3_task3_price_range_services.py      # Task 3 — Price Range vs Services
├── level3_task3_price_range_services.png
│
└── README.md
```

---

## ⚙️ Setup & Usage

**1. Install dependencies**
```bash
pip install pandas matplotlib numpy
```

**2. Run any task from inside the `Tasks` folder**
```bash
cd Cognifyz/Level3/Tasks
python level3_task1_restaurant_reviews.py
python level3_task2_votes_analysis.py
python level3_task3_price_range_services.py
```

> ⚠️ `Dataset_.csv` must be present in the same folder as the scripts.

---

## 📊 Task Breakdown

### 💬 Task 1 — Restaurant Reviews
> Analyze text reviews to identify common positive and negative keywords; explore the relationship between review length and rating.

**Note:** The dataset does not contain raw review text. The `Rating text` column (`Excellent`, `Very Good`, `Good`, `Average`, `Poor`) is used as the sentiment keyword proxy. Votes are used as an engagement proxy (in place of review length).

**Sentiment Distribution:**

| Rating Text | Restaurants | % of Total |
|---|---:|---:|
| Average | 3,737 | 39.13% |
| Not Rated | 2,148 | 22.49% |
| Good | 2,100 | 21.99% |
| Very Good | 1,079 | 11.30% |
| Excellent | 301 | 3.15% |
| Poor | 186 | 1.95% |

**Sentiment Summary:**
- ✅ Positive (Excellent + Very Good + Good): **36.44%**
- ➖ Neutral (Average): **39.13%**
- ❌ Negative (Poor): **1.95%**

**Votes vs Sentiment (Engagement Proxy):**

| Rating Text | Avg Votes |
|---|---:|
| Poor | 90 |
| Average | 48 |
| Good | 229 |
| Very Good | 520 |
| Excellent | **851** |

> 💡 Higher sentiment → significantly more votes. "Excellent" restaurants receive ~18x more votes than "Average" rated ones.

---

### 🗳️ Task 2 — Votes Analysis
> Identify restaurants with the highest and lowest votes; analyze correlation between votes and aggregate rating.

**Top 5 Most Voted Restaurants:**

| Restaurant | Votes | Rating |
|---|---:|---:|
| 🥇 Toit | 10,934 | 4.8 |
| 🥈 Truffles | 9,667 | 4.7 |
| 🥉 Hauz Khas Social | 7,931 | 4.3 |
| Peter Cat | 7,574 | 4.3 |
| AB's - Absolute Barbecues | 6,907 | 4.6 |

**Correlation Analysis:**

| Metric | Value |
|---|---:|
| Pearson Correlation (Votes vs Rating) | **0.409** |
| Interpretation | Moderate positive correlation |

**Avg Votes per Rating Range:**

| Rating Range | Avg Votes |
|---|---:|
| 1–2 | 144 |
| 2–3 | 39 |
| 3–3.5 | 76 |
| 3.5–4 | 276 |
| 4–4.5 | 575 |
| **4.5–5** | **914** |

> 💡 Restaurants rated 4.5–5 receive on average **914 votes** vs just **39** for 2–3 rated ones — a clear positive relationship between quality and engagement.

---

### 💰 Task 3 — Price Range vs Online Delivery & Table Booking
> Analyze whether higher-priced restaurants are more likely to offer online delivery and table booking.

| Price Range | Online Delivery | Table Booking |
|---|---:|---:|
| 1 — Cheap | 15.77% | 0.02% |
| 2 — Moderate | **41.31%** | 7.68% |
| 3 — Expensive | 29.19% | 45.74% |
| 4 — Very Expensive | 9.04% | **46.76%** |

> 💡 **Online Delivery** peaks at Price Range 2 (Moderate) — affordable restaurants drive delivery adoption.
> 💡 **Table Booking** rises sharply with price — premium restaurants (Price 3 & 4) focus on dine-in experience over delivery.

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| **Python 3.11** | Core scripting language |
| **Pandas** | Data loading, cleaning, aggregation |
| **Matplotlib** | Bar charts, scatter plots, line charts |
| **NumPy** | Correlation trend line calculation |

---

## 🏢 About Cognifyz Technologies

Cognifyz Technologies is a technology company specializing in **AI, Machine Learning, and Data Analytics**, offering hands-on training programs to build industry-ready skills.

🔗 [cognifyz.com](https://www.cognifyz.com) &nbsp;|&nbsp; 📧 contact@cognifyz.com &nbsp;|&nbsp; 💼 [LinkedIn](https://www.linkedin.com/company/cognifyz-technologies)

<div align="center">

**#cognifyz · #cognifyzTech · #cognifyzTechnologies**

</div>
