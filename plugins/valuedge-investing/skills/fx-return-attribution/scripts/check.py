from math import isfinite
def check(*xs):
    if not all(type(x) in (float,int) and isfinite(x) for x in xs):
        raise ValueError('Finite numbers required')

def home(local,initial_fx,final_fx):
    check(local,initial_fx,final_fx)
    if min(initial_fx,final_fx)<=0 or local< -1:raise ValueError('Check rates and return')
    return (1+local)*final_fx/initial_fx-1
