<div align="center">

<h1>📊 DemandTrace — Interactive Dashboard</h1>
<p><i>Power BI Business Intelligence Dashboard · Quick Commerce Dark Store Intelligence</i></p>

<br/>

[![Power BI](https://img.shields.io/badge/Power_BI-Live_Dashboard-F2C811?style=for-the-badge&logo=powerbi&logoColor=black)](https://app.powerbi.com/view?r=eyJrIjoiM2Q5YzAzNDEtNGNkOS00M2QyLTkzNWYtMmRhYWY5YTgzMGVjIiwidCI6ImM0NDIxZDFiLWZlMjctNDJmYS1hNDY3LTFmODFjMDJmN2MzZCJ9)
[![Status](https://img.shields.io/badge/Status-Live-22C55E?style=for-the-badge&logo=checkmarx&logoColor=white)]()

<br/>

## 🔗 [Click Here to View Live Dashboard](https://app.powerbi.com/view?r=eyJrIjoiM2Q5YzAzNDEtNGNkOS00M2QyLTkzNWYtMmRhYWY5YTgzMGVjIiwidCI6ImM0NDIxZDFiLWZlMjctNDJmYS1hNDY3LTFmODFjMDJmN2MzZCJ9)

> No login required · Opens directly in browser · Best viewed on desktop

</div>

---

## 📌 About This Dashboard

This dashboard is the final business deliverable of **DemandTrace** — a data analytics capstone project that identifies optimal dark store placement locations in Bangalore using food demand intelligence from Zomato and Swiggy.

The `.pbix` source file is not uploaded here since Power BI Desktop files contain embedded data and cannot be rendered directly on GitHub. The live published version above reflects the complete, final analysis.

---

## 📊 What's Inside the Dashboard

### Page 1 — Demand Overview
- Location-wise food demand distribution across Bangalore
- Top 10 high-demand zones ranked by total engagement score
- Cuisine-level demand breakdown — which food categories dominate which areas
- Price segment analysis — demand concentration by cost range (₹150 to ₹800+)
- Online ordering penetration across locations

### Page 2 — Delivery Intelligence
- Average delivery time by zone across Bangalore
- Slow delivery corridor identification — zones with delivery time above 50 minutes
- Demand vs delivery delay scatter — mapping high demand against poor delivery coverage
- Restaurant supply distribution — where supply is concentrated vs where it is sparse

### Page 3 — Placement Recommendations
- Opportunity Score ranking — top zones for dark store placement
- Demand-supply gap visualization per location
- Top 5 recommended dark store zones with business rationale
- Zone-level profile cards — demand, supply, delivery time, opportunity score

---

## 🧠 Key Metrics Defined

| Metric | Formula | What It Tells Us |
|--------|---------|-----------------|
| **Demand Score** | Zomato votes + Swiggy total ratings | Proxy for food ordering intent per zone |
| **Supply Count** | Total restaurants per location | Existing coverage in the zone |
| **Gap Score** | `Demand / (Supply + 1)` | How underserved a zone is relative to its demand |
| **Opportunity Score** | `Gap Score × Delivery Weight` | Final ranking metric for dark store placement |

---

## 🎯 How to Navigate the Dashboard

```
Open the link → Dashboard loads in browser (no login needed)

Page 1  →  Understand WHERE demand is concentrated
Page 2  →  Understand WHERE delivery is failing
Page 3  →  See the final dark store placement recommendations
```

Use the **filter panel** on the right side to slice by:
- Specific location or area
- Cuisine type
- Price range
- Delivery time threshold

---

## 🗂️ Folder Contents

```
dashboard/
│
├── README.md          ← You are here
└── (DemandTrace.pbix  ← Not uploaded — live link provided above)
```

---

## ⚠️ Note on File Upload

Power BI `.pbix` files embed raw data internally and can exceed GitHub's 100MB file limit. More importantly, `.pbix` files cannot be previewed or rendered on GitHub — they require Power BI Desktop to open locally.

For maximum accessibility, the dashboard has been published to **Power BI Service** and is publicly accessible via the link above — no account, no download, no friction.

---

<div align="center">

*Part of the DemandTrace capstone project*
*[← Back to Main Repository](../README.md)*

</div>