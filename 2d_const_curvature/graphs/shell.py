"""Exact Cartesian shells on the sphere of squared radius 5/12."""
from collections import defaultdict
from itertools import combinations, product
from math import isqrt


def enumerate_shell(N):
    buckets = defaultdict(list)
    for v in product(range(-isqrt(N//3), isqrt(N//3)+1), repeat=3):
        buckets[3*sum(x*x for x in v)].append(v)
    points = set()
    for a in product(range(-isqrt(N), isqrt(N)+1), repeat=3):
        for b in buckets[N-sum(x*x for x in a)]:
            if sum(x*y for x,y in zip(a,b)) == 0:
                points.add(tuple(t for pair in zip(a,b) for t in pair))
    return points


def check_shell(folder, N):
    rows = [tuple(map(int, line.split())) for line in (folder/'coordinates.txt').read_text().splitlines()]
    if set(rows) != enumerate_shell(N) or len(rows) != len(set(rows)):
        raise ValueError('incorrect shell coordinates')
    edges = set()
    for (i,x),(j,y) in combinations(enumerate(rows,1),2):
        a,b,c,d,e,f = x
        A,B,C,D,E,F = y
        if a*A+c*C+e*E+3*(b*B+d*D+f*F) == -N//5 and a*B+b*A+c*D+d*C+e*F+f*E == 0:
            edges.add((i,j))
    with (folder/'graph.edges').open() as stream:
        n,m=map(int,next(stream).split())
        listed=[tuple(sorted(map(int,line.split()))) for line in stream]
    if n != len(rows) or m != len(edges) or m != len(listed) or edges != set(listed):
        raise ValueError('incorrect shell edge list')
    colors=list(map(int,(folder/'five_colors.txt').read_text().split()))
    if len(colors)!=n or not set(colors)<=set(range(1,6)) or any(colors[i-1]==colors[j-1] for i,j in edges):
        raise ValueError('incorrect five-coloring')
    print(f'{folder.name}: checked complete shell, {n} vertices, {m} edges, and five-coloring.',flush=True)
    return rows,edges


def check_shells(root):
    source,edges=check_shell(root/'G',60)
    target,big_edges=check_shell(root/'G180',180)
    index={row:i for i,row in enumerate(target,1)}
    ids=[index[(3*b,a,3*d,c,3*f,e)] for a,b,c,d,e,f in source]
    image=set(ids)
    induced={pair for pair in big_edges if all(v in image for v in pair)}
    mapped={tuple(sorted((ids[i-1],ids[j-1]))) for i,j in edges}
    if len(image)!=len(source) or induced!=mapped:
        raise ValueError('G failed the induced subgraph check in G180')
