from math import isfinite
def check(*xs):
    if not all(type(x) in (float,int) and isfinite(x) for x in xs):
        raise ValueError('Finite numbers required')

def costs(side,benchmark,fills,fees):
    check(benchmark,fees)
    if side not in ('buy','sell') or benchmark<=0 or fees<0 or not fills:raise ValueError('Check inputs')
    qty=cash=0.
    for q,p in fills:
        check(q,p)
        if min(q,p)<=0:raise ValueError('Bad fill')
        qty+=q;cash+=q*p
    cost=(cash-qty*benchmark)*(1 if side=='buy' else -1)+fees
    return cash/qty,cost,10000*cost/(qty*benchmark)
