#!/usr/bin/env python3
"""Verify the unit lengths at both conjugate radii using exact integer arithmetic."""
import argparse
import csv
import math
import ast
import re
from pathlib import Path

ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)
# u = 2c.  Its monic relation is u^4 = -u^3 + 3u^2 + u - 1.
U = (0, 1, 0, 0)


def scale(a, k):
    return tuple(k*x for x in a)


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x-y for x, y in zip(a, b))


def mul(a, b):
    product = [0]*7
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            product[i+j] += x*y
    for i in range(6, 3, -1):
        v = product[i]
        for j, coefficient in enumerate((-1, 1, 3, -1)):
            product[i-4+j] += v*coefficient
    return tuple(product[:4])


def square(a):
    return mul(a, a)


ONE_MINUS_U = sub(ONE, U)
FOUR_MINUS_U2 = sub(scale(ONE, 4), square(U))
FOUR_TIMES_TWO_MINUS_U = scale(sub(scale(ONE, 2), U), 4)


def biform(a, b):
    return add(scale(square(a), 4), mul(FOUR_MINUS_U2, square(b)))


def read_points(filename):
    points = []
    for line in filename.read_text().splitlines():
        a, d = line.split('/')
        coeffs = ast.literal_eval(a.strip())
        assert len(coeffs) == 8 and all(isinstance(z, int) for z in coeffs)
        assert int(d) > 0
        polys = []
        for row in (coeffs[:4], coeffs[4:]):
            polys.append(tuple(x*k for x,k in zip(reversed(row), (8,4,2,1))))
        a,b = polys
        D = 8*int(d)
        N = add(scale(ONE, 4*D*D), mul(ONE_MINUS_U, biform(a,b)))
        points.append((a,b,D,N))
    return points


def read_graph(filename):
    graph = []
    for line in filename.read_text().splitlines():
        data = [int(item) for item in re.findall(r'\d+', line)]
        assert data[0] == len(graph)+1
        adj = {x-1 for x in data[1:]}
        assert len(adj) == len(data)-1 and len(graph) not in adj
        graph.append(adj)
    for v, neighbors in enumerate(graph):
        for w in neighbors:
            assert 0 <= w < len(graph) and v in graph[w]
    return graph


def get_edges(graph, prefix):
    return [(v,w) for v,neighbors in enumerate(graph[:prefix])
            for w in sorted(neighbors) if v < w < prefix]


def check_all_pairs(points, graph):
    # A zero residue in Z[u]/(m) remains zero in F_p under any m-root.
    # Thus either of the two modular evaluations can exclude a nonedge.
    edges = set(get_edges(graph, len(graph)))
    candidates = {(i,j) for i in range(len(points)) for j in range(i+1,len(points))}
    for u in (59, 398):
        p = 1021
        assert (u**4+u**3-3*u*u-u+1) % p == 0
        def value(poly):
            return sum(coef*pow(u,k,p) for k,coef in enumerate(poly)) % p
        vals = [(value(a),value(b),d%p,value(n)) for a,b,d,n in points]
        def survives(pair):
            i,j = pair
            a,b,D,N = vals[i]
            c,d,E,M = vals[j]
            da = (a*E-c*D) % p
            db = (b*E-d*D) % p
            return (4*(2-u)*(4*da*da+(4-u*u)*db*db)-N*M) % p == 0
        candidates = {e for e in candidates if survives(e)}
    if candidates != edges:
        raise ValueError('Modular tests did not separate the listed edges from all unlisted pairs.')
    print(f'The other {len(points)*(len(points)-1)//2-len(edges)} pairs are exact nonedges.')


