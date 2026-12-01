import Std

/-! Coordinate identities used in the original hypotheses and the audit. -/

namespace CoffeeAudit

def chosenDegree : List Bool → Nat
  | [] => 0
  | chosen :: edges => (if chosen then 1 else 0) + chosenDegree edges

def leftIndegree (edges : List Bool) : Nat := chosenDegree (edges.map not)
def rightIndegree (edges : List Bool) : Nat := chosenDegree edges

/-- At a left vertex, orienting selected edges to the right and unselected
    edges to the left complements the selected degree. -/
theorem selected_add_left_indegree (edges : List Bool) :
    chosenDegree edges + leftIndegree edges = edges.length := by
  induction edges with
  | nil => rfl
  | cons chosen edges ih =>
    cases chosen <;> simp [chosenDegree, leftIndegree] at ih ⊢ <;> omega

theorem left_indegree_eq_degree_sub (edges : List Bool) :
    leftIndegree edges = edges.length - chosenDegree edges := by
  have := selected_add_left_indegree edges
  omega

/-- At a right vertex the incoming edges are exactly the selected edges. -/
theorem right_indegree_eq_selected (edges : List Bool) :
    rightIndegree edges = chosenDegree edges := rfl

theorem complementary_coordinate_injective {degree x y : Nat}
    (hx : x ≤ degree) (hy : y ≤ degree)
    (same : degree - x = degree - y) : x = y := by
  omega

theorem selected_degree_le_length (edges : List Bool) : chosenDegree edges ≤ edges.length := by
  have := selected_add_left_indegree edges
  omega

private theorem chosen_replicate (n : Nat) (chosen : Bool) :
    chosenDegree (List.replicate n chosen) = if chosen then n else 0 := by
  induction n with
  | zero => cases chosen <;> rfl
  | succ n ih =>
    cases chosen <;> simp [List.replicate_succ, chosenDegree] at ih ⊢ <;> omega

private theorem chosen_append (left right : List Bool) :
    chosenDegree (left ++ right) = chosenDegree left + chosenDegree right := by
  induction left with
  | nil => simp [chosenDegree]
  | cons chosen left ih => simp [chosenDegree, ih, Nat.add_assoc]

/-- Any integer entry from 0 to k is realized by a subset of k labelled copies. -/
theorem chosen_copies_iff (k m : Nat) :
    (∃ bits : List Bool, bits.length = k ∧ chosenDegree bits = m) ↔ m ≤ k := by
  constructor
  · rintro ⟨bits, size, rfl⟩
    simpa [size] using selected_degree_le_length bits
  · intro hm
    refine ⟨List.replicate m true ++ List.replicate (k - m) false, ?_, ?_⟩
    · simp
      omega
    · rw [chosen_append, chosen_replicate, chosen_replicate]
      simp

def shiftValues (q : Int) (xs : List Int) : List Int := xs.map (· + q)

/-- Every fixed row or column gains its number of available entries times q. -/
theorem sum_shift_values (q : Int) (xs : List Int) :
    (shiftValues q xs).sum = xs.sum + (xs.length : Int) * q := by
  induction xs with
  | nil => simp [shiftValues]
  | cons x xs ih =>
    simp only [shiftValues, List.map_cons, List.sum_cons, List.length_cons] at ih ⊢
    rw [ih, Int.natCast_add, Int.add_mul]
    change x + q + (xs.sum + (xs.length : Int) * q) =
      x + xs.sum + ((xs.length : Int) * q + 1 * q)
    rw [Int.one_mul]
    omega

def shiftDegrees {V : Type} (b x : V → Int) : V → Int := fun i => x i + b i

def projection {V : Type} (b : V → Int) (pivot : V) (x : V → Int) : V → Int :=
  fun i => b pivot * x i - x pivot * b i

/-- Polynomial coordinates for projection along the line of an incidence vector. -/
theorem projection_invariant {V : Type} (b : V → Int) (pivot : V) (x : V → Int) :
    projection b pivot (shiftDegrees b x) = projection b pivot x := by
  funext i
  simp only [projection, shiftDegrees, Int.mul_add, Int.add_mul]
  omega

theorem pivot_increases {V : Type} (b x : V → Int) (pivot : V)
    (positive : 0 < b pivot) : x pivot < shiftDegrees b x pivot := by
  simp only [shiftDegrees]
  omega

/-- The vertex equations on an odd cycle force every edge coefficient to
    be zero. The sequence includes the initial coefficient again at its end. -/
theorem odd_cycle_coefficients_zero (a : Nat → Int) (k : Nat)
    (alternates : ∀ i < 2 * k + 1, a (i + 1) = -a i)
    (closes : a (2 * k + 1) = a 0) :
    ∀ i ≤ 2 * k + 1, a i = 0 := by
  have evenPosition (j : Nat) (bound : j ≤ k) : a (2 * j) = a 0 := by
    induction j with
    | zero => rfl
    | succ j ih =>
      have h₁ := alternates (2 * j) (by omega)
      have h₂ := alternates (2 * j + 1) (by omega)
      have index : 2 * (j + 1) = (2 * j + 1) + 1 := by omega
      rw [index, h₂, h₁, Int.neg_neg, ih (by omega)]
  have hlast := alternates (2 * k) (by omega)
  have zero : a 0 = 0 := by
    rw [evenPosition k (by omega), closes] at hlast
    omega
  intro i bound
  induction i with
  | zero => exact zero
  | succ i ih =>
    rw [alternates i (by omega), ih (by omega)]
    rfl

end CoffeeAudit
