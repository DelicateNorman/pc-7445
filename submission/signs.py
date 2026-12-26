"""Exact rational implementation of the one-variable sign step in Section 4."""
from fractions import Fraction as F
from itertools import product
from math import prod
from functools import reduce

def trim(a):
    a=list(map(F,a))
    while a and a[-1]==0:
        a.pop()
    return a

def mul(a,b):
    c=[F(0)]*(len(a)+len(b))
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return trim(c)

def sign(x):
    return int(x>0)-int(x<0)

def signature(A):
    total=0
    while A:
        n=len(A)
        k=next((i for i in range(n) if A[i][i]),None)
        if k is None:
            # A nonzero off-diagonal pair contributes one sign of each kind.
            pair=next(((i,j) for i in range(n) for j in range(i) if A[i][j]),None)
            if pair is None:
                break
            i,j=pair
            I=[x for x in range(n) if x not in pair]
            A=[[A[x][y]-(A[x][i]*A[j][y]+A[x][j]*A[i][y])/A[i][j] for y in I] for x in I]
        else:
            total+=sign(A[k][k])
            I=[i for i in range(n) if i!=k]
            A=[[A[x][y]-A[x][k]*A[k][y]/A[k][k] for y in I] for x in I]
    return total

def sign_patterns(polys):
    polys=list(map(trim,polys))
    # exterior patterns
    out={tuple(sign(p[-1])*side**(len(p)-1) if p else 0 for p in polys) for side in (-1,1)}
    f=reduce(mul,(p for p in polys if len(p)>1),[F(1)])
    if len(f)==1:
        return out
    G=mul(f,[i*x for i,x in enumerate(f)][1:])
    n=len(G)-1
    # Newton sums give the power traces without eigenvectors.
    tau=[F(n)]
    for k in range(1,2*n+2*len(f)):
        tau.append(-(sum(G[n-j]*tau[k-j] for j in range(1,min(k,n+1)))+
                     (k*G[n-k] if k<=n else 0))/G[n])
    query={}
    for e in product(range(3),repeat=len(polys)):
        poly=reduce(mul,(p for p,h in zip(polys,e) for _ in range(h)),[F(1)])
        t=[sum((x*tau[i+j] for j,x in enumerate(poly)),F(0)) for i in range(2*n-1)]
        query[e]=signature([t[i:i+n] for i in range(n)])
    # Lagrange interpolation on {-1,0,1}
    V={0:[1,0,-1],1:[0,F(1,2),F(1,2)],-1:[0,F(-1,2),F(1,2)]}
    count=0
    for pattern in product(V,repeat=len(polys)):
        mult=sum(v*prod(V[s][h] for s,h in zip(pattern,e)) for e,v in query.items())
        assert mult>=0 and mult.denominator==1
        if mult:
            out.add(pattern)
            count+=mult
    assert count<=n
    return out

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Checks require assertions')
    tests=[
        ([[0],[2],[-3]],{(0,1,-1)}),
        ([[1,0,1]],{(1,)}),
        ([[0,0,1],[0,1]],{(0,0),(1,-1),(1,1)}),
        ([[-1,0,1],[1,0,1]],{(-1,1),(0,1),(1,1)}),
        ([[-1,1],[1,1]],{(-1,-1),(-1,0),(-1,1),(0,1),(1,1)}),
        ([[0,1],[0,0,0,1],[]],{(-1,-1,0),(0,0,0),(1,1,0)}),
    ]
    for p,expected in tests:
        assert sign_patterns(p)==expected
    # Two-path root r constrained to [0,1/2]. Does the score exceed b?
    # s=1/2, q=3/32, r=1/4, P=53/64.
    for q,b,expected in [(F(3,32),F(53,64),{0}),(F(3,32),F(52,64),{1}),
                         (F(3,32),F(54,64),{-1}),(F(1,8),F(11,16),{0}),
                         (F(1,7),0,set()),(0,F(7,8),{0})]:
        pats=sign_patterns([[2*q,-1,1],[0,1],[1,-2],[7-8*b,0,-6]])
        assert {a for z,x,y,a in pats if z==0 and x>=0 and y>=0}==expected
    print('exact sign-pattern tests',len(tests))
    print('two-path endpoint / infeasibility tests',6)
