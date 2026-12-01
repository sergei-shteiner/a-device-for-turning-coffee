import CoffeeAudit.Bands

/-! Weighted four- and five-diagonal transfer identities. All matrix entries are
obtained by enumerating the choices of new edges. Polynomial identities are
checked coefficient by coefficient; specialization then gives every integral
edge weight at once. -/

namespace CoffeeAudit.YearTwo
open CoffeeAudit.Bands

/-- Coefficients in increasing degree. Arithmetic trims trailing zeros. -/
abbrev Poly := List Int

def value (q : Int) : Poly → Int
  | [] => 0
  | a :: tail => a + q * value q tail

private def attach (a : Int) (tail : Poly) : Poly :=
  if a = 0 ∧ tail = [] then [] else a :: tail

private theorem value_attach (q a : Int) (tail : Poly) :
    value q (attach a tail) = a + q * value q tail := by
  unfold attach
  split
  next h => simp [h.1, h.2, value]
  next => rfl

private def plus : Poly → Poly → Poly
  | [], ys => ys
  | x :: xs, [] => x :: xs
  | x :: xs, y :: ys => attach (x + y) (plus xs ys)

private theorem value_plus (q : Int) (xs ys : Poly) :
    value q (plus xs ys) = value q xs + value q ys := by
  induction xs generalizing ys with
  | nil => simp [plus, value]
  | cons x xs ih =>
    cases ys with
    | nil => simp [plus, value]
    | cons y ys => simp only [plus, value_attach, value, ih, Int.mul_add]; omega

private def scale (c : Int) : Poly → Poly
  | [] => []
  | a :: xs => attach (c * a) (scale c xs)

private theorem value_scale (q c : Int) (xs : Poly) :
    value q (scale c xs) = c * value q xs := by
  induction xs with
  | nil => simp [value, scale]
  | cons a xs ih => simp only [scale, value_attach, ih, value, Int.mul_add]; ac_rfl

private def times : Poly → Poly → Poly
  | [], _ => []
  | a :: xs, ys => plus (scale a ys) (attach 0 (times xs ys))

private theorem value_times (q : Int) (xs ys : Poly) :
    value q (times xs ys) = value q xs * value q ys := by
  induction xs with
  | nil => simp [times, value]
  | cons a xs ih =>
    simp only [times, value_plus, value_scale, value_attach, Int.zero_add, ih, value, Int.add_mul]
    ac_rfl

/-- Build q^a (1+q)^b times the residual polynomial. -/
private def term (a b : Nat) (residual : Poly) : Poly :=
  Nat.repeat (attach 0) a (Nat.repeat (times [1, 1]) b residual)

def fourCoefficients : List Poly := [term 0 0 [1,4,9], term 2 0 [-3,-8,-6],
  term 4 1 [2,6], term 4 2 [-1,-6,-9], term 6 4 [1]]

def fiveCoefficients : List Poly := [term 0 0 [1,5,15], term 2 0 [-3,-2,10],
  term 2 0 [-2,-23,-105,-222,-165], term 4 0 [4,24,27,-42,-85],
  term 4 0 [1,19,144,563,1221,1428,648], term 6 1 [-2,-25,-106,-218,-200,-85],
  term 7 2 [-1,-14,-79,-229,-332,-165], term 9 3 [1,8,31,38,10],
  term 11 5 [1,8,15], term 13 7 [-1]]