def write_csv(path, points, ids, interval):
    def polynomial(c):
        return (((16*c+8)*c-12)*c-2)*c+1
    lo,hi = interval
    for _ in range(55):
        mid=(lo+hi)/2
        if polynomial(mid)*polynomial(lo) <= 0:
            hi=mid
        else:
            lo=mid
    c=(lo+hi)/2
    r=math.sqrt((1-c)/(2*(1-2*c)))
    def value(poly):
        return sum(coef*(2*c)**i for i,coef in enumerate(poly))
    with path.open('w', newline='') as f:
        writer=csv.writer(f)
        writer.writerow(('original_id','X','Y','Z'))
        for i in ids:
            a,b,D,_=points[i]
            x=math.sqrt(1-2*c)*value(a)/D
            y=math.sqrt((1-2*c)*(1-c*c))*value(b)/D
            q=x*x+y*y
            writer.writerow((i+1,2*r*x/(1+q),2*r*y/(1+q),r*(1-q)/(1+q)))
    print(f'Wrote approximate Euclidean coordinates for r={r:.12f} to {path}.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prefix', type=int, default=762)
    parser.add_argument('--edges', type=Path, help='also write a simple edge list for check_coloring')
    parser.add_argument('--vertices', type=Path, help='select a space-separated list of one-based original IDs instead of a prefix')
    parser.add_argument('--all-pairs', action='store_true', help='also certify that there are no extra unit-distance edges on all 762 points')
    parser.add_argument('--csv', type=Path, help='filename stem for optional floating-point XYZ exports for both roots')
    args = parser.parse_args()
    directory = Path(__file__).resolve().parent
    points = read_points(directory/'g762coords.txt')
    # At the hyperbolic real place N/(4D²) = 1 - |z|² must be positive.
    from fractions import Fraction
    p = lambda u: u**4+u**3-3*u*u-u+1
    bounds = [(-2096,-2094),(-738,-736),(476,478),(1354,1356)]
    for left,right in bounds:
        assert p(Fraction(left,1000))*p(Fraction(right,1000))<0
    # Four disjoint sign changes isolate every root of this quartic.
    lo,hi = Fraction(1354,1000),Fraction(1356,1000)
    for _ in range(80):
        mid=(lo+hi)/2
        if p(lo)*p(mid)<=0: hi=mid
        else: lo=mid
    for a,b,D,N in points:
        lower=upper=0
        for v in reversed(N):
            products=(lower*lo,lower*hi,upper*lo,upper*hi)
            lower,upper=min(products)+v,max(products)+v
        assert lower>0, 'point outside the open Poincare disk'
    print('Checked all disk points at the hyperbolic real place.')
    graph = read_graph(directory/'g762adjlist.txt')
    assert len(points) == len(graph) == 762
    assert 1 <= args.prefix <= len(graph)
    ids = list(range(args.prefix))
    if args.vertices:
        ids = [int(s)-1 for s in args.vertices.read_text().split()]
        assert ids == sorted(set(ids)) and 0 <= min(ids) <= max(ids) < 762
    selected = set(ids)
    edges = [(i,j) for i in ids for j in sorted(graph[i]) if i < j and j in selected]
    colors = [int(s) for s in (directory/'g762_five_colors.txt').read_text().split()]
    assert len(colors) == 762 and all(1<=c<=5 for c in colors)
    assert all(colors[i]!=colors[j] for i,j in get_edges(graph,762))
    print('Checked the five-color assignment on all listed edges.')
    # Injectivity follows from the reduced coefficient tuples of (A,B) being distinct.
    from fractions import Fraction
    assert len({tuple(Fraction(v,D) for v in a+b) for a,b,D,_ in points}) == len(points)
    witness_ids = [int(x)-1 for x in (directory/'spherical_witness_ids.txt').read_text().split()]
    local = {v:k for k,v in enumerate(witness_ids)}
    witness_edges = [(local[u],local[v]) for u,v in get_edges(graph,762) if u in local and v in local]
    checked = set()
    for line in (directory/'reduced_deletion_colorings.txt').read_text().splitlines():
        number, digits = line.split()
        dropped = local[int(number)-1]
        assert dropped not in checked and len(digits) == len(witness_ids)
        assert digits.count('0') == 1 and digits[dropped] == '0' and set(digits) <= set('01234')
        assert all(digits[u] != digits[v] for u,v in witness_edges)
        checked.add(dropped)
    assert len(checked) == len(witness_ids)
    print(f'Checked all {len(checked)} single-vertex-deletion four-colorings of the reduced graph.')
    if args.all_pairs:
        check_all_pairs(points,graph)
    if args.csv:
        for name,interval in (('small',(-0.369,-0.368)),('large',(0.238,0.239))):
            write_csv(args.csv.parent/(args.csv.name+'_'+name+'.csv'),points,ids,interval)
    for i,j in edges:
        a,b,D,N = points[i]
        c,d,E,M = points[j]
        da = sub(scale(a,E), scale(c,D))
        db = sub(scale(b,E), scale(d,D))
        left = mul(FOUR_TIMES_TWO_MINUS_U, biform(da, db))
        if left != mul(N,M):
            raise ValueError(f'Edge {i+1},{j+1} failed the exact distance identity.')
    if args.edges:
        with args.edges.open('w') as fh:
            index = {v: k+1 for k,v in enumerate(ids)}
            print(len(ids), len(edges), file=fh)
            for i,j in edges:
                print(index[i],index[j],file=fh)
    print(f'All {len(edges)} listed edges on {len(ids)} vertices satisfy the exact polynomial identity.')


if __name__ == '__main__':
    main()
