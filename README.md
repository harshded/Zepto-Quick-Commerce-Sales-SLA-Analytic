# Zepto Quick-Commerce: Sales, Dark-Store Capacity & Delivery SLA Analytics

> **Multi-Table Python Quick-Commerce Analytics (`pandas`, `matplotlib`, `seaborn`) — 10,000 Orders, 100 Dark-Store Hubs, Delivery SLA Recovery & Cold-Chain Returns Triage**

[![Live Control Tower](https://img.shields.io/badge/Streamlit-SLA%20Control%20Tower-FF4B4B?logo=streamlit&logoColor=white)](https://zepto-quick-commerce-sales-sla-analytics.streamlit.app)
[![Notebook](https://img.shields.io/badge/Jupyter-Bug--Fixed%20Pandas%2FSeaborn%20Notebook-F37626?logo=jupyter&logoColor=white)](notebooks/zepto_quick_commerce_eda_fixed.ipynb)
[![Tests](https://img.shields.io/badge/Pytest-Unit%20Tested-0A9EDC?logo=pytest&logoColor=white)](tests/test_zepto_analytics.py)

> **Live Interactive Dashboard:** [`Zepto Quick-Commerce`](https://zepto-quick-commerce-sales-sla-analytics.streamlit.app)

## Executive Impact & Contribution Highlights

- **Joined & Analyzed** 6 relational quick-commerce tables (`Orders`, `Dark_warehouses`, `Products`, `Delivery`, `Inventory`, `Returns`; `10,000` orders across `100` Zepto Hubs totaling **`₹5.01M`**) in Python (`pandas`, `matplotlib`, `seaborn`), uncovering a **75.0% Pareto revenue concentration** across Grocery (`₹1.48M`), Personal Care (`₹1.25M`), and Beverages (`₹1.02M`) and a **mid-week Wed/Thu sales peak (`₹7.92L/day`)**.
- **Diagnosed** a critical **79.9% Late Delivery SLA breach** (`20.1%` on-time) driven by uncapped `1–10 km` dispatch distances, and built an interactive **SLA Radius-Cap Simulator** proving that geofencing dark stores to `≤ 3.5 km` recovers on-time performance toward **`92%+`**.
- **Audited & Fixed** 4 reporting/code defects from the original PDF export (missing `ascending=False` on Top-10 Brand revenue sort, mislabeled `"Revenue in Rs"` y-axes on stock/capacity charts, loop typo, and missing cold-chain triage for **Vegetables `13.6%`** and **Dairy `11.8%`** returns) inside a fully runnable Jupyter notebook ([zepto_quick_commerce_eda_fixed.ipynb](notebooks/zepto_quick_commerce_eda_fixed.ipynb)).

---

## 1. Verified Quick-Commerce KPIs

| Operational Pillar | Verified Metric | Executive Action |
|---|---|---|
| **Top 3 Revenue Categories** | Grocery `₹1.48M`, Personal Care `₹1.25M`, Beverages `₹1.02M` (**75.0%**) | Prioritize safety stock & prime dark-store slotting for top 3 categories |
| **Weekly Demand Peak** | **Wed (`₹7.92L`) & Thu (`₹7.92L`)** vs. Sat (`₹6.23L`) | Shift rider rosters & warehouse replenishment toward mid-week peaks |
| **Delivery SLA Performance** | **20.1% On-Time / 79.9% Late** (`1–10 km` uniform routes) | Cap dark-store dispatch radius at `≤ 3.5 km` & rebalance fringe demand |
| **Returns & Refund Leakage** | **`1,000` returns (`₹4.79L` refunds)**; **Vegetables `13.6%`**, **Dairy `11.8%`** | Upgrade cold-chain crates & transit sleeves for `Sprite 2L` (`37`) / `Amul Milk 1L` (`29`) |

---

## 2. Visual Highlights

### Category Revenue Concentration (Pareto)
![Category Revenue Pareto](assets/charts/01_category_revenue_pareto.png)

### Day-of-Week Quick-Commerce Demand Pattern
![Day of Week Sales](assets/charts/02_day_of_week_sales_trend.png)

### Delivery SLA Breach & Radius-Cap Recovery
![Delivery SLA Recovery](assets/charts/03_delivery_sla_recovery.png)

### Return Rate by Category (Cold-Chain Perishables)
![Return Rate Cold Chain](assets/charts/04_return_rate_cold_chain.png)

---

## 3. Repository Structure

```text
13-zepto-quick-commerce-sales-sla-analytics/
├── notebooks/
│   └── zepto_quick_commerce_eda_fixed.ipynb # Full bug-fixed pandas, matplotlib & seaborn notebook
├── streamlit_app.py                         # 4-tab Sales, Dark-Store & SLA Control Tower
├── src/
│   ├── __init__.py
│   └── zepto_analytics.py                   # Verified KPIs, SLA simulator & 6-table synthetic generator
├── tests/
│   └── test_zepto_analytics.py              # Pytest math, bug-fix & sanitization guards
├── scripts/
│   └── generate_charts.ps1                  # Publication-grade PNG chart generator
├── assets/charts/                           # 4 verified analytical charts (1280x720 PNG)
├── docs/gemini_notebook_upload_pack.md      # NotebookLM interview prep pack
├── requirements.txt
└── .gitignore
```

---

## 4. Quick Start

```bash
pip install -r requirements.txt
pytest -v tests/
streamlit run streamlit_app.py
```

---

## 5. Role Attribution & Limitations
- **Role:** Individual Project (Python Data Analytics — Quick-Commerce Case Study).
- **Limitations:** Source mock CSV tables were not bundled in the original workspace; `src/zepto_analytics.py` includes a deterministic 6-table synthetic generator matching the original schema so the recovered `pandas`/`matplotlib`/`seaborn` notebook executes end-to-end out of the box.
