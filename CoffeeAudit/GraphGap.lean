import CoffeeAudit.Examples

/-! Finite certificates for selected graph-gap examples. A connected
component is allowed if it is a tree, or if it has exactly one cycle
and admits no two-colouring. Vertices are indexed from zero. -/

namespace CoffeeAudit.GraphGap

open CoffeeAudit.Examples

private def componentLabels (n : Nat) (edges : List Edge) : Array Nat :=
  edges.foldl (fun labels (u, v) =>
    let fromLabel := labels[v]!
    let toLabel := labels[u]!
    labels.map (fun label => if label = fromLabel then toLabel else label))
    (List.range n).toArray

def isOddPseudoforest (n : Nat) (edges : List Edge) : Bool :=
  if !(edges.all (fun (u, v) => u < n && v < n)) then false
  else
    let labels := componentLabels n edges
    labels.toList.eraseDups.all (fun label =>
      let vertices := (List.range n).filter (fun v => labels[v]! == label)
      let component := edges.filter (fun (u, _) => labels[u]! == label)
      let isBipartite := (sublists vertices).any (fun side =>
        component.all (fun (u, v) => side.contains u != side.contains v))
      component.length + 1 == vertices.length ||
        (component.length == vertices.length && !isBipartite))

def oddPseudoforestCount (n : Nat) (edges : List Edge) : Nat :=
  ((sublists edges).filter (isOddPseudoforest n)).length

def counts (n : Nat) (edges : List Edge) : Nat × Nat × Nat :=
  (forestCount n edges, oddPseudoforestCount n edges, degreeCount n edges)

theorem doubled_triangle_edge :
    counts 3 ((0, 1) :: triangle) = (10, 12, 12) := by native_decide

theorem tripled_triangle_edge :
    counts 3 ((0, 1) :: (0, 1) :: triangle) = (13, 16, 16) := by native_decide

theorem triangle_and_parallel_pair :
    counts 4 (triangle ++ [(0, 3), (0, 3)]) = (21, 24, 24) := by native_decide

theorem two_loops :
    counts 2 [(0, 0), (1, 1)] = (1, 4, 4) := by native_decide

theorem diamond :
    counts 4 [(0, 1), (0, 2), (2, 1), (0, 3), (3, 1)] = (24, 30, 30) :=
  by native_decide

theorem even_gap_greater_than_one :
    counts 4 (triangle ++ [(0, 3)]) = (14, 16, 16) := by native_decide

def twoTriangles : List Edge :=
  triangle ++ [(3, 4), (4, 5), (5, 3)]

theorem disjoint_odd_cycles :
    counts 6 twoTriangles = (49, 64, 64) := by native_decide

theorem joined_odd_cycles :
    counts 6 (twoTriangles ++ [(2, 3)]) = (98, 127, 128) := by native_decide

def separatedTriangles : List Edge := twoTriangles ++ [(2, 6), (6, 3)]

/-- Half of each cycle edge gives the target, but a discrete subgraph
would have to match both triples internally while avoiding vertex 6. -/
theorem separated_cycle_hole :
    (List.range 7).map (degree twoTriangles) = [2, 2, 2, 2, 2, 2, 0] ∧
    [1, 1, 1, 1, 1, 1, 0] ∉ degreeVectors 7 (sublists separatedTriangles) := by
  native_decide

end CoffeeAudit.GraphGap
