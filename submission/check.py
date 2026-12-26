"""Independent finite checks. Python standard library. Run without -O."""
from fractions import Fraction as F
from decimal import Decimal as D, getcontext
from math import comb
from itertools import product

getcontext().prec = 85
Z, ONE = F(0), F(1)

def circle(v):
    return ((1-v*v)/(1+v*v), 2*v/(1+v*v))

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

def direct(psi, U, s):
    """Real optical experiments via attenuated amplitudes."""
    n = len(psi)
    assert dot(psi,psi)==1
    for i,row in enumerate(U):
        for j,col in enumerate(U):
            assert dot(row,col)==int(i==j)
    empty=[dot(row,psi) for row in U]
    neg=sum(max(Z,-w*u*x) for row,w in zip(U,empty) for u,x in zip(row,psi))
    tab=[]
    for j,x in enumerate(psi):
        atten=list(psi)
        atten[j]*=s
        out=[(1-s*s)*x*x]+[dot(row,atten)**2 for row in U]
        assert sum(out)==1
        tab.append(out)
    return sum(map(max,zip(*tab)))/n,neg,empty,tab

def complex_two():
    n=0
    for i,j,k,m in product(range(8),range(8),range(-5,6),range(4)):
        a,b=circle(F(i,20))
        c,d=circle(F(j,20))
        re,im=circle(F(k,4))
        s=F(m,4)
        # First row (c, d*phase), second row (d, -c*phase)
        def rows(A,B):
            return ((c*A+d*re*B)**2+(d*im*B)**2,
                    (d*A-c*re*B)**2+(c*im*B)**2)
        P=rows(a*s,b)+((1-s*s)*a*a,)
        Q=rows(a,b*s)+((1-s*s)*b*b,)
        assert sum(P)==sum(Q)==1
        score=sum(max(x,y) for x,y in zip(P,Q))/2
        assert 2*score-1==(1-s*s)*(a*a+max(a*a,c*c)-1)
        # Real KD from the polarization identity using empty probabilities
        probs=rows(a,b)
        q=Z
        for e,A,B in zip(probs,rows(a,Z),rows(Z,b)):
            q+=max(Z,(B-e-A)/2)+max(Z,(A-e-B)/2)
        assert 8*q<=1
        # Compare (2) after isolating its single radical
        w=1-(2*score-1)/(1-s*s)
        target=1-4*q-w
        assert target<=0 or target**2<=1-8*q
        if 0 in probs:
            assert q==0 and (2*score-1)**2==(1-s*s)**2*(1-4*a*a*b*b)
        n+=1
    return n

def decimal(x):
    return D(x.numerator)/D(x.denominator)

def near(a,b):
    assert abs(a-b)<D('1e-76')

def attainment():
    n=0
    for i,m in product(range(1,101),range(8)):
        r=D(i)/200
        s=D(m)/8
        x,y=r*r,(1-r)/2
        a,b,c,d=((1-x).sqrt(),x.sqrt(),(1-y).sqrt(),y.sqrt())
        q=-(c*a-d*b)*(-d*b)
        near(q,(r-r*r)/2)
        assert c*a-d*b>0 and d*a+c*b>0
        one=((1-s*s)*a*a,(s*a*c-b*d)**2,(s*a*d+b*c)**2)
        two=((1-s*s)*b*b,(a*c-s*b*d)**2,(a*d+s*b*c)**2)
        total=sum(max(x,y) for x,y in zip(one,two))
        near(total,1+(1-s*s)*(1-2*r*r))
        n+=1
    return n

def many():
    n=0
    # A Householder basis containing the probe. One bright port.
    for d in range(2,10):
        v=list(map(F,range(1,d+1)))
        U=[[int(i==j)-2*x*y/dot(v,v) for j,y in enumerate(v)] for i,x in enumerate(v)]
        p=[x*x for x in U[0]]
        for s in [Z,F(1,5),F(1,3),F(1,2),F(9,10)]:
            score,q,amp,_=direct(U[0],U,s)
            assert amp==[1]+[0]*(d-1) and q==0
            B=[[x*x*y*y for x,y in zip(U[0],row)] for row in U[1:]]
            assert [sum(a) for a in zip(*B)]==[x-x*x for x in p]
            assert score*d==(1-s*s)*max(p)+(1-(1-s)*min(p))**2+(1-s)**2*sum(map(max,B))
            assert score*d<=1+(1-s*s)*max(p)+(1-s)**2*(1-max(p)**2)
            n+=1
    # Regular Hadamard, orders 4 and 16
    U=[[ONE]]
    for _ in range(2):
        U=[[x*F(1-2*int(i==j),2) for x in row for j in range(4)] for row in U for i in range(4)]
        d=len(U)
        r=F(2 if d==4 else 4)
        for s in [Z,F(1,3),F(11,12)]:
            score,q,empty,_=direct([1/r]*d,U,s)
            assert q==(r-1)/2 and empty==[1/r]*d
            assert score*d==(1-s*s)/d+(1+(1-s)/r)**2
            n+=1
    return n

