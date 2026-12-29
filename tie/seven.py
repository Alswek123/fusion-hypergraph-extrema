"""Numerical backstop for d=7. Every possible 11-member intersecting
subfamily of triples is tested, not just maximal families. No scheme search.
Python >= 3.10, no dependencies.
"""
from itertools import combinations
from collections import Counter
from math import comb

if not __debug__:
    raise RuntimeError("Use Python without -O")

def bits(b):
    while b:
        x=b&-b
        yield x
        b^=x

V=(1<<7)-1
vertices=tuple(bits(V))
triples=[sum(t) for t in combinations(vertices,3)]
pairs=[sum(t) for t in combinations(vertices,2)]
con=[sum(1<<j for j,e in enumerate(triples) if i<j and e&t)
     for i,t in enumerate(triples)]
stats=Counter()

def test(family):
    stats['intersecting']+=1
    # If all these triples contain y, their other two points give 11 edges
    # in the link on six points. At least five vertices have degree >= 2
    # since two of degree <= 1 would give at most 6 + 2 edges. Each is
    # a forced neighbor of y. Section 3 forces a complete link.
    if any(all(t&v for t in family) for v in vertices):
        stats['common point']+=1
        return
    freq=Counter(p for t in family for p in pairs if t&p==p)
    must={p for p in pairs if freq[p]>=2}
    binary=0
    for v in vertices:
        common=V
        for t in family:
            if t&v:common&=t
        if common==v:binary|=v
    # Any connected subgraph on binary vertices containing a triangle
    # lies in a clique component. Every triple there must be feasible.
    todo=binary
    while todo:
        c=todo&-todo
        while True:
            old=c
            for p in must:
                if p&binary==p and p&c:c|=p
            if c==old:break
        todo^=c
        cliques=[r for r in triples if r&c==r]
        if not any(all(p in must for p in pairs if p&r==p) for r in cliques):continue
        if any(not (t&r) for t in family for r in cliques) or c.bit_count()>=6:
            stats['forced disjoint']+=1
            return
        if c.bit_count()>=4:
            # Its size forces at least two singleton supports. All binary
            # vertices lie in it, and no nonbinary vertex can be adjacent to it.
            # The component observed so far may only be a fragment of the
            # actual clique. Enlarge it before testing disjointness.
            forced=c|binary
            while True:
                old=forced
                for p in must:
                    if p&forced:forced|=p
                if old==forced:break
            if forced.bit_count()>=6 or any((forced&~t).bit_count()>=3 for t in family):
                stats['singleton supports']+=1
                return
    stats['other']+=1
    if stats['other']<=2:print('unfiltered sample', family,'binary',binary,'pairs',sorted(must))

def walk(rest,chosen=()):
    if len(chosen)==11:
        test(chosen)
        return
    while rest.bit_count()+len(chosen)>=11:
        x=rest&-rest
        rest^=x
        i=x.bit_length()-1
        walk(rest&con[i],chosen+(triples[i],))
walk((1<<len(triples))-1)
print(stats)
assert stats['common point']==7*comb(15,11)
assert stats==Counter({'intersecting':29295,'common point':9555,'singleton supports':9240,'forced disjoint':10500})
print('SEVEN_PASS')
