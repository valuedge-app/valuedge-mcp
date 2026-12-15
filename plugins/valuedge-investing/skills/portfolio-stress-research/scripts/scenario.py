"""Optional local arithmetic for hypothetical scenarios. Rates use basis points."""
from math import isfinite


def bounded(x, low, high, integer=False):
    if type(x) not in (int, float) or (integer and type(x) is not int):
        raise ValueError("Invalid numeric type")
    if not low <= x <= high or not isfinite(x):
        raise ValueError("Value outside accepted range")
    return x


def stress(positions):
    """Return a one-period long-only scenario. Omitted weight is assumed flat."""
    if not isinstance(positions, list) or not 1 <= len(positions) <= 100:
        raise ValueError("Expected 1 to 100 weights and shocks")
    total, impacts = 0, []
    for row in positions:
        if type(row) is not dict or set(row) != {"weight_bps", "shock_bps"}:
            raise ValueError("Only anonymous weight and shock pairs are accepted")
        w = bounded(row["weight_bps"], 1, 10000, True)
        s = bounded(row["shock_bps"], -10000, 50000, True)
        total += w
        if total > 10000:
            raise ValueError("Weight exceeds 100 percent")
        impacts.append(w * s)
    return dict(contributions=[v / 10000 for v in impacts],
                portfolio_return_bps=sum(impacts) / 10000,
                unchanged_weight_bps=10000 - total)
