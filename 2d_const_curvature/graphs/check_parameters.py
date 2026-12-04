"""Verify polynomial identities and isolate every real evaluation used in the proof."""
from fractions import Fraction
from math import comb
from fields import FIELDS, TARGET, ROOTS, PRIMES

def irreducible(p,q):
    # Frobenius sends x to x^q modulo p. A reducible polynomial of degree d
    # has a factor of degree <= d//2. Any irreducible degree-i factor divides
    # x^(q^i)-x. Check all these gcds and the final degree-d identity.
    d=len(p)-1
    if p[-1]%q==0:
        return False
    def trim(a):
        a=[v%q for v in a]
        while a and a[-1]==0:
            a.pop()
        return a
    def rem(a,b):
        a=trim(a); b=trim(b); inv=pow(b[-1],-1,q)
        while len(a)>=len(b):
            k=len(a)-len(b); c=a[-1]*inv%q
            for j,v in enumerate(b):
                a[k+j]-=c*v
            a=trim(a)
        return a
    def times(a,b):
        if not a or not b: return []
        c=[0]*(len(a)+len(b)-1)
        for i,u in enumerate(a):
            for j,v in enumerate(b): c[i+j]+=u*v
        return rem(c,p)
    def frobenius(a):
        n=q; result=[1]
        while n:
            if n%2: result=times(result,a)
            a=times(a,a); n//=2
        return result
    a=[0,1]
    for i in range(1,d+1):
        a=frobenius(a)
        if i<=d//2:
            v=a+[0]*max(0,2-len(a));v[1]-=1
            m,n=trim(p),trim(v)
            while n: m,n=n,rem(m,n)
            if len(m)>1: return False
    return a==[0,1]

def unique_in_interval(p,a,b,den):
    # Descartes' rule on (den*(1+x))^d p((a+b*x)/(den*(1+x))).
    d=len(p)-1; q=[0]*(d+1)
    for i,c in enumerate(p):
        for j in range(i+1):
            for k in range(d-i+1):
                q[j+k]+=c*den**(d-i)*comb(i,j)*a**(i-j)*b**j*comb(d-i,k)
    signs=[1 if c>0 else -1 for c in q if c]
    return q[0]*q[-1]<0 and sum(s!=t for s,t in zip(signs,signs[1:]))==1

def composition_vanishes(p, numer, den, target):
    degree=len(p)-1
    residue=[Fraction(0)]*degree
    for constant in reversed(target):
        prod=[Fraction(0)]*(2*degree-1)
        for i,v in enumerate(residue):
            for j,c in enumerate(numer):
                prod[i+j]+=v*Fraction(c,den)
        prod[0]+=constant
        for k in range(len(prod)-1,degree-1,-1):
            coefficient=prod[k]/p[-1]
            for j,m in enumerate(p):
                prod[k-degree+j]-=coefficient*m
        residue=prod[:degree]
    return not any(residue)

def image_interval(poly,den,a,b):
    lo=hi=Fraction(0)
    for c in reversed(poly):
        products=[x*y for x in (a,b) for y in (lo,hi)]
        lo,hi=min(products)+c,max(products)+c
    return lo/den,hi/den

def check_parameters():
    for family,(p,num,den) in FIELDS.items():
        target=TARGET[family]
        if not irreducible(p, PRIMES[family]) or not composition_vanishes(p,num,den,target):
            raise ValueError(f'{family}: incorrect field or target polynomial')
        for u,v in ROOTS[family]:
            if not unique_in_interval(p,u,u+1,10**9) or not unique_in_interval(target,v,v+1,1000):
                raise ValueError(f'{family}: isolation failure at {u},{v}')
            lo,hi=image_interval(num,den,Fraction(u,10**9),Fraction(u+1,10**9))
            if not (Fraction(v,1000)<lo<=hi<Fraction(v+1,1000)):
                raise ValueError(f'{family}: wrong root correspondence')
    print('Checked all field polynomials, target identities and isolating intervals.',flush=True)
if __name__=='__main__':
    check_parameters()
