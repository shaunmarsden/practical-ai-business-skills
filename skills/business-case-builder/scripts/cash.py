"""Incremental undiscounted cash flows in one currency, exact arithmetic."""
from fractions import Fraction
import sys

def assess(initial,*pairs):
    if not pairs or len(pairs)%2:
        raise ValueError("Give cost and benefit for every month")
    vals=[Fraction(str(x)) for x in (initial,)+pairs]
    if min(vals)<0:
        raise ValueError("Use non-negative cost and benefit columns")
    cost=vals[0]
    benefit=Fraction(0)
    balances=[]
    for c,b in zip(vals[1::2],vals[2::2]):
        cost+=c
        benefit+=b
        balances.append(benefit-cost)
    first=next((i for i,x in enumerate(balances,1) if x>=0),None)
    return dict(months=len(balances),cost=cost,benefit=benefit,net=benefit-cost,
                roi_pct=100*(benefit-cost)/cost if cost else None,
                break_even_average=cost/len(balances),first_nonnegative_month=first,
                later_deficit=bool(first and any(x<0 for x in balances[first:])),
                balances=balances)

if __name__=='__main__':
    for k,v in assess(*sys.argv[1:]).items():
        print(k, v if k!='balances' else ' '.join(map(str,v)))
