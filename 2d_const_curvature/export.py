"""Export Cartesian sphere coordinates or upper-hyperboloid coordinates to CSV."""
import argparse
import csv
from decimal import Decimal as D, localcontext
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
DATA=ROOT/'graphs'
sys.path[:0]=[str(DATA),str(ROOT/'EI')]
from fields import FIELDS, ROOTS
from check_geometry import read_points


def value(coeffs,x):
    result=D(0)
    for c in reversed(coeffs):
        result=result*x+c
    return result


def root(poly,left,right):
    negative=value(poly,left)<0
    for _ in range(190):
        mid=(left+right)/2
        if (value(poly,mid)<0)==negative:
            left=mid
        else:
            right=mid
    return (left+right)/2


def write(out,name,geometry,scale,points):
    path=out/f'{name}_{geometry}_{scale:.12f}.csv'
    columns=('x','y','z') if geometry=='sphere' else ('time','x','y')
    with path.open('w',newline='') as f:
        writer=csv.writer(f)
        writer.writerow(('vertex',*columns))
        for i,point in enumerate(points,1):
            writer.writerow((i,*(f'{v:.28f}' for v in point)))


def export(out):
    out.mkdir(exist_ok=True,parents=True)
    for name,(p,T,den) in FIELDS.items():
        degree=len(p)-1
        raw=[list(map(int,r.split())) for r in (DATA/name/'coordinates.txt').read_text().splitlines()]
        for lo,_ in ROOTS[name]:
            u=root(p,D(lo)/10**9,D(lo+1)/10**9)
            t=value(T,u)/den
            coords=[[value(row[k:k+degree],u)/div for k in range(0,len(row),degree)] for div,*row in raw]
            if t<1:
                r=1/(2-2*t).sqrt()
                a=(1-t).sqrt()
                b=((1+2*t).sqrt()-a)/3
                write(out,name,'sphere',r,([r*(a*x+b*sum(v)) for x in v] for v in coords))
            else:
                d=(t+(t*t-1).sqrt()).ln()
                points=[]
                for x,y,z in coords:
                    time=((1+2*t)/3).sqrt()*(x+y+z)
                    sign=1 if time>0 else -1
                    points.append((abs(time),sign*((t-1)/2).sqrt()*(x-y),
                                   sign*((t-1)/6).sqrt()*(x+y-2*z)))
                write(out,name,'hyperbolic',d,points)
    for name,N in [('G',60),('G180',180)]:
        rows=[list(map(int,s.split())) for s in (DATA/name/'coordinates.txt').read_text().splitlines()]
        scale=(D(12)*N/5).sqrt()
        write(out,name,'sphere',(D(5)/12).sqrt(),([(a+D(3).sqrt()*b)/scale for a,b in zip(v[::2],v[1::2])] for v in rows))
    points=read_points(ROOT/'EI'/'g762coords.txt')
    wids=[int(x)-1 for x in (ROOT/'EI'/'spherical_witness_ids.txt').read_text().split()]
    for lo in (-369,238,677):
        c=root((1,-2,-12,8,16),D(lo)/1000,D(lo+1)/1000)
        a=abs(1-2*c).sqrt()
        b=a*(1-c*c).sqrt()
        t=c/(1-c)
        disk=[(a*value(P,2*c)/div,b*value(Q,2*c)/div) for P,Q,div,_ in points]
        if c<D('.5'):
            scale=1/(2-2*t).sqrt()
            geom='sphere'
            xyz=[tuple(scale*v/(1+x*x+y*y) for v in (2*x,2*y,1-x*x-y*y)) for x,y in disk]
        else:
            geom='hyperbolic'
            scale=(t+(t*t-1).sqrt()).ln()
            xyz=[tuple(v/(1-x*x-y*y) for v in (1+x*x+y*y,2*x,2*y)) for x,y in disk]
        for name,ids in [('EI762',range(762)),('EI621',range(621)),('EI408',wids)]:
            write(out,name,geom,scale,(xyz[i] for i in ids))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    with localcontext() as ctx:
        ctx.prec=80
        export(parser.parse_args().output)