def repetition():
    n=0
    for s in map(F,[0,'1/10','1/3','1/2','9/10','99/100']):
        a,b=(1-s*s)/2,(1+s*s)/2
        f=s/b
        # Raw probabilities from row amplitudes, then exhaustive multinomial sums
        def record(t,u):
            return (a,(t-u*s)**2/(2*(1+s*s)),(s*t+u)**2/(2*(1+s*s)))
        P,Q=record(s,ONE),record(ONE,s)
        assert sum(P)==sum(Q)==1
        assert P[1]==0 and Q[2]==b*f*f
        assert (a+s>a+b*f*f)==(s>0)
        for N in range(1,13):
            total=Z
            for i in range(N+1):
                for j in range(N-i+1):
                    k=N-i-j
                    def term(p):
                        return comb(N,i)*comb(N-i,j)*p[0]**i*p[1]**j*p[2]**k
                    total+=min(term(P),term(Q))
            assert total==(a+b*f*f)**N
            n+=1
    return n

def fixed():
    n=0
    for r in [D('.1'), D('.5'), D('.9')]:
        for i in range(1,12):
            s=1-(1-r)*D(10)**(-i)
            def probs(x,y):
                return ((1-s*s)/2,(x-r*y)**2/(2*(1+r*r)),(r*x+y)**2/(2*(1+r*r)))
            P,Q=probs(s,D(1)),probs(D(1),s)
            path=(1-s*s)/2+s
            def H(z):
                return sum(x**z*y**(1-z) for x,y in zip(P,Q))
            near(H(D('.5')),path)
            # Independent strict witness below the path coefficient
            z=D('.5')-r*(1-s)/100
            assert H(z)<path
            if i==11:
                # Independent bisection of the tilt equation
                logs=[(x/y).ln() for x,y in zip(P,Q)]
                lo,hi=D(0),D(1)
                for _ in range(110):
                    z=(lo+hi)/2
                    grad=sum(x**z*y**(1-z)*g for x,y,g in zip(P,Q,logs))
                    if grad<0:
                        lo=z
                    else:
                        hi=z
                gain=(path/H(z)).ln()/(1-s)**4
                ratio=2*r*r/(9*(1-r*r)**2)
                assert abs(gain/ratio-1)<D('1e-9')
            n+=1
    return n

def strict_endpoint():
    # Exact rational probabilities using orthogonal real/imaginary parts
    p=[F(x,64) for x in [16,16,1,31]]
    D1=[x*x for x in p]
    D2=[Z,Z,F(62,4096),F(62,4096)]
    transverse=[F(1,8),F(1,8),Z,Z]
    def score(w):
        bright=[[u*(1-x)**2+(1-u)*y for x,y in zip(p,transverse)]
                for u in (w,1-w)]
        table=[p,D1,D2]+bright
        assert all(sum(v)==1 for v in zip(*table))
        return sum(map(max,table))/4
    bound=F(117,256)
    assert score(Z)==score(ONE)==bound
    last=ONE
    for i in range(1,44):
        gap=bound-score(F(1,2**i))
        assert 0<gap<=last
        assert gap==min(F(1,32),F(2177,16384*2**i))
        last=gap
    return 43

def reject_mutations():
    def verify(P,Q,N,twice_error):
        assert sum(P)==sum(Q)==1
        assert all(x>=0 for x in P+Q)
        actual=sum(min(tuple(prod(row[i] for i in ids) for row in [P,Q]))
                   for ids in product(range(len(P)),repeat=N))
        assert actual==twice_error
    from math import prod
    P=(F(3,8),Z,F(5,8))
    Q=(F(3,8),F(9,40),F(2,5))
    v=(F(31,40))**4
    verify(P,Q,4,v)
    rejected=0
    for bad in [(P,Q,4,v/2),(P,Q,4,F(7,8)**4),(P[1:],Q[1:],4,v),
                (P,Q,4,F(2,5)**4),(P,tuple(reversed(Q)),4,v)]:
        try:
            verify(*bad)
        except AssertionError:
            rejected+=1
    assert rejected==5
    return rejected

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Checks require assertions')
    for label,f in [('rational complex probe/readout cases',complex_two),
                    ('85-digit extremizers',attainment),
                    ('one-bright and Hadamard cases',many),
                    ('rational full N-trial laws',repetition),
                    ('85-digit fixed readout tests',fixed),
                    ('strict endpoint tests',strict_endpoint),
                    ('false trial records rejected',reject_mutations)]:
        print(label,f(),flush=True)
