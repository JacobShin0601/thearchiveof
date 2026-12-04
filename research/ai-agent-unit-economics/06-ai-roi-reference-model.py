"""Draft reference model. Fictional assumptions; resource value is not cash savings."""
from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True)
class Inputs:
    volume: float = 20000
    eligible: float = 1
    adoption: float = .6
    baseline_hours: float = .5
    review_hours: float = 5/60
    fallback_hours: float = .5
    success: float = .85
    wage: float = 50000
    variable_cost: float = 1500
    realization: float = .4
    initial: float = 50000000
    fixed: float = 30000000
    fte_hours: float = 1920

    def validate(self):
        for name, value in vars(self).items():
            if not isfinite(value) or value < 0:
                raise ValueError(f'{name} must be finite and nonnegative')
        for name in ('eligible', 'adoption', 'success', 'realization'):
            if getattr(self, name) > 1:
                raise ValueError(f'{name} must be between 0 and 1')
        if self.fte_hours == 0:
            raise ValueError('fte_hours must be positive')


def calculate(x: Inputs):
    x.validate()
    n = x.volume * x.eligible * x.adoption
    net_hours = n * (x.baseline_hours - x.review_hours - (1-x.success)*x.fallback_hours)
    potential = net_hours*x.wage
    # Negative value remains a resource burden; it is NOT assumed to be cash expense.
    resource_adjusted = potential*x.realization if potential >= 0 else potential
    variable = n*x.variable_cost
    recurring = x.fixed + variable
    total = x.initial + recurring
    # If potential is negative this is a resource-equivalent scenario, not financial ROI.
    annual_net = resource_adjusted-recurring
    return dict(applied=n, net_hours=net_hours, fte_capacity=net_hours/x.fte_hours,
                potential=potential, modeled_benefit=resource_adjusted,
                negative_capacity_is_cash_assumed=potential < 0,
                variable=variable, recurring=recurring, first_year_cost=total,
                first_year_net=resource_adjusted-total,
                first_year_roi=(resource_adjusted-total)/total if total else None,
                annual_operating_net=annual_net,
                payback_months=12*x.initial/annual_net if annual_net > 0 else None,
                break_even_realization=total/potential if potential > 0 else None)


def npv(initial, annual_cash_flows, discount_rate):
    if not isfinite(initial) or initial < 0 or not isfinite(discount_rate) or discount_rate <= -1:
        raise ValueError('invalid investment or discount rate')
    if any(not isfinite(c) for c in annual_cash_flows):
        raise ValueError('cash flows must be finite')
    return -initial + sum(c/(1+discount_rate)**t for t,c in enumerate(annual_cash_flows, 1))


def thresholds(x: Inputs):
    """Unclipped first-year break-even thresholds; None denotes no unique solution.

    Assumes positive net time, zero non-labor benefits and fixed cost committed.
    Feasibility must be assessed against each input's domain by the caller.
    """
    x.validate()
    hours = x.baseline_hours - x.review_hours - (1-x.success)*x.fallback_hours
    n = x.volume*x.eligible*x.adoption
    benefit_per_task = x.realization*x.wage*hours
    margin = benefit_per_task-x.variable_cost
    required_n = (x.initial+x.fixed)/margin if margin > 0 else None
    total = x.initial+x.fixed+n*x.variable_cost
    scale = n*x.realization*x.wage
    return {
        'applied_tasks': required_n,
        'adoption': required_n/(x.volume*x.eligible) if required_n is not None and x.volume*x.eligible > 0 else None,
        'eligibility': required_n/(x.volume*x.adoption) if required_n is not None and x.volume*x.adoption > 0 else None,
        'success': (total/scale-x.baseline_hours+x.review_hours+x.fallback_hours)/x.fallback_hours if scale > 0 and x.fallback_hours > 0 else None,
        'max_review_hours': x.baseline_hours-(1-x.success)*x.fallback_hours-total/scale if scale > 0 else None,
        'max_variable_cost': benefit_per_task-(x.initial+x.fixed)/n if n > 0 else None,
        'realization': total/(n*hours*x.wage) if n > 0 and hours*x.wage > 0 else None,
        'valid_for_positive_capacity': hours > 0,
        'assumptions': 'positive net capacity and no other benefits',
    }


