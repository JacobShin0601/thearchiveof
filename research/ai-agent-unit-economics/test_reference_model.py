import importlib.util
from pathlib import Path
import unittest
from dataclasses import replace

spec = importlib.util.spec_from_file_location('roi_model', Path(__file__).with_name('06-ai-roi-reference-model.py'))
import sys
model = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = model
spec.loader.exec_module(model)

class ReferenceTests(unittest.TestCase):
    def test_default_oracle(self):
        r = model.calculate(model.Inputs())
        self.assertEqual(r['applied'], 12000)
        self.assertAlmostEqual(r['net_hours'], 4100)
        self.assertAlmostEqual(r['potential'], 205000000)
        self.assertAlmostEqual(r['modeled_benefit'], 82000000)
        self.assertAlmostEqual(r['first_year_roi'], -16/98)
        self.assertAlmostEqual(r['payback_months'], 12*50/34)
        self.assertAlmostEqual(r['break_even_realization'], 98/205)

    def test_zero_and_burden(self):
        x = model.Inputs()
        r = model.calculate(replace(x, volume=0))
        self.assertEqual(r['recurring'], 30000000)
        self.assertIsNone(r['break_even_realization'])
        self.assertIsNone(r['payback_months'])
        r = model.calculate(replace(x, review_hours=1, realization=0))
        self.assertLess(r['modeled_benefit'], 0)
        self.assertTrue(r['negative_capacity_is_cash_assumed'])
        self.assertIsNone(model.calculate(replace(x, initial=0, fixed=0, variable_cost=0))['first_year_roi'])

    def test_thresholds_and_outcomes(self):
        x = model.Inputs()
        t = model.thresholds(x)
        self.assertAlmostEqual(t['realization'], 98/205)
        self.assertAlmostEqual(t['adoption'], 80000000/((.4*50000*(.5-5/60-.15*.5))-1500)/20000)
        self.assertGreater(model.thresholds(replace(x, initial=1e9))['realization'], 1)
        self.assertIsNone(model.verified_outcome_cost(100, 0))
        self.assertEqual(model.verified_outcome_cost(100, 10), 10)

    def test_break_even_thresholds_recalculate(self):
        x = model.Inputs()
        t = model.thresholds(x)
        variants = [replace(x, adoption=t['adoption']),
                    replace(x, eligible=t['eligibility']) if t['eligibility'] <= 1 else None,
                    replace(x, success=t['success']) if 0 <= t['success'] <= 1 else None,
                    replace(x, review_hours=t['max_review_hours']) if t['max_review_hours'] >= 0 else None,
                    replace(x, variable_cost=t['max_variable_cost']) if t['max_variable_cost'] >= 0 else None,
                    replace(x, realization=t['realization'])]
        for variant in variants:
            if variant is not None:
                self.assertAlmostEqual(model.calculate(variant)['first_year_net'], 0, places=6)

    def test_cash_flow_and_irr(self):
        r = model.cash_flow(100, [60, 60], 0)
        self.assertEqual(r['npv'], 20)
        self.assertAlmostEqual(r['payback_years'], 1+40/60)
        self.assertAlmostEqual(r['discounted_payback_years'], r['payback_years'])
        self.assertAlmostEqual(model.npv(100, [60, 60], r['irr']), 0, places=8)
        self.assertIsNone(model.cash_flow(100, [230, -132], .1)['irr'])
        self.assertIsNone(model.cash_flow(100, [20, 20], .1)['payback_years'])
        r = model.scenario(model.Inputs(), [20000]*3, [.6]*3, [30000000]*3, 0)
        self.assertAlmostEqual(r['npv'], 52000000)
        self.assertAlmostEqual(r['years'][0]['net_cash_flow'], 34000000)
        r = model.scenario(replace(model.Inputs(), review_hours=1), [20000], [.6], [0], 0)
        self.assertEqual(r['years'][0]['cash_labor_benefit'], 0)
        self.assertEqual(r['years'][0]['net_cash_flow'], -18000000)

    def test_invalid_and_npv(self):
        for changes in ({'success': 1.1}, {'fte_hours': 0}, {'wage': float('nan')}):
            with self.assertRaises(ValueError): model.calculate(replace(model.Inputs(), **changes))
        self.assertEqual(model.npv(100, [50, 60], 0), 10)

if __name__ == '__main__': unittest.main()
