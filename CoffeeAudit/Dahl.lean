import Std

namespace CoffeeAudit.Dahl

/-- Splitting a column's selected rows across capacities `left` and `right`
changes the Hall bound exactly in the partially saturated case. -/
theorem min_split_iff (s left right : Nat) :
    min s (left + right) = min s left + min s right ↔
      s = 0 ∨ left = 0 ∨ right = 0 ∨ left + right ≤ s := by
  omega

/-- A single hole in a tridiagonal row set can interact only through the
middle column. That column matters exactly for `1 ≤ s < 2*k` when `k > 0`. -/
theorem one_hole_split_iff (s k : Nat) (positive : 0 < k) :
    min s (k + k) = min s k + min s k ↔ s = 0 ∨ k + k ≤ s := by
  rw [min_split_iff]
  omega

/-- For capacities two, the interacting column sums are 1, 2 and 3. -/
theorem ternary_hole (s : Nat) :
    min s 4 ≠ min s 2 + min s 2 ↔ s = 1 ∨ s = 2 ∨ s = 3 := by
  omega

def splitBounds : List (Nat × Nat × Nat) → Nat × Nat × Nat
  | [] => (0, 0, 0)
  | (s, a, b) :: columns =>
    let (union, left, right) := splitBounds columns
    (min s (a + b) + union, min s a + left, min s b + right)

/-- If each column's rank is additive, summing over columns preserves it. -/
theorem splitBounds_add (columns : List (Nat × Nat × Nat))
    (h : ∀ t ∈ columns, t.1 = 0 ∨ t.2.1 = 0 ∨ t.2.2 = 0 ∨
      t.2.1 + t.2.2 ≤ t.1) :
    (splitBounds columns).1 = (splitBounds columns).2.1 + (splitBounds columns).2.2 := by
  induction columns with
  | nil => rfl
  | cons head columns ih =>
    obtain ⟨s, a, b⟩ := head
    have hHead := (min_split_iff s a b).2 (h (s, a, b) (by simp))
    have hTail := ih (fun t ht => h t (by simp [ht]))
    rcases hTotals : splitBounds columns with ⟨union, left, right⟩
    simp [splitBounds, hTotals] at *
    omega

/-- Eliminate an integer predecessor in the tridiagonal interval algorithm. -/
theorem interval_step (previousLower previousUpper pairLower pairUpper next : Int)
    (previousNonempty : previousLower ≤ previousUpper)
    (pairNonempty : pairLower ≤ pairUpper) :
    (∃ previous : Int, previousLower ≤ previous ∧ previous ≤ previousUpper ∧
      pairLower ≤ previous + next ∧ previous + next ≤ pairUpper) ↔
    pairLower - previousUpper ≤ next ∧ next ≤ pairUpper - previousLower := by
  constructor
  · intro ⟨previous, hpLow, hpHigh, hsLow, hsHigh⟩
    omega
  · intro ⟨hLow, hHigh⟩
    refine ⟨max previousLower (pairLower - next), ?_⟩
    omega

/-- Diagonal and lower-band entries recovered from the upper band and the
prefix differences give exactly the requested row and column sums. -/
theorem reconstructed_sums (r s left right diffLeft diffRight : Int)
    (hDiff : diffRight = diffLeft + r - s) :
    let d := r + diffLeft - left - right
    let belowLeft := left - diffLeft
    let belowRight := right - diffRight
    belowLeft + d + right = r ∧ left + d + belowRight = s := by
  dsimp
  omega

inductive ExchangePath {α : Type} (edge : α → α → Prop) : α → α → Prop
  | nil (a : α) : ExchangePath edge a a
  | cons {a b c : α} : edge a b → ExchangePath edge b c → ExchangePath edge a c

theorem predecessor_closed_along_path {α : Type} {edge : α → α → Prop}
    (cut : α → Prop) (closed : ∀ a b, edge a b → cut b → cut a)
    {a b} (path : ExchangePath edge a b) (targetInside : cut b) : cut a := by
  induction path with
  | nil => exact targetInside
  | cons step _ ih => exact closed _ _ step (ih targetInside)

