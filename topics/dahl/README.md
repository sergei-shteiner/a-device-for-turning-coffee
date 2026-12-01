# Dahl's questions about prescribed matrix margins

Given proposed row sums and column sums, can a band matrix realize them? Which inequalities suffice, and how short can that list be? For a tridiagonal matrix, feasibility and construction take linearly many arithmetic operations. The minimum size of a fixed list can grow quadratically, or exponentially for five diagonals. These answers address different questions in the second half of the diary. [November 18](../../research/diary-index.md#day-18) · [November 21](../../research/diary-index.md#day-21) · [November 28](../../research/diary-index.md#day-28) · [Project](../../README.md)

## Cut criterion

Let the integer entries satisfy $0\le a_{ij}\le c_{ij}$, with zero capacity outside the support. Let $R=(r_i),S=(s_j)$ be proposed nonnegative integer margins of equal total. For $I\subseteq[n]$ put $R(I)=\sum_{i\in I}r_i$, $C_j(I)=\sum_{i\in I}c_{ij}$ and $F_S(I)=\sum_j\min(s_j,C_j(I))$. A matrix exists exactly when every set of rows satisfies

$$
R(I)\le F_S(I).\tag{1}
$$

Put capacities $r_i$ on source-to-row arcs, $c_{ij}$ on row-to-column arcs and $s_j$ on column-to-sink arcs. Fix the source-side row set $I$ in a cut. Column $j$ contributes $s_j$ if it stays on the source side and $C_j(I)$ if it goes to the sink side. Minimizing each independently gives $\sum_{i\notin I}r_i+F_S(I)$. Max-flow/min-cut proves (1), and integral capacities give an integral maximum flow. Real flows describe the corresponding real margin polytope. For the full binary support, the right side depends only on the cardinality of $I$, which gives the usual Gale–Ryser reduction to sorted sums. [Ford and Fulkerson](https://doi.org/10.4153/CJM-1956-045-5) · [Ryser](https://doi.org/10.4153/CJM-1957-044-3)

Adding one at each permitted position converts the signed alphabet $\{-1,0,1\}$ to $\{0,1,2\}$. This adds the number of permitted positions to each corresponding row or column sum. Subtracting individual lower bounds handles arbitrary integer intervals. For an arithmetic-progression alphabet, also check divisibility of the shifted margins by the common step before scaling.

## Holes

Split $I=A\sqcup B$. Column $j$ contributes additively across this split exactly when

$$
s_j=0\quad\text{or}\quad C_j(A)=0\quad\text{or}\quad C_j(B)=0\quad\text{or}\quad C_j(A)+C_j(B)\le s_j.
$$

This is the equality condition in $\min(s,a+b)\le\min(s,a)+\min(s,b)$. If it holds for every column, the inequalities on $A,B$ imply that on $I$. More generally, for each column with $0<s_j<C_j(I)$ connect all its positive-capacity rows in $I$. Then $F_S(I)$ is additive across the components. The same test applies to nonuniform capacities.

In a tridiagonal matrix of uniform capacity $k$, two consecutive missing indices disconnect the rows on their opposite sides. Across a single missing row $h$, only column $h$ can link the two sides. Its selected capacity is $2k$, so a link requires $1\le s_h\le2k-1$. Repeated splitting leaves intervals and sets with isolated holes. A binary hole requires $s_h=1$. For entries in $\{0,1,2\}$, all three values 1, 2 and 3 must be allowed in the reduction. With $S=(0,3,3)$ and $R=(2,0,4)$ the only violation is $6\le5$ on $I=\{1,3\}$.

For half-width $b$ with $|i-j|\le b$, a column can connect rows only up to distance $2b$. It suffices to keep subsets with at most $2b-1$ skipped indices between successive selected rows. For five diagonals the bound of three skipped rows is sharp. With $S=(0,0,1,2,0)$ and $R=(1,0,0,0,2)$ the sole violation is $3\le2$ on $I=\{1,5\}$. Lean verifies both finite examples by `decide`. [November 25](../../research/diary-index.md#day-25) · [November 30](../../research/diary-index.md#day-30) · [Dahl.lean](../../CoffeeAudit/Dahl.lean)

### Counting all binary quasi-intervals

Dahl's candidates are nonempty subsets of $[n]$ whose internal holes are isolated and can occur only where $s_h=1$. Both ends of the span are selected. For $n\ge1$ there are $n(n+1)/2$ ordinary nonempty intervals. Taking all interior column sums to be one maximizes the larger family of quasi-intervals, since this choice permits every isolated hole. It is an admissible column vector. Write $F_1=F_2=1$ for the Fibonacci numbers. The exact maximum number of candidates is

$$
Q_n=\sum_{L=1}^n(n-L+1)F_L=F_{n+4}-n-3.
$$

To see the factor $F_L$, encode the selected rows of a span of length $L$ by a word with selected endpoints and no consecutive holes. Lengths 1 and 2 have one word each. For $L\ge3$, either the final two rows are selected, or the word ends with a hole followed by a selected row. Deleting the last selected row in the first case, or the last two positions in the second, gives a bijection with words of lengths $L-1$ and $L-2$. Each shape has $n-L+1$ possible starts. Extending the ambient row set from $n-1$ to $n$ adds precisely the candidates ending at row $n$. There are $\sum_{L=1}^n F_L=F_{n+2}-1$ of them by induction. Summing these increments from $Q_0=0$ gives the displayed formula. The empty subset, if retained in an implementation, adds one trivial inequality. Lean proves the two summation identities for all $n$ and checks the match with actual cut masks through $n=6$. [November 21](../../research/diary-index.md#day-21) · [November 26](../../research/diary-index.md#day-26) · [Lean certificates](../../CoffeeAudit/Dahl.lean)

### Which column can bridge a five-diagonal gap?

With four rows, $S=(0,0,1,2)$ and $R=(1,0,0,2)$ violate only the cut $I=\{1,4\}$. Its demand is three and its bound two. This explains the failure on November 27 even if *every* column sum is permitted at an isolated hole. At five rows the example above forces three skipped rows. Across such a gap, say between selected rows $i$ and $i+4$, only column $i+2$ reaches both selected endpoints. It contains no other selected row. In a binary band its separate contributions add to $2\min(s_{i+2},1)$ and its joint contribution is $\min(s_{i+2},2)$. They differ exactly when $s_{i+2}=1$. Thus this middle column sum is necessary for the cut to resist splitting across a three-row gap. The column-by-column test above covers shorter gaps with several possible bridges. [November 27](../../research/diary-index.md#day-27) · [November 30](../../research/diary-index.md#day-30) · [Four-row and five-row Lean witnesses](../../CoffeeAudit/Dahl.lean)

## Linear algorithms

**Constructing a tridiagonal matrix.** Let $a_i=A_{i,i+1}$, $b_i=A_{i+1,i}$, $d_i=A_{ii}$ and $\delta_i=\sum_{h\le i}(r_h-s_h)$. Put $a_0=a_n=b_0=b_n=\delta_0=\delta_n=0$. Subtracting the two prefix totals leaves only the boundary terms, so $\delta_i=a_i-b_i$. In terms of the upper, lower and diagonal capacities $c_i^+,c_i^-,c_i^0$, the necessary and sufficient bounds are

$$
\max(0,\delta_i)\le a_i\le\min(c_i^+,c_i^-+\delta_i),\qquad
r_i+\delta_{i-1}-c_i^0\le a_{i-1}+a_i\le r_i+\delta_{i-1}.
$$

Reachable values of $a_i$ form an integer interval. If the preceding interval is $[L,U]$ and the allowed pair sum is $[l,u]$, intersect the individual bounds on $a_i$ with $[l-U,u-L]$. A predecessor for any retained $a_i$ belongs to $[L,U]\cap[l-a_i,u-a_i]$. An empty intersection rejects the margins. Backtrack from $a_n=0$, then recover $b_i=a_i-\delta_i$ and $d_i=r_i+\delta_{i-1}-a_{i-1}-a_i$. Construction takes $O(n)$ arithmetic operations and space. For a feasibility decision, keep just the current bounds and prefix difference. [November 21](../../research/diary-index.md#day-21)

**Finding a violating set at any fixed width.** Maximize $R(I)-F_S(I)$ by processing the row membership bits. When bit $i$ arrives, column $i-b$ is determined. Pad missing bits by zeros at both ends. Retain the last $2b$ bits and the best partial difference for each state. Add $r_i$ for a selected row and subtract the closed column's contribution. For uniform capacities a population count computes that contribution. There are $O(n2^{2b})$ transitions when $b\le n$, with an additional factor $O(b)$ for a direct nonuniform column sum. A positive maximum and its backpointers give a violated inequality. For fixed $b$ the arithmetic-operation count is linear in $n$ and independent of the magnitudes of capacities.

For fixed width and bounded capacities, a different constructive algorithm stores partial column sums still open. Enumerate placements with the current row sum, update active columns and check each closed column against its target. The two fixed bounds limit states and transitions per row independently of $n$. With large capacities at $b>1$, the bit algorithm still decides feasibility and integral flow constructs a matrix.

## Minimum systems

Fix $S$. The background consists of all integer vectors $R$ in the row-capacity box $0\le r_i\le\sum_j c_{ij}$ with the prescribed total. Let $m(S)$ be the minimum number of inequalities (1) cutting out exactly the feasible vectors within this background. Let $M(n)=\max_S m(S)$ over all individually admissible column vectors. Changing which bounds are given for free can change these quantities.

For the binary tridiagonal example $S=(1,2,1,2)$ exactly 13 row vectors are feasible. The unique system of minimum cardinality has four inequalities. Each row vector in the last column violates exactly the indicated inequality among all 16 subsets.

| Row set $I$ | $F_S(I)$ | Witness $R$ |
|---|---:|---|
| $\{1,2,3\}$ | 5 | $(1,2,3,0)$ |
| $\{2,4\}$ | 4 | $(0,3,1,2)$ |
| $\{1,2,4\}$ | 5 | $(2,2,0,2)$ |
| $\{3,4\}$ | 4 | $(0,1,3,2)$ |

Weakening $r_2+r_4\le4$ to $r_2+r_4\le5$ admits $(0,3,1,2)$ even if every other inequality is retained. Exhaustive Lean checking of the background and independent matrix enumeration verify that the four conditions suffice. [November 22](../../research/diary-index.md#day-22) · [November 25](../../research/diary-index.md#day-25)

Inclusion-minimal and minimum-cardinality systems can have different sizes. For $n=4,S=(0,0,0,1)$, either $r_1+r_2\le0$ alone or the pair $r_1\le0,r_2\le0$ suffices. Removing either singleton bound admits a background vector with a one in the corresponding row.

To compute $m(S)$ exactly, list for each infeasible background vector the inequalities it violates. The desired system must hit every such list. Keep the inclusion-minimal lists. Branch on every member of a shortest remaining list, since every solution must pick one. Deduplicate families when counting optimal systems.

| Support and entries | $M(n)$ for $n=1,2,\ldots$ | A maximizing $S$ in the last size |
|---|---|---|
| Three diagonals, $0,1$ | $0,2,3,5,7,12,18,25,33,42$ | $(1,1,2,1,2,1,2,1,2,1)$ |
| Three diagonals, $0,1,2$ | $0,2,5,9,14$ | $(0,3,3,3,0)$ |
| Five diagonals, $0,1$ | $0,2,3,9,19$ | $(1,3,1,3,1)$ |

For binary tridiagonal matrices the largest number of *different* minimum-cardinality systems for one $S$ is 22 at $n=4$ and 976 at $n=5$, confirming the diary. For five diagonals at $n=3$ the stated background gives $M(3)=3$; the diary records 4. All entries are permitted. Each row has common upper bound $3-\#\{j:s_j=0\}$ from singleton cuts and common lower bound $\#\{j:s_j=3\}$ from pairs. Both types can strengthen the box only if $S$ includes 0 and 3. If its third value is 0 or 1, three lower bounds suffice. If it is 2 or 3, three upper bounds suffice. At $S=(0,0,2)$ all three upper bounds are necessary.

### The shortest list can use a disconnected cut

The November 24 entry asks whether one can search only Dahl's quasi-intervals for a minimum-cardinality family. Take binary tridiagonal columns $S=(0,0,1,0,0)$. Every background row vector is a unit vector. The middle column can place its one in rows 2, 3 or 4. The single inequality $r_1+r_5\le0$ therefore cuts out exactly the feasible vectors. To exclude both end unit vectors, any single inequality must have bound zero and include both end rows. The only possible such row set is $\{1,5\}$. It is disconnected and is outside the quasi-interval family. Within that family two inequalities, $r_1\le0$ and $r_5\le0$, suffice. The Lean certificate checks all 32 cut masks against the complete box-and-total background and finds $\{1,5\}$ to be the unique sufficient single cut. [November 24](../../research/diary-index.md#day-24) · [Lean certificate](../../CoffeeAudit/Dahl.lean)

For the *worst* column vector at each fixed size, restricting to quasi-intervals happens to give the same six values $0,2,3,5,7,12$ through $n=6$. These are finite enumerations. In particular the 12 reported after the overnight run is correct under either choice of candidate family. For reproduction run the following Python block from the repository root. Reflecting columns reverses the order of the rows and preserves both the band and the allowed cuts.

```python
from scripts.dahl import boxed_margins, cover_instance, index_bits, minimal_masks, minimum_hitting_sets

def restricted_minimum(columns):
    allowed = 0
    for cut in range(1, (1 << len(columns)) - 1):
        rows = list(index_bits(cut))
        if all(j == i + 1 or (j == i + 2 and columns[i + 1] == 1)
               for i, j in zip(rows, rows[1:])):
            allowed |= 1 << cut
    clauses, _, _ = cover_instance(columns, 1, 1)
    restricted = minimal_masks(clause & allowed for clause in clauses)
    return minimum_hitting_sets(restricted, count_all=False)[0]

for n in range(1, 7):
    representatives = (s for group in boxed_margins(n, 1, 1) for s in group if s <= s[::-1])
    print(n, max(map(restricted_minimum, representatives)))
```

## Tridiagonal minimax

For uniform capacity $k$ and $n\ge5$,

$$
M(n)=\begin{cases}\binom n2-3,&k=1,\\n(n-3)+4,&k\ge2.\end{cases}
$$

For $k=1$ exact enumeration covers $5\le n\le9$, and the general proof below starts at $n=10$. For $k\ge2$ the proof works for every $n\ge5$. Each cut used in the lower bound has its own integer witness. [November 24](../../research/diary-index.md#day-24) · [November 29](../../research/diary-index.md#day-29)

### Facets as switch intervals

At fixed $S$, the real feasible margin polytope is a Minkowski sum of column polytopes. Column $j$ contributes $(x_i)$ with $0\le x_i\le c_{ij}$ and $\sum_i x_i=s_j$. If the sum lies strictly between zero and total capacity, directions span all $e_i-e_{i'}$ on the support. Indeed $x_i=s_jc_{ij}/\sum_i c_{ij}$ is strictly between the bounds at each allowed position. An empty or full column is fixed. Join all pairs of rows in each variable support. The components are intervals, possibly singletons. Each component has a fixed total and its polytope is full-dimensional in that hyperplane. The cuts for a component and its complement can enforce its total.

In a component $B$, the face $R(I)=F_S(I)$ is obtained by maximizing the mass on $I$ in each column. It distributes $q_j=\min(s_j,C_j(I))$ on $I$ and $s_j-q_j$ on the complement, independently within each group. Join pairs of rows in the same part of a column whenever its prescribed mass is strictly between zero and capacity there. These edges span the face directions. With $t$ connected components the dimension is $|B|-t$. A facet has dimension $|B|-2$, so both sides must be connected. [Bach, Proposition 4.7](https://arxiv.org/abs/1111.6453)

No direction edge can jump two missing rows. In the membership word for $I$, each interior monochrome run must thus have length one. A candidate is determined by the interval $[p,q]$ of successive switch positions and the first bit. For $m$ rows and $p=q$ there are at most $2(m-1)$ candidates. For $p<q$ there are two orientations per interval. In the binary case an isolated row $h$ forces at most one. Rows across $h$ must be able to exchange through column $h$. If $h\notin I$ this requires $s_h=1$. If $h\in I$ its own position is filled, and the two complementary rows can vary only if $s_h=2$. There are $\binom{m-1}{2}$ intervals with $p<q$. Over all components this gives at most $n^2/2+O(n)$ candidates for binary entries and $n^2+O(n)$ for $k\ge2$. Facets and the affine hull describe the whole real polytope. Integrality of flows makes them sufficient on the integer background.

### Integer witnesses

Choose a feasible integer matrix with row sums $x$, column sums $S$ and saturated cut $x(I)=F_S(I)$. Draw an arc $u\to v$ if some column can transfer a unit from row $u$ to row $v$. A saturated cut admits no incoming arc. Suppose every row of $I$ can reach $b_*\in I$ and some $a_*\notin I$ reaches every row of the complement. Then $I$ is the only saturated cut containing $b_*$ and excluding $a_*$. Closure under predecessors forces it to include all of $I$ and exclude all of the complement. If $b_*$ has spare row capacity and $x_{a_*}>0$, the background vector $x+e_{b_*}-e_{a_*}$ violates just $I$. Every other strengthened left side had at least one unit of slack. The closure implication is checked in Lean.

For binary entries choose $s_1=s_n=1$ and alternate 1 and 2 inside. Consider switch intervals with at least two rows per side. For one switch both orientations work. With more switches choose the orientation in which each interior isolated row $h$ belongs to $I$ precisely when $s_h=2$.

Construct an increasing exchange path in each colour while saturating $I$. Within the first run, connect consecutive rows $i,i+1$ through column $i$. In the last run use column $i+1$. The whole support of each such column has that colour. For a pair separated by one other row use the intervening column. These arcs use distinct columns. The mass required on each arc's side is strictly between zero and capacity. Place a one at the tail and a zero at the head and complete that column to its sum. Fill other columns independently to maximize their contribution to $I$. The last row of the $I$ path can receive a unit and the first row of the complementary path can donate one. Each cut is therefore indispensable.

There are $2(n-3)$ one-switch choices. Among the $\binom{n-1}{2}$ multiple-switch intervals discard $n-2$ with just one interior row of one colour. This leaves $\binom n2-3$ cuts. For the chosen $S$, every column varies, so singleton-side inequalities follow from the box.

For $k\ge2$ use $s_1=s_n=1$ and $s_h=k+1$ inside. Across an isolated row the mass of the two-row group is either $k+1$ or 1, both strictly between zero and $2k$. Both orientations now work. Integral intermediate mass allows a unit at the tail and a unit of spare capacity at the head. We obtain $2(n-3)+2\binom{n-1}{2}-2(n-2)=n(n-3)$ indispensable cuts with two substantial sides. Four more are upper singleton cuts at rows $1,2,n-1,n$. Each such row can receive a unit since an incident boundary column has total one and capacity $k\ge2$ per position. Build the complementary path as before. When skipping row 2 or $n-1$, the bridging arc has residual mass $s_i-k=1$. Its path can donate a unit. The four witnesses give the claimed lower bound.

### Exact upper bound for capacities at least two

In the connected case allow $n(n-3)$ facets with both sides of size at least two. An interior column can strengthen a singleton bound only if $s_j<k$ (upper bound) or $s_j>2k$ (lower bound). Call such a column extreme. The boundary columns compare with $k$ and together can add at most four singleton bounds. An extreme interior column can create a singleton facet only on one of its two neighbouring rows. For instance, if $s_j<k$, saturating the upper cut on row $j$ puts all this column's mass on $j$. The complementary rows then cannot exchange across it. The complementary argument applies to $s_j>2k$. With $d$ extreme interior columns the singleton additions are at most $\min(2d+4,2n-d)$; for each of the $d$ central rows one orientation is unavailable.

An extreme column rules out at least one orientation of every interval of interior singleton runs that contains it. For $t=n-2$ the lost budget is at least $L=\binom t2-\binom{t-d}2$. To see this, the intervals of length at least two on $t$ positions number $\binom t2$. Those avoiding $d$ marked positions number at most $\binom{t-d}2$. For $n\ge7$, $L\ge2d$. At $n=6$ this bound still works for $d\le3$. For $d=4$, the loss 6 suffices since at most $2n-d=8$ singleton additions remain. At $n=5$, $d=0,1,3$ follow directly. For $d=2$, the loss is at least 3. Eight singleton additions would force upper and lower bounds on both end rows, requiring extreme columns 2 and 4. For row 3 also to acquire both bounds, these columns must have opposite types. Rows 2 and 4 have the same colour in the fully alternating interval, so it loses both orientations. This gives a fourth loss. In every case singleton additions exceed losses by at most four.

For disconnected variable supports, a block of $m$ rows has at most $m(m-1)$ facets by counting both orientations of each switch interval. Allow two cuts per block to fix its total. With $c\ge3$ blocks of sizes $m_i$, $\sum_{i<j}m_im_j\ge2n-3+(c-3)\ge n+c-2$. For two blocks of size at least two the cross product is at least $2(n-2)\ge n$. Inserting these in the sum of block bounds gives at most $n(n-3)+4$. For a singleton and one larger block, the known overall total requires just two cuts, giving $(n-1)(n-2)+2=n(n-3)+4$.

### Exact binary upper bound

Assume $n\ge10$ and first suppose the variable-support graph is connected. Start with a budget of $\binom n2-3$ facets whose two sides each have at least two rows. This counts $2(n-3)$ single-switch candidates and at most one orientation per interval of interior singleton runs of length at least two. A singleton upper bound adds to the background only in a row meeting a zero column. A singleton lower bound requires a full column. Every fixed interior column can therefore add at most three such facets and the two boundary columns together at most four.

If $d\ge1$ interior columns are fixed, every interval of at least two interior singleton runs hitting one of them is lost. For $t=n-2\ge8$ the loss $\binom t2-\binom{t-d}2$ is at least $3d+4$. After subtracting $3d+4$ the expression is concave in $d$ and nonnegative at $d=1,t$. Lean checks the arithmetic inequality.

Now suppose $d=0$. If two adjacent interior values agree, their pair belongs to at least $t-1=n-3$ banned intervals, enough to offset four additions. If interior values alternate and both boundary columns vary, there are no additions. If column 1 is fixed, at least one orientation of a single switch after row 2 is lost. Rows 1 and 2 can then exchange only via column 2, which supports one orientation determined by $s_2$. With the first switch after row 2 and the last after row $q\ge4$, all $n-4$ candidates are lost: alternating orientation is forced by $s_3$, and a link through column 2 would require $s_2=s_3$. Thus at least $n-3$ candidates are lost. The right edge works by reflection.

For $c$ components of sizes $m_i$, a block of size $m$ has at most $\binom m2+m-1$ candidates including singleton sides. Allow two additional cut inequalities per component to fix the total. The resulting bound is $\sum_i\binom{m_i}{2}+n+c$. When $c\ge3$, $\sum_{i<j}m_im_j\ge2n-3+(c-3)\ge n+c+3$ for $n\ge9$. The three-block minimum occurs at sizes $(1,1,n-2)$, and each further split adds at least one. For two blocks both of size at least two, $m_1m_2\ge2(n-2)\ge n+c+3$ at $n\ge9$. Both cases stay within $\binom n2-3$.

Finally take a singleton and a block of size $m=n-1$. Two cuts suffice for the component totals. The large block's boundary column beside the singleton must be fixed, since a variable column there would connect the blocks. An interior fixed column or a pair of equal adjacent interior values loses at least $m-3$ intervals. With alternating interiors the fixed-edge argument again loses $m-3$ facets. The total is at most $\binom m2+m-1-(m-3)+2=\binom m2+4\le\binom n2-3$ for $m\ge7$. This completes the upper bound.

## Wider bands

For fixed half-width $b\ge2$, uniform capacity $k\ge1$ and $n\ge4$,

$$
2^{\lfloor n/2\rfloor}\le M(n)\le O(n^2\lambda_b^n),\qquad
\sum_{t=1}^{2b-1}\lambda_b^{-t}=1,\quad 1<\lambda_b<2.
$$

For five diagonals, $\lambda_2\approx1.83929$. In a facet membership word, an interior same-colour run longer than $2b-1$ disconnects the other colour, since row edges span distance at most $2b$. Choose the lengths of the two end runs and compose the remaining length using parts $1,\ldots,2b-1$. The composition recurrence bounds the count by a constant times $\lambda_b^n$ for each choice. Summing over blocks gives the upper bound. [November 27](../../research/diary-index.md#day-27) · [November 28](../../research/diary-index.md#day-28)

For the lower bound pair the first $2m$ rows, $m=\lfloor n/2\rfloor$. A cut chooses one row of each pair. A final unpaired row stays in the complement. A single column vector works for all $2^m$ cuts. First use binary entries. Set $s_j=1$ at odd columns and $s_j=|N(j)|-1$ at even ones, where $N(j)$ is the support. Connect the chosen rows of successive pairs $t,t+1$ by an increasing arc through odd column $2t+1$ and the complementary rows through even column $2t$. Each endpoint is within distance two of its column. Put the odd column's one at the left chosen end. Fill the even column everywhere except the right complementary end. Both maximize the contribution to $I$. For odd $n$, link the last paired complementary row to the unpaired row using the unused column $2m$. Fill all remaining columns maximizing their contribution to $I$. Each side has an increasing path, the complementary first row has a unit to donate and the selected last row has room for one. The integer witness argument makes every cut indispensable. For capacity $k$ multiply this binary matrix and the column targets by $k$, then move one unit in the witness vector. Every previously positive slack and both room constraints permit this unit change.

## Reproduction and open questions

From the repository root run `python3 scripts/dahl.py` for three checks of Dahl's example and explicit lower-bound witnesses. Run `python3 scripts/dahl.py --minimax 9` for the binary tridiagonal sequence using facets as upper bounds and exact hitting sets. Options `--capacity 2` and `--band 2` change the model. The `--count-family` flag counts distinct optimal systems and is practical through $n=5$ in the binary tridiagonal case. [Python source](../../scripts/dahl.py)

Lean proves the split arithmetic (`min_split_iff`, `splitBounds_add`), interval step and reconstruction formulas (`interval_step`, `reconstructed_sums`), and the closure argument (`unique_predecessor_closed_cut`). Two lemmas check lost-interval budgets. Finite certificates cover Dahl's minimum system, two- and three-row gaps in five-diagonal bands, the ternary hole, and the difference between unrestricted and quasi-interval minimum sizes. The Fibonacci summation for the largest candidate list is formalized for every size. The flow theorem, facet geometry and general witness constructions are invoked or proved in the mathematical text above. [Dahl.lean](../../CoffeeAudit/Dahl.lean)

For five diagonals the exact minimax and its exponential growth rate remain open here. A real facet can lack an integer witness within the chosen background. Directed exchanges give a usable sufficient condition for such a witness. Nonuniform per-position capacities preserve the face-dimension test. For supports whose variable components cease to be intervals one must also track the gaps between components. The bit separation algorithm extends to bounded pathwidth when each column's penalty can be computed locally.
