"""Flat percentage, two-decimal currency. No I/O beyond numeric CLI and stdout."""
from fractions import Fraction as F
from math import ceil
import sys
def quote(price,low,high,target,percent,fixed,cost):
    q,l,h,t,p,k,c=map(lambda x:F(str(x)),(price,low,high,target,percent,fixed,cost))
    if not (0<l<=h and 0<=p<100 and min(q,t,k,c)>=0):
        raise ValueError("Check hours, costs and percentage")
    f=p/100
    fees=q*f+k
    net=q-fees-c
    floor=F(ceil(100*(h*t+k+c)/(1-f)),100)
    return dict(gross=q,fees=fees,expenses=c,proceeds=net,at_low=net/l,at_high=net/h,minimum=floor,meets_target=net>=t*h)
if __name__=='__main__':
    for label,value in quote(*sys.argv[1:]).items():
        if isinstance(value,bool):
            print(label,value)
        else:
            cents=round(abs(value)*100)
            print(label,('-' if value<0 else '')+f'{cents//100}.{cents%100:02}')
