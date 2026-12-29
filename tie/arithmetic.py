"""Checks for Critical40.md, Python >= 3.10. No external packages."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb


def choose(n, a):
    return comb(n, a) if 0 <= a <= n else 0


def arithmetic():
    for t in range(2, 401):
        k = t + 1
        n = 2 * k - 5
        N = choose(2 * k - 2, k)
        C = choose(2 * k - 3, k - 2) + choose(2 * k - 4, k)
        e = choose(2 * t - 2, t - 2)
        assert C == N - e == choose(2 * t - 1, t) + choose(2 * t - 2, t - 3)
        assert C == sum(choose(n + 1, k - j) for j in [0, 2, 3])
        assert sum(choose(n, k - j) for j in range(5)) == C - choose(n, k - 3)
        assert choose(n,k) + 3 * choose(n,k - 2) + choose(n,k - 4) == C - choose(n,k - 1)
        assert choose(n,k - 2) == choose(n,k - 3)
        if t <= 6:
            print("d k N C gap", 2*t + 1, k, N, C, e)
        if t == 2:
            assert (N,C) == (4,3)
            continue
        assert C > choose(2*t - 1,k)
        if k >= 5:
            assert choose(2*k - 2,k - 1)//2 + 1 < C
        else:
            assert 2 + 2*choose(3,2) < C
        D0 = choose(2*t + 1,t - 1)
        G = Q(t + 1,t - 1)*e
        S = Q(4,t + 2)*choose(2*t - 1,t - 2)
        assert 3*C == D0 + G + S
        assert S == choose(2*t - 1,t - 2) - choose(2*t - 1,t - 3)
        assert G == 2*choose(2*t - 2,t - 1) - e
        assert D0 + 3 + max(G,S) < 3 * C
        # Knapsack over multisets of component orders, without using
        # the proof's reduction to one or two profitable orders.
        if t <= 100:
            bound = [0] * (2*t + 1)
            for h in range(t - 1,2*t - 1):
                r = h - t + 2
                coef = max(0, 2-Q(t - 1,r), 1-Q(t - 2,r))
                for i in range(h,2*t + 1):
                    bound[i] = max(bound[i],bound[i-h] + coef*choose(h,t - 1))
            assert bound[2*t] == G
            for h in (2*t - 1,2*t):
                z = h-2 if t==3 else max(0,1-Q(t - 2,h - t + 2))*choose(h - 1,t - 2)
                assert z <= S
    print("IDENTITIES_TO_t400_AND_COMPONENTS_TO_t100_PASS")


def subs(ground, size):
    return {frozenset(e) for e in combinations(ground, size)}


def matching(t):
    x,y,z,w = range(4)
    full = frozenset(range(2*t + 1))
    A = full - {x,y,z}
    paired = {}
    for V in subs(A,t - 2):
        paired[V | {x,y}] = A - V
    for U in subs(A,t - 1):
        paired[U | {y}] = (A - U) | {z}
    assert len(paired) == choose(2*t - 1,t - 1)
    assert len(set(paired.values())) == len(paired)
    for left, right in paired.items():
        assert len(left)==len(right)==t and left.isdisjoint(right)
        assert y in left and z not in left and x not in right and y not in right
    # When w=x, all first-line left choices and the xyz extensions
    # exhaust the sets through xy. When w is outside xyz, force
    # first-line choices with w, then force every second-line choice
    # with w by exhibiting a forbidden disjoint partner.
    for u in [x,w]:
        forced = {L for L,R in paired.items() if R.isdisjoint({y,z,u})}
        for L,R in paired.items():
            if u in L and L not in forced:
                assert x not in L and u == w
                V = L - {y, min(L-{y,u})}
                assert (V | {x,y}) in forced and (V | {x,y}).isdisjoint(R)
                forced.add(L)
        assert all({u,y} <= L for L in forced)
        assert len(forced)+choose(2*t-2,t-3) == choose(2*t-1,t-2)
    return len(paired)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    arithmetic()
    print("MATCHING_AND_EQUALITY_PASS",sum(matching(t) for t in range(3,10)), "pairs")