/-- In the indispensable-cut construction, every selected row reaches `b`
and `a` reaches every unselected row. A feasible margin tight on `J` makes
`J` predecessor-closed for every available exchange. -/
theorem unique_predecessor_closed_cut {α : Type} {edge : α → α → Prop}
    (chosen other : α → Prop) (a b : α)
    (towardsB : ∀ i, chosen i → ExchangePath edge i b)
    (fromA : ∀ i, ¬chosen i → ExchangePath edge a i)
    (closed : ∀ i j, edge i j → other j → other i)
    (hasB : other b) (missingA : ¬other a) : ∀ i, chosen i ↔ other i := by
  intro i
  constructor
  · intro inside
    exact predecessor_closed_along_path other closed (towardsB i inside) hasB
  · intro inside
    apply Classical.byContradiction
    intro outside
    exact missingA (predecessor_closed_along_path other closed (fromA i outside) inside)

/-- Twice the lost interval count covers all singleton sides that can become
nontrivial when there are `d` fixed internal columns among `t` columns. -/
theorem lost_intervals_cover_singletons (t d : Nat) (long : 8 ≤ t)
    (hasDefect : 1 ≤ d) (within : d ≤ t) :
    6 * d + 8 ≤ d * (2 * t - d - 1) := by
  by_cases large : 8 ≤ d
  · have hFactor : 7 ≤ 2 * t - d - 1 := by omega
    have hProduct := Nat.mul_le_mul_left d hFactor
    omega
  · have cases : d = 1 ∨ d = 2 ∨ d = 3 ∨ d = 4 ∨ d = 5 ∨ d = 6 ∨ d = 7 := by omega
    rcases cases with h | h | h | h | h | h | h <;> subst d <;> omega

/-- For capacity at least two, the two types of singleton accounting are
enough from six rows onward. The five-row edge case uses the sign pattern. -/
theorem lost_intervals_cover_ternary_singletons (n d : Nat) (long : 6 ≤ n)
    (within : d ≤ n - 2) :
    2 * min (2 * d + 4) (2 * n - d) ≤ d * (2 * (n - 2) - d - 1) + 8 := by
  by_cases extraRow : 7 ≤ n
  · have hFactor : 4 ≤ 2 * (n - 2) - d - 1 := by omega
    have hProduct := Nat.mul_le_mul_left d hFactor
    omega
  · have n6 : n = 6 := by omega
    subst n
    have cases : d = 0 ∨ d = 1 ∨ d = 2 ∨ d = 3 ∨ d = 4 := by omega
    rcases cases with h | h | h | h | h <;> subst d <;> decide

def allowed (band i j : Nat) : Bool := decide (i ≤ j + band ∧ j ≤ i + band)

def selectedSum (cut : Nat) (values : List Nat) : Nat :=
  ((values.enum.filter fun pair => cut.testBit pair.1).map Prod.snd).sum

def marginBound (band capacity length i : Nat) : Nat :=
  capacity * ((List.range length).filter (allowed band i)).length

def cutBound (band capacity cut : Nat) (columns : List Nat) : Nat :=
  (columns.enum.map fun (j, s) =>
    min s (capacity * ((List.range columns.length).filter
      (fun i => cut.testBit i && allowed band i j)).length)).sum

def passes (band capacity cut : Nat) (rows columns : List Nat) : Bool :=
  decide (selectedSum cut rows ≤ cutBound band capacity cut columns)

def passesAll (band capacity : Nat) (cuts rows columns : List Nat) : Bool :=
  cuts.all (fun cut => passes band capacity cut rows columns)

def allCuts (columns : List Nat) : List Nat := List.range (2 ^ columns.length)

def boxed : List Nat → List (List Nat)
  | [] => [[]]
  | bound :: bounds =>
    (List.range (bound + 1)).flatMap fun entry => (boxed bounds).map (entry :: ·)

def boxedOfTotal (band capacity : Nat) (columns : List Nat) : List (List Nat) :=
  let bounds := (List.range columns.length).map (marginBound band capacity columns.length)
  (boxed bounds).filter (fun rows => decide (rows.sum = columns.sum))

def dahlColumns : List Nat := [1, 2, 1, 2]

def fourCuts : List Nat := [7, 10, 11, 12]

/-- The four displayed inequalities suffice among box-and-total candidates. -/
theorem dahl_four_cuts_suffice :
    (boxedOfTotal 1 1 dahlColumns).all
      (fun rows => passesAll 1 1 fourCuts rows dahlColumns ==
        passesAll 1 1 (allCuts dahlColumns) rows dahlColumns) = true := by decide

def violatedCuts (band capacity : Nat) (rows columns : List Nat) : List Nat :=
  (allCuts columns).filter (fun cut => !(passes band capacity cut rows columns))

