"""Local threshold checks using exact rational inputs. Pass decimal strings."""
from fractions import Fraction
def scenario(price,value,target):
    vals=(price,value,target)
    if not all(type(v) is str and 0<len(v)<=32 and v.isascii() and v.replace(".","",1).isdigit() for v in vals):
        raise ValueError("Use ordinary decimal strings")
    p,v,t=map(Fraction,vals)
    if min(p,v)<=0 or not 0<=t<1: raise ValueError("Check positive amounts and target fraction")
    threshold=v*(1-t)
    return dict(margin=float((v-p)/v),upside=float((v-p)/p),threshold=float(threshold),meets=p<=threshold)
