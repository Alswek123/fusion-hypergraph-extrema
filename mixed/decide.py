"""Mixed fusion criterion, Python 3.10+. Labels are 1,...,d.
Usage: python -B decide.py 6 1,2,3 1,4 2,5 3,6
NO includes a containing obstruction, with D listing the endpoint first.
"""
from itertools import permutations, combinations
from collections import defaultdict
import sys


def path_order(V, E, endpoint=None):
    """Only connected spanning instances with at least two labels are needed."""
    def fits(o):
        if not o or (endpoint is not None and o[0] != endpoint):
            return False
        idx = {x:i for i,x in enumerate(o)}
        return all(max(idx[x] for x in e)-min(idx[x] for x in e)==len(e)-1 for e in E)

    n = len(V)
    if n<=3:
        return next((o for o in permutations(sorted(V)) if fits(o)),None)
    # Inclusion-maximal intervals have strictly increasing starts and ends.
    F = [e for e in E if not any(e < g for g in E)]
    if not (2<=len(F)<=n-1):
        return None
    queue = [F[0]]
    start = {F[0]:0}
    ref = {}
    for e in queue:
        for g in F:
            if g in start or not e & g:
                continue
            if e in ref:
                h = ref[e]
                same = (e & h)<=(e & g) or (e & g)<=(e & h)
                right = (start[e]<start[h])==same
            else:
                right = True
                ref[e] = g
            start[g] = start[e]+(len(e-g) if right else -len(g-e))
            ref[g] = e
            queue.append(g)
    if len(start)!=len(F):
        return None
    lo = min(start.values())
    if max(start[e]+len(e) for e in F)-lo!=n:
        return None
    given = {x:0 for x in V}
    target = [0]*n
    for j,e in enumerate(F):
        for x in e:
            given[x] |= 1<<j
        for k in range(start[e]-lo,start[e]-lo+len(e)):
            target[k] |= 1<<j
    if not all(target) or not all(given.values()):
        return None
    slots = defaultdict(list)
    choices = defaultdict(list)
    for j,s in enumerate(target):
        slots[s].append(j)
    for x,s in given.items():
        choices[s].append(x)
    if set(slots)!=set(choices):
        return None
    for s,indices in slots.items():
        if len(choices[s])!=len(indices) or len(indices)>2:
            return None
        if indices[-1]-indices[0]+1!=len(indices):
            return None
    fixed = {}
    def fix(x,i):
        return i in slots[given[x]] and fixed.setdefault(x,i)==i
    if endpoint is not None:
        left = slots[given[endpoint]][0]
        if not fix(endpoint,0 if left==0 else n-1):
            return None
    for e in E:
        if len(e)!=2:
            continue
        x,y = sorted(e,key=lambda v:slots[given[v]][0])
        if given[x]==given[y]:
            continue
        i,j = slots[given[x]][-1],slots[given[y]][0]
        if j!=i+1 or not fix(x,i) or not fix(y,j):
            return None
    order = [None]*n
    for s,L in slots.items():
        match = next((o for o in permutations(sorted(choices[s]))
                      if all(fixed.get(x,i)==i for x,i in zip(o,L))),None)
        if match is None:
            return None
        for i,x in zip(L,match):
            order[i] = x
    if endpoint is not None and order[0]!=endpoint:
        order.reverse()
    return tuple(order) if fits(order) else None


def obstruction(d, tests):
    V = frozenset(range(1,d+1))
    E = sorted({frozenset(e) for e in tests},key=lambda e:(len(e),sorted(e)))
    if d<5 or any(len(e) not in (2,3) or not e<=V for e in E):
        raise ValueError("Use d>=5 and tests of two or three distinct labels from 1,...,d.")
    sig = {v:sum(1<<i for i,e in enumerate(E) if v in e) for v in V}
    seen = {}
    for v,s in sig.items():
        if not s:
            return "A",v
        if s in seen:
            return "B",(seen[s],v)
        seen[s]=v
    todo=set(V)
    parts=[]
    while todo:
        Q=[todo.pop()]
        for x in Q:
            for e in E:
                if x in e:
                    Q.extend(sorted(e & todo))
                    todo.difference_update(e)
        parts.append(sorted(Q))
    if len(parts)>1:
        J=min(parts,key=len)
        if len(J)==3:
            return "C",tuple(J)
        return "E",(tuple(J),tuple(sorted(V-set(J))))
    o=path_order(V,E)
    if o:
        return "P",o
    for labels in combinations(sorted(V),3):
        J=frozenset(labels)
        cross=[e for e in E if e & J and e-J]
        if not cross or any(len(e)!=3 or len(e & J)!=2 for e in cross):
            continue
        pair=cross[0]&J
        if all(e & J==pair for e in cross):
            return "C",tuple(sorted(pair)+sorted(J-pair))
        ext=set().union(*cross)-J
        if len(ext)==1:
            o=path_order(V-J,[e for e in E if not e & J],next(iter(ext)))
            if o:
                return "D",(labels,o)
    return None


if __name__=="__main__":
    if len(sys.argv)<2:
        raise SystemExit(__doc__)
    tests=[tuple(map(int,s.split(","))) for s in sys.argv[2:]]
    if any(len(t)!=len(set(t)) for t in tests):
        raise SystemExit("Repeated label within a test")
    answer=obstruction(int(sys.argv[1]),tests)
    print("NO "+repr(answer) if answer else "YES")
