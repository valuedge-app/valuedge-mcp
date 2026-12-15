from math import isfinite
def check(*xs):
    if not all(type(x) in (float,int) and isfinite(x) for x in xs):
        raise ValueError('Finite numbers required')

def twr(opening, events, close):
    check(opening,close)
    if opening<=0 or close<0: raise ValueError('Invalid boundary')
    factor,base,flows=1.,opening,0.
    for pre,flow in events:
        check(pre,flow)
        if pre<=0 or pre+flow<=0: raise ValueError('Split at wipeout or liquidation')
        factor*=pre/base
        base=pre+flow
        flows+=flow
    return factor*close/base-1,close-opening-flows
