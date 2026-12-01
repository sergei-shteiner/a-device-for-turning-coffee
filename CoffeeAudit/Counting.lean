import CoffeeAudit.Margins

/-!
Finite counting lemmas for the graph-degree audit.

Lists without duplicates represent finite sets. The quotient map for an
edge can be supplied as any invariant of translation by that edge.
-/

namespace CoffeeAudit

theorem length_le_of_nodup_subset {α : Type} [DecidableEq α]
    {xs ys : List α} (distinct : xs.Nodup)
    (included : ∀ a ∈ xs, a ∈ ys) : xs.length ≤ ys.length := by
  induction xs generalizing ys with
  | nil => simp
  | cons a xs ih =>
    have notInTail : a ∉ xs := (List.nodup_cons.mp distinct).1
    have inYs : a ∈ ys := included a (List.mem_cons_self _ _)
    have tailIncluded : ∀ b ∈ xs, b ∈ ys.erase a := by
      intro b inTail
      have different : b ≠ a := by
        intro same
        exact notInTail (same ▸ inTail)
      exact (List.mem_erase_of_ne different).2 (included b (List.mem_cons_of_mem _ inTail))
    have bound := ih (List.nodup_cons.mp distinct).2 tailIncluded
    rw [List.length_erase_of_mem inYs] at bound
    have hl : 0 < ys.length := by
      cases ys with
      | nil => simp at inYs
      | cons => simp
    simp only [List.length_cons]
    omega

theorem lengths_of_complementary_filters {α : Type} (p : α → Bool) (xs : List α) :
    (xs.filter p).length + (xs.filter (fun x => !p x)).length = xs.length := by
  induction xs with
  | nil => rfl
  | cons x xs ih =>
    cases h : p x <;> simp [h] <;> omega

private theorem exists_max_in_fiber {α β : Type} [DecidableEq β]
    (q : α → β) (height : α → Int) (xs : List α) (p : β)
    (inhabited : ∃ x ∈ xs, q x = p) :
    ∃ x ∈ xs, q x = p ∧ ∀ y ∈ xs, q y = p → height y ≤ height x := by
  induction xs with
  | nil => simp at inhabited
  | cons a xs ih =>
    by_cases hasTail : ∃ x ∈ xs, q x = p
    · obtain ⟨m, hm, hmp, maximal⟩ := ih hasTail
      by_cases replace : q a = p ∧ height m ≤ height a
      · refine ⟨a, List.mem_cons_self _ _, replace.1, ?_⟩
        intro y hy hyq
        rcases List.mem_cons.mp hy with rfl | hy
        · omega
        · have := maximal y hy hyq
          omega
      · refine ⟨m, List.mem_cons_of_mem _ hm, hmp, ?_⟩
        intro y hy hyq
        rcases List.mem_cons.mp hy with rfl | hy
        · have invalid : ¬ height m ≤ height y := fun h => replace ⟨hyq, h⟩
          omega
        · exact maximal y hy hyq
    · obtain ⟨w, hw, hwq⟩ := inhabited
      have haq : q a = p := by
        rcases List.mem_cons.mp hw with rfl | hw
        · exact hwq
        · exact False.elim (hasTail ⟨w, hw, hwq⟩)
      refine ⟨a, List.mem_cons_self _ _, haq, ?_⟩
      intro y hy hyq
      rcases List.mem_cons.mp hy with rfl | hy
      · omega
      · exact False.elim (hasTail ⟨y, hy, hyq⟩)

/-- Every occupied fiber contributes a fresh point after an increasing shift
    that preserves the fiber. This is the counting step of the gap proof. -/
theorem length_add_fibers_le_after_shift {α β : Type}
    [DecidableEq α] [DecidableEq β] (q : α → β) (height : α → Int)
    (step : α → α) (old next : List α) (fibers : List β)
    (oldDistinct : old.Nodup) (fibersDistinct : fibers.Nodup)
    (oldIncluded : ∀ x ∈ old, x ∈ next)
    (shiftIncluded : ∀ x ∈ old, step x ∈ next)
    (occupied : ∀ p ∈ fibers, ∃ x ∈ old, q x = p)
    (preservesFiber : ∀ x, q (step x) = q x)
    (increasesHeight : ∀ x, height x < height (step x)) :
    old.length + fibers.length ≤ next.length := by
  let retained := next.filter (fun x => decide (x ∈ old))
  let fresh := next.filter (fun x => !decide (x ∈ old))
  have retainedBound : old.length ≤ retained.length := by
    apply length_le_of_nodup_subset oldDistinct
    intro x hx
    exact List.mem_filter.mpr ⟨oldIncluded x hx, by simp [hx]⟩
  have freshBound : fibers.length ≤ fresh.length := by
    suffices h : fibers.length ≤ (fresh.map q).length by simpa using h
    apply length_le_of_nodup_subset fibersDistinct
    intro p hp
    obtain ⟨x, hx, hxq, maximal⟩ := exists_max_in_fiber q height old p (occupied p hp)
    have hstep : q (step x) = p := (preservesFiber x).trans hxq
    have freshStep : step x ∉ old := by
      intro included
      have := maximal (step x) included hstep
      have := increasesHeight x
      omega
    exact List.mem_map.mpr ⟨step x, List.mem_filter.mpr
      ⟨shiftIncluded x hx, by simp [freshStep]⟩, hstep⟩
  have split : retained.length + fresh.length = next.length :=
    lengths_of_complementary_filters (fun x => decide (x ∈ old)) next
  omega

/-- Transfer a lower bound for the new independent sets in the quotient to
    monotonicity of the cardinality gap. -/
theorem gap_monotone_of_quotient {old new fibers oldForests newForests : Nat}
    (growth : old + fibers ≤ new)
    (forestGrowth : newForests ≤ oldForests + fibers) :
    (old : Int) - oldForests ≤ (new : Int) - newForests := by
  omega

/-- Integer-coordinate form of the edge-addition argument. The only
    graph-specific hypothesis is the bound on forest growth in the quotient. -/
theorem integer_degree_gap_monotone {V : Type} [DecidableEq (V → Int)]
    (b : V → Int) (pivot : V) (positive : 0 < b pivot)
    (old next quotient : List (V → Int)) (oldForests newForests : Nat)
    (oldDistinct : old.Nodup) (quotientDistinct : quotient.Nodup)
    (oldIncluded : ∀ x ∈ old, x ∈ next)
    (shiftIncluded : ∀ x ∈ old, shiftDegrees b x ∈ next)
    (occupied : ∀ p ∈ quotient, ∃ x ∈ old, projection b pivot x = p)
    (forestGrowth : newForests ≤ oldForests + quotient.length) :
    (old.length : Int) - oldForests ≤ (next.length : Int) - newForests := by
  have growth := length_add_fibers_le_after_shift (projection b pivot)
    (fun x => x pivot) (shiftDegrees b) old next quotient
    oldDistinct quotientDistinct oldIncluded shiftIncluded occupied
    (projection_invariant b pivot) (fun x => pivot_increases b x pivot positive)
  exact gap_monotone_of_quotient growth forestGrowth

end CoffeeAudit
