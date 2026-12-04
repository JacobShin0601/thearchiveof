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

    def test_invalid_and_npv(self):
        for changes in ({'success': 1.1}, {'fte_hours': 0}, {'wage': float('nan')}):
            with self.assertRaises(ValueError): model.calculate(replace(model.Inputs(), **changes))
        self.assertEqual(model.npv(100, [50, 60], 0), 10)

if __name__ == '__main__': unittest.main()
