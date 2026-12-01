# Counting margins of band matrices

How many different pairs of row and column sums can a band matrix produce? The five central diagonals looked especially puzzling in the diary. Their binary counts satisfy a linear recurrence of order 10. Every fixed set of diagonals has such a recurrence, including asymmetric bands with holes. [November 9](../../research/diary-index.md#day-09) · [November 16](../../research/diary-index.md#day-16) · [Project](../../README.md)

Write $A_{m,n}(D;k)$ for the number of margin pairs of $m\times n$ matrices with entries from $0,\ldots,k$ at positions $j-i\in D$ and zeros elsewhere. The finite set of offsets $D\subseteq\mathbb Z$ and $k$ are fixed. Put $a_n=A_{n,n}(D;k)$, with $a_0=1$. Subtracting $q$ at every allowed position translates all margin vectors by the same vector, so the alphabet $q,\ldots,q+k$ gives the same count.

## Transfer matrix

The support graph has one vertex per row and column and one edge per allowed position. Replace every edge by $k$ distinguishable parallel copies. A subgraph gives a matrix by counting its chosen copies at each position. The degrees are its margins. By the bipartite degree–forest equality, their number equals the number of forests. A forest uses at most one copy of each original edge. Thus we can work in the simple support graph and give every forest with $h$ edges weight $k^h$. [The original conjectures](../core/README.md) · [Liber, Theorem 1.2(a)](https://arxiv.org/html/2603.02151v2#S1)

Let $p=\max(\{0\}\cup D)$, $q'=\max(\{0\}\cup(-D))$ and $w=\max(p,q')$. Layer $t$ introduces vertices $r_t,c_t$ when present, and every edge $r_ic_j$ with $\max(i,j)=t$. After this step, only the last $p$ rows and last $q'$ columns can meet a future edge. Indeed, $i\le t-p$ implies $j\le i+p\le t$ for every neighbour of row $i$.

A state is a partition of those retained vertices by connectivity in the chosen forest. The connecting paths may run through discarded vertices. Introduce each new vertex in its own block. Skipping an edge has weight one. Adding it has weight $k$ and merges its two blocks. An edge within a block would close a cycle, so this choice is excluded. At the end of the layer, restrict the partition to the retained vertices and sum weights of equal states. By induction on the processed edges, each state now counts precisely its forests. Summing the states gives the answer.

For square matrices, after $w$ layers the rule repeats up to relabelling. With $u$ the row vector of weights at that time, $T$ the one-layer matrix and $\mathbf 1$ a column of ones,

$$
a_n=uT^{n-w}\mathbf 1\qquad(n\ge w).
$$

There are at most $B_{p+q'}$ states, where $B_j$ is a Bell number. Cayley–Hamilton gives a constant integer coefficient recurrence of order at most $B_{p+q'}$. The initial layers contribute only a polynomial to the ordinary generating function. For fixed $D,k$ the algorithm takes linearly many integer arithmetic operations in $n$. The integers grow with $n$. For periodic masks or capacities, include the phase in the state.

For rectangles, process $\min(m,n)$ full layers and append the remaining rows or columns. If $m=t,n=t+d$ with $d\ge0$ fixed, the final layers give a fixed column $v_d$, hence $A_{t,t+d}=uT^{t-w}v_d$ for $t\ge w$. Excess rows work the same way. Columns past $m+p$ and rows past $n+q'$ are isolated. Summing over the finitely many relevant offsets and the two geometric tails gives a rational bivariate generating function in the dimensions.

## Recurrences

For a binary matrix, the coefficient list is in the order $a_n=c_1a_{n-1}+\cdots+c_da_{n-d}$. The final column gives the first index where the recurrence holds throughout the tail.

| Offsets $D$ | Order | Coefficients | First $n$ |
|---|---:|---|---:|
| $0,1$ | 1 | $4$ | 2 |
| $-1,0,1$ | 2 | $8,-4$ | 3 |
| $0,1,2$ | 2 | $8,-4$ | 4 |
| $-1,0,1,2$ | 5 | $14,-17,16,-64,16$ | 7 |
| $-2,-1,0,1,2$ | 10 | $21,5,-517,-72,4024,-1272,-3280,704,768,-128$ | 12 |

Any two different offsets give a forest. Degrees are at most two and a cycle would alternate the two offsets, changing the row index by the same nonzero amount every two steps. For $D=\{0,1\}$ the answer is $(k+1)^{2n-1}$ for $n\ge1$. For the two diagonals strictly above the main diagonal, $D=\{1,2\}$, it is $(k+1)^{2n-3}$ for $n\ge2$ and $1$ for $n=1$.

## Ladder

The three central diagonals give the $2\times n$ ladder. Substituting $a_1=2$ and $a_2=15$ in the solution of its binary recurrence fixes the exponent in the diary's closed form. [November 13](../../research/diary-index.md#day-13)

$$
a_n=\left(1+\frac{7\sqrt3}{12}\right)(4+2\sqrt3)^{n-1}
+\left(1-\frac{7\sqrt3}{12}\right)(4-2\sqrt3)^{n-1},\qquad n\ge1.
$$

Let $t_m$ count spanning trees of the $2\times m$ ladder. Then $t_1=1$, $t_2=4$ and $t_m=4t_{m-1}-t_{m-2}$ for $m\ge3$. Track trees and two-component spanning forests in which each component meets the last column. Adding a column sends the two counts $(t,d)$ to $(3t+d,2t+d)$. The transfer matrix has trace 4 and determinant 1. Consequently $2^{n-2}t_{n+1}$ and $a_n$ have the same recurrence and first two values. The identity also holds for $n=1$, where $t_2=4$. [OEIS A022026](https://oeis.org/A022026) · [OEIS A001353](https://oeis.org/A001353)

In the shifted band $D=\{0,1,2\}$, $r_n,c_1$ are leaves with distinct edges when $n\ge2$. Delete them and renumber $c_j$ as $c_{j-1}$ to obtain the central band of size $n-1$. Thus $b_n=(k+1)^2a_{n-1}$. In the binary case the counts start $2,8,60,448,3344,24960,\ldots$, matching A099156 from $n=2$. Its recurrence begins at $n=4$. At $n=1$ the two leaves share a single edge. [November 15](../../research/diary-index.md#day-15) · [OEIS A099156](https://oeis.org/A099156)

## Four and five diagonals

The initial values for four and five diagonals, respectively, begin at $n=0$.

```text
1, 2, 15, 194, 2478, 31570, 402014

1, 2, 15, 328, 6688, 134092, 2680600, 53541544, 1069267516,
21353247196, 426420561424, 8515526204048
```

For four diagonals take the frontier order $(r_{t-1},r_t,c_t)$ and number blocks by first appearance. In lexicographic order the partitions are 000, 001, 010, 011, 012. After the second layer the initial row and the binary transition matrix are

```text
u = [5, 1, 3, 3, 3]
T = [[5, 1, 2, 1, 1],
     [4, 0, 4, 2, 2],
     [4, 0, 3, 4, 3],
     [6, 2, 2, 2, 2],
     [4, 0, 4, 4, 4]]
```

The characteristic polynomial is $P_4(x)=x^5-14x^4+17x^3-16x^2+64x-16$. For five diagonals use all 15 partitions of $(r_{t-1},c_{t-1},r_t,c_t)$. Add the five edges $r_{t-1}c_{t+1}, r_tc_{t+1},r_{t+1}c_{t-1},r_{t+1}c_t,r_{t+1}c_{t+1}$. The characteristic polynomial factors as $(x-1)(x^4-x^3+14x^2-4x+8)P_5(x)$, where

$$
P_5(x)=x^{10}-21x^9-5x^8+517x^7+72x^6-4024x^5+1272x^4+3280x^3-704x^2-768x+128.
$$

Horner evaluation gives $P_5(T)\mathbf1=0$. To verify minimality for orders $d=5,10$, compute the determinants of $(a_{2+i+j})_{0\le i,j<d}$ modulo 101. They are 11 and 5, respectively. Their rows are independent. Since the constant terms of $P_4,P_5$ are nonzero, a lower-order recurrence valid eventually could be propagated backwards to every $n\ge2$, contradicting independence.

The dominant roots are $12.7331992378719\ldots$ and $19.9697726999538\ldots$. From any state, skipping two layers reaches the discrete partition. From the discrete partition one can reproduce the starting states on two fresh layers without edges to the old ones. The discrete state has a self-loop. Perron–Frobenius thus gives $a_n\sim C\lambda^n$ with $C>0$. For seven central diagonals the same computation yields 203 states and a minimal order of 76.

For the binary five-diagonal family the multiplicative constant can also be recovered. Write $H(z)=\sum_{m\ge0}a_{m+2}z^m$ and $Q(z)=z^{10}P_5(1/z)$. Multiplying $H$ by $Q$, using the ten initial counts beginning at $a_2$, gives

$$
N(z)=15+13z-275z^2-241z^3+1884z^4-564z^5-1600z^6+368z^7+384z^8-64z^9.
$$

The recurrence makes all later coefficients vanish, so $H=N/Q$. At its unique dominant pole $\rho=1/\lambda$, the leading coefficient of $\rho^{-m}$ in $a_{m+2}$ is $-N(\rho)/(\rho Q'(\rho))$. Adjusting the index gives

$$
a_n\sim C\lambda^n,\qquad C=-\rho N(\rho)/Q'(\rho)\approx0.04227729769145616,\qquad \lambda\approx19.969772699953787.
$$

## Grids

Build an $h\times n$ grid column by column, adding vertical edges within the new column and horizontal edges to the old one. The frontier has $h$ vertices, giving a stationary finite matrix at fixed height. This specializes the transfer method of Calkin, Merino, Noble and Noy for the full Tutte polynomial. At $h=3$ the counts from $n=0$ are $1,4,112,3102,85818,2373870,\ldots$ and the recurrence has coefficients $(33,-154,176,-32)$ from $n=5$. At $h=4$ they begin $1,8,836,85818,8790016,900013270,\ldots$. [November 20](../../research/diary-index.md#day-20) · [Calkin et al.](https://www.math.clemson.edu/~calkin/Papers/calkin_merino_noble_noy.pdf) · [A158450](https://oeis.org/A158450) · [A360195](https://oeis.org/A360195) · [A360194](https://oeis.org/A360194) · [A080691](https://oeis.org/A080691)

To exhibit a margin problem with this count, checkerboard-colour the grid and number each colour column by column, top to bottom. Make black vertices the rows and white vertices the columns. Allow a binary entry for each neighbouring pair. For $h=2s$, horizontal edges give offsets $\pm s$ and vertical edges give $0,\pm1$. For $h=2s+1$ with a black top left vertex, horizontal edges give $s,-(s+1)$ and vertical edges give $0,-1$. At height coordinate $i$ starting at zero the within-colour rank in a column is $\lfloor i/2\rfloor$. Successive columns alternate between $s$ and $s+1$ vertices of each colour. Some entries on these diagonals are periodically absent. Two odd side lengths give a rectangular biadjacency matrix with side lengths differing by one.

The central tridiagonal band is outerplanar. Four offsets $-1,0,1,2$ already contain $K_{2,3}$ at $n=3$. The five central diagonals contain $K_{3,3}$. All have bounded pathwidth since a bag needs only the frontier and new vertices. This explains the efficient fixed-width algorithm. The recurrence also uses repetition of the transitions. [Noble, 1998](https://doi.org/10.1017/S0963548398003551)

Growing width changes the count substantially. An $n\times n$ grid has a spanning tree with $n^2-1$ edges, hence at least $2^{n^2-1}$ forests. The upper triangular support contains a complete bipartite subgraph with both parts of size of order $n/2$. Choosing one neighbour for every vertex in one part already gives superexponentially many forests. Both lower bounds exclude a constant-coefficient linear recurrence since such sequences are at most exponential. [Ferrers supports](../ferrers/README.md)

## Reproduction and Lean

Lean checks all 225 entries of the five-diagonal transfer matrix from the five-edge merge rule and the initial row from two layers. It proves $P_5(T)\mathbf1=0$, the recurrence at every tail index and ten initial values $a_2,\ldots,a_{11}$. A general lemma propagates vector identities through all shifts and linear observations. The ladder module checks the normalization of the two recurrences at all indices. The interpretation of the transitions as forests and margins, and the proof of minimality, appear above. [Bands.lean](../../CoffeeAudit/Bands.lean) · [Ladder.lean](../../CoffeeAudit/Ladder.lean)

Run the following from the repository root. The standard-library program constructs the exact transfer matrix, finds a candidate by Berlekamp–Massey over the rationals, and checks its recurrence residual on a window as long as the matrix dimension. Cayley–Hamilton propagates that zero window throughout the tail. Direct enumeration independently checked 1,536 combinations of $m,n\in\{0,1,2,3\}$, $D\subseteq\{-2,-1,0,1,2\}$ and $k\in\{0,1,2\}$. [Python source](../../scripts/band_forests.py)

```sh
python3 scripts/band_forests.py band 6 6 -1 0 1 2 --prefixes
python3 scripts/band_forests.py band 12 12 -2 -1 0 1 2 --recurrence
python3 scripts/band_forests.py band 3 4 -1 0 2 --colors 2 --brute-check
python3 scripts/band_forests.py grid 4 5 --prefixes
```
