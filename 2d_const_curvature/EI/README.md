# Exoo–Ismailescu data and induced witnesses

The original 762 vertices use the supplementary coordinate octuples and adjacency lists of Geoffrey Exoo and Dan Ismailescu. Each coordinate row consists of the coefficients of two cubics $A(c),B(c)$ in descending order and a common denominator. [Paper](https://arxiv.org/abs/2303.06801) · [Original coordinates](https://cs.indstate.edu/ge/ExooIsmailescuData/g762coords.txt) · [Original adjacency lists](https://cs.indstate.edu/ge/ExooIsmailescuData/g762adjlist.txt)

Let $c$ be a root of $16c^4+8c^3-12c^2-2c+1$. For the roots in $(-0.369,-0.368)$ and $(0.238,0.239)$ set $z=(\sqrt{1-2c}\,A(c),\sqrt{(1-2c)(1-c^2)}\,B(c))$. Inverse stereographic projection gives the unit vector $(2z_x,2z_y,1-|z|^2)/(1+|z|^2)$. Multiply by $r=\sqrt{(1-c)/(2(1-2c))}$ for unit chords.

At the root in $(0.677,0.678)$ replace $1-2c$ by $2c-1$ in the two radicals. The resulting $z$ are Poincaré disk coordinates. The edge length is $d=\operatorname{arcosh}(c/(1-c))$. The same quartic identity verifies all listed edges at each of the three places.

Run from this directory to write any of the three edge lists with consecutive one-based labels.

```sh
python3 check_geometry.py --edges EI762.edges
python3 check_geometry.py --prefix 621 --edges EI621.edges
python3 check_geometry.py --vertices spherical_witness_ids.txt --edges EI408.edges
```

For EI408, the $i$th whitespace-separated integer in `spherical_witness_ids.txt` gives the original ID of the $i$th point in the extracted order. Restrict `g762_five_colors.txt` to those IDs for its five-coloring. Each row of `reduced_deletion_colorings.txt` gives one original ID and a four-coloring after its deletion, with zero at the deleted position. Together with exhaustive exclusion of a four-coloring this certifies vertex-criticality.
