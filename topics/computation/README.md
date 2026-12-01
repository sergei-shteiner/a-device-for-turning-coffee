# Forest counts for named graphs

For bipartite graphs, counting forests also counts distinct subgraph degree tuples. The diary tried this on cubes and on a double cover of an expander. Reconstructing the small cases exposed a choice that changes the answer by orders of magnitude. [Original conjectures](../core/README.md) · [November 18](../../research/diary-index.md#day-18) · [November 19](../../research/diary-index.md#day-19) · [Project](../../README.md)

## RAID

In the diary's model each row and column has a single-symbol parity check. Put an edge between the row and column of each failed position. A vertex of degree one recovers its sole missing symbol. Peeling these edges succeeds exactly when the failure graph is a forest. A cycle survives every peeling step. If there are $m$ positions and each independently fails with probability $p$, the recovery probability is $\sum_h F_h p^h(1-p)^{m-h}$, where $F_h$ counts the $h$-edge forests. Counting forests is #P-complete even for bipartite planar graphs. Fixed-width bands permit efficient transfer methods because their pathwidth is bounded. [November 14](../../research/diary-index.md#day-14) · [Complete bipartite graphs](../ferrers/README.md#complete-bipartite-graphs) · [Fixed bands](../bands/README.md#grids) · [Vertigan and Welsh](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/abs/computational-complexity-of-the-tutte-plane-the-bipartite-case/CA3593AC82CDAA86410933A195088943)

## Hypercubes

The $d$-dimensional cube $Q_d$ is bipartite by parity of the number of ones in a vertex. The numbers of forests for $d=1,2,3,4$ are **2, 15, 2,656 and 619,801,985**. The last term extends the diary. The program tracks the connected components at the boundary between processed and unprocessed vertices. This is the same idea as for bands, with a frontier that grows with dimension. [Forest counter](../../scripts/graph_forests.py)

An asymptotic bound needs no enumeration. The Laplacian eigenvalues are $2j$ with multiplicities $\binom dj$, by diagonalization on the sign characters of the binary cube. Kirchhoff's theorem gives $\tau(Q_d)=2^{-d}\prod_{j=1}^d(2j)^{\binom dj}$. Degrees bound the forest count by $(d+1)^{2^d}$. For $J\sim\mathrm{Bin}(d,1/2)$ the normalized logarithm of the tree lower bound involves the average of $\log(2J)$ with $J=0$ omitted. On $|J-d/2|\le d/4$, symmetry cancels the linear Taylor term and the variance bounds the quadratic remainder by $O(1/d)$. The complementary probability is exponentially small. It follows that

$$
\log F(Q_d)=2^d\bigl(\log d+O(1/d)\bigr).
$$

## Expanders

For the Margulis–Gabber–Galil example, use the following precise convention. At each $(x,y)$ modulo $m$, insert one undirected edge for each move to $(x+2y,y),(x+2y+1,y),(x,y+2x),(x,y+2x+1)$. Keep parallel copies. A loop contributes two to a degree and cannot lie in a forest. In the bipartite double cover each original loop creates two parallel edges between the two lifts. In the simplified cover, remove duplicates after lifting. [Gabber and Galil](https://doi.org/10.1016/0022-0000(81)90040-4) · [Definition of the expander](https://www.math.ias.edu/~avi/BOOKS/expanderbookr1.pdf#page=69)

| $m$ | Original multigraph | Simplified original | Cover with multiplicities | Simplified cover |
|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 9 | 2 |
| 2 | 65 | 15 | 637,425 | 2,656 |
| 3 | 306,801 | 56,101 | 223,894,191,608,001 | 239,108,985,612 |

At $m=2$, deleting loops from the original multigraph leaves a square with two copies of each edge, so $F=3^4-2^4=65$. Its simplified double cover is $K_{4,4}$ minus a perfect matching, hence $Q_3$. The diary's 2 and 2,656 agree with the simplified cover. Its original-family prefix “1, 4, …” differs from both conventions above. Recovering the author's graph generator would settle which convention produced that prefix. [November 19](../../research/diary-index.md#day-19)

## Reproduction and Lean

Run these commands from the repository root. Add `--simple` to discard loops and merge parallel copies after graph construction. The Lean enumerator handles loops and distinguishable edges and checks the small cube and expander certificates. The larger numbers in the table come from Python. [Python source](../../scripts/graph_forests.py) · [Examples.lean](../../CoffeeAudit/Examples.lean)

```sh
python3 scripts/graph_forests.py cube 4
python3 scripts/graph_forests.py margulis 2
python3 scripts/graph_forests.py margulis-cover 2 --simple
```
