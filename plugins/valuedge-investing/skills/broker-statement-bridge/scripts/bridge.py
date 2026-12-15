"""Aligned long holdings, FX quoted as reporting currency per local unit."""
from fractions import Fraction
def reconcile(q0,p0,f0,q1,p1,f1):
    values=(q0,p0,f0,q1,p1,f1)
    if any(type(v) not in (int,float) or not 0<=v<=1e24 for v in values) or min(p0,p1,f0,f1)<=0:
        raise ValueError("Expected matched long quantities, positive prices and FX")
    a,b,c,d,e,f=map(lambda x:Fraction(str(x)),values)
    result=((d-a)*b*c,d*(e-b)*c,d*e*(f-c))
    if sum(result)!=d*e*f-a*b*c: raise ArithmeticError("Unbalanced")
    return dict(zip(("quantity","price","fx","total"),map(float,(*result,sum(result)))))
