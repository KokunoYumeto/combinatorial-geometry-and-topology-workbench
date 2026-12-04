"""Independent definitions-based finite checks, 2 December 2026.
Python standard library only. No inputs or candidate-author code are used.
"""
import itertools,json

class Group:
    def __init__(self,name,els,law):
        self.name=name;self.els=els;self.n=len(els);self.index={a:i for i,a in enumerate(els)}
        self.mul=[[self.index[law(a,b)] for b in els] for a in els]
        self.inv=[next(j for j in range(self.n) if self.mul[i][j]==0 and self.mul[j][i]==0) for i in range(self.n)]
        self.all=frozenset(range(self.n))
    def power(self,a,k):
        r=0
        for _ in range(k):r=self.mul[r][a]
        return r
    def conv(self,f,g):
        out=[0]*self.n
        for a,x in enumerate(f):
            if x:
                for b,y in enumerate(g):
                    if y:out[self.mul[a][b]]+=x*y
        return tuple(out)
    def indicator(self,A):return tuple(int(i in A) for i in range(self.n))
    def translate(self,t,A):return frozenset(self.mul[t][a] for a in A)
    def subgroup(self,gens):
        S={0};change=True
        while change:
            old=set(S)
            S.update(self.mul[a][b] for a in old for b in gens)
            change=S!=old
        return frozenset(S)

def cyc(n):return Group('C'+str(n),list(range(n)),lambda a,b:(a+b)%n)
def dih(m):return Group('D'+str(2*m),[(i,j) for j in range(2) for i in range(m)],lambda a,b:((a[0]+(-1)**a[1]*b[0])%m,(a[1]+b[1])%2))
def sym3():return Group('S3',list(itertools.permutations(range(3))),lambda a,b:tuple(a[b[i]] for i in range(3)))
def prefix(v):
    out=[0];s=0
    for a in sorted(v,reverse=True):s+=a;out.append(s)
    return tuple(out)
def subsets(G):return [frozenset(i for i in range(G.n) if (b>>i)&1) for b in range(1<<G.n)]
def comonotone(f,g):return all((f[i]-f[j])*(g[i]-g[j])>=0 for i in range(len(f)) for j in range(i))
def nested(sets):return all(A<=B or B<=A for A in sets for B in sets)
def in_cone(f,family):
    return min(f)>=0 and all(frozenset(i for i,x in enumerate(f) if x>=t) in family for t in set(f) if t>0)

Gs=[cyc(n) for n in range(2,8)]+[sym3(),dih(4)]
weighted=[];wc=0
for G in Gs:
    allsets=subsets(G)
    for alpha,beta in [(2,1),(3,3)]:
        for m in range(1,G.n+1):
            cases=[]
            for A in allsets:
                if len(A)!=m:continue
                f=G.indicator(A)
                for d in range(1,G.n):
                    g=[0]*G.n;g[0]=alpha;g[d]=beta
                    actual=G.conv(f,g)
                    Ad={G.mul[a][d] for a in A};r=len(A&Ad)
                    expected=tuple(sorted([alpha+beta]*r+[alpha]*(m-r)+[beta]*(m-r)+[0]*(G.n-2*m+r),reverse=True))
                    assert tuple(sorted(actual,reverse=True))==expected
                    defect=sum(1 for a in A if G.mul[a][d] not in A)
                    assert defect==m-r
                    cases.append((r,prefix(actual)))
                    wc+=1
            D=max(r for r,p in cases)
            torsion_condition=any(m%next(k for k in range(1,G.n+1) if G.power(d,k)==0)==0 for d in range(1,G.n))
            assert D==(m if torsion_condition else m-1)
            envelope=tuple(max(p[k] for r,p in cases) for k in range(G.n+1))
            assert all((p==envelope)==(r==D) for r,p in cases)
            weighted.append([G.name,m,alpha,beta,D])

complement_cases=0
for G in [cyc(4),cyc(5),sym3(),dih(4)]:
    sets=subsets(G);profiles={};maxima={}
    for A in sets:
        f=G.indicator(A)
        for B in sets:
            p=prefix(G.conv(f,G.indicator(B)));profiles[A,B]=p;key=(len(A),len(B))
            maxima[key]=tuple(max(a,b) for a,b in zip(maxima.get(key,(0,)*(G.n+1)),p))
    def extremal(A,B):return profiles[A,B]==maxima[len(A),len(B)]
    for A in sets:
        for B in sets:
            assert extremal(A,B)==extremal(G.all-A,B)==extremal(A,G.all-B)
            u=G.conv(G.indicator(A),G.indicator(B));v=G.conv(G.indicator(G.all-A),G.indicator(B))
            assert all(prefix(v)[k]==k*len(B)-len(A)*len(B)+prefix(u)[G.n-k] for k in range(G.n+1))
            complement_cases+=1

