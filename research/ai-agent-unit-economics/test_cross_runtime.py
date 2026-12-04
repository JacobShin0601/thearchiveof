"""Compare shared nonnegative-capacity cases across Python and browser math."""
import importlib.util
import json
import subprocess
import sys
import unittest
from dataclasses import replace
from pathlib import Path

here = Path(__file__).resolve().parent
repo = here.parent.parent
spec = importlib.util.spec_from_file_location('reference_roi', here / '06-ai-roi-reference-model.py')
model = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = model
spec.loader.exec_module(model)

class Parity(unittest.TestCase):
    def test_scenarios(self):
        inputs = model.Inputs()
        cases = [inputs, replace(inputs, volume=0), replace(inputs, success=1),
                 replace(inputs, realization=0), replace(inputs, review_hours=0)]
        for x in cases:
            p = model.calculate(x)
            js = dict(volume=x.volume,eligible=x.eligible*100,adoption=x.adoption*100,
                      baseline=x.baseline_hours*60,review=x.review_hours*60,
                      fallback=x.fallback_hours*60,success=x.success*100,wage=x.wage,
                      variable=x.variable_cost,realization=x.realization*100,
                      initial=x.initial,fixed=x.fixed)
            program = "import('./src/lib/enterprise-ai-roi.mjs').then(m=>console.log(JSON.stringify(m.calculate(JSON.parse(process.argv[1])))))"
            result = subprocess.run(['node','-e',program,json.dumps(js)],cwd=repo,check=True,capture_output=True,text=True)
            j = json.loads(result.stdout)
            for a,b in [('applied','n'),('net_hours','netHours'),('potential','potential'),('modeled_benefit','benefit'),('recurring','recurring'),('first_year_cost','total'),('first_year_roi','roi'),('payback_months','paybackMonths'),('break_even_realization','breakEven')]:
                if p[a] is None: self.assertIsNone(j[b],a)
                else: self.assertAlmostEqual(p[a],j[b],delta=max(1e-7,abs(p[a])*1e-12),msg=a)

    def test_yearly_cash_flow_parity(self):
        x = model.Inputs()
        volumes = [10000,12000,15000,18000,20000]
        adoption = [.2,.3,.4,.5,.6]
        fixed = [30000000,31000000,32000000,33000000,34000000]
        p = model.scenario(x, volumes, adoption, fixed, .10)
        annual = [dict(volume=v,fixed=f,variable=x.variable_cost) for v,f in zip(volumes,fixed)]
        code = "import('./src/lib/enterprise-ai-roi.mjs').then(m=>console.log(JSON.stringify(m.cashScenario(m.defaults,[20,30,40,50,60],.1,0,0,JSON.parse(process.argv[1])))))"
        result = subprocess.run(['node','-e',code,json.dumps(annual)],cwd=repo,check=True,capture_output=True,text=True)
        j = json.loads(result.stdout)
        self.assertAlmostEqual(p['npv'],j['npv'],delta=.001)
        if p['irr'] is None: self.assertIsNone(j['irr'])
        else: self.assertAlmostEqual(p['irr'],j['irr'],delta=1e-10)
        for a,b in [('payback_years','paybackYears'),('discounted_payback_years','discountedPaybackYears')]:
            if p[a] is None: self.assertIsNone(j[b])
            else: self.assertAlmostEqual(p[a],j[b],delta=1e-10)
        for a,b in zip(p['years'],j['flows']): self.assertAlmostEqual(a['net_cash_flow'],b,delta=.001)

    def test_conventional_irr_and_discounted_payback(self):
        p=model.scenario(model.Inputs(),[20000]*5,[.6]*5,[30000000]*5,.10)
        code="import('./src/lib/enterprise-ai-roi.mjs').then(m=>console.log(JSON.stringify(m.cashScenario(m.defaults,[60,60,60,60,60],.1,0,0))))"
        result=subprocess.run(['node','-e',code],cwd=repo,check=True,capture_output=True,text=True)
        j=json.loads(result.stdout)
        self.assertAlmostEqual(p['irr'],j['irr'],delta=1e-10)
        self.assertAlmostEqual(p['discounted_payback_years'],j['discountedPaybackYears'],delta=1e-10)

    def test_negative_capacity_is_deliberately_different(self):
        x=replace(model.Inputs(),review_hours=1)
        self.assertTrue(model.calculate(x)['negative_capacity_is_cash_assumed'])
        scenario=model.scenario(x,[20000],[.6],[30000000],0)
        self.assertEqual(scenario['years'][0]['cash_labor_benefit'],0)
        # Browser calculate intentionally withholds ROI; its cash scenario follows
        # the explicit incremental cash basis of Python scenario().

if __name__ == '__main__': unittest.main()
