"""Zepto Quick-Commerce Sales, Dark-Store Capacity & Delivery SLA Analytics Engine.

Encodes exact verified metrics from the 6-table Zepto Quick-Commerce analysis
(10,000 orders, 100 dark-store hubs, 1,000 returns, ₹5.01M total revenue),
provides a deterministic synthetic relational dataset generator so the recovered
pandas/matplotlib/seaborn notebook executes cleanly end-to-end, and models
delivery-radius SLA recovery scenarios.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List

# Verified Revenue by Product Category (Total = INR 5,014,167 across 9 categories)
CATEGORY_REVENUE_VERIFIED: List[Dict[str, Any]] = [
    {"category": "Grocery", "revenue_inr": 1_481_783},
    {"category": "Personal Care", "revenue_inr": 1_253_595},
    {"category": "Beverages", "revenue_inr": 1_023_266},
    {"category": "Snacks", "revenue_inr": 461_932},
    {"category": "Dairy", "revenue_inr": 384_661},
    {"category": "Health", "revenue_inr": 180_600},
    {"category": "Fruits", "revenue_inr": 135_900},
    {"category": "Electronics", "revenue_inr": 71_500},
    {"category": "Vegetables", "revenue_inr": 20_930},
]

# Verified Day-of-Week Sales Trend (Mid-week Wed/Thu peak at ~INR 792k)
DAY_OF_WEEK_SALES_VERIFIED: List[Dict[str, Any]] = [
    {"day": "Sunday", "sales_inr": 670_359},
    {"day": "Monday", "sales_inr": 683_797},
    {"day": "Tuesday", "sales_inr": 743_042},
    {"day": "Wednesday", "sales_inr": 791_819},
    {"day": "Thursday", "sales_inr": 791_845},
    {"day": "Friday", "sales_inr": 710_226},
    {"day": "Saturday", "sales_inr": 623_079},
]

# Verified Top 10 Dark Stores by Revenue
TOP_HUBS_REVENUE_VERIFIED: List[Dict[str, Any]] = [
    {"store": "Zepto Hub 17", "revenue_inr": 71_038},
    {"store": "Zepto Hub 64", "revenue_inr": 67_866},
    {"store": "Zepto Hub 80", "revenue_inr": 67_439},
    {"store": "Zepto Hub 3", "revenue_inr": 65_430},
    {"store": "Zepto Hub 67", "revenue_inr": 64_717},
    {"store": "Zepto Hub 46", "revenue_inr": 61_104},
    {"store": "Zepto Hub 11", "revenue_inr": 60_439},
    {"store": "Zepto Hub 95", "revenue_inr": 60_370},
    {"store": "Zepto Hub 23", "revenue_inr": 60_329},
    {"store": "Zepto Hub 9", "revenue_inr": 60_045},
]

# Verified Delivery SLA & Returns Summary
SLA_VERIFIED_METRICS: Dict[str, Any] = {
    "total_orders": 10_000,
    "total_hubs": 100,
    "on_time_pct": 20.1,
    "late_pct": 79.9,
    "distance_min_km": 1.0,
    "distance_max_km": 10.0,
    "total_returns": 1_000,
    "avg_refund_inr": 479.20,
    "total_refunds_inr": 479_203,
    "top_return_reasons": ["Stale Product", "Damaged Item"],
}

TOP_RETURNED_PRODUCTS_VERIFIED: List[Dict[str, Any]] = [
    {"product": "Sprite 2L", "returns": 37, "category": "Beverages"},
    {"product": "Amul Taaza Milk 1L", "returns": 29, "category": "Dairy"},
    {"product": "Bournvita 500g", "returns": 29, "category": "Grocery"},
    {"product": "Frooti Mango Drink 1L", "returns": 28, "category": "Beverages"},
    {"product": "Amul Butter 500g", "returns": 27, "category": "Dairy"},
]

RETURN_RATE_BY_CATEGORY_VERIFIED: List[Dict[str, Any]] = [
    {"category": "Vegetables", "return_rate_pct": 13.6},
    {"category": "Dairy", "return_rate_pct": 11.8},
    {"category": "Snacks", "return_rate_pct": 10.4},
    {"category": "Beverages", "return_rate_pct": 10.0},
    {"category": "Grocery", "return_rate_pct": 9.8},
    {"category": "Personal Care", "return_rate_pct": 9.4},
    {"category": "Fruits", "return_rate_pct": 9.4},
    {"category": "Electronics", "return_rate_pct": 9.0},
    {"category": "Health", "return_rate_pct": 5.8},
]

NOTEBOOK_BUG_FIXES: List[Dict[str, str]] = [
    {
        "bug_id": "BUG-01",
        "chart_or_cell": "Revenue by Brand (Cell 48)",
        "original_issue": "Called `sort_values('TotalAmount').head(10)` without `ascending=False`, plotting the 10 lowest-selling brands instead of top sellers.",
        "fix_applied": "Added `ascending=False` so the chart accurately surfaces top revenue-driving brands.",
    },
    {
        "bug_id": "BUG-02",
        "chart_or_cell": "Highest Sales per Sq. Capacity (Cell 50)",
        "original_issue": "Mislabeled y-axis as `Revenue in Rs` and had loop typo `for conatiner in ax.containers:`.",
        "fix_applied": "Corrected y-axis to `Revenue per Sq. Ft. Capacity (Rs/sq ft)` and fixed iterator typo.",
    },
    {
        "bug_id": "BUG-03",
        "chart_or_cell": "Total Stock Quantity Available (Cell 51)",
        "original_issue": "Mislabeled y-axis as `Revenue in Rs` while plotting `StockQuantity` units.",
        "fix_applied": "Relabeled y-axis to `Available Stock Units` and sorted clearly.",
    },
    {
        "bug_id": "BUG-04",
        "chart_or_cell": "Executive Recommendations (Missing)",
        "original_issue": "Original PDF ended immediately after Return Rate chart without operational triage.",
        "fix_applied": "Added SLA delivery-radius capping analysis and cold-chain QC action plan for Vegetables (13.6%) & Dairy (11.8%).",
    },
]


# Compute category revenue share and cumulative Pareto percentage; output shows top 3 categories drive ~75% of total quick-commerce sales.
def compute_category_pareto() -> List[Dict[str, Any]]:
    total = sum(row["revenue_inr"] for row in CATEGORY_REVENUE_VERIFIED)
    cum = 0.0
    out: List[Dict[str, Any]] = []
    for row in CATEGORY_REVENUE_VERIFIED:
        share = (row["revenue_inr"] / total) * 100.0
        cum += share
        out.append(
            {
                "category": row["category"],
                "revenue_inr": row["revenue_inr"],
                "share_pct": round(share, 2),
                "cumulative_pct": round(cum, 2),
            }
        )
    return out


# Simulate on-time SLA recovery by capping max delivery radius and speeding dark-store picking; shows why 10 km dispatches cause 79.9% late deliveries.
def simulate_sla_radius_recovery(
    max_radius_km: float = 3.5,
    sla_target_min: float = 15.0,
    pick_pack_min: float = 4.0,
    avg_speed_kmh: float = 18.0,
) -> Dict[str, Any]:
    if not 1.0 <= max_radius_km <= 10.0:
        raise ValueError("max_radius_km must be between 1.0 and 10.0 km.")
    if pick_pack_min < 1.0 or avg_speed_kmh <= 0.0:
        raise ValueError("pick_pack_min must be >= 1.0 and avg_speed_kmh > 0.")

    # Max feasible distance within SLA budget: (sla_target - pick_pack) * (speed / 60)
    max_feasible_km = max(0.0, (sla_target_min - pick_pack_min) * (avg_speed_kmh / 60.0))
    # Uniform distance distribution over [1.0, max_radius_km]
    if max_radius_km <= 1.0:
        on_time_rate = 100.0 if max_feasible_km >= 1.0 else 0.0
    else:
        covered = max(0.0, min(max_radius_km, max_feasible_km) - 1.0)
        on_time_rate = (covered / (max_radius_km - 1.0)) * 100.0
        if max_feasible_km >= max_radius_km:
            on_time_rate = 100.0

    baseline_on_time = SLA_VERIFIED_METRICS["on_time_pct"]
    return {
        "max_radius_km": max_radius_km,
        "sla_target_min": sla_target_min,
        "max_feasible_distance_km": round(max_feasible_km, 2),
        "projected_on_time_pct": round(on_time_rate, 1),
        "projected_late_pct": round(100.0 - on_time_rate, 1),
        "sla_uplift_pp": round(on_time_rate - baseline_on_time, 1),
    }


# Generate a deterministic synthetic 6-table Zepto dataset (Orders, Hubs, Products, Delivery, Returns, Inventory) so the recovered notebook runs out of the box.
def generate_synthetic_zepto_tables(n_orders: int = 1000, seed: int = 42) -> Dict[str, List[Dict[str, Any]]]:
    if not 100 <= n_orders <= 10000:
        raise ValueError("n_orders must be between 100 and 10,000.")
    rng = random.Random(seed)
    cities = ["Mumbai", "Bangalore", "Pune", "Jaipur"]
    hubs = [
        {"StoreID": 2001 + i, "StoreName": f"Zepto Hub {i + 1}", "City": cities[i % 4], "StoreCapacity": rng.randint(800, 1400)}
        for i in range(25)
    ]
    catalog = [
        (1001, "Aashirvaad Atta 5kg", "Aashirvaad", "Grocery", 340),
        (1002, "Fortune Sunflower Oil 1L", "Fortune", "Grocery", 165),
        (1003, "Bournvita 500g", "Cadbury", "Grocery", 260),
        (1004, "Dove Body Wash 250ml", "Dove", "Personal Care", 240),
        (1005, "Colgate Total 200g", "Colgate", "Personal Care", 190),
        (1006, "Sprite 2L", "Coca-Cola", "Beverages", 98),
        (1007, "Frooti Mango Drink 1L", "Parle Agro", "Beverages", 75),
        (1008, "Oreo Family Pack", "Oreo", "Snacks", 110),
        (1009, "Lays Classic Salted", "Lays", "Snacks", 50),
        (1010, "Amul Taaza Milk 1L", "Amul", "Dairy", 72),
        (1011, "Amul Butter 500g", "Amul", "Dairy", 285),
        (1012, "Organic Tomatoes 1kg", "FarmFresh", "Vegetables", 65),
        (1013, "Eveready AA Pack", "Eveready", "Electronics", 140),
    ]
    products = [
        {"ProductID": pid, "ProductName": pname, "Brand": brand, "Category": cat, "UnitPrice": price}
        for pid, pname, brand, cat, price in catalog
    ]
    # Weight categories roughly toward verified distribution
    weights = [18, 15, 12, 14, 12, 12, 10, 8, 6, 9, 8, 5, 3]
    days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]

    orders: List[Dict[str, Any]] = []
    deliveries: List[Dict[str, Any]] = []
    returns: List[Dict[str, Any]] = []
    ret_id = 17001

    for idx in range(n_orders):
        oid = 10001 + idx
        hub = rng.choice(hubs)
        prod = rng.choices(products, weights=weights, k=1)[0]
        qty = rng.randint(1, 4)
        amt = prod["UnitPrice"] * qty
        dist = round(rng.uniform(1.0, 10.0), 2)
        is_late = dist > 2.8
        orders.append(
            {
                "OrderID": oid,
                "StoreID": hub["StoreID"],
                "ProductID": prod["ProductID"],
                "DayOfWeek": days[idx % 7],
                "Quantity": qty,
                "TotalAmount": amt,
                "DeliveryStatus": "Late" if is_late else "On Time",
            }
        )
        deliveries.append({"OrderID": oid, "DistanceTraveled": dist, "DeliveryStatus": "Late" if is_late else "On Time"})

        ret_prob = 0.136 if prod["Category"] == "Vegetables" else (0.118 if prod["Category"] == "Dairy" else 0.095)
        if rng.random() < ret_prob:
            returns.append(
                {
                    "ReturnID": ret_id,
                    "OrderID": oid,
                    "ProductID": prod["ProductID"],
                    "StoreID": hub["StoreID"],
                    "ReturnReason": "Stale Product" if prod["Category"] in {"Vegetables", "Dairy"} else "Damaged Item",
                    "RefundAmount": amt,
                }
            )
            ret_id += 1

    inventory = [
        {"StoreID": h["StoreID"], "StockQuantity": rng.randint(21500, 25500)}
        for h in hubs
    ]
    return {
        "orders": orders,
        "dark_warehouses": hubs,
        "products": products,
        "delivery": deliveries,
        "returns": returns,
        "inventory": inventory,
    }


if __name__ == "__main__":
    print("Top 3 Category Pareto:", compute_category_pareto()[:3])
    print("SLA Recovery (3.5 km cap, 15 min SLA):", simulate_sla_radius_recovery(3.5, 15.0))
    tables = generate_synthetic_zepto_tables(500, seed=42)
    print("Synthetic Table Row Counts:", {k: len(v) for k, v in tables.items()})
