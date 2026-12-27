# FedEx Logistics — Supply Chain & SCMS Delivery History EDA

**Author:** **Suneel Sai**  
**GitHub:** [https://github.com/sunilsai8247/fedex-logistics-scms-eda](https://github.com/sunilsai8247/fedex-logistics-scms-eda)  
**Dataset:** `SCMS_Delivery_History_Dataset.csv` (`10,324` rows × `33` columns, `2006-05-02` to `2015-12-31`, **\$1.63B** commodity value)

## Quick Start — How to Run

- **Google Colab *(1-click, no manual upload required)*:**  
  [Open FedEx_Logistics_SCMS_EDA.ipynb in Colab](https://colab.research.google.com/github/sunilsai8247/fedex-logistics-scms-eda/blob/main/notebooks/FedEx_Logistics_SCMS_EDA.ipynb) → click **Connect** → **`Runtime → Run all`**. *(Auto-fetches the CSV directly from this public repository if not present locally.)*
- **Local Jupyter:**
  ```bash
  git clone https://github.com/sunilsai8247/fedex-logistics-scms-eda.git
  cd fedex-logistics-scms-eda
  pip install -r requirements.txt
  jupyter notebook notebooks/FedEx_Logistics_SCMS_EDA.ipynb
  ```

---

## Project Overview

A clean, end-to-end Exploratory Data Analysis (EDA) of the global **SCMS Delivery History Dataset** framed around **FedEx Logistics**. Every statistic, subgroup breakdown, ranking, statistical test, recommendation, and conclusion inside the notebook is **computed dynamically from the loaded dataset at runtime** — if the CSV is updated and re-run, all written findings update automatically.

- **20 UBM Visualizations** (`17` Matplotlib/Seaborn static charts + `3` interactive Plotly charts; Chart 9 includes both a world choropleth and a top-10 bar panel, for `21` visual panels total).
- **Hidden-Missingness Audit & Strict Range Validation (`validate_scms_data()`):** Surfaces domain text placeholders, consolidated `See ASN/DN` pointers (`2,445` rows), zero values, weights `> 100,000 kg` (`5`), negative PO lead times (`4`), and negative recording lags (`3`).
- **Subgroup Breakdowns:** Looks past the headline **88.5%** on-time/early rate to uncover where delays truly concentrate across channels, modes, countries, suppliers, and years.

---

## Key Verified Findings *(All Recomputed Dynamically in the Notebook)*

| Metric / Finding | Verified Value |
| :--- | :--- |
| Total Shipments | **10,324** (`0` duplicate IDs, `43` countries, `73` vendors, `87` manufacturing sites) |
| Date Span | **`2006-05-02` to `2015-12-31`** |
| Total Commodity Value | **\$1,627,584,457.29** (~\$1.63B; **82.8%** ARV HIV medications) |
| Overall Delivery SLA | **88.5%** on-time or early (`61.3%` exact on-time, `27.3%` early) vs. **11.5% delayed** |
| Delay Severity (Late Only) | **1,186 late** — avg **21.4 days**, median **12.0 days**, max **192 days** |
| **#1 Bottleneck: `From RDC`** | **17.2% delay rate** — generates **78.2% of ALL delays (927 / 1,186)** vs. **5.3%** for `Direct Drop` |
| **`Mode × Channel` Interaction** | `From RDC \| Truck`: **23.2% late** vs. `Direct Drop \| Truck`: **1.2% late** |
| **Cost vs. Reliability** | `Air`: **9.6% late** (\$10.02/kg) · `Air Charter`: **11.5% late** (\$4.43/kg) · `Truck`: **16.1% late** (\$2.50/kg) · `Ocean`: **17.5% late** (\$1.68/kg) |
| **Top Risk Corridors (`n ≥ 100`)** | **Congo, DRC (24.9%)**, **Mozambique (18.4%)**, **Zambia (15.8%)**, **Zimbabwe (14.3%)** |
| **Highest Delay Volumes** | **Nigeria (142 late)**, **Côte d'Ivoire (134 late)** |
| **Insurance Driver** | Raw numeric Weight vs. Insurance **`r = 0.6172`** (`n = 6,177`); **Line Item Value** vs. Insurance **`r = 0.9614`** (`n = 10,037`) |
| **Team Imbalance Caveat** | `PMO - US` accounts for **99.4% (10,265)** of records — field offices (`n = 57, 1, 1`) are too small for fair ranking |

---

## Repository Structure

```text
fedex-logistics-scms-eda/
├── data/
│   └── SCMS_Delivery_History_Dataset.csv   # Raw dataset (10,324 rows x 33 cols)
├── notebooks/
│   └── FedEx_Logistics_SCMS_EDA.ipynb      # Complete Colab-ready 20-chart EDA notebook
├── src/
│   └── eda_utils.py                        # Reusable loading, audit, validation & wrangling helpers
├── docs/
│   ├── DATA_DICTIONARY.md                  # Full 33-column + engineered feature reference
│   ├── GITHUB_SETUP.md                     # Clean Git push & Colab output-saving guide
│   ├── PRESENTATION_SLIDES.md              # 8-slide presentation outline
│   └── VIDEO_PRESENTATION_SCRIPT.md        # 5.5-minute narration script (25% rubric weight)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Scope & Limitations *(What This Analysis Is — and Isn't — Good For)*

- **Good for:** Identifying operational delay bottlenecks (`From RDC` vs. `Direct Drop`), comparing mode cost-vs-reliability trade-offs, spotting high-risk destination corridors, benchmarking direct vendors, and prioritizing data-hygiene improvements.
- **Not good for:** Ranking `Managed By` teams fairly (`PMO - US` = **99.4%** of records), inferring causality (observational historical data without customs, weather, or lane-distance logs), or summing raw `Weight`/`Freight` across multi-line `See ASN/DN` rows without respecting `First Line Designation == 'Yes'`.
- **Clipped visual bounds:** Chart 3 clips delivery variance display at `±90` days and Chart 13 clips `Freight/kg` display at `≤ \$50/kg` (**416** of `6,174` rows `> \$50/kg` are clipped from the plot visual only — **all** rows stay in summary statistics).

---

## Core Architecture Questions Answered
1. Are shipments managed by specific teams more likely to arrive on time? *(Chart 7)*
2. Does shipment mode influence meeting the scheduled delivery date? *(Chart 8 + Chi-Square)*
3. Do certain countries experience more delays than others? *(Chart 9a Plotly World Map + Chart 9b Bar)*
4. How does shipment mode impact on-time frequency & unit cost? *(Chart 8 & Chart 13)*
5. Does `PO Sent to Vendor → Scheduled Delivery` lead time differ between on-time and delayed shipments? *(Chart 11 + Mann-Whitney U)*
6. Does vendor `INCO Term` (and fulfillment channel) impact delivery performance? *(Chart 10 + Chi-Square)*
7. Are heavier shipments more likely to incur higher `Line Item Insurance (USD)`? *(Chart 12 — Pearson & Spearman)*

---

## Tech Stack
- **Python 3.10+**
- **Pandas & NumPy** — Data cleaning, auditing, validation, feature engineering
- **Matplotlib & Seaborn** — Static statistical visualizations (**17** of the 20 charts, plus Chart 9b panel)
- **Plotly** — Interactive visualizations (**3** charts: Chart 9a world choropleth, Chart 17 YoY combo chart, Chart 18 4D bubble plot)
- **SciPy** — Chi-Square, Mann-Whitney U, Pearson, and Spearman hypothesis tests
