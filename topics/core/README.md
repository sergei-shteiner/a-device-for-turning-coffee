# Degree vectors, forests and the three original conjectures

Write $F(G)$ for the number of acyclic edge sets of $G$, including the empty set, and $D(G)$ for the number of distinct degree vectors of subgraphs on its fixed vertex set. Parallel edges are distinguishable, and a loop contributes two to the degree. The **gap** is $\Delta(G)=D(G)-F(G)$.

## What was known when the diary closed

The diary records two proofs by 1 December 2025. Steven Noble suggested reducing the bipartite case to indegree vectors of orientations. Sergei made the coordinatewise bijection explicit and observed that parallel edges settle the coloured conjecture. The diary credits AI with finding references, exploring ideas and writing code. In 2026 Benjamin Liber gave a proof for non-bipartite graphs. He credits the Bolzano system with finding the key argument and Václav Rozhoň with communicating it. [The letter on 3 November](https://sergei-shteiner.github.io/a-device-for-turning-coffee/edition/diary.html#en/day-03) · [The final entry](https://sergei-shteiner.github.io/a-device-for-turning-coffee/edition/diary.html#en/day-31) · [Liber, v2, introduction and acknowledgements](https://arxiv.org/html/2603.02151v2)

### Conjecture 2

Let $G$ be bipartite with parts $L,R$. Orient the edges of a chosen subgraph $H$ from $L$ to $R$ and all remaining edges in the opposite direction. At each vertex in $R$ the indegree is $d_H$, while at each vertex in $L$ it is $d_G-d_H$. Every orientation arises from exactly one choice of $H$. The coordinate transformation is invertible, so $D(G)$ equals the number of distinct indegree vectors of orientations. By the theorem of Kleitman and Winston this number is $F(G)=T_G(2,1)$. Their 1981 paper uses outdegrees. Reversing all edges translates its statement into the indegree convention used here. [Kleitman and Winston, 1981](https://link.springer.com/article/10.1007/BF02579176)

Stanley stated the bipartite equality itself in Corollary 5.4 in 1991. Grinberg and Liber gave a detailed Tutte-polynomial proof in the version dated 2 March 2026. The June version, authored by Liber, covers both graph conjectures. [Stanley, 1991](https://math.mit.edu/~rstan/pubs/pubfiles/83.pdf) · [Grinberg and Liber, v1](https://arxiv.org/abs/2603.02151v1) · [Liber, v2](https://arxiv.org/abs/2603.02151v2)

**Lean.** The formalization checks the indegree formulas and the involution $x\mapsto d_G-x$ on admissible coordinates. The equality between the number of orientation vectors and the number of forests is invoked from the literature. [Margins.lean](../../CoffeeAudit/Margins.lean)

### Conjecture 1

The bipartite support graph of a tridiagonal matrix is the $2\times n$ ladder. Replace each edge by $k$ parallel copies. A matrix entry $m\in\{0,\dots,k\}$ records that $m$ copies were chosen. Row and column sums give the degree vector. Two parallel edges form a cycle of length two, so each included edge in a forest carries one of $k$ colours. Conjecture 2 for multigraphs now gives the coloured equality. For an alphabet $q,\dots,q+k$, subtracting $q$ at every allowed position translates every margin vector by the same vector, determined by the support and $q$. This works even for real $q$. [Original preprint, §§ 4–5](https://arxiv.org/html/2510.26936v1)

The same argument covers **every bipartite support** and individual nonnegative integral capacities $k_e$. The number of distinct pairs of row and column sums for integer entries $0\le x_e\le k_e$ is

$$
\sum_{A\text{ acyclic}} \prod_{e\in A} k_e.
$$

Fixed lower bounds at individual positions only translate the sums. In particular, varying the uniform capacity $k$ recovers the entire forest polynomial graded by number of edges.

**Lean.** The formalization checks that every $m\in\{0,\ldots,k\}$ can be realised with $k$ copies and verifies the sum formula under an integral translation. The real translation in the text uses the same additivity. [Margins.lean](../../CoffeeAudit/Margins.lean)

### Conjecture 3

Put $b_{uv}=e_u+e_v$ and $b_{vv}=2e_v$. The set of degree vectors consists of the distinct subset sums $\Sigma(b)$ of this list of columns. Liber’s Lemma 3.1 states that $|\Sigma(b)|$ is at least the number of linearly independent sublists. Forests are independent by successive leaf removal. In a linear dependence on an odd cycle, the edge coefficients would alternate in sign and return to the first coefficient with its sign reversed. Thus all coefficients vanish. The cycle supplies an additional independent sublist. More precisely, independent column sets correspond to **odd pseudoforests**, in which every component is either a tree or has exactly one cycle, of odd length. [Liber, §§ 3–4](https://arxiv.org/html/2603.02151v2#S3)

**Lean.** The formal results include the lower bound on growth in the number of sums, the projection invariant in integer coordinates, and the vanishing of integral coefficients satisfying the odd-cycle equations. Finite checks give $F=7,D=8$ on the triangle and $F=13,D=16$ on a triangle with one edge tripled. The full graph-theoretic characterization of linear independence is given in the mathematical proof. [Counting.lean](../../CoffeeAudit/Counting.lean) · [Margins.lean](../../CoffeeAudit/Margins.lean) · [Examples.lean](../../CoffeeAudit/Examples.lean)

## The matrix approach and the failed splitting argument

The entry for 13 November proposes an incorrect claim about splitting a single fibre. On a domain of three points, take $f=(0,0,1)$ and $g=(0,1,0)$. The first fibre of $f$ splits, yet both images have size two. A sufficient condition would be that the partition induced by $g$ refines the entire partition induced by $f$, so $g(x)=g(y)\Rightarrow f(x)=f(y)$, with at least one fibre splitting strictly. The two degree statistics need not satisfy this refinement. On a triangle, distinct orientations can give equal indegrees and different degrees of the selected edges. On a square with the edges initially directed around the cycle, the two perfect matchings have identical degree vectors. Reversing the edges outside each matching gives the two different indegree vectors $(0,2,0,2)$ and $(2,0,2,0)$.

The entry for 14 November asks about $\{Ax:x\in\{0,1\}^m\}$. Rank gives the universal lower bound $2^{\mathrm{rank}(A)}$, since all subsets of a column basis have different sums. Even in dimension one, $A=(1,1,\dots,1)$ has $m+1$ sums and $B=(1,2,\dots,2^{m-1})$ has $2^m$, at the same rank. Projecting along the new column gives a stronger bound. It proves monotonicity of $\Delta$ and produces an injection that assigns each forest the degrees of a subgraph containing that forest. [Proof of monotonicity and the injection](../graph-gap/README.md#monotonicity-of-the-gap)

**Lean.** `split_without_cardinality_growth` checks the counterexample. `length_add_fibers_le_after_shift` chooses a point of greatest height in each nonempty fibre and proves the growth bound. [Examples.lean](../../CoffeeAudit/Examples.lean) · [Counting.lean](../../CoffeeAudit/Counting.lean)

## Edge counts and the structure of the bijection

Write $D_h$ for the number of distinct degree vectors realised by subgraphs with exactly $h$ edges. The vector determines this level via $h=\tfrac12\sum_v d(v)$. Taking complements gives $D_h=D_{m-h}$, where $m=|E(G)|$. For forests, $F_h=0$ above the graphic rank. A bijection preserving $h$ is therefore impossible in general. On the square the two profiles are $(1,4,5,4,1)$ and $(1,4,6,4,0)$ respectively, and both totals equal 15.

It is nevertheless possible to assign each forest a distinct degree vector **of a subgraph containing it**. This follows from the construction for independent sublists. For every $h$, the number of forests with at least $h$ edges is therefore bounded above by the number of degree vectors in those same upper levels. In the bipartite case the injection is a bijection. The projections and the representatives of fibres admit choices. It remains to identify the statistic on degree vectors that corresponds to edge count for a specified traversal order in the Kleitman–Winston bijection. [Construction of the injection](../graph-gap/README.md#an-explicit-injection-into-degree-vectors-of-supergraphs)

For a simple bipartite graph of girth $2g$ there is an exact first correction. For $0\le h<g$ we have $D_h=\binom mh$. At $h=g$ we have

$$
D_g=\binom mg-\#\{\text{cycles of length }2g\}.
$$

The symmetric difference of two realisations of the same degree vector decomposes into alternating cycles. Orient the edges unique to the first realisation from $L$ to $R$ and those unique to the second in the other direction. The resulting balanced digraph decomposes into directed cycles. No collision is possible before $g$ edges. At $h=g$, the realisations are disjoint and their entire symmetric difference is a single shortest cycle. They are its two perfect matchings. A third realisation would require a chord, creating a shorter cycle. Hence each shortest cycle contributes exactly one double collision. For a forest the formula $\binom mh$ holds at every level. Stones gives an algorithm for counting $F_h$ in complete bipartite graphs. [Stones, 2014](https://dmtcs.episciences.org/articles/1248/download)

**Lean.** `square_edge_grading` checks both profiles in full. The general girth formula is proved above. [Examples.lean](../../CoffeeAudit/Examples.lean)

### An explicit edge statistic for bipartite cacti

For a simple bipartite cactus, choose one of the two alternating perfect matchings of each cycle and mark it. Here a cactus is a graph in which an edge belongs to at most one simple cycle. Cycles may share a vertex, and the graph can be disconnected. Given a forest $F$, examine its edges on each cycle $C$. If they are exactly the marked matching, fill in the remaining edges of $C$. Leave every other edge selection as it was. Call the resulting subgraph $H(F)$. Sending $F$ to its degree vector $d_{H(F)}$ gives a bijection. Its original edges stay present, and its number of extra edges is determined directly by the source forest.

To see why the rule works even at a shared vertex, compare two subgraphs of equal degrees. Orient the edges belonging only to the first from left to right and the edges belonging only to the second from right to left. At each vertex the two counts balance. The difference therefore decomposes into edge-disjoint directed simple cycles. On a cactus each such cycle is an entire cycle block, and on it the two subgraphs select opposite alternating matchings. Conversely, exchanging these matchings keeps the degree of every vertex fixed, including articulation vertices. Thus each degree vector has exactly one representative that avoids the marked matching as its exact choice on every cycle. On each block, forests allow every proper subset and canonical representatives allow every subset except the marked matching. The single replacement in the construction is a bijection between these two lists. To invert it, replace every full cycle of the canonical representative by its marked matching.

Let $b$ count bridges, $2g_C$ be the length of cycle $C$, and let $x$ mark the size of the **source** forest and $y$ the number of **added** edges. The joint distribution factors over the blocks:

$$
\sum_{F\text{ forest}} x^{|F|}y^{|H(F)|-|F|}
=(1+x)^b\prod_C\bigl((1+x)^{2g_C}-x^{2g_C}-x^{g_C}+x^{g_C}y^{g_C}\bigr).
$$

The first subtraction excludes the full cycle from the source. The marked matching contributes $x^{g_C}y^{g_C}$ instead of $x^{g_C}$. For a square the factor is $1+4x+5x^2+4x^3+x^2y^2$. Two squares sharing a vertex give its square. Among the 225 source forests, 196 gain no edges, 28 gain two and one gains four. Under a uniform choice of forest the expected number of added edges is $\sum_C g_C/(2^{2g_C}-1)$. Each marked matching occurs once among the $2^{2g_C}-1$ allowable local choices. This answers the diary’s question about clusters for this specific map. The statistic for the originally coded traversal remains a separate question.

**Lean.** The finite certificate checks that the 225 images for the two-square cactus are distinct, exhaust all subgraph degree vectors and have realizations containing each source. It also checks every coefficient of the displayed product for that graph. The block argument above establishes the general result. [Two-square certificate](../../CoffeeAudit/Cactus.lean)

## The double cover and a maximum bipartite subgraph

The bipartite double cover $\widetilde G$ has vertices $v_L,v_R$ for every $v$. Each edge $uv$ lifts to $u_Lv_R$ and $v_Lu_R$. A subgraph $H$ lifts to one with degrees $(d_H,d_H)$. Thus $D(G)\le D(\widetilde G)=F(\widetilde G)$. For a symmetric vector to descend, one needs an edge choice invariant under exchanging the sheets. Equal degree vectors on the two sheets alone do not ensure this. The triangle cover has a subgraph of degrees $(1,1,1;1,1,1)$, obtained from the three edges of a cyclic orientation. The vector $(1,1,1)$ cannot occur in the triangle because its degree sum is odd.

For a loopless graph and integral $d$, a symmetric vector $(d,d)$ occurs in the cover exactly when the original degree equations admit a half-integral solution $x_e\in\{0,\tfrac12,1\}$. In one direction average the indicators of the two lifted edges. Conversely, take the subgraph of edges of weight $1/2$. Its degrees are even because the other contributions are integral. Give it an Eulerian orientation, choose one lifted copy in the indicated direction for each of its edges, and choose both copies of every edge of weight 1. This characterizes what the cover solves. Integral edge choice in a general graph is an $f$-factor problem. [Tutte’s factor theorem](https://web.eecs.umich.edu/~pettie/matching/Tutte-short-proof-of-factor-theorem.pdf)

A maximum bipartite subgraph gives a starting point with $\Delta=0$. Monotonicity applies as the deleted edges are restored. If the original graph is non-bipartite, the first edge that creates an odd cycle increases the gap by at least one. Any bipartite starting subgraph suffices for this argument.

**Lean.** `triangle_cover_counts` and `triangle_cover_symmetric_vector` check the triangle example, including the cover’s count of 63 and the impossibility of the required degree vector downstairs. [Examples.lean](../../CoffeeAudit/Examples.lean)

## Dilating the alphabet

Let $D_G(k)$ count the distinct degrees when each original edge has $k$ copies. Put $S=\Sigma(b)$, $Z=\sum_e[0,b_e]$ and $L=\sum_e\mathbb Zb_e$. Then $D_G(k)=|kS|$, where $kS$ is the Minkowski sum of $k$ copies of $S$. For each edge independently, an integral coefficient $m_e\in[0,k]$ can be distributed across $k$ binary layers.

The algebra with monomial generators $t z^s$, $s\in S$, is standard graded and has Hilbert function $D_G(k)$. Its exponent group has rank $1+\mathrm{rank}(L)$ because $0,b_e\in S$. Thus $D_G(k)$ eventually agrees with a polynomial of degree $\dim Z$ and leading coefficient $\mathrm{vol}_L(Z)$, measured with a fundamental cell of $L$ in its real span having volume one. This follows from the degree formula for a projective toric variety after dividing the degree by $(\dim Z)!$. In the bipartite case the coloured formula already gives an exact polynomial for every $k\ge0$. The degree of the eventual polynomial for $D_G(k)$ exceeds that of the forest polynomial by the number of non-bipartite connected components. Signed incidence columns lose one rank per component. For unsigned columns, the equations $x_u+x_v=0$ leave one free coordinate only on a bipartite component. [Sturmfels, Corollary 4.15](https://math.berkeley.edu/~bernd/GBCP.pdf#page=24)

When the integer kernel has rank one there is an exact formula at all $k$. Let $c\in\mathbb Z^m$ be its primitive generator. Each nonempty fibre in $\{0,\dots,k\}^m$ is a chain with step $c$. The integer points on a line are ordered and its intersection with the cube is an interval. A chain has one more vertex than adjacent pairs. Counting the points for which both $x$ and $x+c$ remain in the cube gives

$$
D_G(k)=(k+1)^m-\prod_{i=1}^{m}\max\{0,k+1-|c_i|\}.
$$

For two triangles joined by a bridge, the absolute coefficients of the unique relation are 1 on the six cycle edges and 2 on the bridge. Hence $D_G(k)=(k+1)^7-k^6(k-1)$ for $k\ge1$. With $k$ copies of each edge the number of odd pseudoforests is $(k+1)^7-k^7$. The difference between the degree-vector and odd-pseudoforest counts is $k^6$.

### When the zonotope contains no missing lattice points

The Fulkerson–Hoffman–McAndrew criterion requires that, within each connected component, every pair of vertex-disjoint odd cycles be joined by an edge. Then every point of $kZ\cap L$ is realisable for every integer $k\ge1$. If the condition fails, there are missing points at every $k\ge1$. The criterion applies componentwise, since $Z$ and $L$ split as products. [Fulkerson, Hoffman and McAndrew, Theorem 2.1](https://doi.org/10.4153/CJM-1965-016-2) · [Stanley, Theorem 5.3](https://math.mit.edu/~rstan/pubs/pubfiles/83.pdf)

Here is a proof using odd pseudoforests. For $d\in kZ\cap L$, take a vertex of the polytope $\{x\in[0,k]^E:Bx=d\}$. The columns corresponding to fractional coordinates are independent, since a dependence would permit a perturbation in both directions. Ignoring isolated vertices, the subgraph of fractional edges has no leaf, since a sole fractional contribution at a vertex cannot give an integral degree. Its components are therefore odd cycles. The degree equations force every fractional part on these cycles to equal $1/2$. The fractional parts from one cycle add its odd length to the total degree sum. As $d\in L$, each connected component contains an even number of such cycles. Pair them and use a joining edge for each pair. The coefficient on that edge is integral. Increase it by one if it is below $k$ and decrease it by one otherwise. Alternating corrections of $\pm1/2$ around both cycles compensate for the changes at its endpoints, preserve the other degrees and round all coefficients within the allowed bounds.

For necessity take $d_v=1$ on the vertices of two disjoint odd cycles with no joining edge in the same component, and $d_v=0$ elsewhere. Half weights on the cycles give $d\in kZ$. In a connected non-bipartite component, $L$ consists of all integral vectors of even coordinate sum. Indeed, removing leaves shows that the edges of a spanning tree generate the kernel of the integral signed-sum functional on its two parts. An edge within one part gives signed sum $2$ or $-2$. It follows that $d\in L$. An integral realisation of $d$ would require a perfect matching within each of two odd vertex sets, which is impossible.

The number of holes can be calculated explicitly for two triangles joined by a path of $\ell\ge1$ edges, with no other edges. The primitive relation has absolute coefficients 1 on the cycles and 2 along the path. Write $m=6+\ell$. For $k\ge1$,

$$
D_G(k)=(k+1)^m-k^6(k-1)^\ell,\qquad
P_G(k)=(k+1)^m-k^m.
$$

In the Ehrhart formula for a zonotope, each independent set contributes $k^{|A|}$ multiplied by the index of its lattice in its saturation. Here the index is 2 precisely for sets containing both entire triangles and a proper subset of the connecting path. In the real span of such a set, the two cyclic components impose independent parity conditions, while $L$ imposes only the combined parity condition. Every other independent set has at most one odd cycle and index 1. It follows that the number of unrealised points in $kZ\cap L$ is

$$
k^6\bigl((k+1)^\ell+(k-1)^\ell-2k^\ell\bigr).
$$

For $\ell=1$ it vanishes. For $\ell=2$ it equals $2k^6$. For larger fixed $\ell$, its leading term is $\ell(\ell-1)k^{m-2}$. For general graphs the degree of the deficit and its dependence on the arrangement of unjoined odd cycles remain questions. [Stanley’s zonotope formula](https://math.mit.edu/~rstan/pubs/pubfiles/83.pdf)

**Lean.** Finite counts with edge multiplicities and a missing-point witness for $\ell=2$ are formalized. The general formulas and the Hilbert-function statement are proved in the text. [Examples.lean](../../CoffeeAudit/Examples.lean) · [GraphGap.lean](../../CoffeeAudit/GraphGap.lean)
