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


if __name__ == '__main__':
    import json
    print(json.dumps(calculate(Inputs()), indent=2))
