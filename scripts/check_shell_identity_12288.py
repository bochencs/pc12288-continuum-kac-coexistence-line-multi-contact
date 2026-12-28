"""Exact rational check of the contour replacement identity on concentric shells (radii 0..8)."""
from fractions import Fraction
from itertools import product
from functools import lru_cache
from collections import defaultdict,Counter
M = 8
@lru_cache(None)
def physical_states(i,c):
    return (2*c,2*c+1)
@lru_cache(None)
def onsite(i,x):
    return 1+(i+7*x+x*i)%13
@lru_cache(None)
def cross(i,x,y):
    if (x%2==y%2==1) and (x//2==y//2 or i%2): return 0
    return 1+(i+1+x+2*y+3*x*y)%17
def partition(labels, l, inner=None):
    weights= {}
    for i,t in enumerate(labels,l):
        z={}
        for x in physical_states(i,t):
            if i==l: q=inner[x] if inner is not None else 1
            else: q=sum(p*cross(i-1,y,x) for y,p in weights.items())
            z[x]=onsite(i,x)*q
        weights=z
    return weights
def components(s):
    wrong=[i for i,a in enumerate(s) if a==2 or i>0 and s[i-1]!=a or i+1<len(s) and s[i+1]!=a]
    groups=[]
    for i in wrong:
        if not groups or groups[-1][-1]!=i-1: groups.append([])
        groups[-1].append(i)
    return groups
Z={}
catalog=defaultdict(set)
hist=Counter()
for c in (0,1):
    Z[-1,c]={e:1 for e in physical_states(0,c)}
    for m in range(M+1):
        totals=defaultdict(int)
        for prefix in product(range(3),repeat=max(m-1,0)):
            labels=prefix+(c,)*min(m+1,2)
            groups=components(labels)
            if m==M: hist[len(groups)]+=1
            if groups:
                l,r=groups[-1][0],groups[-1][-1]
                assert labels[r]==c and (not l or labels[l]==labels[l-1]!=2)
                catalog[c].add((l,r,labels[l:r+1]))
            for x,w in partition(labels,0).items(): totals[x]+=w
        Z[m,c]={e:sum(w*cross(m,x,e) for x,w in totals.items()) for e in physical_states(m+1,c)}
agg=defaultdict(Fraction)
for c in (0,1):
    for l,r,s in catalog[c]:
        num=partition(s,l,Z[l-1,s[0]] if l else None)
        den=partition((c,)*len(s),l,Z[l-1,c] if l else None)
        for e in physical_states(r+1,c):
            n=sum(w*cross(r,x,e) for x,w in num.items())
            d=sum(w*cross(r,x,e) for x,w in den.items())
            agg[c,l,r,e]+=Fraction(n,d)
checks=0
for c,m in product(range(2),range(M+1)):
    totals=defaultdict(Fraction)
    for bg in product(physical_states(0,c),repeat=m+1):
        weight=1
        for i,x in enumerate(bg):
            weight*=onsite(i,x)
            if i: weight*=cross(i-1,bg[i-1],x)
        if not weight: continue
        gas={-2:Fraction(1),-1:Fraction(1)}
        for r in range(m):
            gas[r]=gas[r-1]+sum(agg[c,l,r,bg[r+1]]*gas[l-2] for l in range(r+1))
        totals[bg[-1]]+=weight*gas[m-1]
    for e in physical_states(m+1,c):
        assert sum(w*cross(m,x,e) for x,w in totals.items())==Z[m,c][e]
        checks+=1
print('catalog sizes',list(map(len,catalog.values())), 'physical label profiles at outer radius 8 by nesting depth',dict(hist),'exact equalities',checks)
