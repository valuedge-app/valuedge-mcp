from math import isfinite
def check(*xs):
    if not all(type(x) in (float,int) and isfinite(x) for x in xs):
        raise ValueError('Finite numbers required')

def path(capital,returns,spending):
    check(capital)
    if capital<0 or not returns or len(returns)!=len(spending):raise ValueError('Check path')
    for i,(r,w) in enumerate(zip(returns,spending),1):
        check(r,w)
        if r< -1 or w<0:raise ValueError('Check cash flows')
        capital=capital*(1+r)-w
        if capital<0:return 0,i,-capital
    return capital,None,0
