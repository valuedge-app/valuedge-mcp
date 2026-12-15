"""Optional local arithmetic for hypothetical scenarios. Rates use basis points."""
from math import isfinite


def bounded(x, low, high, integer=False):
    if type(x) not in (int, float) or (integer and type(x) is not int):
        raise ValueError("Invalid numeric type")
    if not low <= x <= high or not isfinite(x):
        raise ValueError("Value outside accepted range")
    return x


def grid(annual_fcfe_per_share, cost_of_equity_bps, terminal_growth_bps, step_bps):
    """Nine scenarios ordered by cost of equity and then terminal growth."""
    if not isinstance(annual_fcfe_per_share, list) or not 1 <= len(annual_fcfe_per_share) <= 20:
        raise ValueError("Supply 1 to 20 year-end equity flows per share")
    flows = [bounded(v, -1e9, 1e9) for v in annual_fcfe_per_share]
    if flows[-1] <= 0:
        raise ValueError("Normalize the final positive equity flow")
    cost = bounded(cost_of_equity_bps, 1, 5000, True)
    growth = bounded(terminal_growth_bps, -5000, 3000, True)
    step = bounded(step_bps, 1, 500, True)
    rows = []
    for r in (cost-step, cost, cost+step):
        for g in (growth-step, growth, growth+step):
            cell = dict(cost_of_equity_bps=r, terminal_growth_bps=g)
            if r <= 0 or r <= g:
                cell.update(status="invalid_rate_spread", value_per_share=None)
            else:
                factor = 1 + r / 10000
                explicit = sum(cf / factor**year for year, cf in enumerate(flows, 1))
                terminal = flows[-1] * (10000 + g) / (r - g) / factor**len(flows)
                cell.update(status="calculated", explicit_pv=explicit, terminal_pv=terminal,
                            value_per_share=explicit + terminal)
            rows.append(cell)
    return rows
