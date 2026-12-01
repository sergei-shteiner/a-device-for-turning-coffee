import Std

namespace CoffeeAudit.Bands

abbrev Vec (size : Nat) := Fin size → Int
abbrev Transfer (size : Nat) := Fin size → Fin size → Int

def sumFin : (size : Nat) → Vec size → Int
  | 0, _ => 0
  | size + 1, v => v 0 + sumFin size (fun i => v i.succ)

private theorem sumFin_zero (size : Nat) : sumFin size (fun _ => 0) = 0 := by
  induction size with
  | zero => rfl
  | succ size ih => simp [sumFin, ih]

private theorem sumFin_add (size : Nat) (u v : Vec size) :
    sumFin size (fun i => u i + v i) = sumFin size u + sumFin size v := by
  induction size with
  | zero => rfl
  | succ size ih =>
    simp only [sumFin, ih]
    ac_rfl

private theorem sumFin_scale (size : Nat) (c : Int) (v : Vec size) :
    sumFin size (fun i => c * v i) = c * sumFin size v := by
  induction size with
  | zero => simp [sumFin]
  | succ size ih => simp [sumFin, ih, Int.mul_add]

def observe {size : Nat} (u v : Vec size) : Int :=
  sumFin size (fun i => u i * v i)

def act {size : Nat} (matrix : Transfer size) (v : Vec size) : Vec size :=
  fun i => observe (matrix i) v

def pow {size : Nat} (matrix : Transfer size) : Nat → Vec size → Vec size
  | 0, v => v
  | n + 1, v => act matrix (pow matrix n v)

private theorem pow_add {size : Nat} (matrix : Transfer size) (n i : Nat) (v : Vec size) :
    pow matrix n (pow matrix i v) = pow matrix (n + i) v := by
  induction n with
  | zero => simp [pow]
  | succ n ih => simp [pow, Nat.succ_add, ih]

/-- Coefficients from the largest to the smallest shift. -/
def evaluate (f : Nat → Int) : List Int → Int
  | [] => 0
  | c :: tail => c * f tail.length + evaluate f tail

def combination {size : Nat} (coefficients : List Int) (v : Nat → Vec size) : Vec size :=
  fun i => evaluate (fun n => v n i) coefficients

private theorem observe_combination {size : Nat} (u : Vec size) (coefficients : List Int)
    (v : Nat → Vec size) :
    observe u (combination coefficients v) = evaluate (fun n => observe u (v n)) coefficients := by
  induction coefficients with
  | nil => simp [combination, evaluate, observe, sumFin_zero]
  | cons c tail ih =>
    simp only [combination, evaluate, observe] at ih ⊢
    simp only [Int.mul_add, sumFin_add]
    have commute (i : Fin size) : u i * (c * v tail.length i) = c * (u i * v tail.length i) := by
      ac_rfl
    simp only [commute, sumFin_scale, ih]

private theorem act_combination {size : Nat} (matrix : Transfer size) (coefficients : List Int)
    (v : Nat → Vec size) :
    act matrix (combination coefficients v) = combination coefficients (fun n => act matrix (v n)) := by
  funext i
  exact observe_combination (matrix i) coefficients v

private theorem pow_combination {size : Nat} (matrix : Transfer size) (n : Nat)
    (coefficients : List Int) (v : Nat → Vec size) :
    pow matrix n (combination coefficients v) = combination coefficients (fun i => pow matrix n (v i)) := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [pow, ih, act_combination]

/-- A vector identity for one transfer proves the corresponding scalar recurrence
    for every later step and for every linear observation. -/
theorem recurrence_of_vector_identity {size : Nat} (matrix : Transfer size) (u v : Vec size)
    (coefficients : List Int)
    (identity : pow matrix coefficients.length v =
      combination coefficients (fun i => pow matrix i v)) (n : Nat) :
    observe u (pow matrix (n + coefficients.length) v) =
      evaluate (fun i => observe u (pow matrix (n + i) v)) coefficients := by
  have shifted := congrArg (fun w => observe u (pow matrix n w)) identity
  simpa only [pow_combination, observe_combination, pow_add] using shifted

private theorem evaluate_congr (coefficients : List Int) (f g : Nat → Int)
    (agree : ∀ i < coefficients.length, f i = g i) :
    evaluate f coefficients = evaluate g coefficients := by
  induction coefficients with
  | nil => rfl
  | cons c tail ih =>
    rw [evaluate, evaluate, agree tail.length (by simp)]
    rw [ih (fun i hi => agree i (by simp only [List.length_cons]; omega))]

private def partitions : Array (Array Nat) := #[
  #[0, 0, 0, 0], #[0, 0, 0, 1], #[0, 0, 1, 0], #[0, 0, 1, 1], #[0, 0, 1, 2],
  #[0, 1, 0, 0], #[0, 1, 0, 1], #[0, 1, 0, 2], #[0, 1, 1, 0], #[0, 1, 1, 1],
  #[0, 1, 1, 2], #[0, 1, 2, 0], #[0, 1, 2, 1], #[0, 1, 2, 2], #[0, 1, 2, 3]]

