# A Device for Turning Coffee

*A conceptual artwork and research diary by Sergei Shteiner. 31 days, 31 coffees, three conjectures.*

**[Read the diary in English](https://sergei-shteiner.github.io/a-device-for-turning-coffee/edition/diary.html#en/day-01)** · **[Read the diary in Russian](https://sergei-shteiner.github.io/a-device-for-turning-coffee/edition/diary.html#ru/day-01)**

The project began with a paper Sergei wrote with his brother Pavel Shteyner. On 30 October 2025 they posted *Comparing the numbers of subforests and subgraph-degree-tuples* on arXiv. They had proved that two counts agree. One counts the distinct row and column totals of tridiagonal matrices filled with zeros and ones. The other counts the ways to choose edges of a ladder graph without forming a cycle. Three conjectures from that paper became the questions Sergei would work on over coffee in November. [Read the paper on arXiv](https://arxiv.org/abs/2510.26936)

For a week-long artists’ residency, Sergei had proposed *Viel Kaffee*. He imagined stacking his used takeaway cups into a sculpture and giving visitors the brothers’ paper as the exhibition catalogue. The residency turned down the proposal. Sergei carried out his own month-long version, testing the old description of a mathematician as a device for turning coffee into theorems.

On 1 November 2025, Sergei bought a large cappuccino for four euros at Barista Bäckerei in Berlin, started GPT-5 Pro, and wrote that he had probably proved nothing that day. On “31 November” he went back and ordered the same coffee. The price was still four euros. The design on the cup had changed.

Between the two cappuccinos, Sergei kept a daily record of a mathematical experiment. Each entry names the drink, place, time and price, then records whatever the day produced. One cup marks a proof. Another marks a computer running through the night. The smallest cup prompts a question about how to stack the collection. By the time Sergei returns to the first café, he has drunk 31 coffees and can account for two of the three proofs he was looking for. What does the device turn coffee into on the other days? [The daily rule and the cups](topics/art/README.md) · [The last entry](research/diary-index.md#day-31)

One year later, on “31 November” 2026 (1 December), Sergei returned to Barista Bäckerei and ordered the same large cappuccino. This time it cost €4.20. [Anniversary note in the diary](https://sergei-shteiner.github.io/a-device-for-turning-coffee/edition/diary.html#en/day-31/31.01)

## Exhibition

Sergei exhibited *A Device for Turning Coffee* at *Reiecta selecta*, his solo exhibition at the artspring Pop Up Store in Berlin’s Rathauscenter Pankow, from 12 to 27 August 2026. The show brought together works he had proposed for various open calls. Each of those proposals had been rejected. [Exhibition announcement](https://www.artspring.berlin/sergeyi-shteiner-im-pop-up-store/)

[![A tall stack of used coffee cups stands on a table between two printed documents.](topics/art/reiecta-selecta-installation.jpg)](topics/art/reiecta-selecta-installation.jpg)

*Installation view, Berlin, August 2026. The brothers’ mathematical paper lies to the left of the cups and the printed diary to the right. Photograph courtesy of the artist.*

## Read the diary

The diary contains all 31 entries, their original page layouts and 174 replies from December 2026. Hover over a marked phrase or tap it to see the reply. Choose **Notes** for all the answers on the page, or **Reading text** to read the entry on a small screen.

“31 November” is the artist’s date for 1 December 2025. You can enter the diary through a date or an individual question. [Day-by-day index](research/diary-index.md) · [Question index](research/questions.md) · [Reader guide](edition/README.md)

You can also read offline. [Download the HTML diary](https://github.com/sergei-shteiner/a-device-for-turning-coffee/raw/refs/heads/main/edition/diary.html) · [Local preview with research chapters](edition/README.md#local-preview)

## What the three conjectures were

In a graph, choose any set of edges and write down how many meet each vertex. Different choices can give the same list. Now count the ways to choose edges without making a cycle, including the empty choice. The brothers asked when the two counts agree. They also asked what happens when a matrix entry can take more than two values. [Shteiner and Shteyner, 30 October 2025](https://arxiv.org/abs/2510.26936)

| Conjecture | What happened |
|---|---|
| **1. Coloured forests.** Counting row and column sums of tridiagonal matrices with entries from $0$ to $k$ gives the number of ladder forests with $k$ colour choices per edge. | Sergei realised that each colour could be represented by a parallel copy of an edge. This reduced the question to the bipartite case and works on every bipartite support. [Reduction](topics/core/README.md#conjecture-1) |
| **2. Bipartite equality.** The two graph counts agree when the vertices split into two parts with every edge running between them. | Steven Noble suggested using orientations. Sergei wrote out the correspondence, and Pavel located Kleitman and Winston’s 1981 theorem. Stanley had stated the bipartite equality in 1991. [Proof and earlier sources](topics/core/README.md#conjecture-2) |
| **3. Strict inequality.** A graph containing an odd cycle has more degree vectors than forests. | This was still open in the diary. Benjamin Liber’s June 2026 preprint proves it and credits the Bolzano AI system with finding the key proof, communicated by Václav Rozhoň. [Liber, June 2026](https://arxiv.org/abs/2603.02151v2) |

In his final entry Sergei credits Pavel and Noble, and singles out the AI’s speed at searching and writing code. A year later Sergei asked GPT Astra 6.2 Ultra Code to reread the diary, revisit its open questions and use Lean to check individual steps in the proofs. The comments, research notes, computations and formal proofs in this edition grew out of that second reading. The 2025 entries retain the conclusions available on the day. [Final entry](research/diary-index.md#day-31) · [The 2026 account of the conjectures](topics/core/README.md)

## Follow a question

| Question from the diary | Where the audit took it |
|---|---|
| Does adding an edge ever reduce the gap between the two graph counts? | The gap is monotone, including for loops and parallel edges. A simple graph cannot have gap 3. Two disjoint triangles attain 15, the smallest odd gap after 1. [Graph gaps](topics/graph-gap/README.md) |
| Can the forest-to-degree correspondence preserve the number of edges? | A square rules out exact size preservation. Each forest can receive a distinct degree vector of a subgraph containing it. On two squares joined at a vertex, an explicit bijection adds zero edges to 196 forests, two edges to 28, and four edges to one. [Edge counts and bijections](topics/core/README.md#edge-counts-and-the-structure-of-the-bijection) |
| Why did seven terms fail to reveal a recurrence for five diagonals? | Its minimal order is 10. The four-diagonal case has order 5 and the binary seven-diagonal case has order 76. [Band matrices and grids](topics/bands/README.md) |
| What happens when we count forests by their number of edges? | For four and five diagonals the audit obtains polynomial recurrence coefficients. The orders stay 5 and 10 when **all edges share any one positive real weight**. [Weighted recurrences and their proof](topics/extensions/README.md) |
| How many inequalities are needed to decide whether row and column totals are possible? | For three diagonals and $n\ge5$, the worst-case minimum is $\binom n2-3$ for binary entries and $n(n-3)+4$ for each uniform capacity $k\ge2$, under the stated row bounds and fixed total. A matrix can also be constructed in a linear number of arithmetic steps. [Dahl’s questions](topics/dahl/README.md) |
| How quickly do the triangular and “northern” counts grow? | Their nested rows give an exact counting algorithm and logarithmic asymptotics. For full square matrices, the audit reproduces all 101 tabulated terms of A297077 and computes the next two. [The 402- and 407-digit counts](topics/ferrers/README.md#two-terms-beyond-the-oeis-table) [Ferrers shapes and complete matrices](topics/ferrers/README.md) |
| What is the next cube count, and which expander did the code count? | The four-dimensional cube has 619,801,985 forests. The expander counts depend on when parallel edges are merged. [Computations, conventions and RAID](topics/computation/README.md) |

## Run the checks

The project uses Lean 4.14.0 and its standard library. The mathematical counting scripts require only Python 3 and its standard library. From the repository root, run any of the following.

```sh
lake build
python3 scripts/year_two.py
python3 scripts/band_forests.py band 3 3 -2 -1 0 1 2 --brute-check
python3 scripts/dahl.py --minimax 6
python3 scripts/ferrers_forests.py northern 12
python3 scripts/graph_forests.py cube 4
python3 scripts/complete_bipartite.py 101 102
python3 scripts/diary_checks.py multigraphs
```

Lean checks the coordinate and counting lemmas behind the original proofs, the ladder normalization, finite counterexamples, selected integer-matrix witnesses, and the weighted four- and five-diagonal transfer identities for every integer weight and every subsequent index. The two-square [cactus certificate](CoffeeAudit/Cactus.lean) checks the explicit map and its edge statistic. The [Dahl certificates](CoffeeAudit/Dahl.lean) also verify that restricting the allowed inequalities can increase the minimum. Some finite certificates use `native_decide`. The graph independence characterization, extremal proofs for Dahl’s inequalities, asymptotics and the bridge from the transfer states to the original graph problem are explained in the mathematical text. Each topic identifies the results its Lean files cover. [Lean modules](CoffeeAudit) · [Weighted certificate](CoffeeAudit/YearTwo.lean) · [Counting scripts](scripts)

## Open questions

Which column-sum vectors attain Dahl’s tridiagonal maximum, and what is the exact exponential growth rate for five diagonals? Does every common positive edge weight preserve the seven-diagonal recurrence order of 76? What is the precise ratio of forests to spanning trees for the northern shape along even and odd sizes? Other unfinished lines include the edge statistic of the original bijection, classification of larger graph gaps, and a Lean formalization connecting the graph-specific independence theorem to the general counting lemmas. [Dahl](topics/dahl/README.md#reproduction-and-open-questions) · [Weighted bands](topics/extensions/README.md) · [Ferrers shapes](topics/ferrers/README.md#asymptotics) · [Bijections](topics/core/README.md#edge-counts-and-the-structure-of-the-bijection) · [Gaps](topics/graph-gap/README.md)
