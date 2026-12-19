import unittest

import pandas as pd
from build import ROOT, forecast


class PlanTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plan = pd.read_csv(ROOT / "data/plan.csv")
        cls.preset = pd.read_csv(ROOT / "data/scenarios.csv")
        cls.series, summary = forecast(cls.plan, cls.preset)
        cls.summary = summary.set_index("scenario")

    def test_base_reconciliation(self):
        base = self.series.query("scenario=='Base plan'")
        self.assertEqual(base.revenue.tolist(), [8100, 117500, 354100, 882400, 1801800])
        self.assertEqual(base.operating.tolist(), [-160305, -188375, -143605, 94280, 691710])
        self.assertEqual(base.closing_cash.iloc[-1], 943705)
        self.assertEqual(self.summary.loc["Base plan", "recovery"], 5)

    def test_accounting_identity(self):
        for name, rows in self.series.groupby("scenario"):
            self.assertLess(
                (rows.operating.cumsum() + 650000 - rows.closing_cash).abs().max(), 0.01
            )
            self.assertLess(
                (rows.revenue - rows.ads - rows.subscriptions - rows.employers).abs().max(), 0.01
            )

    def test_no_ads(self):
        a = self.summary.loc["No advertising"]
        self.assertEqual(a.y4_operating, -720)
        self.assertAlmostEqual(a.y4_gap, 757.89)
        self.assertEqual(a.first_profit, 5)
        self.assertTrue(pd.isna(a.recovery))

    def test_downside(self):
        a = self.summary.loc["Combined downside"]
        self.assertEqual(a.first_shortfall, 3)
        self.assertEqual(a.bridge_needed, 333545)

    def test_sensitivity(self):
        grid = pd.read_csv(ROOT / "results/sensitivity.csv")
        self.assertEqual(len(grid), 55)
        self.assertTrue(
            grid.groupby("employer_pct")
            .y4_operating.apply(lambda x: x.is_monotonic_increasing)
            .all()
        )
        self.assertEqual(grid.query("employer_pct==100 and ad_pct==0").y4_operating.iloc[0], -720)

    def test_invalid_margin(self):
        with self.assertRaises(AssertionError):
            forecast(self.plan, self.preset.assign(variable_pct=100))
