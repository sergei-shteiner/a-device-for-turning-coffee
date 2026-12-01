# Counting forests by their number of edges

The November 12–13 entries looked for recurrences as a band matrix grows. The first audit obtained orders 5 and 10 for binary matrices on four and five diagonals. What happens when we keep track of the number of edges in each forest? **The same orders are minimal for every positive real edge weight.** This includes every integer cell capacity, so allowing larger entries changes the coefficients but never the order. [Diary index](../../research/diary-index.md) · [Band construction](../bands/README.md)

For an $n$ by $n$ matrix let $G_n$ have a vertex for each row and column, with an edge $r_ic_j$ when $j-i$ is an allowed offset. Write

$$Z_n(q)=\sum_{F\text{ forest of }G_n}q^{|F|}.$$

A coefficient counts forests with a prescribed number of edges. For a nonnegative integer $k$, the **value** $Z_n(k)$ also counts distinct row and column sum vectors of matrices with allowed entries $0,\ldots,k$. Replace each edge by $k$ distinct copies and apply the bipartite forest theorem. A forest can select at most one copy of each original edge. This evaluation identity need not preserve the number of edges of an individual representative of a degree vector. [Degree sequences vs. forests, Theorem 1.2](https://arxiv.org/html/2603.02151v2#S1)

For instance, on five central diagonals at $n=3$ the graph is $K_{3,3}$. Its polynomial is $1+9q+36q^2+84q^3+117q^4+81q^5$. Among the four-edge subsets exactly the nine squares contain a cycle. The 81 five-edge forests are the spanning trees. The binary and ternary counts of distinct margin vectors are therefore 328 and 5,299.

## The two recurrences

Let $d$ denote the order. In each table, row $j$ gives $c_j(q)$ in

$$Z_n(q)=\sum_{j=1}^d c_j(q)Z_{n-j}(q),\qquad n\ge d+2.$$

For compactness, $[b_0,\ldots,b_s]_q=b_0+b_1q+\cdots+b_sq^s$. The factors in the second and third columns are multiplied together.

| $j$ | Factor for four diagonals $(-1,0,1,2)$ | Remaining factor |
|---:|---|---|
| 1 | $1$ | $1+4q+9q^2$ |
| 2 | $-q^2$ | $3+8q+6q^2$ |
| 3 | $2q^4(1+q)$ | $1+3q$ |
| 4 | $-q^4(1+q)^2$ | $(1+3q)^2$ |
| 5 | $q^6(1+q)^4$ | $1$ |

| $j$ | Factor for five diagonals $(-2,-1,0,1,2)$ | Remaining factor |
|---:|---|---|
| 1 | $1$ | $1+5q+15q^2$ |
| 2 | $q^2$ | $[-3,-2,10]_q$ |
| 3 | $-q^2$ | $[2,23,105,222,165]_q$ |
| 4 | $-q^4$ | $[-4,-24,-27,42,85]_q$ |
| 5 | $q^4$ | $[1,19,144,563,1221,1428,648]_q$ |
| 6 | $-q^6(1+q)$ | $[2,25,106,218,200,85]_q$ |
| 7 | $-q^7(1+q)^2$ | $[1,14,79,229,332,165]_q$ |
| 8 | $q^9(1+q)^3$ | $[1,8,31,38,10]_q$ |
| 9 | $q^{11}(1+q)^5$ | $(1+3q)(1+5q)$ |
| 10 | $-q^{13}(1+q)^7$ | $1$ |

The coefficients give identities in $\mathbb Z[q]$, so equating powers of $q$ yields exact recurrences for the numbers of forests of each size. The orders stated here concern recurrences in $n$ with coefficients independent of $n$. At $q=0$ only the empty forest contributes and both sequences are identically one.

## Why the recurrences hold

Process rows and columns in pairs. A state records the connected components of a forest on the vertices that can still meet an edge of the next layer. Skipping an edge has weight 1. Taking it has weight $q$ and requires its ends to belong to different blocks. At the end of the layer, restrict the partition to the new frontier. The four-diagonal frontier has three vertices and five possible partitions. The five-diagonal frontier has four vertices and fifteen partitions. The initial row $u(q)$ records all choices in the first two layers, with their weights. With $T(q)$ the transition matrix and $\mathbf 1$ the column of ones, this gives $Z_{2+t}(q)=u(q)T(q)^t\mathbf 1$.

For each table the certificate establishes an identity of polynomial vectors

$$T(q)^d\mathbf 1=\sum_{j=1}^d c_j(q)T(q)^{d-j}\mathbf 1.$$

Multiplying by $u(q)T(q)^t$ proves the claimed recurrence for every $t\ge0$. Lean constructs the entries of $T$ directly from the possible edge choices, performs integer polynomial arithmetic, and checks equality of the coefficient lists. It also proves that evaluation commutes with the transfer. The resulting recurrence theorems apply to every integer weight, every initial row and every subsequent index. The two finite polynomial certificate checks use `native_decide`. [Lean proof](../../CoffeeAudit/YearTwo.lean)

There is an independent way to check the polynomial identity using just integer arithmetic. Let $s$ be the number of diagonals. Every matrix entry has degree at most $s$, since at most $s$ new edges appear. The coefficients in the tables have $\deg c_j\le 2j$, so every entry of the residual has degree at most $sd$. Checking that each entry vanishes at $1,\ldots,sd+1$ proves it identically. The Python certificate checks 21 weights for the first band and 51 for the second using the original frontier counting implementation. [Integer certificate](../../scripts/year_two.py) · [Frontier counting](../../scripts/band_forests.py)

## Why the orders never drop for positive weights

Let $H_d(q)=\det (Z_{2+i+j}(q))_{0\le i,j<d}$. For four diagonals the exact factorization is

$$H_5(q)=8q^{39}(1+q)^8(1+4q)^4(1+3q+4q^2)^2.$$

For five diagonals it is

$$H_{10}(q)=-65536\,q^{144}(1+q)^{22}A(q)^2B(q)^2,$$

where the following rows list coefficients in order of increasing degree.

| Polynomial | Coefficients |
|---|---|
| $A$ | 1, 30, 449, 3960, 22266, 83724, 217342, 388904, 445581, 273910, 60025 |
| $B$ | 4, 125, 1785, 15620, 94025, 411653, 1344643, 3295094, 5989491, 7834668, 6952220, 3721600, 896000 |

These factorizations have short finite proofs. A forest on $2m$ vertices has at most $2m-1$ edges, so $\deg Z_m\le 2m-1$ for $m\ge1$. Each permutation term of the Hankel determinant has degree at most $\sum_{i=0}^{d-1}(3+2i+2\sigma(i))=d(2d+1)$. The right sides meet the same bound. The certificate evaluates the determinant by exact fraction-free elimination and compares the two sides at 56 distinct integers for $d=5$ and 211 for $d=10$. The degree bound makes these computations a proof of the polynomial identities. [Executable certificate](../../scripts/year_two.py)

All factors shown are nonzero at every $q>0$. Thus the first $d$ shifted columns are independent and a recurrence of smaller order cannot hold on the entire tail starting at $n=2$. This also rules out a recurrence starting arbitrarily late. Its residual would obey the displayed order-$d$ recurrence, whose last coefficient is nonzero at positive $q$. A residual vanishing eventually can therefore be propagated backwards to every index of the tail. The same determinants establish minimality over $\mathbb Q(q)$ with the weight left as a variable.

## Reproducing the result

Run from the root of the repository with Python 3 and the project Lean toolchain.

```sh
python3 scripts/year_two.py
lake build CoffeeAudit.YearTwo
```

A next case is the seven-diagonal band. The unweighted calculation gives order 76. Whether all positive weights retain that order remains open in this audit. [Seven-diagonal computation](../bands/README.md)
