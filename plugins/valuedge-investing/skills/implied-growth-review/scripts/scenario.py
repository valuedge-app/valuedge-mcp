"""Optional local arithmetic for hypothetical scenarios. Rates use basis points."""
from math import isfinite


def bounded(x, low, high, integer=False):
    if type(x) not in (int, float) or (integer and type(x) is not int):
        raise ValueError("Invalid numeric type")
    if not low <= x <= high or not isfinite(x):
        raise ValueError("Value outside accepted range")
    return x


def hurdle(price, current_eps, exit_pe, years, price_return_bps):
    """Price-only return in bps per year. Return the annual EPS rate as a fraction."""
    bounded(price, 1e-6, 1e10)
    bounded(current_eps, 1e-6, 1e10)
    bounded(exit_pe, 0.1, 1000)
    bounded(years, 1, 30, True)
    bounded(price_return_bps, -9900, 50000, True)
    end = price * (1 + price_return_bps / 10000)**years
    eps = end / exit_pe
    return dict(required_end_price=end, required_end_eps=eps,
                implied_eps_cagr=(eps / current_eps)**(1 / years) - 1)
