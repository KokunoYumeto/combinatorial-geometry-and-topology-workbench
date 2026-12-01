#!/usr/bin/env python3
"""Fresh bounded check of B0 intersect U1 and the 288 ordered products."""
from pathlib import Path
import argparse, json
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output', type=Path,
                    default=Path(__file__).resolve().parents[1]/'audits/inventory/INDEPENDENT_MODULAR601_TYPING_RESULT.json')
output=parser.parse_args().output
def mm(a,b,n):return ((a[0]*b[0]+a[1]*b[2])%n,(a[0]*b[1]+a[1]*b[3])%n,(a[2]*b[0]+a[3]*b[2])%n,(a[2]*b[1]+a[3]*b[3])%n)
def canon(q):return min(tuple(z%12 for z in q),tuple(-z%12 for z in q))
I=(1,0,0,1);A=(1,4,1,0);powers=[I]
for j in range(5):powers.append(mm(powers[-1],A,5))
# Keep the known character exponent as a third descriptor coordinate.
def mul(g,h):
    u,k,q=g;v,l,t=h;a=powers[k]
    return (((u[0]+a[0]*v[0]+a[1]*v[1])%5,(u[1]+a[2]*v[0]+a[3]*v[1])%5),(k+l)%6,canon(mm(q,t,12)))
one=((0,0),0,I);r=((0,0),5,(1,1,0,1));x=((1,0),3,canon((0,-1,1,0)));lam=((0,0),0,(5,0,0,5))
U0=[];g=one
for j in range(12):U0.append(g);g=mul(g,r)
assert g==one and len(set(U0))==12
U1={mul(x,mul(g,x)) for g in U0};T={one,lam}
B0={mul(g,t) for g in U0 for t in T}
products={mul(g,mul(t,h)) for g in U0 for t in T for h in U1}
assert len(B0)==24 and len(U1)==12 and B0&U1=={one} and len(products)==288
result={'status':'PASS','U0_order':12,'T_order':2,'U1_order':12,'B0_order':24,'B0_intersect_U1_order':1,'ordered_product_input_count':288,'distinct_product_count':len(products),'scope':'Faithful-typing clause only; original six-claim frozen proof unchanged.'}
output.parent.mkdir(parents=True,exist_ok=True)
output.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result))
