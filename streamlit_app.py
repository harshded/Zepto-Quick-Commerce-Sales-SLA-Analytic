"""Zepto Quick-Commerce Sales, Dark-Store Capacity & Delivery SLA Control Tower."""

from __future__ import annotations

import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from src.zepto_analytics import (
    DAY_OF_WEEK_SALES_VERIFIED,
    NOTEBOOK_BUG_FIXES,
    RETURN_RATE_BY_CATEGORY_VERIFIED,
    SLA_VERIFIED_METRICS,
    TOP_HUBS_REVENUE_VERIFIED,
    TOP_RETURNED_PRODUCTS_VERIFIED,
    compute_category_pareto,
    simulate_sla_radius_recovery,
)

st.set_page_config(
    page_title="Zepto Quick-Commerce | Sales & Delivery SLA Control Tower",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)

PURPLE = "#6D28D9"
TEAL = "#0D9488"
RED = "#DC2626"
AMBER = "#D97706"

pareto_df = pd.DataFrame(compute_category_pareto())
total_rev = int(pareto_df["revenue_inr"].sum())

with st.sidebar:
    st.title("⚡ Zepto Control Tower")
    st.caption("Quick-Commerce Sales, Dark-Store Capacity & Delivery SLA Analytics")
    st.divider()
    st.subheader("SLA Recovery Simulator (Tab 3)")
    radius_km = st.slider("Max Dispatch Radius per Dark Store (km)", 2.0, 10.0, 3.5, step=0.5)
    sla_min = st.slider("Target Delivery SLA (Minutes)", 10.0, 25.0, 15.0, step=1.0)
    pick_min = st.slider("Dark-Store Pick & Pack Time (Minutes)", 2.0, 8.0, 4.0, step=0.5)
    speed_kmh = st.slider("Avg Rider Speed (km/h)", 12.0, 28.0, 18.0, step=1.0)
    st.divider()
    st.caption("Role: Individual Project (Python Quick-Commerce Analytics)")

st.title("Zepto Quick-Commerce: Sales, Dark-Store Capacity & Delivery SLA Analytics")
st.caption("6-Table Relational Analysis (10,000 Orders | 100 Dark-Store Hubs | 1,000 Returns) + Bug-Fixed Pandas/Seaborn Notebook")

k1, k2, k3, k4 = st.columns(4)
k1.metric(
    "Total Revenue (9 Categories)",
    f"₹{total_rev / 1e6:.2f}M",
    "Top 3 = 75.0% Pareto Share",
    help="Total revenue across 10,000 orders; Grocery, Personal Care, and Beverages drive 75% of sales.",
)
k2.metric(
    "Orders & Dark Stores",
    f"{SLA_VERIFIED_METRICS['total_orders']:,}",
    f"{SLA_VERIFIED_METRICS['total_hubs']} Zepto Hubs",
    help="Order volume distributed across 100 neighborhood micro-fulfillment dark stores.",
)
k3.metric(
    "Baseline Delivery SLA",
    f"{SLA_VERIFIED_METRICS['on_time_pct']}% On-Time",
    f"{SLA_VERIFIED_METRICS['late_pct']}% Late Breach",
    delta_color="inverse",
    help="Share of orders delivered within SLA under uncapped 1–10 km dispatch routes.",
)
k4.metric(
    "Total Returns & Refunds",
    f"{SLA_VERIFIED_METRICS['total_returns']:,}",
    f"₹{SLA_VERIFIED_METRICS['total_refunds_inr']:,} (Avg ₹479)",
    help="Total returned orders and refund leakage, concentrated in perishable Vegetables and Dairy.",
)

