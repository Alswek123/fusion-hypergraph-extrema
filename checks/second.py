"""Exact numerical checks for Section 7. These are tests of the proof, not a search over schemes."""
from collections import Counter
from itertools import combinations
from math import comb


def C(n, r):
    return comb(n, r) if 0 <= r <= n else 0


def parameters(t, d):
    k = d - t
    N = C(d, t)
    A = C(d-1, k)
    B = C(d-2, k) + C(d-2, k-2)
    third = C(d-3, k) + C(d-2, k-2)
    gap = C(d-3, t-2)
    assert B > max(A, third) and B - third == gap
    assert (third-A)*d*(d-1)*(d-2) == k*N*((k-1)*(k-2)-2*t*(t-1))
    assert C(d-3, t-1) > gap
    assert C(d-4, t-1) + C(d-4, t-3) > gap
    if t == 2:
        assert C(d-3, 2) + 3 <= third
        assert (C(d-3, 2) + 3 == third) == (d == 6)
        return
    low = d*third - t*N  # (d-t) times the lower bound for L
    assert low*(d-1)*(d-2) == k*N*((d-1-2*t)*(d-2)-t*(t-1))
    if d >= 3*t:
        hi = max(C((d+t-1)//2, t), 2*C((d-1)//2, t))
        assert k*hi < low
        return
    s = 2*t-1-t*(t-1)//d  # round (8) up
    assert s > t
    if (t,d) == (4,11):
        assert s == 6 and k*C(6,4) < low == 22*k
        s = 7
    units = 2*s-d+1
    assert units >= 3 and (units > 3 or t <= 7)
    if units <= t:
        assert C(d-4,t-1) > C(d-units,t-units)


def deletions(d, t, kind):
    # Feasible sets T are complements of mergers. Use the corresponding model
    # directly on both layers and tally all incidences without (7).
    def feasible(T):
        if kind == "A":
            return 0 in T
        if kind == "B":
            return (0 in T) == (1 in T)
        return (0 not in T and 1 not in T) or {0,1,2} <= T

    good = L = E = M = 0
    extensions = Counter()
    for items in combinations(range(d), t):
        T = frozenset(items)
        ok = feasible(T)
        bad = 0
        for x in T:
            S = T - {x}
            if feasible(S):
                M += int(not ok)
            else:
                bad += 1
                extensions[S] += int(ok)
        if ok:
            good += 1
            L += int(not bad)
            E += max(0, bad-1)

    assert all(v <= 1 for v in extensions.values())
    D = sum(v == 0 for v in extensions.values())
    assert (d-t)*L == d*good - t*C(d,t) + M + (d-t)*E + (d-t+1)*D
    assert good == {"A": C(d-1,t-1), "B": C(d-2,t) + C(d-2,t-2),
                    "C": C(d-2,t) + C(d-3,t-3)}[kind]
    if kind == "A":
        assert L == M == E == D == 0


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    count = models = 0
    for t in range(2,151):
        for d in range(2*t+2,4*t+40):
            parameters(t,d)
            count += 1
            if d <= 16:
                for kind in "ABC":
                    deletions(d,t,kind)
                    models += 1
    print("parameter pairs", count, "deletion models", models)
    print("SECOND_PASS")
