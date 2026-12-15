"""Endpoint comparison. Caller establishes like-for-like basis and time alignment."""
from math import isfinite
from fractions import Fraction
def move(stock0,stock1,index0,index1):
    xs=stock0,stock1,index0,index1
    if any(type(v) not in (int,float) or not 1e-24<=v<=1e24 or not isfinite(v) for v in xs):
        raise ValueError("Expected positive aligned endpoints")
    a,b,c,d=[Fraction(str(x)) for x in xs]
    rs,rb=b/a,d/c
    out=dict(stock_return=float(rs-1),benchmark_return=float(rb-1),spread_pp=float(100*(rs-rb)),relative_gain=float(rs/rb-1))
    if not all(isfinite(x) for x in out.values()): raise ValueError("Check magnitude")
    return out
