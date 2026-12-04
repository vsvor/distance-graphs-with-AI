#!/usr/bin/env python3
"""Verify the spherical and hyperbolic witnesses. Python 3.9+."""
import argparse
import lzma
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
GRAPHS = ROOT/'graphs'
EI = ROOT/'EI'
sys.path.insert(0, str(GRAPHS))
from algebraic import verify_geometry
from check_parameters import check_parameters
from fields import FIELDS
from shell import check_shells


def run(*args):
    subprocess.run(list(map(str,args)), check=True)


def verify_ei(tmp, full):
    common = [sys.executable, EI/'check_geometry.py']
    run(*common, '--all-pairs')
    if full:
        solver = tmp/'color'
        run('c++','-O3','-std=c++17',EI/'check_coloring.cpp','-o',solver)
        for n,m,args in [(408,1530,['--vertices', EI/'spherical_witness_ids.txt']),
                         (621,2381,['--prefix','621'])]:
            edges=tmp/'witness.edges'
            run(*common,*args,'--edges',edges)
            result=subprocess.check_output([solver,edges],text=True)
            if not result.startswith(f'No four-coloring ({n} vertices, {m} edges,'):
                raise ValueError(result)
            print(result.strip(),flush=True)
        # Both induced subgraphs inherit the full G762 five-coloring. A
        # refutation on either induced subgraph applies to the entire graph.


def verify_proofs(archive,tmp):
    checker=tmp/'check-lrat'
    run('c++','-O2','-std=c++17',ROOT/'check_lrat_fast.cpp','-o',checker)
    with ZipFile(archive) as proofs:
        for name in 'ABCDEFGHI':
            folder=GRAPHS/name
            print(f'{name}: replaying four-color refutation',flush=True)
            with proofs.open(name+'/proof.lrat.xz') as packed, lzma.open(packed,'rb') as data:
                command=[checker,folder/'graph.edges',folder/'color.cnf','-']
                with subprocess.Popen(command,stdin=subprocess.PIPE) as process:
                    try:
                        shutil.copyfileobj(data,process.stdin,1024*1024)
                    finally:
                        process.stdin.close()
                    if process.wait():
                        raise ValueError(f'{name}: invalid four-color refutation')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--proofs',type=Path,help='also check every lower bound with five-chromatic-proofs.zip and C++17')
    args=parser.parse_args()
    if not __debug__:
        parser.error('run without Python optimization so all assertions are checked')
    check_parameters()
    for name in sorted(FIELDS):
        verify_geometry(GRAPHS/name)
    check_shells(GRAPHS)
    with TemporaryDirectory() as work:
        tmp=Path(work)
        verify_ei(tmp,bool(args.proofs))
        if args.proofs:
            verify_proofs(args.proofs,tmp)
    print('All geometry and five-color witnesses verified.' if not args.proofs
          else 'All geometry, five-color witnesses, and four-color obstructions verified.')


if __name__=='__main__':
    main()
