"""Decide whether the supplied triples force amorphicity. Python 3.10+.
Example: python -B decide.py 6 1,2,3 3,4,5 5,6,1
Labels are 1 through d. NO comes with a checkable obstruction.
"""
from collections import defaultdict
from itertools import combinations
import sys


def signatures(V,E):
    result = {v:0 for v in V}
    for j,e in enumerate(E):
        for v in e:
            result[v] |= 1 << j
    return result


def path_order(V,E,endpoint=None):
    n = len(V)
    if n < 3 or not E or len(E)>n-2:
        return None
    # Start coordinates are determined up to translation and reflection.
    pos, parent, queue = {0:0}, {}, [0]
    for i in queue:
        for j,S in enumerate(E):
            if j in pos or not E[i] & S:
                continue
            gap = 3-len(E[i] & S)
            if len(pos)==1:
                pos[j] = gap
                parent[i] = j  # reference for later neighbors of the root
            else:
                ref = parent[i]
                choices = [p for p in (pos[i]-gap,pos[i]+gap)
                           if max(0,3-abs(p-pos[ref]))==len(S & E[ref])]
                if len(choices)!=1:
                    return None
                pos[j] = choices[0]
            parent[j] = i
            queue.append(j)
    if len(pos)!=len(E):
        return None
    lo = min(pos.values())
    if max(pos.values())-lo != n-3 or len(set(pos.values()))!=len(E):
        return None
    given = signatures(V,E)
    target = signatures(range(n),[range(pos[j]-lo,pos[j]-lo+3) for j in range(len(E))])
    if 0 in given.values() or 0 in target.values():
        return None
    available = defaultdict(list)
    for v in sorted(V):
        available[given[v]].append(v)
    order = [None]*n
    if endpoint is not None:
        side = next((q for q in (0,n-1) if target[q]==given[endpoint]),None)
        if side is None:
            return None
        order[side] = endpoint
        available[given[endpoint]].remove(endpoint)
    for i,sig in target.items():
        if order[i] is None:
            if not available[sig]:
                return None
            order[i] = available[sig].pop()
    if endpoint is not None and order[0]!=endpoint:
        order.reverse()
    return order


def obstruction(d,triples):
    """Return (type, order, split) or None if these triples force."""
    if d<5:
        raise ValueError("Need d >= 5")
    V = set(range(1,d+1))
    E = list(dict.fromkeys(frozenset(e) for e in triples))
    if not all(len(e)==3 and e<=V for e in E):
        raise ValueError("Use triples of distinct labels in 1..d")
    seen = {}
    for v,sig in signatures(range(1,d+1),E).items():
        if not sig:
            return 'A',[v]+sorted(V-{v}),None
        if sig in seen:
            return 'B',[seen[sig],v]+sorted(V-{v,seen[sig]}),None
        seen[sig] = v
    comp = {1}
    while True:
        n = len(comp)
        for e in E:
            if comp & e:
                comp.update(e)
        if n==len(comp):
            break
    if comp!=V:
        assert min(len(comp),d-len(comp))>=4
        return 'E',sorted(comp)+sorted(V-comp),len(comp)
    if len(E)>d-1:
        return None
    P = path_order(V,E)
    if P:
        return 'P',P,None
    if d<8:
        return None
    cores = {e | f for e,f in combinations(E,2) if len(e & f)==2}
    for U in sorted(cores,key=sorted):
        tail = [e for e in E if not e<=U]
        contact = set().union(*tail) & U
        if len(contact)!=1:
            continue
        x = next(iter(contact))
        P = path_order((V-U)|{x},tail,x)
        if P:
            return 'D',sorted(U-{x})+P,None
    return None


def witness(d,triples,answer):
    """Check a negative certificate by membership alone."""
    code,order,split = answer
    if sorted(order)!=list(range(1,d+1)) or d<5:
        return False
    if code=='D' and d<8:
        return False
    if code=='E' and not 4<=split<=d-4:
        return False
    for e in triples:
        a,b,c = sorted(order.index(v) for v in e)
        if code=='A' and a==0:
            return False
        if code=='B' and a<2<=b:
            return False
        if code=='P' and c-a!=2:
            return False
        if code=='D' and c>=4 and not (a>=3 and c-a==2):
            return False
        if code=='E' and a<split<=c:
            return False
    return code in ('A','B','P','D','E')


if __name__=='__main__':
    if len(sys.argv)<2:
        raise SystemExit("Usage: python decide.py d i,j,k ...")
    d = int(sys.argv[1])
    triples = [tuple(map(int,s.split(','))) for s in sys.argv[2:]]
    ans = obstruction(d,triples)
    if ans is None:
        print("YES, these triples force amorphicity.")
    else:
        assert witness(d,triples,ans)
        code, order, split = ans
        print("NO, type",code,"in order",*order)
        if code=='E':
            print("First component order",split)
