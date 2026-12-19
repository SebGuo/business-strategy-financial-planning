"""Reconcile the drivers, compute five-year cash projections and export a stress grid."""

import sqlite3
from pathlib import Path

import pandas as pd
from render import render

ROOT = Path(__file__).resolve().parent


def forecast(plans, assumptions):
    assert list(plans.year) == list(range(1, 6))
    assert assumptions.scenario.is_unique and assumptions.variable_pct.between(0, 99).all()
    assert assumptions.drop(columns="scenario").ge(0).all().all()
    db = sqlite3.connect(":memory:")
    plans.to_sql("plan", db, index=False)
    assumptions.to_sql("scenarios", db, index=False)
    db.executescript((ROOT / "sql/plan.sql").read_text())
    annual = pd.read_sql("SELECT * FROM forecast ORDER BY scenario,year", db)
    summary = pd.read_sql((ROOT / "sql/decisions.sql").read_text(), db)
    return annual, summary


def main():
    plan = pd.read_csv(ROOT / "data/plan.csv")
    cases = pd.read_csv(ROOT / "data/scenarios.csv")
    annual, summary = forecast(plan, cases)
    annual.to_csv(ROOT / "results/forecast.csv", index=False)
    summary.to_csv(ROOT / "results/decisions.csv", index=False)
    grid = pd.DataFrame(
        [
            dict(cases.iloc[0], scenario=f"E{e}-A{a}", employer_pct=e, ad_pct=a)
            for e in range(70, 121, 5)
            for a in range(0, 101, 25)
        ]
    )
    _, sensitivity = forecast(plan, grid)
    grid[["scenario", "employer_pct", "ad_pct"]].merge(sensitivity, on="scenario").to_csv(
        ROOT / "results/sensitivity.csv", index=False
    )
    render()


if __name__ == "__main__":
    main()
