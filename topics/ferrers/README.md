# Forests in triangular and complete matrices

The upper triangular and “northern-diagonal” matrices in the diary have nested row supports. Their counts grow superexponentially. A partition of the current columns gives an exact counting algorithm, and a spanning-tree formula determines the first two terms of their logarithmic growth. [November 17](../../research/diary-index.md#day-17) · [November 20](../../research/diary-index.md#day-20) · [Project](../../README.md)

## Nested supports

With indices starting at zero, the northern support is $i\le j$ and $i+j<n$. The lengths of its nonempty rows are $n,n-2,\ldots$. The upper triangular support has lengths $1,\ldots,n$. Both are Ferrers graphs after relabelling columns. The strictly upper triangular support at size $n$ gives the ordinary upper triangular support at size $n-1$, together with two isolated vertices. The bipartite degree–forest equality lets us count margin vectors by counting forests of the support. [Ehrenborg and van Willigenburg, Theorem 2.1](https://arxiv.org/abs/0706.2918) · [Degree–forest equality](../core/README.md)

Process rows in order of increasing length and introduce any new columns as isolated vertices before each row. The new row is adjacent to every column already present. Store the multiset of component sizes, measured in columns. A row left isolated never meets a future edge. To keep the graph acyclic, the new row can meet each existing component at most once. When it meets $t_s$ of the $m_s$ components of size $s$, the transition has weight

$$
\prod_s\binom{m_s}{t_s}s^{t_s}.
$$

The selected components merge into one with $\sum_s s t_s$ columns. An empty choice has weight one and leaves the partition unchanged. For the polynomial by edge count, multiply by $z^{\sum_s t_s}$. With $k$ copies per edge the weight uses $(ks)^{t_s}$ in place of $s^{t_s}$. A layer with $j$ columns has at most as many states as there are integer partitions of $j$. The frontier grows as the shape grows.

| $n$ | Upper triangular | Northern |
|---:|---:|---:|
| 1 | 2 | 2 |
| 2 | 8 | 4 |
| 3 | 60 | 16 |
| 4 | 776 | 60 |
| 5 | 15,944 | 432 |
| 6 | 484,912 | 2,712 |
| 7 | 20,616,384 | 31,296 |
| 8 | 1,171,119,472 | 296,232 |
| 9 | 85,767,132,288 | 4,981,152 |
| 10 | 7,870,700,296,608 | 65,622,192 |
| 11 | 884,488,975,461,856 | 1,498,826,304 |
| 12 | 119,444,372,715,667,360 | 25,936,411,152 |

## Asymptotics

For a connected Ferrers graph with active parts of sizes $p,q$, vertex degrees $d_v$, spanning tree count $\tau$ and forest count $F$, we have

$$
\tau=\frac{\prod_v d_v}{pq},\qquad \tau\le F\le\prod_v(d_v+1).
$$

The equality is the Ferrers spanning-tree theorem. The upper bound follows from the $d_v+1$ possible degrees of each vertex and the bipartite degree–forest equality. The upper triangular shape gives $\tau=((n-1)!)^2$ and $F/\tau\le n^2(n+1)^2$. [Spanning-tree formula](https://www.ms.uky.edu/~jrge/Papers/Ferrers_graphs.pdf#page=3)

For the northern shape the column degrees rise from 1 to $\lceil n/2\rceil$ and fall to 1, with the maximum occurring once or twice. At $n=2m$ one gets $\tau=2^{m-1}(m!)^3/m^2$. At $n=2m-1$ it is $(2m-3)!!((m-1)!)^2$, where $(-1)!!=1$. The product of $(d_v+1)/d_v$ over columns telescopes on either side. The product over rows is at most $n+1$, since their positive lengths are distinct integers at most $n$. Thus $F/\tau$ is polynomially bounded for this family as well. Stirling's formula yields

$$
\log F_{\rm upper}(n)=2n\log n-2n+O(\log n),
$$

$$
\log F_{\rm north}(n)=\tfrac32 n\log n-(\tfrac32+\log 2)n+O(\log n).
$$

Superexponential growth rules out an eventual constant-coefficient linear recurrence for either sequence. The exact asymptotics of $F/\tau$ for the odd and even northern shapes remain open here.

## Complete bipartite graphs

The question on November 13 has a published answer. If $m\le n$, $m\to\infty$ and $n=o(m^{6/5})$, Dudley Stark proved

$$
F(K_{m,n})\sim\exp(n/m+m/n-1)m^{n-1}n^{m-1}.
$$

For a full binary $n\times n$ matrix, the number of margin pairs is therefore asymptotic to $e\,n^{2n-2}$. [November 13](../../research/diary-index.md#day-13) · [Stark, Theorem 1](https://doi.org/10.1016/j.disc.2012.10.026)

There is an exact bivariate exponential generating function. For bipartite trees rooted in either colour, the series satisfy $R=x\exp S$ and $S=y\exp R$. The unrooted tree series is $R+S-RS$ since each tree has one more vertex than edge. A forest is a set of unrooted trees, hence

$$
F(K_{m,n})=m!n![x^my^n]\exp(R+S-RS).
$$

A variable marking each component recovers the distribution by $h=m+n-\text{number of components}$ edges. The first twelve square counts match A297077. [OEIS A297077](https://oeis.org/A297077) · [Stones on a prescribed number of edges](https://dmtcs.episciences.org/articles/1248/download) · [The RAID interpretation](../computation/README.md#raid)

When $m$ is fixed, add columns one at a time, retaining the partition of the $m$ rows into components. An isolated column or a column incident to one row preserves the partition in $m+1$ ways. Every other allowed column merges at least two blocks. The transfer matrix has the form $(m+1)I+N$ with $N^m=0$. Let $c_{m,j}$ count forests on $m$ rows and $j$ columns in which every column has degree at least two. Choosing the $j$ merging columns gives

$$
F(K_{m,n})=\sum_{j=0}^{m-1}c_{m,j}\binom nj(m+1)^{n-j}.
$$

At $j=m-1$ every merging column joins exactly two components. Contract the two-edge path at each such column to get a labelled tree on the rows with a labelling of its edges. Thus $c_{m,m-1}=(m-1)!m^{m-2}$ for $m\ge2$, and $F(K_{m,n})\sim m^{m-2}n^{m-1}(m+1)^{n-m+1}$. In particular $F(K_{2,n})=(n+3)3^{n-1}$.

### Two terms beyond the OEIS table

On November 14 the artist found that the online table already reached $n=100$. The table checked for this audit lists 101 terms, beginning with $a_0=1$. The next two counts have 402 and 407 decimal digits, respectively. Here each line gives the index and its complete value. [November 14](../../research/diary-index.md#day-14) · [OEIS table](https://oeis.org/A297077/b297077.txt)

~~~text
101 202836242719366709084417635810636566615013623593421948908345718736239329688647552791138983080252160554893150959811756715923189350190180779929817245604031797171396947765591088286957124160753414016929602423595060344820329005713889969980357129508185497404197962143197275420238688820096214509036490834946149290308050333791100395028971981289731043879817124164360400110984832255744801148568454187513651658752
102 15136367591767219855683769734326876620693621974138621862743419525016267343526569627620364576351746747892186618444246621301221478270618638446618444012353385650489991428828937362322674558656745519981218023947635224129754504043439536286420926785814450773839827342582708544970903629800495209667799856640718522825795129277755942943355352517405806818799175485033045734678576889559091754909693732087698871825820615
~~~

Let $F_{m,n}=F(K_{m,n})$ with labelled vertices and the empty forest included. In the tree series above set $u=R$, $v=S$, so $x=u\exp(-v)$ and $y=v\exp(-u)$. The logarithmic Jacobian of this change is $1-uv$. Bivariate Lagrange–Good inversion gives

$$
\frac{F_{m,n}}{m!n!}=[u^mv^n](1-uv)\exp\big((n+1)u+(m+1)v-uv\big).
$$

The coefficient of $z^k$ in $(1-z)\exp(-z)$ is $(-1)^k(k+1)/k!$. Multiplying by the two remaining exponential coefficients and cancelling factorials yields an alternating sum of integers,

$$
F_{m,n}=\sum_{k=0}^{\min(m,n)}(-1)^k(k+1)k!\binom mk\binom nk
  (n+1)^{m-k}(m+1)^{n-k}.
$$

Thus even the larger of the two new entries takes just 103 summands. From the repository root run `python3 scripts/complete_bipartite.py 101 102`. With Python 3.11 the two function evaluations together took about 0.00034 seconds in this run, excluding startup. All values from 0 to 100 agree exactly with the linked OEIS table. [Counting script](../../scripts/complete_bipartite.py) · [Good’s inversion theorem](https://www.cambridge.org/core/journals/mathematical-proceedings-of-the-cambridge-philosophical-society/article/abs/generalizations-to-several-variables-of-lagranges-expansion-with-applications-to-stochastic-processes/26EF8FA662B93EA10D788140C4982560)

An independent arithmetic check marks one fixed vertex in the left part. Its component is either a singleton or a tree on $i$ left and $j$ right vertices. Choose the other vertices of that component, select one of the $i^{j-1}j^{i-1}$ labelled bipartite trees, and put an arbitrary forest on the complement. This gives $F_{0,n}=F_{m,0}=1$ and, for $m\ge1$,

$$
F_{m,n}=F_{m-1,n}+
\sum_{i=1}^{m}\sum_{j=1}^{n}\binom{m-1}{i-1}\binom nj
i^{j-1}j^{i-1}F_{m-i,n-j}.
$$

This recurrence agrees with the alternating sum on all 10,609 rectangles $0\le m,n\le102$, including the two displayed terms. The existing partition counter gives a third check on all 81 rectangles $0\le m,n\le8$. [Partition counter](../../scripts/ferrers_forests.py)

## Reproduction and Lean

From the repository root, run `python3 scripts/ferrers_forests.py northern 12` to reproduce the northern counts. Choose `triangular` or `complete` for the other families and add `--polynomial` to track the number of edges. Lean verifies the general multiplicity of a row-attachment choice and checks the first four upper triangular and first six northern counts by enumeration. The asymptotic estimates are proved above. [Python source](../../scripts/ferrers_forests.py) · [Ferrers.lean](../../CoffeeAudit/Ferrers.lean)
