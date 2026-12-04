# Five-chromatic distance graphs on spheres and the hyperbolic plane

Exact coordinates, edge lists, and five-colorings for witnesses at **16 distinct spherical radii** and **three hyperbolic distances**. On a sphere of radius $r$ the specified edges have Euclidean chord length one. In the hyperbolic plane of curvature $-1$ the edges have geodesic length $d$. In either case the finite witness has chromatic number exactly five, giving a lower bound of five for the ambient distance graph.

| Graph | Vertices | Edges | Sphere radii $r$ | Hyperbolic edge length $d$ |
|---|---:|---:|---|---|
| [A](graphs/A) | 847 | 3,639 | 0.591777554285, 0.819483856496 | 1.982220589011 |
| [B](graphs/B) | 804 | 3,358 | 0.596374406479 | |
| [C](graphs/C) | 170 | 685 | 0.599282391178, 0.877225039210 | |
| [D](graphs/D) | 701 | 3,151 | 0.622869619354, 1.101484596056 | |
| [E](graphs/E) | 536 | 2,280 | 0.847224402957 | |
| [F](graphs/F) | 1,163 | 4,898 | 0.601049471323, 0.836949481122 | 2.898149445355 |
| [G](graphs/G) | 576 | 2,652 | $\sqrt{5/12}=0.645497224368\ldots$ | |
| [G180](graphs/G180) | 1,728 | 7,548 | $\sqrt{5/12}$ | |
| [H](graphs/H) | 1,037 | 5,147 | 0.596145146214, 0.658253721503 | |
| [I](graphs/I) | 1,977 | 9,902 | 0.619360308731 | |
| [EI762](EI) | 762 | 2,983 | 0.627593239404, 0.853375194162 | 1.375033508816 |
| [EI621](EI) | 621 | 2,381 | same as EI762 | same as EI762 |
| [EI408](EI/spherical_witness_ids.txt) | 408 | 1,530 | same as EI762 | same as EI762 |

The decimals are rounded. Families A and F give the two hyperbolic distances obtained by transfer. EI762 and its original hyperbolic distance are due to Geoffrey Exoo and Dan Ismailescu. The two spherical evaluations and the 408-vertex critical witness use their published coordinate data. EI621 is the induced prefix on vertices 1 through 621. The earlier icosahedral spherical examples of Voronov, Neopryatnaya and Dergachev are historical background and fall outside the table. [Exoo–Ismailescu](https://arxiv.org/abs/2303.06801) · [Voronov–Neopryatnaya–Dergachev](https://arxiv.org/abs/2106.11824)

## Verify or export

From the repository root, Python 3.9 or newer checks the exact geometry, every five-coloring, the shell inclusion, and all 408 single-vertex-deletion colorings.

```sh
python3 verify.py
```

For full verification, supply the companion proof archive and a C++17 compiler named `c++`. Leave the ZIP compressed. This command also replays the nine graph-aware LRAT refutations and exhausts the four-color searches for EI408 and EI621. G180 inherits its refutation from G. EI762 inherits one from EI408.

```sh
python3 verify.py --proofs ../five-chromatic-proofs.zip
```

To produce a CSV for each graph and embedding, run

```sh
python3 export.py xyz
```

The columns are one-based vertex index and either $(x,y,z)$ on the radius-$r$ sphere or $(T,X,Y)$ on the upper hyperboloid $T^2-X^2-Y^2=1$. CSVs are rounded. The files below define the exact points.

## Exact data

**Algebraic families A–F, H, I.** For a real generator $g$ the file below supplies its polynomial $P$, its isolating interval, and an edge product $t=T(g)$. Each line of `coordinates.txt` gives a positive denominator followed by three blocks of numerator coefficients in ascending powers of $g$. These are coordinates in a basis with Gram matrix $(1-t)I+tJ$, where $J$ is the all-ones matrix. The verifier checks $v_i^\top Bv_i=1$ and $v_i^\top Bv_j=t$ on every listed edge. For $-1/2<t<1$ the form is positive definite and $r=(2-2t)^{-1/2}$. For $t>1$ it has signature $(1,2)$ and $d=\operatorname{arcosh}t$. Taking the future-pointing representative preserves all edge products since adjacent points are on the same sheet. The verifier also excludes antipodal identifications in A and F. [Exact polynomials and root intervals](graphs/fields.py)

For H the basis is a triangle of the graph and $g=t$. Its two spherical embeddings come from the roots of $41t^5-15t^4-18t^3+14t^2+9t+1$ in $(-0.407,-0.406)$ and $(-0.154,-0.153)$.

**Quadratic shells G and G180.** For $N=60,180$, enumerate $a,b\in\mathbb Z^3$ with $a\cdot b=0$ and $\|a\|^2+3\|b\|^2=N$. The six entries in a row are $(a_1,b_1,a_2,b_2,a_3,b_3)$. The point is $(a+\sqrt3 b)/\sqrt{12N/5}$. Join pairs satisfying $a\cdot a'+3b\cdot b'=-N/5$ and $a\cdot b'+b\cdot a'=0$. The overnight graph G180 contains G as an induced subgraph via $(a,b)\mapsto(3b,a)$. After normalization this inclusion fixes each geometric point. [Exact shell verification](graphs/shell.py)

**Files and labels.** For A–I and G180 the first row of `graph.edges` is the vertex count and edge count. Each subsequent row lists a pair of one-based endpoints. Coordinate row $i$ and the $i$th whitespace-separated color belong to vertex $i$. The four-color CNFs can be subsets of the full encoding. The checker validates the source clauses, the clique used to fix color names, and every inference ending in the empty clause. EI uses the authors' original indexing and has a separate extraction command. [EI data](EI/README.md)