/-- Each inequality is indispensable, even if all the others are checked. -/
theorem dahl_four_forced_cuts :
    [(7, [1, 2, 3, 0]), (10, [0, 3, 1, 2]), (11, [2, 2, 0, 2]), (12, [0, 1, 3, 2])].all
      (fun (cut, rows) => (boxedOfTotal 1 1 dahlColumns).contains rows &&
        violatedCuts 1 1 rows dahlColumns == [cut]) = true := by decide

theorem dahl_example_bound : cutBound 1 1 10 dahlColumns = 4 := by decide

/-- A ternary tridiagonal example forces a one-hole cut whose middle column
has sum three. -/
theorem ternary_requires_three :
    (boxedOfTotal 1 2 [0, 3, 3]).contains [2, 0, 4] = true ∧
      violatedCuts 1 2 [2, 0, 4] [0, 3, 3] = [5] := by decide

/-- A five-diagonal example forces a cut with three consecutive missing rows. -/
theorem pentadiagonal_requires_three_holes :
    (boxedOfTotal 2 1 [0, 0, 1, 2, 0]).contains [1, 0, 0, 0, 2] = true ∧
      violatedCuts 2 1 [1, 0, 0, 0, 2] [0, 0, 1, 2, 0] = [17] := by decide

/-- On four rows the only violated five-diagonal cut skips two rows.
Masks 9 and 17 select the two end rows at sizes four and five respectively. -/
theorem pentadiagonal_requires_two_holes :
    (boxedOfTotal 2 1 [0, 0, 1, 2]).contains [1, 0, 0, 2] = true ∧
      violatedCuts 2 1 [1, 0, 0, 2] [0, 0, 1, 2] = [9] := by decide

/-- In the binary tridiagonal model successive selected rows are adjacent,
or have one intervening row whose corresponding column sum is one. -/
def binaryQuasiInterval (columns : List Nat) (cut : Nat) : Bool :=
  let rows := (List.range columns.length).filter cut.testBit
  (rows.zip rows.tail).all fun (i, j) =>
    j == i + 1 || (j == i + 2 && columns[i + 1]? == some 1)

/-- With a single unit in the middle column, the unique adequate single cut
has mask 17. Among quasi-intervals two cuts (masks 1 and 16) suffice. -/
theorem quasi_intervals_can_cost_an_extra_cut :
    let columns := [0, 0, 1, 0, 0]
    let rows := boxedOfTotal 1 1 columns
    let complete := allCuts columns
    let adequate := fun cuts => rows.all fun r =>
      passesAll 1 1 cuts r columns == passesAll 1 1 complete r columns
    adequate [] = false ∧
      complete.filter (fun cut => adequate [cut]) = [17] ∧
      binaryQuasiInterval columns 17 = false ∧
      [1, 16].all (binaryQuasiInterval columns) = true ∧
      adequate [1, 16] = true := by decide

def fibonacci : Nat → Nat
  | 0 => 0
  | 1 => 1
  | n + 2 => fibonacci (n + 1) + fibonacci n

/-- Count nonempty spans with a fixed right endpoint. A span of length L
admits F(L) arrangements of isolated holes when every interior column sum is 1. -/
def endingAt : Nat → Nat
  | 0 => 0
  | n + 1 => endingAt n + fibonacci (n + 1)

def nonemptySpans : Nat → Nat
  | 0 => 0
  | n + 1 => nonemptySpans n + endingAt (n + 1)

theorem endingAt_formula (n : Nat) : endingAt n + 1 = fibonacci (n + 2) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change endingAt n + fibonacci (n + 1) + 1 = fibonacci (n + 2) + fibonacci (n + 1)
    omega

theorem nonemptySpans_formula (n : Nat) :
    nonemptySpans n + n + 3 = fibonacci (n + 4) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    change nonemptySpans n + endingAt (n + 1) + (n + 1) + 3 =
      fibonacci (n + 4) + fibonacci (n + 3)
    have hEnd : endingAt (n + 1) + 1 = fibonacci (n + 3) := endingAt_formula (n + 1)
    omega

theorem nonemptySpans_small_masks :
    (List.range 7).all (fun n =>
      let columns := List.replicate n 1
      ((allCuts columns).filter (fun cut => cut != 0 && binaryQuasiInterval columns cut)).length
        == nonemptySpans n) = true := by decide

end CoffeeAudit.Dahl
