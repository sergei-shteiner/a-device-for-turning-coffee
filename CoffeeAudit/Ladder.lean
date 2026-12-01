import Std

/-! Normalization of the forest recurrence for a two-row ladder.
Index zero denotes width one for forests and width two for trees.
-/

namespace CoffeeAudit.Ladder

def forests : Nat → Int
  | 0 => 2
  | 1 => 15
  | n + 2 => 8 * forests (n + 1) - 4 * forests n

def trees : Nat → Int
  | 0 => 4
  | 1 => 15
  | n + 2 => 4 * trees (n + 1) - trees n

private theorem recurrence_scaling (c x y : Int) :
    8 * (c * 2 * x) - 4 * (c * y) = c * 2 * 2 * (4 * x - y) := by
  rw [Int.mul_sub]
  have left : 8 * (c * 2 * x) = c * 2 * 2 * (4 * x) := calc
    8 * (c * 2 * x) = c * x * (8 * 2) := by ac_rfl
    _ = c * x * (2 * 2 * 4) := rfl
    _ = c * 2 * 2 * (4 * x) := by ac_rfl
  have right : 4 * (c * y) = c * 2 * 2 * y := calc
    4 * (c * y) = c * y * 4 := by ac_rfl
    _ = c * y * (2 * 2) := rfl
    _ = c * 2 * 2 * y := by ac_rfl
  rw [left, right]

/-- (2 F_{j+1}=2^j T_{j+2}), stated without rational powers. -/
theorem normalization : (n : Nat) → 2 * forests n = (2 : Int) ^ n * trees n
  | 0 => by decide
  | 1 => by decide
  | n + 2 => by
    have previous := normalization (n + 1)
    have before := normalization n
    calc
      2 * forests (n + 2) = 8 * (2 * forests (n + 1)) - 4 * (2 * forests n) := by
        rw [forests]
        omega
      _ = 8 * ((2 : Int) ^ (n + 1) * trees (n + 1)) -
          4 * ((2 : Int) ^ n * trees n) := by rw [previous, before]
      _ = (2 : Int) ^ (n + 2) * trees (n + 2) := by
        rw [trees, Int.pow_succ, Int.pow_succ]
        exact recurrence_scaling ((2 : Int) ^ n) (trees (n + 1)) (trees n)

end CoffeeAudit.Ladder