def verified_outcome_cost(total_resource_cost, verified_outcomes):
    """Same scope and quality threshold for each alternative; includes failures."""
    if not all(isfinite(v) and v >= 0 for v in (total_resource_cost, verified_outcomes)):
        raise ValueError('cost and verified outcomes must be finite and nonnegative')
    return total_resource_cost/verified_outcomes if verified_outcomes else None


def cash_flow(initial, annual_net_cash_flows, discount_rate):
    """Explicit incremental after-tax cash flows supplied by analyst; end-of-year timing.

    A positive and then negative flow can create multiple IRRs; no general IRR is
    reported for non-conventional flows. Payback assumes interpolation within year.
    """
    annual_net_cash_flows = list(annual_net_cash_flows)
    present = npv(initial, annual_net_cash_flows, discount_rate)
    cumulative = -initial
    discounted_cumulative = -initial
    payback = 0.0 if initial == 0 else None
    discounted_payback = 0.0 if initial == 0 else None
    for year, value in enumerate(annual_net_cash_flows, 1):
        before = cumulative
        cumulative += value
        discounted = value/(1+discount_rate)**year
        dbefore = discounted_cumulative
        discounted_cumulative += discounted
        if payback is None and cumulative >= 0 and value > 0:
            payback = year-1-before/value
        if discounted_payback is None and discounted_cumulative >= 0 and discounted > 0:
            discounted_payback = year-1-dbefore/discounted
    # Uniqueness follows for nonnegative future cash flows with at least one > 0.
    irr = None
    irr_status = 'nonconventional or no unique IRR'
    if initial > 0 and annual_net_cash_flows and all(v >= 0 for v in annual_net_cash_flows) and any(v > 0 for v in annual_net_cash_flows):
        lo, hi = -0.999999, 1.0
        while npv(initial, annual_net_cash_flows, hi) > 0 and hi < 1e9:
            hi = hi*2+1
        if npv(initial, annual_net_cash_flows, lo) >= 0 and npv(initial, annual_net_cash_flows, hi) <= 0:
            for _ in range(100):
                mid = (lo+hi)/2
                if npv(initial, annual_net_cash_flows, mid) > 0: lo = mid
                else: hi = mid
            irr = (lo+hi)/2
            irr_status = 'unique conventional IRR'
        else:
            irr_status = 'root outside numerical search range'
    return {'cash_flows': [-initial]+annual_net_cash_flows, 'npv': present,
            'irr': irr, 'irr_status': irr_status, 'payback_years': payback,
            'discounted_payback_years': discounted_payback}


def scenario(x: Inputs, annual_volume, annual_adoption, annual_fixed, rate,
             other_cash_benefits=None, extra_cash_costs=None):
    """Annual scenario; realization is a user-specified cash conversion assumption.

    For negative capacity, additional paid labor is supplied explicitly in
    extra_cash_costs; no automatic cash charge is assumed. No tax adjustment is
    implicit. Other benefits must not overlap labor, cost or risk entries.
    """
    from dataclasses import replace
    n = len(annual_volume)
    if len(annual_adoption) != n or len(annual_fixed) != n:
        raise ValueError('annual arrays must have equal lengths')
    other_cash_benefits = [0]*n if other_cash_benefits is None else other_cash_benefits
    extra_cash_costs = [0]*n if extra_cash_costs is None else extra_cash_costs
    if len(other_cash_benefits) != n or len(extra_cash_costs) != n:
        raise ValueError('annual arrays must have equal lengths')
    years = []
    for volume, adoption, fixed, other, extra in zip(annual_volume, annual_adoption, annual_fixed, other_cash_benefits, extra_cash_costs):
        if not all(isfinite(v) and v >= 0 for v in (other, extra)):
            raise ValueError('other benefits and extra costs must be nonnegative and finite')
        r = calculate(replace(x, volume=volume, adoption=adoption, fixed=fixed, initial=0))
        cash_labor_benefit = max(0, r['potential'])*x.realization
        r['cash_labor_benefit'] = cash_labor_benefit
        r['net_cash_flow'] = cash_labor_benefit+other-extra-r['recurring']
        years.append(r)
    return {'years': years, **cash_flow(x.initial, [r['net_cash_flow'] for r in years], rate)}


if __name__ == '__main__':
    import json
    print(json.dumps(calculate(Inputs()), indent=2))
