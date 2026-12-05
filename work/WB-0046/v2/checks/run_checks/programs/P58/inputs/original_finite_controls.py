"""Original exact checks using definitions, without importing earlier programs."""
from collections import Counter
from itertools import product
from pathlib import Path
import json

events=[]
def record(name, actual, expected):
    assert actual == expected, (name,actual,expected)
    events.append({'name':name,'actual':actual,'expected':expected,'passed':True})
def compose(p,q):
    return tuple(p[q[i]] for i in range(len(p)))
def conv_sets(A,B,mul):
    return Counter(mul(a,b) for a in A for b in B)

e=(0,1,2); h=(1,0,2); s=(1,2,0)
H={e,h}; Hs={compose(t,s) for t in H}
record('S3 forward convolution profile',sorted(conv_sets(H,Hs,compose).values(),reverse=True),[2,2])
record('S3 reversed convolution profile',sorted(conv_sets(Hs,H,compose).values(),reverse=True),[1,1,1,1])
record('Z4 three-point self-convolution',dict(sorted(conv_sets({0,1,2},{0,1,2},lambda a,b:(a+b)%4).items())),{0:2,1:2,2:3,3:2})
record('noninterval top two convolution entries',sum(sorted(conv_sets({0,1,3,4},{0,1,3,4},lambda a,b:a+b).values(),reverse=True)[:2]),6)
record('interval top two convolution entries',sum(sorted(conv_sets({0,1,2,3},{0,1,2,3},lambda a,b:a+b).values(),reverse=True)[:2]),7)
v=[1,0,0]; f=[2,1,1]
for n in range(13):
    c=(4**n-1)//3
    record(f'Z3 convolution power {n}',v,[c+1,c,c])
    v=[sum(v[j]*f[(i-j)%3] for j in range(3)) for i in range(3)]

# P1(F5), index5 denotes infinity.
p=5; points=tuple(range(p+1))
def mobius(a,b,c,d):
    ans=[]
    for z in points:
        num,den=(a,c) if z==p else ((a*z+b)%p,(c*z+d)%p)
        ans.append(p if den%p==0 else num*pow(den,-1,p)%p)
    return tuple(ans)
G={mobius(a,b,c,d) for a,b,c,d in product(range(p),repeat=4) if (a*d-b*c)%p}
V={mobius(1,0,0,1),mobius(-1,0,0,1),mobius(0,1,1,0),mobius(0,-1,1,0)}
def inv(t):
    return tuple(t.index(i) for i in range(len(t)))
def conjugate(g,v):
    return compose(compose(g,v),inv(g))
normalizer={g for g in G if {conjugate(g,v) for v in V}==V}
record('PGL2(F5) cardinality',len(G),120)
record('standard Klein subgroup cardinality',len(V),4)
record('normalizer cardinality',len(normalizer),24)
record('translation preserves six-point set but does not normalize V',mobius(1,1,0,1) in G and mobius(1,1,0,1) not in normalizer,True)
identity=tuple(range(p+1)); fixed=set()
for v in V-{identity}:
    fixed.update(i for i in points if v[i]==i)
record('union of fixed points in characteristic five',sorted(fixed),list(points))
result={'model':'GPT-6 Astra Pro','role':'targeted mathematical finite controls',
        'human_or_formal_check':'none','source_programs_imported':False,
        'events':events,'all_passed':True}
target=Path(__file__).with_name('original_finite_controls_result.json')
target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(json.dumps({'checks':len(events),'all_passed':True,'result':str(target)}))
