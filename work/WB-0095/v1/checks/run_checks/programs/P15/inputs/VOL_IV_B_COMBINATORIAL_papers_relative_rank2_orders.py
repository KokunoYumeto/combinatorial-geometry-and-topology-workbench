#!/usr/bin/env python3
"""Independent rank-two chirotope order enumeration for alternating deletion.
No candidate proof opened; each row is checked directly for localization signs.
"""
from itertools import permutations
from collections import Counter
from pathlib import Path
import json

def valid(q):
 n=len(q)
 for i in range(n):
  row=[q[i][j%n] for j in range(i+1,i+n)]
  assert all(x in [-1,0,1] for x in row)
  if row.count(0)>1:return False
  nz=[x for x in row if x]
  if sum(x!=y for x,y in zip(nz,nz[1:]))>1:return False
  if 0 in row:
   k=row.index(0)
   for sign in (-1,1):
    resolved=row[:];resolved[k]=sign
    if sum(x!=y for x,y in zip(resolved,resolved[1:]))>1:return False
 return True

def main():
 assert valid([[0,1,1],[-1,0,1],[-1,-1,0]])
 assert not valid([[0,1,-1,1],[-1,0,1,1],[1,-1,0,1],[-1,-1,-1,0]])
 rows=[]
 for n in range(3,10):
  counts={}
  for cut in range(2,n+1):
   signs=[1]+[1 if j<cut else -1 for j in range(1,n)]
   count=0
   for order in permutations(range(1,n)):
    rank={i:k for k,i in enumerate(order)};q=[[0]*n for _ in range(n)]
    for i in range(1,n):q[0][i]=signs[i];q[i][0]=-signs[i]
    for i in range(1,n):
     for j in range(i+1,n):q[i][j]=signs[i]*signs[j]*(1 if rank[i]<rank[j] else -1);q[j][i]=-q[i][j]
    if valid(q):count+=1
   counts[cut-1]=count
  rows.append({'n':n,'by_positive_initial_block':counts,'stable_total':sum(counts.values())})
 print(json.dumps(rows,indent=2));Path('VOL_IV_B_COMBINATORIAL_papers_relative_rank2_orders.json').write_text(json.dumps(rows,indent=2)+'\n')
if __name__=='__main__':main()
