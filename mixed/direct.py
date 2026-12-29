"""Direct intersection-number and fusion checks. Python 3.10+, no dependencies."""
from itertools import product, combinations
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



def field(m):
    n=1<<m
    poly={1:3,2:7,3:11,4:19,5:37,6:67,7:131,8:285}[m]
    def mul(a,b):
        z=0
        while b:
            if b&1:z^=a
            a<<=1
            if a>=n:a^=poly
            b>>=1
        return z
    def tr(x):
        a=0
        for i in range(m):
            a^=x
            x=mul(x,x)
        assert a in (0,1)
        return a
    return n,mul,tr



q,mul,tr=field(2)
def sq(a):
    return mul(a,a)
rt=sq
def add(a,b):
    x,y=a
    z,w=b
    return (x^z,y^w^rt(mul(x,z)))
def neg(a):
    return (a[0],a[0]^a[1])
def diff(P,Q):
    return tuple(add(a,neg(b)) for a,b in zip(P,Q))
O=(0,0)
R=2
assert tr(R)==1
def label(P):
    (a,x),(b,y)=P
    if a==b==0:return 0 if P==(O,O) else 6
    if a:
        i=mul(b,sq(a))
        A=mul(i^R,rt(i))
        C=A^sq(i)^sq(R)^i
        z=mul(y^mul(i,x),sq(a))
        sign=tr(i^mul(x,sq(a)))
    else:
        A=0
        C=1
        z=mul(x,sq(b))
        sign=tr(mul(y,sq(b)))
    assert A!=C
    if z==A:return 1+sign
    if z==C:return 3
    return 4+int(z==max(set(range(4))-{A,C}))
ring=list(product(range(q),repeat=2))
pts=list(product(ring,repeat=2))

def table(dx):
    # 2 times the normalized rows, after grouping the ordinary colors.
    rows=[(1,1,0),(1,-1,2),(-1,1,2)]
    rows=[r+(0,)*(dx-3) for r in rows]
    rows += [tuple(2*int(k==a) for k in range(dx)) for a in range(3,dx)]
    return rows

def verify(dx, primitive):
    def col(x,y):
        c=label(diff(x,y))
        if dx==5:
            if primitive and c==6:return 5
            if not primitive and c>=5:return c-1
        return c
    works=check_algebra(dx,pts,col)
    rows=table(dx)
    count=good=0
    for p in partitions(dx):
        projected={tuple(sum(row[j-1] for j in block) for block in p) for row in rows}
        assert works(p)==(len(projected)==len(p)),p
        good+=int(works(p))
        count+=1
    for k in (2,3):
        for s in combinations(range(1,dx+1),k):
            yes=(min(s)>=4 or (k==2 and max(s)<=3) or (k==3 and s[:2]==(1,2)))
            assert works(single(dx,s))==yes,s
    print("classes",dx,"axis merged",primitive,"partitions",count,"pass",good)

verify(6,False)
verify(5,False)
verify(5,True)