private def partitions : Nat → List (Array Nat)
  | 0 => [#[]]
  | n + 1 => (partitions n).flatMap fun old =>
    let next := old.foldl (fun bound label => max bound (label + 1)) 0
    (List.range (next + 1)).map fun label => old.push label

private def edgeChoices (accept : Array Nat → Bool) : List (Nat × Nat) → Array Nat → Poly
  | [], p => if accept p then [1] else []
  | (r, c) :: tail, p =>
    let skip := edgeChoices accept tail p
    let a := p[r]!
    let b := p[c]!
    if a = b then skip else plus skip (attach 0 (edgeChoices accept tail
      (p.map fun label => if label = b then a else label)))

private def sameConnectivity (p target : Array Nat) (kept : List Nat) : Bool :=
  (List.range kept.length).all fun i => (List.range kept.length).all fun j =>
    (p[kept[i]!]! == p[kept[j]!]!) == (target[i]! == target[j]!)

private structure Packed (α : Type) (n : Nat) where
  entries : Array α
  size_eq : entries.size = n

private def pack {α : Type} {n : Nat} (f : Fin n → α) : Packed α n :=
  ⟨Array.ofFn f, Array.size_ofFn f⟩

private def atIndex {α : Type} {n : Nat} (v : Packed α n) (i : Fin n) : α :=
  v.entries[i.val]'(by rw [v.size_eq]; exact i.isLt)

private theorem at_pack {α : Type} {n : Nat} (f : Fin n → α) (i : Fin n) :
    atIndex (pack f) i = f i := by simp [atIndex, pack]

private abbrev PolyMatrix (n : Nat) := Packed (Packed Poly n) n

private def transition (n width : Nat) (edges : List (Nat × Nat)) (kept : List Nat) : PolyMatrix n :=
  let states := (partitions width).toArray
  pack fun i => pack fun j => edgeChoices (fun p => sameConnectivity p states[j.val]! kept)
    edges (states[i.val]! ++ #[width, width + 1])

private def four : PolyMatrix 5 := transition 5 3 [(0,4),(1,4),(3,2),(3,4)] [1,3,4]
private def five : PolyMatrix 15 := transition 15 4 [(0,5),(2,5),(4,1),(4,3),(4,5)] [2,3,4,5]

private def specialize {n : Nat} (q : Int) (m : PolyMatrix n) : Transfer n :=
  fun i j => value q (atIndex (atIndex m i) j)

private def sumPoly : (n : Nat) → (Fin n → Poly) → Poly
  | 0, _ => []
  | n + 1, f => plus (f 0) (sumPoly n fun i => f i.succ)

private theorem value_sum (q : Int) (n : Nat) (f : Fin n → Poly) :
    value q (sumPoly n f) = sumFin n (fun i => value q (f i)) := by
  induction n with
  | zero => rfl
  | succ n ih => simp [sumPoly, sumFin, value_plus, ih]

private def iterate {n : Nat} (m : PolyMatrix n) : Nat → Packed Poly n
  | 0 => pack fun _ => [1]
  | k + 1 =>
    let old := iterate m k
    pack fun i => sumPoly n fun j => times (atIndex (atIndex m i) j) (atIndex old j)

private theorem value_iterate {n : Nat} (q : Int) (m : PolyMatrix n) (k : Nat) (i : Fin n) :
    value q (atIndex (iterate m k) i) = pow (specialize q m) k (fun _ => 1) i := by
  induction k generalizing i with
  | zero => simp [iterate, at_pack, value, pow]
  | succ k ih => simp [iterate, at_pack, value_sum, value_times, ih, pow, act, observe, specialize]

private def combinePoly (f : Nat → Poly) : List Poly → Poly
  | [] => []
  | c :: tail => plus (times c (f tail.length)) (combinePoly f tail)

private theorem value_combine (q : Int) (f : Nat → Poly) (cs : List Poly) :
    value q (combinePoly f cs) = evaluate (fun j => value q (f j)) (cs.map (value q)) := by
  induction cs with
  | nil => rfl
  | cons c tail ih => simp [combinePoly, value_plus, value_times, evaluate, ih]

private def Certificate {n : Nat} (m : PolyMatrix n) (cs : List Poly) : Prop :=
  ∀ i : Fin n, atIndex (iterate m cs.length) i = combinePoly (fun j => atIndex (iterate m j) i) cs

private theorem fourCertificate : Certificate four fourCoefficients := by unfold Certificate; native_decide
private theorem fiveCertificate : Certificate five fiveCoefficients := by unfold Certificate; native_decide

private theorem recurrence {n : Nat} (m : PolyMatrix n) (cs : List Poly) (h : Certificate m cs)
    (q : Int) (u : Vec n) (t : Nat) :
    observe u (pow (specialize q m) (t + cs.length) (fun _ => 1)) =
      evaluate (fun i => observe u (pow (specialize q m) (t + i) (fun _ => 1))) (cs.map (value q)) := by
  have identity : pow (specialize q m) (cs.map (value q)).length (fun _ => 1) =
      combination (cs.map (value q)) (fun k => pow (specialize q m) k (fun _ => 1)) := by
    funext i
    have hi := congrArg (value q) (h i)
    simpa only [List.length_map, value_iterate, value_combine, combination] using hi
  simpa only [List.length_map] using
    recurrence_of_vector_identity (specialize q m) u (fun _ => 1) (cs.map (value q)) identity t

/-- Weighted continuation counts for an arbitrary distribution of starting states. -/
def fourTail (q : Int) (u : Vec 5) (t : Nat) : Int := observe u (pow (specialize q four) t (fun _ => 1))
def fiveTail (q : Int) (u : Vec 15) (t : Nat) : Int := observe u (pow (specialize q five) t (fun _ => 1))

theorem fourWeightedRecurrence (q : Int) (u : Vec 5) (t : Nat) :
    fourTail q u (t + 5) = evaluate (fun i => fourTail q u (t + i)) (fourCoefficients.map (value q)) :=
  recurrence four fourCoefficients fourCertificate q u t

theorem fiveWeightedRecurrence (q : Int) (u : Vec 15) (t : Nat) :
    fiveTail q u (t + 10) = evaluate (fun i => fiveTail q u (t + i)) (fiveCoefficients.map (value q)) :=
  recurrence five fiveCoefficients fiveCertificate q u t

end CoffeeAudit.YearTwo
