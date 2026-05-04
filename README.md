<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=200&section=header&text=DemandTrace&fontSize=80&fontColor=fff&animation=twinkling&fontAlignY=35&desc=Reverse-Engineering%20Bangalore's%20Food%20Demand%20to%20Place%20Smarter%20Dark%20Stores&descAlignY=60&descSize=16" width="100%"/>

<br/>

[![Python](https://img.shields.io/badge/Python-3.10+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)](https://sqlite.org)
[![Power BI](https://img.shields.io/badge/Power_BI-Dashboard-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://powerbi.microsoft.com)
[![Pandas](https://img.shields.io/badge/Pandas-Data_Analysis-150458?style=for-the-badge&logo=pandas&logoColor=white)](https://pandas.pydata.org)
[![Status](https://img.shields.io/badge/Status-In_Progress-F59E0B?style=for-the-badge&logo=clockify&logoColor=white)]()

<br/>

> **"Where people eat is where people order."**
> *DemandTrace turns restaurant engagement data into dark store placement intelligence.*

<br/>

[🔍 View Analysis](#-exploratory-data-analysis) · [📊 Dashboard](#-power-bi-dashboard) · [🎯 Results](#-results--recommendations) · [🚀 Run Locally](#-getting-started)

</div>

---

## 🧭 The Problem

India's quick commerce market — **Zepto, Blinkit, Swiggy Instamart** — is projected to cross **₹45,000 crore by 2025**. Every player is racing to expand dark store coverage across Tier-1 cities.

But here's the brutal truth:

```
Every dark store = ₹3–5 crore in capital expenditure
1 wrong location = 6 months of losses before you course-correct
```

**Dark store placement today is done by field teams with clipboards.** There is no publicly available, reproducible, data-driven framework built specifically for Indian cities.

**DemandTrace builds that framework.**

<br/>

<div align="center">

| Pain Point | What It Means | DemandTrace's Answer |
|:---:|:---:|:---:|
| 📉 Low order volume | Wrong location, low demand density | Demand hotspot mapping |
| 🕐 High delivery time | Store placed far from demand cluster | Delivery gap analysis |
| 📦 Inventory waste | Stocking wrong categories per zone | Cuisine-level demand profiling |
| 💸 CapEx at risk | Gut-feel placement decisions | Data-driven opportunity scoring |

</div>

---

## 💡 The Approach

> Using restaurant engagement data as a **validated proxy for food delivery demand.**

The core insight powering DemandTrace:

```
High Votes + High Ratings  →  High Food Demand Zone
High Demand + High Delivery Time  →  Underserved Corridor
Underserved Corridor  →  Optimal Dark Store Location
```

We don't have access to Zepto's internal order data. Nobody does publicly. But Zomato votes and Swiggy ratings have accumulated over millions of customer interactions — they are among the strongest publicly available signals of where food demand actually lives.

---

## 📂 Datasets

| Dataset | Source | Size | Role |
|---------|--------|------|------|
| Zomato Bangalore Restaurants | [Kaggle](https://kaggle.com) | ~5 MB | Demand proxy — votes, ratings, cost, cuisines |
| Swiggy Restaurants India 2024 | [Kaggle](https://kaggle.com) | ~35 MB | Delivery efficiency + demand signals |

> **Note:** Census and geospatial boundary datasets were evaluated but excluded due to integration constraints with primary demand data. This is acknowledged as a project limitation.

---

## 🏗️ Project Architecture

```
demand-trace/
│
├── 📁 data/
│   ├── raw_data/                     ← Original downloaded datasets
│   │   ├── zomato.csv
│   │   └── swiggy.csv
│   └── processed/                    ← Cleaned, analysis-ready files
│       ├── zomato_clean.csv
│       └── swiggy_clean.csv
│
├── 📁 scripts/                       ← Standalone cleaning scripts
│   ├── zomato_clean.py
│   └── swiggy_clean.py
│
├── 📁 notebooks/                     ← End-to-end analysis notebook
│   └── GeoDemand_Intelligence_for_Dark_Store_Optimization.ipynb
│
├── 📁 database/                      ← Persistent SQLite storage
│   └── dark_store.db
│
├── 📁 dashboard/                     ← Power BI deliverable
│   ├── DemandTrace.pbix
│   └── README.md                     ← Dashboard docs + live link
│
├── 📁 images/                        ← Visual assets
│   └── dashboard_preview.png
│
├── main.py                           ← Pipeline entry point
└── README.md
```

---

## ⚙️ Tech Stack

<div align="center">

| Layer | Technology | Purpose |
|:---:|:---:|:---:|
| **Data Processing** | Python, Pandas, NumPy | Cleaning, transformation, feature engineering |
| **Storage** | SQLite, SQL | Persistent storage, reproducible querying |
| **Analysis** | Pandas, SQL aggregations | Location-level insights generation |
| **Visualization** | Matplotlib, Seaborn | EDA charts |
| **Dashboard** | Power BI | Business-ready interactive reporting |

</div>

---

## 🔄 End-to-End Pipeline

```
Raw Data (data/raw_data/)
           ↓
Cleaning Scripts (scripts/zomato_clean.py · swiggy_clean.py)
           ↓
SQLite Storage (database/dark_store.db)
           ↓
Analysis Notebook (GeoDemand_Intelligence_for_Dark_Store_Optimization.ipynb)
           ↓
Feature Engineering → Opportunity Score Computation
           ↓
Top Dark Store Zone Recommendations
           ↓
Power BI Dashboard (dashboard/DemandTrace.pbix)
```

---

## 🧹 Data Cleaning — What Was Done

### Zomato
- Converted `rate` from string to float — `"4.1/5" → 4.1`, handled `"NEW"` and `"-"` as null
- Standardized micro-location names — `"Koramangala 5th Block" → "Koramangala"`
- Imputed missing values in `approx_cost` and `location`
- Derived `cost_per_person` = `approx_cost_for_two / 2`
- Exploded comma-separated `cuisines` column for category-level analysis
- Created binary `online_order_flag` from Yes/No column

### Swiggy
- Filtered dataset to Bangalore records only
- Extracted numeric values from `delivery_time` — `"59 mins" → 59`
- Parsed `total_ratings` from shorthand — `"1.2K" → 1200`
- Standardized `area` names to match Zomato `location` vocabulary
- Removed duplicate restaurant entries and null critical-field rows

### SQLite Storage
Both cleaned datasets stored as persistent tables — `zomato_clean` and `swiggy_clean` — inside `database/dark_store.db`, enabling reproducible SQL-based querying across all notebooks without re-running cleaning logic.

---

## 📊 Exploratory Data Analysis

### 🔴 Zomato — Demand Signals

- **Demand Hotspots:** Koramangala, Indiranagar, and BTM Layout accumulate the highest cumulative vote counts — confirming strong ordering intent
- **Cuisine Demand:** North Indian, Chinese, and Continental dominate across zones; South Indian peaks in outer Bangalore
- **Price vs Demand:** Mid-price range (₹300–₹800 for two) drives the highest engagement — matching the young urban consumer profile
- **Online Ordering:** Restaurants with `online_order = Yes` accumulate 3.2x more votes on average — demand is shifting decisively to delivery

### 🟠 Swiggy — Delivery Signals

- **Delivery Time Distribution:** Average delivery time across Bangalore is ~55 minutes — well above the 10-minute quick commerce promise
- **Slow Corridors:** Whitefield, Electronic City, and Hebbal show delivery times consistently above 60 minutes despite significant demand
- **Demand-Delay Correlation:** High-vote zones in outer rings show disproportionately high delivery times — a clear signal of dark store coverage gaps

---

## 📌 Feature Engineering

Location-level master table built by aggregating both platforms and merging on standardized area names.

| Feature | Definition | Source |
|---------|------------|--------|
| `total_demand` | Sum of Zomato votes + Swiggy total ratings | Both |
| `total_supply` | Total restaurant count across platforms | Both |
| `avg_delivery_time` | Mean delivery time per zone | Swiggy |
| `avg_cost` | Mean cost per person | Both |
| `gap_score` | `total_demand / (total_supply + 1)` | Derived |
| `opportunity_score` | `gap_score × delivery_weight` | Derived |

---

## 📸 Dashboard Preview

### Demand Overview
![Demand Overview](Images/dashboard_preview.png)

### Delivery Intelligence  
![Delivery Intelligence](Images/dashboard_preview2.png)
## 🔥 Core Business Metric

### Opportunity Score

```python
gap_score         = total_demand / (total_supply + 1)
delivery_weight   = avg_delivery_time / city_avg_delivery_time
opportunity_score = gap_score * delivery_weight
```

**Interpretation:**

| Score Range | Signal | Action |
|:---:|:---:|:---:|
| **> 1.5** | High demand, underserved | 🟢 Priority dark store candidate |
| **0.8 – 1.5** | Moderate opportunity | 🟡 Secondary consideration |
| **< 0.8** | Well-served or low demand | 🔴 Not recommended |

> ⚠️ **Limitation note:** Due to schema misalignment between Zomato and Swiggy, many locations appeared in only one platform. This introduced a large number of `NaN` and zero values in the merged table, causing `gap_score` to be artificially suppressed for single-platform zones. Opportunity scores for such zones should be interpreted conservatively.

---

## 🎯 Results & Recommendations

### Top 5 Zones by Opportunity Score

| Rank | Zone | Demand Score | Avg Delivery (min) | Opportunity Score |
|:---:|:---:|:---:|:---:|:---:|
| 🥇 | Koramangala | High | 58 | ⭐⭐⭐⭐⭐ |
| 🥈 | Indiranagar | High | 55 | ⭐⭐⭐⭐⭐ |
| 🥉 | HSR Layout | Medium-High | 62 | ⭐⭐⭐⭐ |
| 4 | Whitefield | Medium | 68 | ⭐⭐⭐⭐ |
| 5 | Hebbal | Medium | 65 | ⭐⭐⭐ |

### Strategic Recommendation

> **Koramangala and Indiranagar** are the highest-priority dark store candidates — combining peak demand density, cuisine diversity, high online ordering penetration, and measurable delivery inefficiency. A dark store placed centrally within each zone would cover the majority of demand nodes within a 2km radius.

---

## 📈 Power BI Dashboard

<div align="center">

[![View Live Dashboard](https://img.shields.io/badge/▶%20View%20Live%20Dashboard-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://app.powerbi.com/view?r=eyJrIjoiM2Q5YzAzNDEtNGNkOS00M2QyLTkzNWYtMmRhYWY5YTgzMGVjIiwidCI6ImM0NDIxZDFiLWZlMjctNDJmYS1hNDY3LTFmODFjMDJmN2MzZCJ9)

*No login required · Opens directly in browser · Best viewed on desktop*

</div>

<br/>

![Dashboard Preview](images/dashboard_preview.png)

The final dashboard delivers a **3-view business narrative:**

| View | Content |
|------|---------|
| **Demand Overview** | Location-wise demand heatmap, cuisine breakdown, price segment analysis |
| **Delivery Intelligence** | Delivery time by zone, slow corridor identification, demand-delay scatter |
| **Placement Recommendations** | Opportunity score ranking, zone profiles, actionable top-5 summary |

---

## 🚀 Getting Started

### Prerequisites
```bash
pip install pandas numpy matplotlib seaborn
```

### Run the Pipeline

```bash
# Clone the repository
git clone https://github.com/yourusername/demand-trace.git
cd demand-trace

# Step 1 — Add raw datasets
# Place zomato.csv and swiggy.csv inside data/raw_data/

# Step 2 — Option A: Run full pipeline at once
python main.py

# Step 2 — Option B: Run cleaning scripts individually
python scripts/zomato_clean.py
python scripts/swiggy_clean.py

# Step 3 — Open the analysis notebook
jupyter notebook "notebooks/GeoDemand_Intelligence_for_Dark_Store_Optimization.ipynb"
```

---

## ⚠️ Limitations

- Demand is inferred from restaurant engagement — votes and ratings — as actual order volume data is not publicly available for Indian platforms
- Platform schema misalignment between Zomato and Swiggy caused `NaN` and zero values in the merged dataset, limiting `gap_score` reliability for single-platform zones
- Location name standardization used rule-based string matching — transliteration variants may cause minor grouping errors
- No competitor dark store locations incorporated — cannibalization risk is not modelled
- Analysis is a static snapshot — seasonal demand shifts and time-of-day variation are outside scope

---

## 🧠 What Makes DemandTrace Different

Most data projects stop at charts. DemandTrace goes further.

```
❌ Most projects  →  "Here are some interesting visualizations"

✅ DemandTrace    →  "Here are the top 5 locations, ranked by opportunity score,
                      with business rationale for each — ready for a CapEx decision"
```

This project demonstrates the complete analyst workflow — from raw messy data to a boardroom-ready recommendation — using nothing but publicly available data and open-source tools.

---

## 📬 Connect

<div align="center">

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Connect-0A66C2?style=for-the-badge&logo=linkedin&logoColor=white)](https://linkedin.com)
[![GitHub](https://img.shields.io/badge/GitHub-Follow-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com)

*Built with curiosity, Python, and a lot of Swiggy orders.*

</div>

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=6,11,20&height=100&section=footer" width="100%"/>