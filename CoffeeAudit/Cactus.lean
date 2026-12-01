import CoffeeAudit.Examples

/-! The two-square cactus is small enough to certify the actual map on every
forest. The general alternating-cycle argument is in the core chapter. -/

namespace CoffeeAudit.Cactus

open CoffeeAudit.Examples

private def secondSquare : List Edge := [(0, 4), (4, 5), (5, 6), (6, 0)]

private def edges : List Edge := square ++ secondSquare

private def forests : List (List Edge) := (sublists edges).filter (isForest 7)

/-- Replace one of the two alternating matchings by its entire cycle. -/
private def completeMatching (cycle marked selected : List Edge) : List Edge :=
  let part := cycle.filter selected.contains
  if part == marked then cycle else part

private def realization (source : List Edge) : List Edge :=
  completeMatching square [(1, 2), (3, 0)] source ++
    completeMatching secondSquare [(4, 5), (6, 0)] source

private def image (source : List Edge) : List Nat :=
  (List.range 7).map (degree (realization source))

/-- The images are distinct, exhaust the degree vectors of all subgraphs,
and each displayed realization contains its source forest. -/
theorem twoSquares_bijection :
    forests.length = 225 ∧
    (forests.map image).Nodup ∧
    (degreeVectors 7 (sublists edges)).all (forests.map image).contains = true ∧
    forests.all (fun source => source.all (realization source).contains) = true := by
  native_decide

/-- Terms of 1 + 4x + 5x² + 4x³ + x²y², labelled by the exponent pair. -/
private def squareTerms : List ((Nat × Nat) × Nat) :=
  [((0, 0), 1), ((1, 0), 4), ((2, 0), 5), ((3, 0), 4), ((2, 2), 1)]

private def productCoefficient (size gain : Nat) : Nat :=
  (squareTerms.flatMap fun ((s, g), a) =>
    squareTerms.map fun ((t, k), b) =>
      if s + t = size ∧ g + k = gain then a * b else 0).sum

private def measurements : List (Nat × Nat) :=
  forests.map fun source => (source.length, (realization source).length - source.length)

/-- All 81 possible exponent pairs for this eight-edge graph agree with the
square of the single-cycle polynomial. -/
theorem twoSquares_jointProfile :
    (List.range 9).all (fun size => (List.range 9).all (fun gain =>
      measurements.count (size, gain) == productCoefficient size gain)) = true := by
  native_decide

end CoffeeAudit.Cactus
