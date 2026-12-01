import CoffeeAudit.Examples

/-! A row of a Ferrers graph can attach to at most one column in each
existing component. These lemmas count the local list of legal choices.
-/

namespace CoffeeAudit.Ferrers

def attachments {α : Type} : List (List α) → List (List α)
  | [] => [[]]
  | component :: rest =>
    let tail := attachments rest
    tail ++ component.flatMap (fun column => tail.map (column :: ·))

def attachmentProduct {α : Type} : List (List α) → Nat
  | [] => 1
  | component :: rest => (component.length + 1) * attachmentProduct rest

private theorem flatMap_constant_length {α β : Type} (f : α → List β)
    (xs : List α) (m : Nat) (size : ∀ a, (f a).length = m) :
    (xs.flatMap f).length = xs.length * m := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    simp [List.flatMap_cons, size, ih, Nat.add_mul, Nat.add_comm]

/-- Every component independently offers an omission or one of its columns. -/
theorem attachments_count {α : Type} (components : List (List α)) :
    (attachments components).length = attachmentProduct components := by
  induction components with
  | nil => rfl
  | cons component rest ih =>
    simp only [attachments, attachmentProduct, List.length_append]
    rw [flatMap_constant_length _ _ (attachments rest).length (by simp), ih]
    simp [Nat.add_mul, Nat.add_comm]

def supportEdges (n : Nat) (supported : Nat → Nat → Bool) : List Examples.Edge :=
  (List.range n).flatMap (fun i => (List.range n).filterMap
    (fun j => if supported i j then some (i, n + j) else none))

def upperEdges (n : Nat) : List Examples.Edge := supportEdges n (fun i j => i ≤ j)

def northEdges (n : Nat) : List Examples.Edge :=
  supportEdges n (fun i j => i ≤ j && i + j < n)

theorem triangular_small :
    ([1, 2, 3, 4].map (fun n => Examples.forestCount (2 * n) (upperEdges n))) =
    [2, 8, 60, 776] := by native_decide

theorem northern_small :
    ([1, 2, 3, 4, 5, 6].map (fun n => Examples.forestCount (2 * n) (northEdges n))) =
    [2, 4, 16, 60, 432, 2712] := by native_decide

end CoffeeAudit.Ferrers
