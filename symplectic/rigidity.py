"""Print the 4r+1 tests and verify them by exact column sums.
Run python -B rigidity.py or python -B rigidity.py --show 2
Python 3.10+, NumPy. No external files.
"""
from itertools import product
from argparse import ArgumentParser
import numpy as np

def check(test):
    if not test:
        raise AssertionError("Unexpected value")

def data(r):
    # Label i<N is the even word obtained by appending its parity
    # bit in position 2r. The extra label is N.
    s=2**r
    N=s*s
    def parity(i):
        return i.bit_count() % 2
    def B(i,j):
        return parity(i & j) ^ (parity(i) & parity(j))
    # The r disjoint pairs on the first 2r coordinates span J.
    # Shift half-weight by a linear form so Q vanishes there.
    L=sum(1<<(2*j) for j in range(r))
    def Q(i):
        return (i.bit_count()+1)//2 % 2 ^ parity(i & L)
    V=range(N)
    signs=np.array([(-1)**Q(i) for i in V],dtype=np.int32)
    check(signs.sum()==s)
    t=np.arange(N)
    A=np.zeros((N+1,N+1),dtype=np.int32)
    A[:N,:N]=signs[t[:,None]^t[None,:]]
    A[N,N]=s
    check(np.all(A.sum(axis=0)==s))
    check(all((Q(x^y)^Q(x)^Q(y))==B(x,y) for x in V for y in V))
    tests=[]
    for h in [1<<i for i in range(2*r)]:
        for c in range(2):
            tests.append([(x,x^h) for x in V if x<(x^h) and B(x,h)==c])
    J=[x for x in V if not Q(x) and not ((x^(x>>1))&L)]
    check(len(J)==s)
    cosets={tuple(sorted(x^z for z in J)) for x in V}
    tests.append([C+((N,) if 0 in C else ()) for C in sorted(cosets)])
    return A,tests,B

def count(A,T):
    n=len(A)
    seen=set()
    sums=A.copy()
    for C in T:
        check(len(C)==len(set(C)) and seen.isdisjoint(C))
        seen.update(C)
        sums[:,C[0]]=A[:,C].sum(axis=1)
        sums[:,list(C[1:])]=0
    return len({row.tobytes() for row in sums})==len(T)+n-len(seen)

def demo(r,show):
    A,tests,B=data(r)
    N=len(A)-1
    check(len(tests)==4*r+1 and all(count(A,T) for T in tests))
    check(not count(A,[(0,1)]))
    if show:
        print("Extra label",N,". Only nonsingleton blocks shown.")
        for i,T in enumerate(tests,1):
            print(i, *[','.join(map(str,C)) for C in T])
    # The basis transpositions give one spectral coefficient per weight.
    # Exhaust all signs on weights extending a character of J.
    def index(x):
        return (x.bit_count()-1)//2
    patterns=[]
    J=tests[-1][0][:-1]
    check(len(J)==2**r and all(B(x,y)==0 for x in J for y in J))
    chars={tuple((-1)**B(x,y) for x in J if x) for y in range(N)}
    check(len(chars)==len(J))
    for v in product((1,-1),repeat=r):
        if tuple(v[index(x)] for x in J if x) in chars:
            patterns.append(v)
    check(patterns==[(1,)*r,tuple((-1)**(i+1) for i in range(r))])
    print('r',r,'classes',N+1,'tests',len(tests),'sign patterns',len(patterns))

def products(r):
    A,tests,B=data(r)
    N=len(A)-1
    s=1<<r
    # Evaluate coefficients independently by diagonalizing products
    # against the entire putative restricted table, including Omega.
    # The signed 3N parameter checks are formal, not realizations.
    for n,a in [(4,2),(3,2),(-3,-2),(2,2)]:
        c=n*N
        w=np.array([a]*N+[1+N*(n-a)],dtype=np.int64)
        k=w*(c-1)
        P=A.astype(np.int64)*(c//s)-w
        for i in range(N):
            for j in range(i,N):
                sigma=np.array([(-1)**B(i^j,i^l) for l in range(N)])
                coeff=np.full(N+1,a*a-a*(i==j),dtype=np.int64)
                coeff[:N]+=n*sigma
                coeff[i]-=a
                coeff[j]-=a
                check(np.min(coeff)>=0)
                diag=int(i==j)*k[i]
                check(diag+coeff@k==k[i]*k[j])
                check(np.array_equal(diag+P@coeff,P[:,i]*P[:,j]))
    print('ordinary products',N,'four signed parameter cases PASS')

if __name__=='__main__':
    parser=ArgumentParser()
    parser.add_argument('--show',type=int,choices=range(2,6))
    a=parser.parse_args()
    if a.show:
        demo(a.show,True)
    else:
        for r in range(2,6):
            demo(r,False)
        products(2)
        products(3)
        print("RIGIDITY_CHECKS_PASS")
