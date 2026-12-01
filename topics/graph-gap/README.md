# The gap between degree vectors and forests

The entries for 13, 15 and 17 November 2025 ask whether the gap is monotone under taking subgraphs and whether it can equal 3. **Deleting edges cannot increase the gap. Among simple graphs the only gaps from 0 to 7 are 0, 1, 2, 4 and 6.** A triangle with one edge tripled gives a multigraph with gap 3.

## Notation and earlier results

Edges of a finite graph are distinguishable, even when they have the same endpoints. A loop contributes 2 to the degree and forms a cycle of length 1. Two parallel edges form a cycle of length 2. A forest is an acyclic spanning subgraph. An **odd pseudoforest** is a spanning subgraph in which each component is a tree or has exactly one cycle, of odd length. Isolated vertices do not affect the counts.

Let $D(G)$ be the number of distinct degree vectors of spanning subgraphs, $F(G)$ the number of forests, $P(G)$ the number of odd pseudoforests, and $\Delta(G)=D(G)-F(G)$ the gap. Each coordinate belongs to a fixed vertex. For $e=uv$, the column of the unsigned incidence matrix is $b_e=\mathbf e_u+\mathbf e_v$, and the degree vector of an edge set $A$ is $\sum_{e\in A} b_e$.

Lemma 3.1 of Benjamin Liber’s June preprint states that for any finite list of real vectors, the number of distinct subset sums is at least the number of linearly independent sublists. Theorem 4.7 identifies the independent sets of columns $b_e$ with odd pseudoforests. Theorem 1.2 gives $D(G)=F(G)$ for bipartite graphs and strict inequality for non-bipartite graphs, allowing both loops and parallel edges. [Liber, *Degree Sequences vs. Forests in Finite Graphs*, §§ 1, 3–4](https://arxiv.org/html/2603.02151v2)

For a triangle with one edge doubled, the diary correctly records $F=10$ and $D=12$. The three distinct edge types give independent columns, and the numbers of chosen copies have 3, 2 and 2 possible values respectively. A forest takes at most one copy of each type. Of the $3\cdot2\cdot2$ choices that meet this restriction, precisely two realise the full triangle, giving $F=3\cdot2\cdot2-2=10$. The paper cited in the diary as *Forests and Score Vectors* appeared in **1981**. Its authors are Daniel Kleitman and Kenneth Winston. [Original preprint, § 5](https://arxiv.org/html/2510.26936v1#S5) · [Kleitman and Winston, *Combinatorica*](https://link.springer.com/article/10.1007/BF02579176)

## Monotonicity of the gap

Let $H=G-e$, retaining the vertex set of $G$. Write $b=b_e$, let $S$ be the set of degree vectors of $H$, and let $\pi$ be the quotient map modulo the line $\mathbb R b$. Then

$$
D(G)-D(H)=|(S+b)\setminus S|\ \ge\ |\pi(S)|.
$$

In every nonempty fibre, $S$ has a last point $s$ in the $+b$ direction. The point $s+b$ lies in the same fibre and outside $S$. Distinct fibres therefore supply distinct new points.

The points of $\pi(S)$ are the subset sums of the vectors $\pi(b_f)$ for $f\in E(H)$. A sublist is independent in the quotient precisely when its original columns together with $b_e$ are independent. Liber’s lemma gives

$$
|\pi(S)|\ge P(G)-P(H)\ge F(G)-F(H).
$$

The second inequality holds because every forest containing $e$ is an odd pseudoforest containing $e$. Thus deleting edges separately makes $D-P$ and $P-F$ nonincreasing, and the same holds for their sum $\Delta$. To delete a vertex, first delete its incident edges and then its zero coordinate. This monotonicity follows from the deletion and projection argument in Liber’s proof, although subgraph monotonicity of the gap is not stated there as a separate result. [Liber, Lemma 3.1 and Theorem 4.7](https://arxiv.org/html/2603.02151v2)

Suppose $H$ already contains an odd cycle $C$. Adding any new edge $e$ creates a cyclic odd pseudoforest that contains $e$. If at least one endpoint of $e$ lies outside $C$, take $C+e$. This also works for a loop outside $C$, which forms a separate component. If $e$ has distinct endpoints on $C$, take $e$ and the even one of the two arcs of $C$ between its ends. For a loop on $C$, take the loop alone. Thus $P-F$ and consequently $\Delta$ increase by at least 1. Applying the construction to every $e\notin C$ gives

$$
\Delta(G)\ \ge\ P(G)-F(G)\ \ge\ 1+|E(G)\setminus E(C)|.
$$

The set assigned to $e$ contains precisely that one edge outside $C$. The cycle $C$ itself supplies one further set. In particular, we may take a shortest odd cycle. Starting from $\Delta(C)=1$ also gives strict inequality for every graph containing an odd cycle.

## An explicit injection into degree vectors of supergraphs

For any finite list of real vectors, each independent index set $I$ can be assigned a distinct sum $\sum_{i\in A}b_i$ with $A\supseteq I$. In particular, each odd pseudoforest of $G$ can be assigned a distinct degree vector of a spanning subgraph of $G$ that contains it. This establishes Hall’s condition for the relation between pseudoforests and these degree vectors.

Proceed by induction. On adding a nonzero vector $b$, start with the existing assignments for old independent sets. For each new independent set containing the index of $b$, apply induction in the quotient by $\mathbb R b$ to get a distinct quotient sum. Lift that sum to a point $s$ using the same chosen superset of old indices, then assign $s+b$ to the new set. If an old assignment occupies this point, move it forward by $b$ by adding the new index to its own representing superset. If the next point is occupied, move that old assignment forward in the same way. Stop at the first vacant point. The set of old assignments is finite, so this process terminates, and each displaced superset gains $b$ exactly once. The chains for different new sets lie in different quotient fibres. A zero vector can be skipped because it belongs to no independent set.

Let $D_{\ge k}$ count vectors with coordinate sum at least $2k$, and let $P_{\ge k}$ and $F_{\ge k}$ count subgraphs with at least $k$ edges. Then $D_{\ge k}\ge P_{\ge k}\ge F_{\ge k}$. The comparison can fail at a single level. In $C_4$ there are six two-edge forests and only five of their degree vectors, since the two perfect matchings have the same degrees.

## Small gaps for multigraphs

| Gap $\Delta$ | All cases up to isolated vertices |
|---|---|
| 0 | A bipartite multigraph |
| 1 | One odd cycle $C$, possibly a loop |
| 2 | One odd cycle with an edge doubled, or one odd cycle together with one nonloop edge sharing at most one vertex with it |
| 3 | One odd cycle with an edge tripled, one odd cycle together with a pair of parallel nonloop edges sharing at most one vertex with it, or two loops on different vertices |

**Proof of completeness.** Fix an odd cycle $C$. If $\Delta\le3$, at most two edges lie outside $C$. Recall that $P-F$ counts odd pseudoforests containing a cycle.

- A chord between nonconsecutive vertices of $C$ gives an odd cycle together with the even arc of $C$. The other arc has odd length $q\ge3$. Adding any proper subset of the other arc to the new cycle produces $2^q-1$ cyclic pseudoforests. Together with $C$ this gives at least 8. An extra edge between consecutive vertices is a parallel copy of a cycle edge.
- A loop at a vertex of a cycle $C$ of length at least 3 can be combined with every proper subset of $E(C)$. Together with $C$ itself this gives at least $2^{|C|}$ cyclic pseudoforests. A loop at the only vertex of a cycle of length 1 is a parallel copy of that cycle. When a loop is added outside $C$, all sums are distinct, and the forests are exactly the proper subsets of $C$. Therefore $\Delta(C\sqcup\text{loop})=2^{|C|}+1$. This gives 3 only for two loops on different vertices, and every further edge strictly increases the gap.
- The remaining possibilities are parallel copies of edges of $C$ and ordinary nonloop edges that each meet $C$ in at most one vertex. Two extra copies of the same edge of $C$ give three realisations of the cycle. Copies of two different cycle edges give four. One copy and one ordinary edge also give four, since the ordinary edge may be added or omitted for each realisation. With two ordinary edges, either may be added to $C$ on its own. If their endpoint pairs differ, either both may be added, or they form a two-edge path between distinct vertices of $C$. In the latter case the path and the odd arc of $C$ give another odd cycle. Both alternatives yield at least four cyclic pseudoforests. The remaining case is a parallel pair of ordinary edges.

For the exact count, collect parallel copies by edge type. Let $m_e$ be the multiplicity of type $e$. If the graph of types has a unique cycle $C$ of odd length, its distinct incidence columns are independent. Thus $D=\prod_e(m_e+1)$. A forest selects at most one copy of each type and must omit at least one type of the cycle. Hence

$$
\Delta=\left(\prod_{e\in C}m_e\right)
\left(\prod_{e\notin C}(m_e+1)\right).
$$

The formula allows a loop as $C$ and tree components elsewhere. For two loops on different vertices $D=4,\ F=1$. Every positive integer $r$ occurs as the gap of a triangle in which one edge is replaced by $r$ copies.

## The low end of the simple-graph spectrum

If $C$ is the only cycle of a simple graph and is odd, $\Delta=2^t$, where $t$ is the number of edges outside $C$. Suppose a second cycle $C'$ shares at most one vertex with $C$. Combining $C$ with every proper subset of $E(C')$ gives $2^{|C'|}-1$ distinct cyclic pseudoforests. If $C'$ is odd, $C'$ itself supplies another. If it is even, it has length at least 4. Either way $\Delta\ge8$.

If a second cycle meets $C$ in two or more vertices, some two consecutive intersections along $C'$ bound a path using no edges of $C$ and having its internal vertices outside $C$. The path and the two arcs of $C$ form a non-bipartite theta graph.

### Exact counts for a theta graph

Take three paths with common endpoints whose interiors are pairwise disjoint. Let two lengths $a,b$ have the same parity and the third length $c$ the opposite parity. Put $m=a+b+c$. Then

$$
F=2^m-2^a-2^b-2^c+2,\qquad
D=2^m-2^c,\qquad \Delta=2^a+2^b-2.
$$

To compute $F$, exclude the sets containing any of the three cycles. Each pairwise intersection of these events consists of the full edge set alone, giving the correction $+2$. For $D$, the unsigned columns have exactly one linear relation up to scale. The graph is connected and non-bipartite. In the left kernel, the edge equations $x_u+x_v=0$ and an odd cycle force $x=0$. There is one more column than vertices. The relation alternates $+1,-1$ around the unique even cycle and vanishes on the third path. Two edge sets with the same degrees therefore differ by exchanging the two alternating halves of that cycle and agree on the third path. This gives $2^c$ double classes.

The count also admits edge multiplicities. Replace each edge $e$ of the three paths by $m_e$ copies and set $A_i=\prod_{e\in P_i}m_e$ and $B_i=\prod_{e\in P_i}(m_e+1)$. Let $P_a,P_b$ form the even cycle. Then

$$
\Delta=A_c(A_a B_b+A_b B_a-2A_aA_b).
$$

For $D$, work in the integer box of multiplicities. Classes along the alternating relation are intervals of integer points. Subtract the number of points with a predecessor in that direction, namely $A_aA_bB_c$. For $F$, use the same inclusion–exclusion over the three cycles, weighting each selected edge by $m_e$.

### Why gaps 5 and 7 cannot occur

In a simple theta graph at most one path can have length 1. The minimum gap of 6 occurs at $a=b=2$, and the next possible gap is at least 8. For odd $a,b$ the minimum is attained at lengths 1 and 3. By monotonicity, gap 5 is impossible, and gap 6 requires a theta graph of lengths $2,2,c$ with $c$ odd. Every additional edge increases the gap.

To exclude 7, add a new edge $f$ to the $2,2,c$ theta graph. For each of its two odd cycles $C_1,C_2$ construct a pseudoforest containing $f$ as in the strict monotonicity proof. If at least one has the form $C_i+f$, then the two results differ. Its cycle omits $f$, and distinct $C_i$ give distinct sets. If both constructions give the same cycle containing $f$, the common arc between the endpoints of $f$ lies entirely on the shared path of length $c$. Add any edge from either length-two path to this new cycle. That edge has an endpoint outside the cycle, producing a second cyclic odd pseudoforest containing $f$. Consequently $P-F$ increases by at least two and $\Delta\ge8$.

Together these arguments show that gap 4 occurs precisely for a graph with a unique cycle, odd, and two edges outside it. Gap 6 occurs precisely for theta graphs with two paths of length 2 and one of odd length, up to isolated vertices. The smallest is $K_4$ with one edge deleted, for which $D=30$ and $F=24$.

## Parity of the gap

The gap is odd exactly when every vertex degree of $G$ is even and at least one connected component has an odd number of edges.

For $D$, complementing edge sets induces the involution $d\mapsto d_G-d$ on degree vectors. Its only possible fixed point is $d_G/2$. This requires all degrees to be even, and the degree-sum formula applied within each component requires that each have an even number of edges. When these conditions hold, choose alternate edges on an Euler tour of each component.

By the Kleitman–Winston formula or Liber’s Theorem 2.10, $F$ equals the number of distinct indegree vectors of orientations. Reversing all edges induces the same complement. When all degrees are even, orienting along Euler tours realises $d_G/2$. Loops may first be removed for this orientation count, since they give a fixed contribution to the indegree and never belong to a forest. Removing them preserves the parity of all vertex degrees. Comparing the fixed points of the two involutions proves the criterion. For example, two disjoint triangles have $D=64,\ F=49,\ \Delta=15$. [Kleitman and Winston](https://link.springer.com/article/10.1007/BF02579176) · [Liber, §§ 2.2–2.3](https://arxiv.org/html/2603.02151v2)

### The first odd gap after 1

In a simple graph **an odd gap is either 1 or at least 15**. Up to isolated vertices, gap 15 occurs for two disjoint triangles, or for an odd cycle and a square sharing at most one vertex.

Indeed, a graph with odd gap has only even degrees. Choose a shortest odd cycle $C$. It has no chord, since a chord and the even arc between its endpoints would give a shorter odd cycle. If edges remain after deleting $E(C)$, all remaining degrees are still even, so the remainder contains a cycle $C'$.

- If $C'$ is even and meets $C$ in at most one vertex, adding each proper subset of its edges to $C$ gives at least $2^{|C'|}-1\ge15$ cyclic odd pseudoforests.
- If $C'$ is odd and meets $C$ in at most one vertex, we may also add each proper subset of $E(C)$ to $C'$. Together the two families give at least $2^{|C'|}+2^{|C|}-2\ge14$. When the cycles are disjoint, the union of both full cycles supplies one more. Odd parity of the gap implies $\Delta\ge15$ in either case.
- If they share at least two vertices, these vertices split $C'$ into internally disjoint paths. Each path has length at least two, since $C$ is chordless and $C'$ uses none of its edges. The first path and $C$ form a non-bipartite theta graph. For each of its two odd cycles one may add any proper subset of the remaining path within the theta graph, giving $P-F=2^a+2^b-2\ge6$. To each of these cyclic pseudoforests we may now add any proper subset of the second path from $C'$. Each of its fragments meets the theta graph in at most one vertex, so we obtain at least $3\cdot6=18$ cyclic pseudoforests.

Equality at 15 in the first case requires $C'$ to have length 4. When a bipartite graph is glued to another graph at one vertex, both $D$ and $F$ multiply. This is immediate for forests. For degree vectors, the bipartite side’s contribution at the shared vertex is determined by the remaining coordinates, since the two partite degree sums agree. Both counts also multiply over disjoint unions. An odd cycle and a square therefore have gap $1\cdot15$, and every additional edge increases it.

For two disjoint odd cycles, the gap $2^{|C'|}+2^{|C|}-1$ equals 15 only for triangles. For odd cycles meeting at one vertex, the gap is $2^{|C'|}+2^{|C|}-2$ by counting odd pseudoforests and using the criterion $D=P$ proved below. Two triangles give 14, and lengthening either cycle gives more than 15. If edges are added to two triangles sharing a vertex while keeping all degrees even, the added edges must contain a cycle. Thus at least three edges are added, and the gap rises to at least 17.

## When the odd-pseudoforest bound is exact

**$D(G)=P(G)$ if and only if no connected component contains two vertex-disjoint odd cycles.** For connected simple graphs, the condition on the right is known as a criterion for unimodularity of the unsigned incidence matrix. The following counting proof allows loops and parallel edges. [Tatakis, *Unimodular toric ideals of graphs*, Theorem 1.1](https://arxiv.org/html/2510.12544)

**Necessity.** Suppose a component contains two disjoint odd cycles. Form $J$ from those cycles and a shortest path joining them. All $2^{|E(J)|}$ subsets give different degrees. Indeed, whether each bridge belongs to a subset is determined by the parity of the degree sum on one side of its cut. Subtract the contributions of the selected bridges. The columns on the two disjoint odd cycles are independent. The only subset of $J$ that fails to be an odd pseudoforest is its full edge set. Thus $D(J)-P(J)=1$, and monotonicity gives $D(G)-P(G)\ge1$. For example, two triangles joined by a bridge have $D=128,\ P=127,\ F=98$.

**Sufficiency.** Work componentwise since $D$ and $P$ multiply. In a connected bipartite graph the column bases are spanning trees. Reversing the row signs in one part gives bases of the oriented incidence matrix, each of which generates its entire integer column lattice. This follows by expanding the determinant of the tree matrix with the root row deleted, successively along leaf rows. For a connected non-bipartite graph the rank equals the number of vertices. By Liber’s Theorem 4.7 a basis is a spanning union of odd unicyclic components, since a tree component would have fewer edges than vertices. Under our assumption there can be only one such component. Removing leaves preserves the absolute determinant, and an odd-cycle matrix, including the case of a loop, has absolute determinant 2. Every basis thus generates the same lattice, the index-two sublattice of $\mathbb Z^V$ of vectors with even coordinate sum. This is the lattice generated by all the columns.

Let $X$ be a vector list such that each column basis generates the same integral lattice $L$. Then the number of distinct subset sums equals the number of independent sublists. For any sublist $Y$, extending a basis of $Y$ to one of $X$ shows that the lattice generated by $Y$ is $L\cap\operatorname{span}_{\mathbb R}Y$. Moreover, every point of $L\cap\{\sum_{y\in Y}t_y y:0\le t_y\le1\}$ is a subset sum from $Y$. Take a vertex of the polytope of feasible coefficients $t_y$ representing the point. The columns with fractional $t_y$ are independent, since otherwise a dependence permits small perturbations in both directions. Subtract the contribution of the coefficients equal to 1 and extend the independent family to a basis of $X$. The remaining point has integral coordinates in that basis. Hence none of those coefficients can be fractional.

Delete a nonzero column $b$, leaving the list $Y$. In each fibre modulo $\mathbb R b$, the subset sums of $Y$ form a consecutive lattice interval with step $b$. Indeed, $b$ is primitive in $L$, and the set of sums with real coefficients in the unit interval is convex. Therefore $|(\Sigma(Y)+b)\setminus\Sigma(Y)|=|\Sigma(\pi(Y))|$. Both $Y$ and $\pi(Y)$ retain the lattice-basis condition. For $Y$, extend a basis. For $\pi(Y)$, lift a basis and adjoin $b$. Induction on the number of columns turns the deletion–projection inequality into equality. This proves $D=P$.

Suppose now that in each component the odd cycles pairwise intersect, and give each edge type $e$ multiplicity $m_e$. The gap is the polynomial

$$
\Delta=\sum_{\substack{A\ \text{an odd pseudoforest}\\A\ \text{contains a cycle}}}\ \prod_{e\in A}m_e,
$$

summed over sets of edge types, including loop types. This also yields the weighted theta-graph formula. In general $P-F$ remains a monotone lower bound. Computing $D-P$ beyond the unimodular case requires accounting for collisions of subset sums.

## Reproducing the checks

The Lean file verifies exact triples $(F,P,D)$ for eight examples, including $(13,16,16)$ for a triangle with an edge tripled and $(98,127,128)$ for two triangles joined by a bridge. [GraphGap.lean](../../CoffeeAudit/GraphGap.lean)

An independent enumeration on six labelled vertices gives 32,768 simple graphs and 245,760 comparisons with a subgraph formed by deleting one edge. No comparison shows a drop in the gap on adding the edge. For gaps $0,1,2,4,6$ the numbers of graphs are $5177,92,600,1140,270$, respectively, accounting for all cases with $\Delta<8$. The classification above holds without a bound on the number of vertices.

~~~python
from collections import Counter
from itertools import combinations

n = 6
edges = list(combinations(range(n), 2))
limit = 1 << len(edges)
degree_code = [0] * limit
is_forest = [True] * limit


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask ^= bit


for mask in range(1, limit):
    first = mask & -mask
    u, v = edges[first.bit_length() - 1]
    degree_code[mask] = degree_code[mask ^ first] + 8**u + 8**v
    labels = list(range(n))
    for bit in bits(mask):
        a, b = edges[bit.bit_length() - 1]
        left, right = labels[a], labels[b]
        if left == right:
            is_forest[mask] = False
            break
        labels = [left if label == right else label for label in labels]

gap = [0] * limit
checks = 0
for mask in range(limit):
    degrees, forests = {0}, 1
    sub = mask
    while sub:
        degrees.add(degree_code[sub])
        forests += is_forest[sub]
        sub = (sub - 1) & mask
    gap[mask] = len(degrees) - forests
    for bit in bits(mask):
        assert gap[mask ^ bit] <= gap[mask]
        checks += 1

print(limit, checks)
print(dict(sorted((d, count) for d, count in Counter(gap).items() if d < 8)))
~~~

## November enumeration and OEIS checks

The 8 November experiment allows loops and parallel edges. On six fixed labelled vertices there are 21 edge types. Choosing a multiset of at most six edges gives $\binom{27}{6}=296{,}010$ graphs. Isolated vertices include the smaller examples. The script extends each multiset one edge at a time and independently tracks its distinct degree vectors, its forests by component partition and all surviving vertex two-colourings. All **38,647** bipartite graphs give equality. Each of the remaining **257,363** graphs has strictly more degree vectors than forests. For exactly six edges the two counts are 25,845 and 204,385. [8 November](../../research/diary-index.md#day-08) · [Enumeration and search code](../../scripts/diary_checks.py)

From the repository root, run either check. For the second, supply the path to a local copy of the official OEIS sequence data.

```sh
python3 scripts/diary_checks.py multigraphs
python3 scripts/diary_checks.py oeis /path/to/stripped.gz
```

The downloaded archive identifies its last modification as **1 December 2026 at 05:58 UTC**. The SHA-256 digest of the compressed file is `d06e21490472e2ab2f65d406b514099b2f1034a9bb594d1b904a604a7735ed86`. Its 402,218 main term lists contained no consecutive exact match for any row below. The search compares whole integers, including signs, anywhere in a list. A longer b-file, a transformed sequence or a different graph convention can give a different result. [OEIS download documentation](https://oeis.org/wiki/Download) · [Official sequence export](https://oeis.org/stripped.gz)

| Calculation | Consecutive terms searched |
|---|---|
| Five central diagonals | 328, 6688, 134092, 2680600, 53541544 |
| Upper triangular | 2, 8, 60, 776, 15944, 484912 |
| Hypercubes | 2, 15, 2656, and the same three followed by 619801985 |
| Original expander as recorded in 2025 | 1, 4, 3417, 761496 |
| Simplified double cover | 2, 2656, and the same two followed by 239108985612 |
| Northern matrices | 2, 4, 16, 60, 432, 2712 |
