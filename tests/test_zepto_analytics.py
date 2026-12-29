"""Unit tests & sanitization guards for Project #13 (Zepto Quick-Commerce Analytics)."""

from __future__ import annotations

import json
import pathlib
import pytest

from src.zepto_analytics import (
    CATEGORY_REVENUE_VERIFIED,
    NOTEBOOK_BUG_FIXES,
    RETURN_RATE_BY_CATEGORY_VERIFIED,
    SLA_VERIFIED_METRICS,
    compute_category_pareto,
    generate_synthetic_zepto_tables,
    simulate_sla_radius_recovery,
)

REPO_ROOT = pathlib.Path(__file__).resolve().parents[1]


def test_category_pareto_top_three_dominate_revenue() -> None:
    pareto = compute_category_pareto()
    assert len(pareto) == 9
    assert pareto[0]["category"] == "Grocery"
    assert pareto[2]["cumulative_pct"] == pytest.approx(74.96, abs=0.2)
    assert pareto[-1]["cumulative_pct"] == pytest.approx(100.0, abs=0.05)


def test_sla_radius_cap_improves_on_time_rate() -> None:
    uncapped = simulate_sla_radius_recovery(max_radius_km=10.0, sla_target_min=15.0, pick_pack_min=4.0, avg_speed_kmh=18.0)
    capped = simulate_sla_radius_recovery(max_radius_km=3.5, sla_target_min=15.0, pick_pack_min=4.0, avg_speed_kmh=18.0)
    assert capped["projected_on_time_pct"] > uncapped["projected_on_time_pct"]
    assert capped["sla_uplift_pp"] > 50.0
    assert SLA_VERIFIED_METRICS["on_time_pct"] + SLA_VERIFIED_METRICS["late_pct"] == pytest.approx(100.0)

    with pytest.raises(ValueError):
        simulate_sla_radius_recovery(max_radius_km=25.0)


def test_synthetic_relational_tables_and_returns_ranking() -> None:
    t1 = generate_synthetic_zepto_tables(400, seed=42)
    t2 = generate_synthetic_zepto_tables(400, seed=42)
    assert t1 == t2
    assert len(t1["orders"]) == 400
    assert len(t1["delivery"]) == 400
    assert RETURN_RATE_BY_CATEGORY_VERIFIED[0]["category"] == "Vegetables"
    assert RETURN_RATE_BY_CATEGORY_VERIFIED[1]["category"] == "Dairy"
    assert len(NOTEBOOK_BUG_FIXES) == 4


def test_recovered_notebook_fixes_ascending_false_and_axis_labels() -> None:
    nb_path = REPO_ROOT / "notebooks" / "zepto_quick_commerce_eda_fixed.ipynb"
    nb = json.loads(nb_path.read_text(encoding="utf-8"))
    code_all = "\n".join("".join(c["source"]) for c in nb["cells"] if c["cell_type"] == "code")
    assert "ascending=False" in code_all
    assert "Revenue per Sq. Ft. Capacity" in code_all
    assert "Available Stock Units" in code_all
    assert "conatiner" not in code_all


def test_sanitization_no_pii_or_raw_csvs() -> None:
    assert list(REPO_ROOT.rglob("*.csv")) == []
    for p in REPO_ROOT.rglob("*"):
        if p.is_file() and p.suffix in {".py", ".md", ".ipynb"} and p.name != "test_zepto_analytics.py":
            txt = p.read_text(encoding="utf-8", errors="ignore")
            for tok in ("1062241595", "C:\\Users\\"):
                assert tok not in txt, f"Forbidden token '{tok}' found in {p}"
