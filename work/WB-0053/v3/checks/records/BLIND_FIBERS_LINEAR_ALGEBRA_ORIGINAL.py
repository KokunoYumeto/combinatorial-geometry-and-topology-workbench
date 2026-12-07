from fractions import Fraction as Q
from pathlib import Path
from datetime import datetime, timezone
root=Path('/workspace/scratch/c80dffcaa5c0')
proof=root/'COMPLEXITY_JOINT/PART_A/AUDIT/papers/05_2612.00028v2/records/BLIND_FIBERS_REPROOF.md'
configs=0
vectors=0
for k in range(7):
    for l in range(5):
        n=2*k+l
        for seed in range(1,8):
            s=[Q((i+1)*(seed+2)-5,seed+1) for i in range(n)]
            d=[s[2*e]-s[2*e+1] for e in range(k)]
            x=[(s[2*e]+s[2*e+1])/2 for e in range(k)]+s[2*k:]
            rebuilt=[]
            for e in range(k):
                rebuilt.extend([x[e]+d[e]/2,x[e]-d[e]/2])
            rebuilt.extend(x[k:])
            assert rebuilt==s
            y=[s[2*e]+s[2*e+1] for e in range(k)]+s[2*k:]
            affine=[]
            for e in range(k):
                affine.extend([y[e]/2+d[e]/2,y[e]/2-d[e]/2])
            affine.extend(y[k:])
            assert affine==s
            flipped=[]
            for e in range(k):
                flipped.extend([s[2*e+1],s[2*e]])
            flipped.extend(s[2*k:])
            df=[flipped[2*e]-flipped[2*e+1] for e in range(k)]
            yf=[flipped[2*e]+flipped[2*e+1] for e in range(k)]+flipped[2*k:]
            assert df==[-t for t in d] and yf==y
            vectors+=1
        configs+=1
assert '[0,\\infty)' in proof.read_text()
assert 'Section 1' in proof.read_text()
print({'checked_at_utc':datetime.now(timezone.utc).isoformat(),'exact_fraction_configurations':configs,'exact_fraction_vectors':vectors,'checks':['s=P^T x+(1/2)D^T d','z=J y+(1/2)D^T Dz','edge-branch exchange fixes P and negates D','empty edge/leg coordinate arrays included'],'proof_bytes':proof.stat().st_size,'proof_lines':len(proof.read_text().splitlines())})
