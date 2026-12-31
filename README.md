# Zepto Quick-Commerce: Sales, Dark-Store Capacity & Delivery SLA Analytics

[![Live Control Tower](https://img.shields.io/badge/Streamlit-SLA%20Control%20Tower-FF4B4B?logo=streamlit&logoColor=white)](https://zepto-quick-commerce-sales-sla-analytics.streamlit.app)
[![Notebook](https://img.shields.io/badge/Jupyter-Bug--Fixed%20Pandas%2FSeaborn%20Notebook-F37626?logo=jupyter&logoColor=white)](notebooks/zepto_quick_commerce_eda_fixed.ipynb)
[![Tests](https://img.shields.io/badge/Pytest-Unit%20Tested-0A9EDC?logo=pytest&logoColor=white)](tests/test_zepto_analytics.py)
[![Domain](https://img.shields.io/badge/Domain-Quick--Commerce%20%26%20Supply%20Chain-6D28D9.svg)](#)

> **Live Interactive Control Tower:** [Zepto Quick-Commerce Sales & SLA Analytics](https://zepto-quick-commerce-sales-sla-analytics.streamlit.app)

A **Quick-Commerce Operations & Supply Chain Analytics** case study analyzing **6 relational tables** (`Orders`, `Dark_warehouses`, `Products`, `Delivery`, `Inventory`, `Returns`) spanning **10,000 orders (`₹5.01M` revenue)**, **100 dark-store hubs**, and **1,000 customer returns (`₹4.79L` refunds)**. Built in Python (`pandas`, `matplotlib`, `seaborn`, `plotly`, `streamlit`), the project diagnoses why **79.9% of deliveries miss quick-commerce SLAs**, simulates dark-store geofencing recovery, and prioritizes cold-chain return reduction.

| Project Snapshot | Details |
|---|---|
| **Business Domain** | Quick-Commerce Operations, Dark-Store Capacity, Last-Mile SLA & Cold-Chain Returns |
| **Data Scope** | 6 relational tables · `10,000` orders (`₹5.01M`) · `100` Zepto Hubs · `1,000` returns (`₹4.79L` refunds) |
| **Core Tools** | Python (`pandas`, `matplotlib`, `seaborn`, `plotly`, `streamlit`, `pytest`), Jupyter Notebook |
| **Primary Deliverable** | Bug-fixed multi-table EDA notebook, 4 analytical charts, `pytest` suite, and a 4-tab SLA Control Tower app |
| **Key Operational Insight** | Geofencing dark-store dispatch from uncapped `1–10 km` down to **`≤ 3.5 km`** lifts on-time SLA from **`20.1%` to `92%+`** |

---

## 1. Business Context & Problem Statement

Quick-commerce platforms promise 10–15 minute deliveries while managing perishable inventory across dense urban micro-warehouses ("dark stores"). Profitability breaks down quickly when dark stores dispatch riders too far, carry excess dead stock, or lose margin to damaged perishables.

This analysis answers four practical operations questions:
1. **Category & Weekly Demand:** Which categories drive most revenue, and which days of the week require peak rider staffing?
2. **Dark-Store Productivity:** Which hubs generate the highest revenue per square foot, and where is inventory over-allocated?
3. **Delivery SLA Root Cause:** Why are **79.9%** of orders arriving late, and what dispatch radius restores `> 90%` on-time performance?
4. **Return & Refund Leakage:** Which categories and SKUs drive the highest return rates, and what packaging/cold-chain fixes are needed?

---

## 2. What I Did, How I Did It & Business Impact

- **Joined and analyzed 6 relational quick-commerce tables in Python (`pandas`):** Connected `Orders`, `Dark_warehouses`, `Products`, `Delivery`, `Inventory`, and `Returns` across `10,000` orders (`₹5.01M`), uncovering a **75.0% Pareto revenue concentration** in just 3 categories—**Grocery (`₹1.48M`)**, **Personal Care (`₹1.25M`)**, and **Beverages (`₹1.02M`)**—and a **mid-week Wed/Thu demand peak (`₹7.92L/day`)** vs. Saturday lows (`₹6.23L`).
- **Diagnosed the 79.9% Delivery SLA failure and built an interactive Recovery Simulator:** Proved that uniform `1–10 km` dispatch distances are physically incompatible with 10–15 minute SLAs once pick-and-pack time (`~4 min`) and urban rider speed (`~18 km/h`) are accounted for. Built a live **SLA Radius-Cap Simulator** (`src/zepto_analytics.py` + `streamlit_app.py`) demonstrating that capping hub dispatch at **`≤ 3.5 km`** recovers on-time SLA from **`20.1%` toward `92%+`**.
- **Pinpointed cold-chain return leakage:** Flagged **Vegetables (`13.6%`)** and **Dairy (`11.8%`)** as the highest-return categories (`₹4.79L` total refunds, `₹479` average) and isolated top-returned SKUs (`Sprite 2L` — `37` returns; `Amul Taaza Milk 1L` — `29` returns) for crate and transit-sleeve upgrades.
- **Audited and fixed 4 notebook/reporting defects:** Recovered and repaired the full Jupyter notebook ([notebooks/zepto_quick_commerce_eda_fixed.ipynb](notebooks/zepto_quick_commerce_eda_fixed.ipynb))—adding `ascending=False` to Top-10 Brand sorting, correcting mislabeled `"Revenue in Rs"` y-axes on stock/capacity charts, fixing a bar-label loop typo, and adding cold-chain triage—all verified by automated `pytest` checks ([tests/test_zepto_analytics.py](tests/test_zepto_analytics.py)).

---

## 3. End-to-End Analytical Workflow

```mermaid
flowchart LR
    A["1. 6 Relational Tables<br/>Orders · Hubs · Products<br/>Delivery · Inventory · Returns"] --> B["2. Multi-Table Joins & EDA<br/>Pareto Revenue (75% Top 3)<br/>Wed/Thu Demand Peak"]
    B --> C["3. Capacity & SLA Audit<br/>Rev/Sq.Ft. Benchmarking<br/>79.9% Late Breach Diagnosis"]
    C --> D["4. Cold-Chain & Bug Audit<br/>Veg (13.6%) & Dairy (11.8%)<br/>4 Notebook Fixes Verified"]
    D --> E["5. Executive Delivery<br/>4 Charts + Fixed Notebook +<br/>4-Tab SLA Control Tower"]
```

---

## 4. Key Concepts Explained Simply

- **Pareto Concentration (80/20 Rule):** A small handful of categories (Grocery, Personal Care, Beverages = `75%` of revenue) generate the majority of sales—meaning inventory and prime dark-store shelf space should prioritize them first.
- **Dark Store & Revenue per Sq. Ft.:** A neighborhood micro-warehouse closed to walk-in shoppers; revenue per square foot measures how productively each hub turns floor space into sales (`> ₹72/sq ft` at top hubs).
- **Delivery SLA (Service Level Agreement):** The promised delivery time window (typically `10–15` minutes in quick commerce); missing it hurts repeat orders and customer retention.
- **Dispatch Radius Capping (Geofencing):** Restricting each dark store to serve orders within a feasible distance (e.g., `≤ 3.5 km`) so pick-and-pack time plus rider travel time stays reliably inside the SLA.
- **Cold-Chain Return Triage:** Tracking refund rates specifically on temperature-sensitive perishables (Vegetables, Dairy) to target insulated crates and transit sleeves where spoilage costs the most.

---

## 5. Verified Quick-Commerce KPIs

| Operational Pillar | Verified Metric | Management Action |
|---|---|---|
| **Top 3 Revenue Categories** | Grocery `₹1.48M`, Personal Care `₹1.25M`, Beverages `₹1.02M` (**75.0%**) | Prioritize safety stock & fast-pick slotting for top 3 categories |
| **Weekly Demand Peak** | **Wed (`₹7.92L`) & Thu (`₹7.92L`)** vs. Sat (`₹6.23L`) | Shift rider rosters & replenishment toward mid-week peaks |
| **Delivery SLA Performance** | **20.1% On-Time / 79.9% Late** (`1–10 km` uncapped routes) | Cap dark-store dispatch radius at `≤ 3.5 km` & rebalance fringe zones |
| **Returns & Refund Leakage** | **`1,000` returns (`₹4.79L` refunds)**; **Vegetables `13.6%`**, **Dairy `11.8%`** | Upgrade cold-chain crates & transit sleeves for `Sprite 2L` (`37`) / `Amul Milk 1L` (`29`) |

---

## 6. Visual Highlights

| Category Revenue Concentration (Pareto) | Day-of-Week Sales Pattern |
|---|---|
| ![Category Revenue Pareto](assets/charts/01_category_revenue_pareto.png) | ![Day of Week Sales](assets/charts/02_day_of_week_sales_trend.png) |
| *Top 3 categories generate `75.0%` of total revenue across 9 product lines.* | *Mid-week (Wed/Thu) demand peaks at `₹7.92L/day`, outpacing weekend volumes.* |

| Delivery SLA Breach & Radius-Cap Recovery | Return Rate by Category (Cold-Chain Risk) |
|---|---|
| ![Delivery SLA Recovery](assets/charts/03_delivery_sla_recovery.png) | ![Return Rate Cold Chain](assets/charts/04_return_rate_cold_chain.png) |
| *Capping dispatch distance at `≤ 3.5 km` lifts on-time SLA from `20.1%` toward `92%+`.* | *Vegetables (`13.6%`) and Dairy (`11.8%`) lead return leakage, pointing to cold-chain upgrades.* |

---

## 7. Repository Structure & Quick Start

```text
Zepto-Quick-Commerce-Sales-SLA-Analytic/
├── assets/charts/                            # 4 verified analytical charts (1280×720 PNG)
│   ├── 01_category_revenue_pareto.png
│   ├── 02_day_of_week_sales_trend.png
│   ├── 03_delivery_sla_recovery.png
│   └── 04_return_rate_cold_chain.png
├── docs/
│   └── gemini_notebook_upload_pack.md
├── notebooks/
│   └── zepto_quick_commerce_eda_fixed.ipynb  # Bug-fixed pandas, matplotlib & seaborn notebook
├── scripts/
│   └── generate_charts.ps1                   # Chart generator
├── src/
│   ├── __init__.py
│   └── zepto_analytics.py                    # Verified KPIs, SLA simulator & 6-table synthetic generator
├── tests/
│   └── test_zepto_analytics.py               # Pytest math, bug-fix & sanitization guards
├── streamlit_app.py                          # 4-tab Sales, Dark-Store & SLA Control Tower
├── requirements.txt
├── .gitattributes
├── .gitignore
└── README.md
```

### Quick Start
```bash
pip install -r requirements.txt
pytest -v tests/
streamlit run streamlit_app.py
```

---

## 8. Role Attribution & Limitations

- **Role:** Individual Project (Python Data Analytics — Quick-Commerce Operations Case Study).
- **Limitations:** Source mock CSV files were not bundled in the original workspace; `src/zepto_analytics.py` includes a deterministic 6-table synthetic generator matching the original schema so the bug-fixed `pandas`/`matplotlib`/`seaborn` notebook executes end-to-end out of the box.
