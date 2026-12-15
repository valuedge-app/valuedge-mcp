from math import isfinite
def check(*xs):
    if not all(type(x) in (float,int) and isfinite(x) for x in xs):
        raise ValueError('Finite numbers required')

def long_expiry(kind,spot,strike,premium,multiplier,contracts,fees):
    check(spot,strike,premium,multiplier,contracts,fees)
    if kind not in ('call','put') or min(spot,premium,fees)<0 or min(strike,multiplier,contracts)<=0 or type(contracts)!=int:raise ValueError('Check long contract')
    intrinsic=max(0,spot-strike if kind=='call' else strike-spot)
    return (intrinsic-premium)*multiplier*contracts-fees
