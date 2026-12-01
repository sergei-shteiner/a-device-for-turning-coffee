import Std

/-! Small finite graph certificates. Vertices are indexed from zero.
An edge list may contain repeated entries. A loop contributes degree two
and makes a chosen edge set cyclic.
-/

namespace CoffeeAudit.Examples

abbrev Edge := Nat × Nat

def sublists {α : Type} : List α → List (List α)
  | [] => [[]]
  | x :: xs =>
    let tail := sublists xs
    tail ++ tail.map (x :: ·)

def degree (edges : List Edge) (v : Nat) : Nat :=
  edges.foldl (fun total (a, b) => total + (if a = v then 1 else 0)
    + (if b = v then 1 else 0)) 0

def degreeVectors (n : Nat) (edgeSets : List (List Edge)) : List (List Nat) :=
  (edgeSets.map (fun edges => (List.range n).map (degree edges))).eraseDups

def isForest (n : Nat) (edges : List Edge) : Bool :=
  let rec join (classes : Array Nat) : List Edge → Bool
    | [] => true
    | (a, b) :: tail =>
      if a < n && b < n then
        let left := classes[a]!
        let right := classes[b]!
        if left = right then false
        else join (classes.map (fun c => if c = right then left else c)) tail
      else false
  join (List.range n).toArray edges

def forestCount (n : Nat) (edges : List Edge) : Nat :=
  ((sublists edges).filter (isForest n)).length

def degreeCount (n : Nat) (edges : List Edge) : Nat :=
  (degreeVectors n (sublists edges)).length

def degreeCountAt (n : Nat) (edges : List Edge) (k : Nat) : Nat :=
  (degreeVectors n ((sublists edges).filter (fun xs => xs.length == k))).length

def forestCountAt (n : Nat) (edges : List Edge) (k : Nat) : Nat :=
  ((sublists edges).filter (fun xs => xs.length == k && isForest n xs)).length

def triangle : List Edge := [(0, 1), (1, 2), (2, 0)]
def square : List Edge := [(0, 1), (1, 2), (2, 3), (3, 0)]

def doubleCover (n : Nat) (edges : List Edge) : List Edge :=
  edges.flatMap (fun (u, v) => [(u, n + v), (v, n + u)])

theorem triangle_counts : (forestCount 3 triangle, degreeCount 3 triangle) = (7, 8) :=
  by decide

theorem tripled_triangle_edge :
    let edges := (0, 1) :: (0, 1) :: triangle
    (forestCount 3 edges, degreeCount 3 edges) = (13, 16) := by decide

theorem square_edge_grading :
    ((List.range 5).map (forestCountAt 4 square),
      (List.range 5).map (degreeCountAt 4 square)) =
    ([1, 4, 6, 4, 0], [1, 4, 5, 4, 1]) := by decide

theorem triangle_cover_counts :
    (forestCount 6 (doubleCover 3 triangle), degreeCount 6 (doubleCover 3 triangle)) =
    (63, 63) := by decide

theorem triangle_cover_symmetric_vector :
    [1, 1, 1, 1, 1, 1] ∈ degreeVectors 6 (sublists (doubleCover 3 triangle)) ∧
    [1, 1, 1] ∉ degreeVectors 3 (sublists triangle) := by decide

def cubeEdges (d : Nat) : List Edge :=
  (List.range (2 ^ d)).flatMap (fun v =>
    (List.range d).filterMap (fun bit =>
      let neighbor := Nat.xor v (2 ^ bit)
      if v < neighbor then some (v, neighbor) else none))

theorem small_cube_counts :
    ([1, 2, 3].map (fun d => forestCount (2 ^ d) (cubeEdges d))) =
    [2, 15, 2656] := by native_decide

def margulisEdges (m : Nat) : List Edge :=
  (List.range m).flatMap (fun x =>
    (List.range m).flatMap (fun y =>
      let vertex := m * x + y
      let encode := fun a b => m * (a % m) + b % m
      [(vertex, encode (x + 2 * y) y), (vertex, encode (x + 2 * y + 1) y),
       (vertex, encode x (y + 2 * x)), (vertex, encode x (y + 2 * x + 1))]))

theorem small_margulis_counts :
    (forestCount 1 (margulisEdges 1), forestCount 4 (margulisEdges 2)) =
    (1, 65) := by native_decide

def splitLeft (x : Fin 3) : Bool := x.val == 2
def splitRight (x : Fin 3) : Bool := x.val == 1

/-- Splitting one fiber can be offset by merging points from different fibers. -/
theorem split_without_cardinality_growth :
    splitLeft 0 = splitLeft 1 ∧ splitRight 0 ≠ splitRight 1 ∧
    (((List.range 3).map (fun i => splitLeft ⟨i % 3, Nat.mod_lt _ (by decide)⟩)).eraseDups).length =
    (((List.range 3).map (fun i => splitRight ⟨i % 3, Nat.mod_lt _ (by decide)⟩)).eraseDups).length :=
  by decide

end CoffeeAudit.Examples
