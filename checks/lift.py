"""Second implementation and audit of seed.py and the first complete GF(64) lift.
Requires numpy. The literal 4096^2 character table of each indicator is
computed by an integer Walsh transform. No files or network are written.
"""
import hashlib
from pathlib import Path
from collections import Counter
import numpy as np
from seed import seed

if not __debug__: raise RuntimeError("Run without -O")
print("seed SHA256", hashlib.sha256(Path(__file__).with_name("seed.py").read_bytes()).hexdigest())
# Independent GF(8) arithmetic via powers of the root of X^3+X+1.
p = [1, 2, 4, 3, 6, 7, 5]
def mul(x,y): return 0 if not x or not y else p[(p.index(x)+p.index(y))%7]
def div(x,y): return 0 if not x else p[(p.index(x)-p.index(y))%7]
def tr(x):
    a = mul(x,x)
    return x^a^mul(a,a)
def direct(a,b):
    if not b: return 4 if a else 0
    y,z = divmod(b,8)
    u,v = divmod(a,8)
    u ^= mul(3,y)^mul(5,z)
    v ^= y
    scale = y or z
    j = div(z,y) if y else 8
    det = mul(y,v)^mul(z,u)
    c = div(det,mul(mul(scale,scale),[3,6,4,7,3,3,6,2,7][j]))^[6,1,5,4,1,1,1,4,2][j]
    if c==1:
        return 1+([0,1,0,1,1,1,0,0,1][j]^tr(div(u if y else v,scale)))
    return 3 if c>=4 else 4
S = np.array([[direct(i,j) for j in range(64)] for i in range(64)],np.uint8)
assert S.tolist()==[[seed(i,j) for j in range(64)] for i in range(64)]
D = np.array([[(-1)**((i&j).bit_count()) for i in range(64)] for j in range(64)],np.int32)
W = np.stack([D@(S==j)@D for j in range(1,5)],axis=-1)
for axis in [0,1]:
    for j,a in enumerate([4,4,32],1):
        assert (np.sum(S==j,axis=axis)==[0]+[a]*63).all()
    assert (np.take(W,range(1,64),axis=axis).take(0,axis=1-axis)==[-4,-4,-32,39]).all()
assert Counter(map(tuple,W.reshape(-1,4).tolist())) == {
    (252,252,2016,1575):1,
    (28,28,-32,-25):504,
    (12,-20,32,-25):1008,
    (-20,12,32,-25):1008,
    (-4,-4,-32,39):1575}
print("seed independently reconstructed, checked both axes, direct matrix Fourier OK")
# GF(64) arithmetic via generator alpha of X^6+X+1.
g=[1]
for _ in range(63): g.append((g[-1]*2)^(67 if g[-1]&32 else 0))
assert g[-1]==1 and set(g)==set(range(1,64))
def gmul(a,b): return 0 if not a*b else g[(g.index(a)+g.index(b))%63]
def trace(x):
    t=0
    for _ in range(6):
        t^=x
        x=gmul(x,x)
    return t
F=np.array([[gmul(i,j) for i in range(64)] for j in range(64)],np.uint16)
phi=np.array([sum(trace(gmul(i,1<<k))<<k for k in range(6)) for i in range(64)],np.uint16)
assert sorted(phi)==list(range(64))
n=4096
ar=np.arange(n,dtype=np.uint16)
x1,x2=divmod(ar,64)
# Binary Walsh label for chi_u(x)=(-1)^Tr(det(u,x)).
dual=64*phi[x2]+phi[x1]
spec=np.empty((n,n),np.uint8)
spec[:,0]=4
spec[0,0]=0
init=np.zeros(n,np.uint8)
lines=[]
for a,b in [(1,i) for i in range(64)]+[(0,1)]:
    idx=64*F[a,1:]+F[b,1:]
    init[idx]+=1
    proj=phi[F[x1,b]^F[x2,a]]
    spec[:,idx]=S[proj,1:]
    lines.append((idx,proj))
assert init[0]==0 and (init[1:]==1).all()
for j,k,m in [(1,256,256),(2,256,256),(3,2048,2048),(4,1537,1537)]:
    assert (spec==j).sum()==k*(n-1)
def fwht_in_place(z):
    for k in range(24):
        t=z.reshape(-1,2,1<<k)
        z0,z1=t[:,0],t[:,1]
        diff=z0-z1
        z0+=z1
        z1[:]=diff
for j in range(1,4):
    Z=(spec==j).astype(np.int32)
    fwht_in_place(Z)
    assert Z[0,0]==[256,256,2048][j-1]*(n-1)
    assert np.all(Z[0,1:]==[-256,-256,-2048][j-1])
    for idx,proj in lines:
        assert np.array_equal(Z[np.ix_(dual[idx],dual)],64*W[1:,proj,j-1])
    if j==1:
        counts=dict(zip(*np.unique(Z,return_counts=True)))
        assert counts=={256*(n-1):1,1792:512*(n-1),768:1024*(n-1),-1280:1024*(n-1),-256:1537*(n-1)}
    for i in range(65):
        a,b=(1,i) if i<64 else (0,1)
        x=64*F[b,x1[1:]]+F[b,x2[1:]]
        y=64*F[a,x1[1:]]+F[a,x2[1:]]
        assert (spec[x,y]==4).all()
        assert (Z[dual[y],dual[x]]==[-256,-256,-2048][j-1]).all()
    del Z
    print("all",n*n,"character sums compared for color",j,"and all 65 slopes passed")
print("residual ordinary valency and multiplicity after 65 splits",(1537-65)*(n-1))
# Enumerate restricted-growth words, using integer coordinates 4 times the normalized rows.
def words(s):
    if len(s)==d: yield s
    else:
        for a in range(max(s)+2): yield from words(s+(a,))
for d in range(4,10):
    total=good=0
    for s in words((0,)):
        x,y,g,*o=s
        m=max(s)+1
        def row(a,b,c): return tuple(a*(x==i)+b*(y==i)+c*(g==i) for i in range(m))
        Z={row(2,2,0),row(1,-1,4),row(-1,1,4)}
        Z.update(tuple(4*(i==j) for i in range(m)) for j in set(o))
        oracle=x==y or all(s.count(t)==1 for t in (x,y,g))
        assert oracle==(len(Z)==m)
        total+=1
        good+=oracle
    print(d,"classes",good,"fusing out of",total)
print("FAMILY_AUDIT_PASS")
