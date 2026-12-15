from math import isfinite
def check(*xs):
    if not all(type(x) in (float,int) and isfinite(x) for x in xs):
        raise ValueError('Finite numbers required')

def price_effect(duration,bps):
    check(duration,bps)
    if duration<0: raise ValueError('Positive-duration examples only')
    return -duration*bps/10000
