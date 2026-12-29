"""Check the two extra 5-index examples by direct product counts, Python >= 3.10.
Check the two tables independently against the algebra and test the dual examples.
"""
from collections import Counter
from fractions import Fraction
from itertools import product, combinations


def table(points, color):
    A = [[color(v,w) for w in points] for v in points]
    assert set(sum(A,[])) == set(range(6))
    assert all(A[i][j] == A[j][i] and (A[i][j] == 0) == (i == j)
               for i in range(len(A)) for j in range(len(A)))
    return A


def algebra(A):
    # Constant two-step path counts on every ordered-pair color.
    known = {}
    for i, row in enumerate(A):
        for j, c in enumerate(row):
            counts = Counter((row[l],A[l][j]) for l in range(len(A)))
            if known.setdefault(c, counts) != counts:
                return None
    return known


def fusion(A):
    good = set()
    for i,j in combinations(range(1,6),2):
        merged = [[c if c in (0,i,j) else 6 for c in row] for row in A]
        if algebra(merged) is not None:
            good.add((i,j))
    return good


def grid(v,w):
    if v == w:
        return 0
    if v[0] == w[0]:
        return 1
    return 2 if v[1] == w[1] else 3


def star(v,w):
    if v[0] != w[0]:
        return 5
    return 4 if v[1] != w[1] else grid(v[2:],w[2:])


def reverse_star(v,w):
    if v[:2] != w[:2]:
        return {1:4,2:3,3:5}[grid(v[:2],w[:2])]
    return 2 if v[2] != w[2] else int(v[3] != w[3])


def path(v,w):
    return next((5-i for i in range(5) if v[i] != w[i]),0)


def check_rows(A, rows):
    structure = algebra(A)
    assert structure
    K = [A[0].count(i) for i in range(6)]
    P = [K] + [[1]+list(R) for R in rows]
    assert len(set(map(tuple,P))) == 6
    # Six distinct unital characters exhaust this six-dimensional algebra.
    for R in P:
        for i,j in product(range(6),repeat=2):
            assert R[i]*R[j] == sum(R[c]*structure[c][i,j] for c in range(6))
    # Q = v P^{-1} via orthogonality. Check the inversion exactly.
    m = [len(A)/sum(Fraction(x*x,k) for x,k in zip(R,K)) for R in P]
    assert all(a.denominator == 1 and a > 0 for a in m)
    Q = [[m[j]*P[j][i]/K[i] for j in range(6)] for i in range(6)]
    for i,j in product(range(6),repeat=2):
        assert sum(P[i][l]*Q[l][j] for l in range(6)) == len(A)*(i == j)
    return [row[1:] for row in Q[1:]]


def retained(rows):
    return {(i+1,j+1) for i,j in combinations(range(5),2)
            if len({(r[i],r[j]) for r in rows}) == 3}


def main():
    if not __debug__:
        raise RuntimeError("Use Python without -O")
    W = table(list(product(range(2),repeat=5)),path)
    P = [[-1,0,0,0,0],[1,-2,0,0,0],[1,2,-4,0,0],[1,2,4,-8,0],[1,2,4,8,-16]]
    Q = check_rows(W,P)
    assert Q == [r[::-1] for r in P[::-1]]
    assert fusion(W) == retained(P) == retained(Q) == {(1,2),(1,5),(4,5)}
    print("32-point path: direct, table and dual checks passed", sorted(fusion(W)))
    S = table(list(product(range(2),range(2),range(2),range(3))),star)
    R = [[2,1,2,6,-12],[2,1,2,-6,0],[2,-1,-2,0,0],[-1,1,-1,0,0],[-1,-1,1,0,0]]
    check_rows(S,R)
    assert fusion(S) == retained(R) == {(1,5),(2,5),(4,5)}
    T = table(list(product(range(2),range(3),range(2),range(2))),reverse_star)
    V = [[1,2,4,-4,-4],[1,2,-4,8,-8],[1,2,-4,-4,4],[1,-2,0,0,0],[-1,0,0,0,0]]
    assert check_rows(T,V) == R
    print("24-point star: direct, table and dual checks passed", sorted(fusion(S)))
    print("SMALL_SCHEMES_PASS")


if __name__ == "__main__":
    main()
