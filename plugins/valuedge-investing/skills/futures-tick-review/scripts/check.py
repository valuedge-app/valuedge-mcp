from math import isfinite
def check(*xs):
    if not all(type(x) in (float,int) and isfinite(x) for x in xs):
        raise ValueError('Finite numbers required')

def net(side,entry,exit,tick,value,count,fees):
    check(entry,exit,tick,value,count,fees)
    if side not in ('long','short') or type(count)!=int or min(tick,value,count)<=0 or fees<0:raise ValueError('Check contract')
    return (1 if side=='long' else -1)*(exit-entry)/tick*value*count-fees
