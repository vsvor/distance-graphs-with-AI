#!/usr/bin/env python3
"""Verify the coordinates, witness colorings and LRAT refutations."""

from fields import FIELDS

def verify_geometry(folder):
    p, T, h = FIELDS[folder.name]
    d, a = len(p)-1, p[-1]
    # Use w=a*g. Its monic polynomial has lower coefficients p_i*a^(d-1-i).
    factor = [a**(d-1-i) for i in range(d)]
    modulus = [p[i]*factor[i] for i in range(d)]
    def convert(coefficients):
        return tuple(c*f for c,f in zip(coefficients,factor))
    def multiply(f,g):
        product = [0]*(2*d-1)
        for i,x in enumerate(f):
            for j,y in enumerate(g):
                product[i+j] += x*y
        for k in range(2*d-2,d-1,-1):
            for j,m in enumerate(modulus):
                product[k-d+j] -= product[k]*m
        return product[:d]
    def dot(f,g):
        return [sum(column) for column in zip(*(multiply(x,y) for x,y in zip(f,g)))]
    def require(ok,what):
        if not ok:
            raise ValueError(what)
    t = convert(T)
    h *= a**(d-1)
    xyz, dual, denominators, signatures = [], [], [], set()
    from math import gcd
    for line in (folder/'coordinates.txt').read_text().splitlines():
        D,*v = map(int,line.split())
        require(D>0 and len(v)==3*d, 'invalid coordinate row')
        divisor = gcd(D,*v)
        signature = tuple(k//divisor for k in (D,*v))
        require(signature not in signatures,'repeated vertex')
        if folder.name in ('A','F') and (signature[0], *(-z for z in signature[1:])) in signatures:
            raise ValueError('antipodal rows merge on the upper hyperboloid')
        signatures.add(signature)
        D *= a**(d-1)
        coord = [convert(v[k:k+d]) for k in range(0,3*d,d)]
        total = list(map(sum,zip(*coord)))
        cov = []
        for x in coord:
            # h G x = h x + T ((sum_j x_j) 1 - x).
            delta = [s-b for s,b in zip(total,x)]
            cov.append([h*b+z for b,z in zip(x,multiply(t,delta))])
        require(dot(coord,cov)==[D*D*h]+[0]*(d-1),'incorrect norm')
        xyz.append(coord); dual.append(cov); denominators.append(D)
    with (folder/'graph.edges').open() as f:
        n,m = map(int,next(f).split())
        edges = [tuple(map(int,line.split())) for line in f]
    require(n==len(xyz) and m==len(edges),'coordinate/graph order or size mismatch')
    colors = list(map(int,(folder/'five_colors.txt').read_text().split()))
    require(len(colors)==n and all(1<=c<=5 for c in colors), 'invalid five-color assignment')
    seen=set()
    for i,j in edges:
        require(1<=i<=n and 1<=j<=n and i!=j,'invalid indices')
        pair=tuple(sorted((i,j)))
        require(pair not in seen,'repeated edge')
        seen.add(pair)
        require(colors[i-1]!=colors[j-1],'improper five-coloring')
        D=denominators[i-1]*denominators[j-1]
        require(dot(xyz[i-1],dual[j-1])==[D*z for z in t],f'bad edge {i},{j}')
    print(f'{folder.name}: checked {n} norms, {m} edge products and the five-coloring.',flush=True)