with st.expander("Quick Guide: How to Use This Control Tower & Key Concepts Explained", expanded=False):
    st.markdown(
        """
        **How to navigate this Control Tower:**
        - **Tab 1 (Category & Weekly Sales):** Inspect the 75% Pareto revenue mix and mid-week Wed/Thu demand peak.
        - **Tab 2 (Dark-Store Productivity):** Compare top-performing Zepto Hubs and revenue per sq. ft. efficiency.
        - **Tab 3 (SLA Simulator):** Use the **left sidebar sliders** to cap dispatch radius (`km`), adjust pick-and-pack time, or change rider speed to see how on-time SLA recovers from `20.1%` toward `92%+`.
        - **Tab 4 (Returns & Code Fixes):** Review cold-chain return rates, top-returned SKUs, and the 4 notebook bugs audited and fixed.

        **Key concepts in plain English:**
        - **Pareto Concentration:** A few core categories drive the majority of revenue—guiding inventory slotting priorities.
        - **Delivery SLA & Radius Capping:** Limiting how far each dark store dispatches riders ensures pick-and-pack + travel time fits inside the 10–15 minute delivery promise.
        - **Cold-Chain Triage:** Isolates high-return perishable categories (Vegetables, Dairy) to target insulated crates and transit sleeves.
        """
    )

st.divider()

tab1, tab2, tab3, tab4 = st.tabs(
    [
        "1. Category & Weekly Sales",
        "2. Dark-Store Productivity",
        "3. Delivery SLA & Radius Simulator",
        "4. Returns Triage & Code Fixes",
    ]
)

with tab1:
    st.caption(
        "What this view shows: Ranks product categories by revenue (highlighting the 75% Top-3 Pareto share) and maps day-of-week sales to guide rider staffing."
    )
    c1, c2 = st.columns(2)
    with c1:
        fig_cat = go.Figure(
            go.Bar(
                x=pareto_df["category"],
                y=pareto_df["revenue_inr"],
                marker_color=PURPLE,
                text=[f"₹{v / 1e5:.1f}L" for v in pareto_df["revenue_inr"]],
                textposition="outside",
            )
        )
        fig_cat.update_layout(title="Revenue by Product Category (₹)", yaxis_title="Revenue (₹)", height=380, plot_bgcolor="white")
        st.plotly_chart(fig_cat, use_container_width=True)

    with c2:
        dow_df = pd.DataFrame(DAY_OF_WEEK_SALES_VERIFIED)
        fig_dow = go.Figure(
            go.Bar(
                x=dow_df["day"],
                y=dow_df["sales_inr"],
                marker_color=[TEAL if d in {"Wednesday", "Thursday"} else "#64748B" for d in dow_df["day"]],
                text=[f"₹{v / 1e5:.2f}L" for v in dow_df["sales_inr"]],
                textposition="outside",
            )
        )
        fig_dow.update_layout(title="Day-of-Week Sales Trend (Wed/Thu Peak)", yaxis_title="Sales (₹)", height=380, plot_bgcolor="white")
        st.plotly_chart(fig_dow, use_container_width=True)

    st.dataframe(pareto_df, use_container_width=True, hide_index=True)

with tab2:
    st.subheader("Top 10 Performing Dark Stores by Revenue (₹)")
    st.caption(
        "What this view shows: Benchmarks the highest-grossing Zepto Hubs to identify high-throughput dark stores versus over-stocked hubs."
    )
    hub_df = pd.DataFrame(TOP_HUBS_REVENUE_VERIFIED)
    fig_hub = go.Figure(
        go.Bar(
            x=hub_df["store"],
            y=hub_df["revenue_inr"],
            marker_color=AMBER,
            text=[f"₹{v:,}" for v in hub_df["revenue_inr"]],
            textposition="outside",
        )
    )
    fig_hub.update_layout(height=390, yaxis_title="Revenue (₹)", plot_bgcolor="white")
    st.plotly_chart(fig_hub, use_container_width=True)
    st.info(
        "Revenue per sq. ft. capacity peaks at **Zepto Hub 64** and **Zepto Hub 98** (>₹72/sq ft), "
        "whereas low-utilization hubs show excess inventory (>25,000 units) without matching throughput."
    )