local_cases=0;good_gradings=0;products=0;reflection_cases=0;coset_summaries=[]
for G in Gs+[cyc(9)]:
    subs={G.subgroup([a,b]) for a in range(G.n) for b in range(G.n)}
    for K in sorted(subs,key=lambda s:(len(s),tuple(sorted(s)))):
        if K==G.all:continue
        for v in range(G.n):
            if frozenset(G.mul[G.mul[v][k]][G.inv[v]] for k in K)!=K:continue
            vK=G.translate(v,K);f=G.indicator(G.all-vK)
            for r in range(1,9):
                local_cases+=1
                vr=G.power(v,r)
                predicted=(vr in K) if r%2==0 else (vr not in K and G.power(v,2*r) in K)
                powers=[f]
                for _ in range(2*r):powers.append(G.conv(powers[-1],f))
                compatible=all(comonotone(powers[i],powers[j]) for i in range(len(powers)) for j in range(i) if (i-j)%r==0)
                assert compatible==predicted
                if not predicted:continue
                good_gradings+=1;families=[]
                for j in range(r):
                    if r%2==0:
                        S=G.translate(G.power(v,j),K)
                        F={G.all, S if j%2==0 else G.all-S}
                    else:
                        even=j if j%2==0 else j+r;odd=j if j%2 else j+r
                        F={G.all,G.translate(G.power(v,even),K),G.all-G.translate(G.power(v,odd),K)}
                    assert nested(F);families.append(F)
                assert in_cone(f,families[1%r])
                for i in range(r):
                    for j in range(r):
                        assert any(nested(list(families[i])+[G.translate(t,B) for B in families[j]]) for t in range(G.n))
                        for A in families[i]:
                            for B in families[j]:
                                assert in_cone(G.conv(G.indicator(A),G.indicator(B)),families[(i+j)%r]);products+=1
                lifts=[w for w in G.translate(G.power(v,2),K) if G.power(w,r)==0]
                if lifts:
                    reflection_cases+=1;w=lifts[0]
                    for j,F in enumerate(families):
                        for A in F:
                            reflected=frozenset(G.mul[G.power(w,j)][G.inv[a]] for a in A)
                            assert reflected==A
                    for i in range(r):
                        for j in range(r):
                            for A in families[i]:
                                for B in families[j]:assert max(G.conv(G.indicator(A),G.indicator(B)))==min(len(A),len(B))
                if G.name=='C9' and K==frozenset({0,3,6}) and v==1 and r==6:
                    assert not lifts;coset_summaries.append({'group':'C9','K':[0,3,6],'v':1,'r':6,'grading_exists':True,'reflection_lift_exists':False})

G=cyc(4);A=frozenset({0,1});K=frozenset({0,2})
p=G.conv(G.indicator(A),G.indicator(A));q=G.conv(G.indicator(K),G.indicator(K))
assert max(p)==2 and prefix(p)[2]==3 and prefix(q)[2]==4
x=(1,0);y=(0,1);actual=tuple(a+b for a,b in zip(x,y));sorted_sum=tuple(a+b for a,b in zip(sorted(x,reverse=True),sorted(y,reverse=True)))
assert not all(a<=b for a,b in zip(sorted(actual,reverse=True),sorted_sum))
assert all(a<=b for a,b in zip(prefix(actual),tuple(a+b for a,b in zip(prefix(x),prefix(y)))))
# Weighted asymmetry, independent of the two-point set degeneracy.
G=sym3();noncomm=next((x,b) for x in range(G.n) for b in range(G.n) if G.mul[x][b]!=G.mul[b][x]);x,b=noncomm
f=[0]*G.n;g=[0]*G.n;f[x]=2;f[G.mul[x][G.inv[b]]]=1;g[0]=2;g[b]=1
assert max(G.conv(f,g))==5 and max(G.conv(g,f))<5
out={'weighted_cases':wc,'weighted_parameter_summaries':weighted,'complement_cases':complement_cases,'local_label_cases':local_cases,'constructed_gradings':good_gradings,'checked_generator_products':products,'reflection_lift_cases':reflection_cases,'boundary_examples':coset_summaries,'controls':{'true_profile_and_prime_torsion_cases':True,'true_comonotonic_and_core_cases':True,'false_peak_implies_majorization_rejected':True,'false_sorted_entrywise_sum_rejected':True,'true_top_k_subadditivity':True,'false_universal_peak_symmetry_nonabelian_rejected':True,'false_quotient_parity_suffices_for_reflection_rejected':True},'scope':'Exact finite checks from multiplication and convolution definitions; uniform and infinite-group claims are proved separately.'}
print(json.dumps(out,indent=2,sort_keys=True))
