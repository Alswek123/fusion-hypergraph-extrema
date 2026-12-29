"""Exhaustive finite checks of the containment and sparse statements.
Python 3.10+, no dependencies. These checks assume the proposed list when
testing forcing. They do not search the class of all association schemes.
"""
from itertools import combinations, permutations
from math import comb, factorial
from decide import obstruction, witness

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def check(d):
    V = tuple(range(1,d+1))
    triples = list(combinations(V,3))
    key = {e:1 << j for j,e in enumerate(triples)}
    def family(edges):
        return sum(key[tuple(sorted(e))] for e in edges)
    def path(order):
        return family(order[i:i+3] for i in range(len(order)-2))
    def clique(vertices):
        return family(combinations(vertices,3))

    obs = set()
    for i in V:
        obs.add(clique(set(V)-{i}))
    for i,j in combinations(V,2):
        obs.add(family(e for e in triples if (i in e)==(j in e)))
    for p in permutations(V):
        obs.add(path(p))
        if d>=8:
            obs.add(clique(p[:4]) | path(p[3:]))
    for k in range(4,d-3):
        for U in combinations(V,k):
            obs.add(clique(U) | clique(set(V)-set(U)))
    expected = d + comb(d,2) + factorial(d)//2
    if d>=8:
        expected += factorial(d)//6 + sum(comb(d,k) for k in range(4,d-3))//2
    assert len(obs) == expected

    # For each edge, a bit set of the indices of all its containers.
    obs = sorted(obs)
    containers = [0]*len(triples)
    for i,F in enumerate(obs):
        s = F
        while s:
            b = s & -s
            containers[b.bit_length()-1] |= 1 << i
            s -= b
    for i,F in enumerate(obs):
        s = F
        hit = (1<<len(obs))-1
        while s:
            b = s & -s
            hit &= containers[b.bit_length()-1]
            s -= b
        assert hit == 1<<i, "obstructions must be incomparable"
        edges = [e for e in triples if key[e] & F]
        ans = obstruction(d, edges)
        assert ans is not None and witness(d,edges,ans)
        # Check every one-edge extension, too.
        for e in triples:
            if not key[e] & F:
                assert obstruction(d,edges+[e]) is None

    def separates(chosen):
        signatures = [0]*d
        for j,c in enumerate(chosen):
            for v in triples[c]:
                signatures[v-1] |= 1<<j
        if 0 in signatures or len(set(signatures))<d:
            return False
        hit = signatures[0]
        while True:
            old = hit
            for a in signatures:
                if a & hit:
                    hit |= a
            if hit == old:
                return hit == (1 << len(chosen))-1

    bound = 4 if d == 5 else (d+1)//2
    count = forcing = 0
    for m in range(1,bound+1):
        for F in combinations(range(len(triples)),m):
            count += 1
            hit = containers[F[0]]
            for i in F[1:]:
                hit &= containers[i]
            family_input = [triples[j] for j in F]
            ans = obstruction(d,family_input)
            assert bool(hit) == (ans is not None), family_input
            if ans is not None:
                assert witness(d,family_input,ans)
            if m < bound:
                assert hit
            if d >= 6 and m==bound:
                assert (not hit) == separates(F)
            if not hit:
                forcing += 1
    assert forcing
    if d%2 == 0:
        assert forcing == factorial(d)//d
    print("d", d, "labelled maximal",len(obs), "tested",count,
          "smallest size",bound,"labelled smallest",forcing)
    return count


if __name__ == "__main__":
    print("CONTAINMENT_PASS",sum(check(n) for n in range(5,9)), "families tested")