with tab3:
    st.subheader("Delivery SLA Breach Diagnosis & Radius-Capping Simulator")
    st.caption(
        "What this view shows: Models how geofencing dark-store dispatch distance (using the sidebar sliders) restores quick-commerce on-time delivery rates."
    )
    sim = simulate_sla_radius_recovery(radius_km, sla_min, pick_min, speed_kmh)

    s1, s2, s3 = st.columns(3)
    s1.metric(
        "Max Feasible Distance in SLA",
        f"{sim['max_feasible_distance_km']} km",
        f"Target {sla_min:.0f} min - {pick_min:.1f} min pick",
        help="Maximum rider travel distance achievable within the SLA window after subtracting dark-store picking & packing time.",
    )
    s2.metric(
        "Projected On-Time SLA",
        f"{sim['projected_on_time_pct']}%",
        f"{sim['sla_uplift_pp']:+.1f} pp vs. 20.1% baseline",
        help="Expected share of orders delivered within the target SLA once dispatch radius is capped at the chosen geofence.",
    )
    s3.metric(
        "Projected Late Rate",
        f"{sim['projected_late_pct']}%",
        "Down from 79.9% baseline",
        help="Remaining percentage of orders expected to breach the SLA under the simulated radius cap and rider speed.",
    )

    fig_sla = go.Figure()
    fig_sla.add_trace(go.Bar(x=["Baseline (10 km Uncapped)", f"Simulated ({radius_km:.1f} km Cap)"], y=[20.1, sim["projected_on_time_pct"]], name="On-Time (%)", marker_color=TEAL))
    fig_sla.add_trace(go.Bar(x=["Baseline (10 km Uncapped)", f"Simulated ({radius_km:.1f} km Cap)"], y=[79.9, sim["projected_late_pct"]], name="Late (%)", marker_color=RED))
    fig_sla.update_layout(barmode="stack", yaxis_title="Share of Deliveries (%)", height=360, plot_bgcolor="white")
    st.plotly_chart(fig_sla, use_container_width=True)
    st.warning("Root Cause: Baseline deliveries are uniformly dispatched up to 10 km from dark stores — physically incompatible with 10–15 minute quick-commerce SLAs.")

with tab4:
    st.caption(
        "What this view shows: Pinpoints perishable cold-chain return leakage (Vegetables & Dairy), top-returned SKUs, and the 4 reporting bugs fixed in the Jupyter notebook."
    )
    r_left, r_right = st.columns(2)
    with r_left:
        st.subheader("Return Rate by Category (Cold-Chain Risk)")
        ret_df = pd.DataFrame(RETURN_RATE_BY_CATEGORY_VERIFIED)
        fig_ret = go.Figure(
            go.Bar(
                x=ret_df["category"],
                y=ret_df["return_rate_pct"],
                marker_color=[RED if c in {"Vegetables", "Dairy"} else TEAL for c in ret_df["category"]],
                text=[f"{v:.1f}%" for v in ret_df["return_rate_pct"]],
                textposition="outside",
            )
        )
        fig_ret.update_layout(height=360, yaxis_title="Return Rate (%)", plot_bgcolor="white")
        st.plotly_chart(fig_ret, use_container_width=True)

    with r_right:
        st.subheader("Top 5 Most Returned SKUs")
        st.dataframe(pd.DataFrame(TOP_RETURNED_PRODUCTS_VERIFIED), use_container_width=True, hide_index=True)
        st.success(
            "**Cold-Chain & Packaging Action:** Prioritize temperature-monitored crates for **Vegetables (13.6%)** "
            "and **Dairy (11.8%)**, and reinforce transit sleeves for **Sprite 2L (37 returns)** and **Amul Taaza Milk 1L (29 returns)**."
        )

    st.divider()
    st.subheader("4 Bugs Audited & Fixed in the Recovered Jupyter Notebook")
    st.dataframe(pd.DataFrame(NOTEBOOK_BUG_FIXES), use_container_width=True, hide_index=True)
