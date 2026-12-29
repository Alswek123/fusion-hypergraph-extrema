"""Direct structure constants for finite examples. Python 3.10+, standard library.
Only colors and path counts are used here. No eigenvalues are assumed.
"""
from itertools import combinations, product
from math import comb

if not __debug__:
    raise RuntimeError("Run with assertions enabled")


def partitions(d):
    if d == 0:
        yield ()
        return
    for p in partitions(d - 1):
        yield p + ((d,),)
        for i, b in enumerate(p):
            yield p[:i] + (b + (d,),) + p[i+1:]


def check_algebra(d, points, col):
    # Each mask is a neighbor set in the given color.
    colors = [[col(x,y) for y in points] for x in points]
    masks = []
    for u, row in enumerate(colors):
        line = [0]*(d + 1)
        for v,c in enumerate(row):
            assert (c == 0) == (u == v) and colors[v][u] == c
            line[c] |= 1 << v
        assert all(line)
        masks.append(line)
    # Verify all ordered point pairs, including the diagonal.
    data = {}
    for u, row in enumerate(colors):
        for v,c in enumerate(row):
            table = tuple(tuple((a & b).bit_count() for b in masks[v]) for a in masks[u])
            assert data.setdefault(c, table) == table
    assert len(data) == d + 1

    def works(p):
        # Compare all the coefficients within every nonsingleton block.
        # Products with the identity and comparisons between singleton
        # coordinates of one block are automatic.
        for C in p:
            for c in C[1:]:
                for A in p:
                    for B in p:
                        if sum(data[c][a][b] - data[C[0]][a][b]
                               for a in A for b in B):
                            return False
        return True
    return works


def single(d,S):
    return (tuple(S),) + tuple((j,) for j in range(1,d+1) if j not in S)


def path_set(a,b):
    return {(i,i+1,i+2) for i in range(a,b-1)}


def grid(x,y):
    return 1 if x[0] == y[0] else 2 if x[1] == y[1] else 3


def glued(p, mode):
    # Labels 1,2,3 = i,j,y. 4=x is shared with the path.
    for block in p:
        segment = [u for u in block if u >= 4]
        if segment and segment[-1] - segment[0] + 1 != len(segment):
            return False
        if segment and segment[0] != 4 and block[0] < 4:
            return False
    U = [tuple(u for u in b if u <= 4) for b in p]
    ns = [b for b in U if len(b)>1]
    if len(ns)>1:
        return False
    if not ns:
        return True
    b = ns[0]
    if len(b)==4:
        return True
    if len(b)==3:
        return b != (1,2,4) or mode == 0
    return 4 not in b and (b != (1,2) or mode != 2)


def attached(mode, reverse):
    # Mode 0 is the Klein scheme. Modes 2,3 are grids.
    size = 4 if mode == 0 else 3 * mode
    points = list(product(range(size),range(32)))

    def col(u,v):
        x,a = u
        y,b = v
        if x != y and (reverse or a == b):
            if mode == 0:
                return x ^ y
            return grid(divmod(x,3),divmod(y,3))
        return (a ^ b).bit_length()+3 if a != b else 0

    works = check_algebra(8, points, col)
    # The reversed product gives the dual, up to a permutation of labels.
    expected = path_set(4,8) | {(1,2,3)}
    if not reverse:
        expected |= {(1,3,4),(2,3,4)}
        if mode == 0:
            expected.add((1,2,4))
    actual = {S for S in combinations(range(1,9),3) if works(single(8,S))}
    assert actual == expected, actual
    total = accepted = 0
    for p in partitions(8):
        yes = works(p)
        if not reverse:
            assert yes == glued(p,mode), (mode,p)
        total += 1
        accepted += int(yes)
    assert total == 4140 and accepted == {0:9, 2:7, 3:8}[mode]*16
    print("core",mode,"reverse",int(reverse),"points",len(points),
          "triples",len(actual),"partitions",total,"pass",accepted)
    return total


def path():
    works = check_algebra(8, range(256), lambda x,y: (x^y).bit_length())
    total = accepted = 0
    for p in partitions(8):
        yes = works(p)
        assert yes == all(max(b)-min(b)+1==len(b) for b in p)
        total += 1
        accepted += int(yes)
    assert total == 4140 and accepted == 128
    print("path 256 points, partitions", total,"pass",accepted)
    return total


def affine(x,y):
    a,b = divmod(x,3)
    c,d = divmod(y,3)
    return 4 if a==c else 1+((d-b)*(c-a))%3


def affine_examples():
    for outer in (2,9):
        points = list(product(range(9),range(outer)))
        def col(u,v):
            x,a = u
            y,b = v
            if a != b:
                return 5 if outer==2 else 4+affine(a,b)
            return 0 if x == y else affine(x,y)
        d = 5 if outer==2 else 8
        works = check_algebra(d, points, col)
        expected = set(combinations(range(1,5),3)) | set(combinations(range(5,d+1),3))
        actual = {S for S in combinations(range(1,d+1),3) if works(single(d,S))}
        assert actual==expected
        print("affine",len(points),"points, triples",len(actual),"of",comb(d,3))


def pair_example():
    # The 64-point example of the earlier project's checks/examples.py.
    f = (0,1,3,6,7,4,5,2)
    points = list(product(range(8),repeat=2))
    def rot(u):
        return ((u << 1) & 7) | (u >> 2)
    def col(pt,qt):
        u,x = pt
        v,y = qt
        if u == v:
            return 0 if x==y else 3
        if x^y == (rot(u)&rot(rot(v)))^(rot(v)&rot(rot(u))):
            return 1
        if ((u^v)&(x^y)).bit_count()%2 == 0:
            return 2
        return 4 if x^y == f[u]^f[v] else 5
    works = check_algebra(5,points,col)
    triples = {S for S in combinations(range(1,6),3) if works(single(5,S))}
    assert triples == {(1,2,3),(1,2,4),(1,2,5),(3,4,5)}
    print("B 64 points, triples",len(triples),"of 10")


if __name__ == "__main__":
    affine_examples()
    pair_example()
    total = path()
    total += sum(attached(kind,rev) for kind in (0,2,3) for rev in (False,True))
    print("DIRECT_PASS", total, "full partition tests")
