"""A 6-class translation scheme on 4096 points. Only Python integers are used."""
from itertools import product, combinations
from collections import Counter

q=8
def mul(a,b):
    r=0
    while b:
        if b&1:r ^= a
        b>>=1
        a<<=1
        if a>=8:a ^= 11
    return r
def inv(a):
    return next(x for x in range(1,q) if mul(a,x)==1)
def tr(a):
    b=mul(a,a)
    return a^b^mul(b,b)

R=[3,6,4,7,3,3,6,2,7]
G=[6,1,5,4,1,1,1,4,2]
f=[0,1,0,1,1,1,0,0,1]

def color(v):
    x,w,y,z=v
    if not (y or z):return int(bool(x or w))
    i=mul(z,inv(y)) if y else 8
    h=inv(y or z)
    p=mul(h,inv(R[i]))
    a,b=(mul(i,p),p) if i<8 else (p,0)
    c=mul(a,x)^mul(b,w)^G[i]
    if c==1:return 5+(f[i]^tr(mul(h,x if y else w)))
    return {0:1,2:2,3:3,4:4,5:4,6:4,7:4}[c]

def fwht(a):
    a=list(a)
    h=1
    while h<len(a):
        for j in range(0,len(a),2*h):
            for k in range(j,j+h):
                a[k],a[k+h]=a[k]+a[k+h],a[k]-a[k+h]
        h*=2
    return a

def partitions(n):
    if n==0:
        yield ()
        return
    for p in partitions(n-1):
        yield p+((n,),)
        for j in range(len(p)):
            yield p[:j]+(p[j]+(n,),)+p[j+1:]

def seed(a,b):
    x,w=divmod(a,8)
    y,z=divmod(b,8)
    c=color((x^mul(3,y)^mul(5,z),w^y,y,z))
    if c==5:return 1
    if c==6:return 2
    if c==4:return 3
    return 4 if a or b else 0

def main():
    if not __debug__:raise RuntimeError("Run without -O")
    C=[seed(x,y) for x in range(64) for y in range(64)]
    assert all(seed(x,0) in [0,4] and seed(0,x) in [0,4] for x in range(64))
    assert all([sum(seed(x,y)==i for x in range(64)) for i in (1,2,3)]==[4,4,32] for y in range(1,64))
    assert all([sum(seed(x,y)==i for y in range(64)) for i in (1,2,3)]==[4,4,32] for x in range(1,64))
    P=Counter(zip(*(fwht(int(c==j) for c in C) for j in range(1,5))))
    print('seed joint spectrum and multiplicities')
    for row,n in P.items():print(row,n)
    assert P=={(252,252,2016,1575):1,
               (28,28,-32,-25):504,
               (12,-20,32,-25):1008,
               (-20,12,32,-25):1008,
               (-4,-4,-32,39):1575}
    # Independent check with no transform. Count ordered decompositions
    # of every vector h into a vector of color i and a vector of color j.
    counts={}
    for h in range(4096):
        m=[0]*25
        for x,c in enumerate(C):m[5*c+C[x^h]]+=1
        assert counts.setdefault(C[h],m)==m
    print('all',4096**2,'ordered pairs counted, all intersection numbers constant')
    # Split off the two axes. Verify every partition of the six colors.
    S=[(5 if y==0 else 6 if x==0 else c) if c==4 else c for (x,y),c in zip(product(range(64),repeat=2),C)]
    V=Counter(zip(*(fwht(int(c==j) for c in S) for j in range(1,7))))
    assert len(V)==7
    def test(p):
        return len(set(tuple(sum(row[j-1] for j in part) for part in p) for row in V))==len(p)+1
    def single(S):
        return test((S,)+tuple((j,) for j in range(1,7) if j not in S))
    for k in range(2,7):
        H=[S for S in combinations(range(1,7),k) if single(S)]
        print('k =',k,'size',len(H),H)
    PP=list(partitions(6))
    assert len(PP)==203 and sum(map(test,PP))==57
    for p in PP:
        model=any(1 in T and 2 in T for T in p) or all((i,) in p for i in [1,2,3])
        assert test(p)==model,p
    print('6 classes after splitting the two axes, 57/203 partitions verified')
    print('SEED_PASS')
if __name__=='__main__':main()