private def canonicalPartitions : Nat → List (List Nat)
  | 0 => [[]]
  | n + 1 => (canonicalPartitions n).flatMap fun labels =>
    let next := labels.foldl (fun next label => max next (label + 1)) 0
    (List.range (next + 1)).map fun label => labels ++ [label]

theorem fivePartitionsComplete : partitions = ((canonicalPartitions 4).map List.toArray).toArray := by
  decide

private def samePartition (old : Array Nat) (drop : Nat) (target : Array Nat) : Bool :=
  (List.range 4).all fun i => (List.range 4).all fun j =>
    (old[drop + i]! == old[drop + j]!) == (target[i]! == target[j]!)

/-- Choose edges without forming a cycle, represented by merging distinct blocks. -/
private def countEdgeChoices (accept : Array Nat → Bool) :
    List (Nat × Nat) → Array Nat → Nat
  | [], partition => if accept partition then 1 else 0
  | (r, c) :: rest, partition =>
    let skipped := countEdgeChoices accept rest partition
    let source := partition[r]!
    let target := partition[c]!
    if source == target then skipped
    else skipped + countEdgeChoices accept rest
      (partition.map fun label => if label == target then source else label)

private def transitionEntry (i j : Fin 15) : Int :=
  countEdgeChoices (fun p => samePartition p 2 partitions[j.val]!)
    [(0, 5), (2, 5), (4, 1), (4, 3), (4, 5)] (partitions[i.val]! ++ #[4, 5])

private def firstTwoLayers (j : Fin 15) : Int :=
  countEdgeChoices (fun p => samePartition p 0 partitions[j.val]!)
    [(0, 1), (0, 3), (2, 1), (2, 3)] #[0, 1, 2, 3]

private def matrixEntries : Array (Array Int) := #[
  #[8, 2, 2, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[5, 1, 0, 0, 0, 5, 0, 1, 2, 1, 1, 2, 0, 1, 1],
  #[5, 0, 1, 0, 0, 1, 0, 0, 2, 5, 2, 1, 1, 1, 1],
  #[11, 3, 3, 4, 3, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[4, 0, 0, 0, 0, 4, 0, 0, 3, 4, 3, 3, 0, 4, 3],
  #[10, 2, 4, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[4, 0, 0, 0, 0, 2, 0, 0, 4, 2, 2, 2, 0, 1, 1],
  #[4, 0, 0, 0, 0, 4, 0, 0, 4, 2, 2, 4, 0, 2, 2],
  #[8, 1, 1, 0, 0, 3, 1, 1, 1, 3, 1, 1, 1, 1, 1],
  #[10, 4, 2, 2, 2, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[6, 2, 0, 0, 0, 6, 0, 2, 2, 2, 2, 2, 0, 2, 2],
  #[6, 0, 2, 0, 0, 2, 0, 0, 2, 6, 2, 2, 2, 2, 2],
  #[4, 0, 0, 0, 0, 2, 0, 0, 4, 4, 4, 2, 0, 2, 2],
  #[12, 4, 4, 4, 4, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
  #[4, 0, 0, 0, 0, 4, 0, 0, 4, 4, 4, 4, 0, 4, 4]]

private def initialEntries : Array Int := #[4, 1, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1, 0, 1, 1]

private def powerEntries : Array (Array Int) := #[
  #[1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
  #[14, 20, 20, 24, 28, 20, 18, 24, 24, 20, 28, 28, 24, 28, 32],
  #[244, 426, 426, 454, 664, 364, 404, 560, 478, 364, 612, 612, 560, 536, 776],
  #[4774, 8494, 8494, 9048, 13466, 7232, 8104, 11368, 9526, 7232, 12376, 12376, 11368, 10808, 15944],
  #[94682, 170056, 170056, 180068, 270850, 143732, 162384, 228352, 190442, 143732, 248284, 248284, 228352, 215296, 321072],
  #[1888598, 3396314, 3396314, 3594660, 5414014, 2868992, 3244928, 4565328, 3802426, 2868992, 4961520, 4961520, 4565328, 4300304, 6422096],
  #[37702714, 67830396, 67830396, 71773144, 108150230, 57281212, 64808544, 91191968, 75938814, 57281212, 99102540, 99102540, 91191968, 85868384, 128297792],
  #[752866670, 1354574630, 1354574630, 1433255496, 2159859146, 1143856264, 1294267296, 1821200976, 1516472326, 1143856264, 1979130848, 1979130848, 1821200976, 1714769232, 2562300832],
  #[15034346522, 27050653800, 27050653800, 28621580572, 43132498282, 22842343764, 25846374496, 36369418784, 30283693538, 22842343764, 39523209516, 39523209516, 36369418784, 34243455648, 51169533136],
  #[300231466230, 540195872186, 540195872186, 571565551676, 861348895910, 456155545728, 516147362144, 726291457488, 604758455778, 456155545728, 789271177120, 789271177120, 726291457488, 683833704080, 1021848541616],
  #[5995549666170, 10787590623804, 10787590623804, 11414030256080, 17200953101966, 9109318790588, 10307348825120, 14503884516512, 12076890081414, 9109318790588, 15761573933980, 15761573933980, 14503884516512, 13656002362592, 20406102453600]]

def fiveMatrix : Transfer 15 := fun i j => matrixEntries[i.val]![j.val]!
def fiveInitial : Vec 15 := fun j => initialEntries[j.val]!

set_option maxHeartbeats 0 in
set_option maxRecDepth 10000 in
/-- The literal matrix agrees entrywise with the five-edge merge rule. -/
theorem fiveMatrix_correct : ∀ i j : Fin 15, fiveMatrix i j = transitionEntry i j := by
  decide

set_option maxRecDepth 10000 in
/-- The initial row agrees with the four-edge enumeration of the first two layers. -/
theorem fiveInitial_correct : ∀ j : Fin 15, fiveInitial j = firstTwoLayers j := by
  decide

private def fivePower (n : Nat) : Vec 15 := fun i => powerEntries[n]![i.val]!
private def ones : Vec 15 := fun _ => 1

private theorem fivePower_zero : fivePower 0 = ones := by
  funext i
  exact (by decide : ∀ j : Fin 15, fivePower 0 j = ones j) i

set_option maxHeartbeats 0 in
set_option maxRecDepth 10000 in
private theorem fivePower_steps : ∀ i : Fin 10, ∀ j : Fin 15,
    act fiveMatrix (fivePower i.val) j = fivePower (i.val + 1) j := by
  decide

private theorem fivePower_agrees (n : Nat) (bound : n ≤ 10) :
    pow fiveMatrix n ones = fivePower n := by
  induction n with
  | zero => exact fivePower_zero.symm
  | succ n ih =>
    have previous := ih (by omega)
    rw [pow, previous]
    funext j
    exact fivePower_steps ⟨n, by omega⟩ j

def fiveCoefficients : List Int := [21, 5, -517, -72, 4024, -1272, -3280, 704, 768, -128]

set_option maxRecDepth 10000 in
private theorem fivePower_identity : ∀ i : Fin 15,
    fivePower 10 i = combination fiveCoefficients fivePower i := by
  decide

/-- The Krylov certificate verifies the degree-ten annihilator exactly. -/
theorem fiveVectorIdentity : pow fiveMatrix fiveCoefficients.length ones =
    combination fiveCoefficients (fun i => pow fiveMatrix i ones) := by
  have size : fiveCoefficients.length = 10 := rfl
  funext j
  rw [size, fivePower_agrees 10 (by decide), fivePower_identity]
  apply evaluate_congr
  intro i hi
  rw [size] at hi
  exact congrFun (fivePower_agrees i (by omega)).symm j

/-- The transfer sequence at size `n + 2`, with the first two layers absorbed
    in the initial vector. -/
def fiveBandTail (n : Nat) : Int := observe fiveInitial (pow fiveMatrix n ones)

/-- Sequence defined by directly enumerating the choices in each new layer. -/
def fiveMergeTail (n : Nat) : Int := observe firstTwoLayers (pow transitionEntry n ones)

theorem fiveBand_eq_mergeEnumeration (n : Nat) : fiveBandTail n = fiveMergeTail n := by
  have initial : fiveInitial = firstTwoLayers := funext fiveInitial_correct
  have matrix : fiveMatrix = transitionEntry := funext fun i => funext (fiveMatrix_correct i)
  simp only [fiveBandTail, fiveMergeTail, initial, matrix]

theorem fiveBandRecurrence (n : Nat) : fiveBandTail (n + 10) =
    21 * fiveBandTail (n + 9) + (5 * fiveBandTail (n + 8) +
    ((-517) * fiveBandTail (n + 7) + ((-72) * fiveBandTail (n + 6) +
    (4024 * fiveBandTail (n + 5) + ((-1272) * fiveBandTail (n + 4) +
    ((-3280) * fiveBandTail (n + 3) + (704 * fiveBandTail (n + 2) +
    (768 * fiveBandTail (n + 1) + (-128) * fiveBandTail n)))))))) := by
  simpa only [fiveBandTail, fiveCoefficients, List.length_cons, List.length_nil, evaluate,
    Int.add_zero, Nat.add_zero] using
    recurrence_of_vector_identity fiveMatrix fiveInitial ones fiveCoefficients fiveVectorIdentity n

set_option maxRecDepth 10000 in
/-- The first ten values of the matrix-defined tail, at sizes 2 through 11. -/
theorem fiveBandInitialValues :
    (List.range 10).map fiveBandTail = [15, 328, 6688, 134092, 2680600, 53541544, 1069267516,
      21353247196, 426420561424, 8515526204048] := by
  have pointwise (i : Nat) (bound : i < 10) :
      fiveBandTail i = observe fiveInitial (fivePower i) := by
    rw [fiveBandTail, fivePower_agrees i (by omega)]
  rw [List.map_congr_left (fun i hi => pointwise i (List.mem_range.mp hi))]
  decide

end CoffeeAudit.Bands
