/- Bell Extraction and the Limits of Holographic Entropy Constraints
   Appendix D. Terminal masks use A as bit 0 and O as bit 7.
   Repetition means multiplicity. For the left tags the second field selects
   a bit of the vertex label. For the right tags it is a 128-bit truth table
   for one threshold of a column of the printed contraction map. -/
namespace Bell.Network
open Lean.Grind
abbrev Tag := Nat × Nat
abbrev Test := Nat → Nat → Bool
def bit (m i : Nat) := (m >>> i) % 2 == 1
def readL (c u : Nat) := bit u c
def readR (c u : Nat) := bit c u
def pack (a b c d e f g : Bool) :=
  a.toNat + 2*b.toNat + 4*c.toNat + 8*d.toNat + 16*e.toNat + 32*f.toNat + 64*g.toNat



def left : List Tag :=
  [
    (29, 0),
    (29, 0),
    (29, 0),
    (29, 0),
    (29, 0),
    (46, 1),
    (46, 1),
    (46, 1),
    (46, 1),
    (63, 2),
    (63, 2),
    (86, 3),
    (86, 3),
    (86, 3),
    (86, 3),
    (101, 4),
    (101, 4),
    (101, 4),
    (101, 4),
    (101, 4),
    (119, 5),
    (119, 5),
    (123, 6),
    (123, 6),
    (123, 6),
    (123, 6),
    (123, 6)]

def right : List Tag :=
  [
    (2, 0x4400000044000000000000000000),
    (2, 0x4400000044000000000000000000),
    (2, 0x4000000040000000000000000000),
    (2, 0x4000000000000000000000000000),
    (4, 0xaa888880a8880000),
    (4, 0xaa88888088800000),
    (4, 0x8880000080000000),
    (4, 0x8000000080000000),
    (4, 0x8000000000000000),
    (8, 0x800000000000000000),
    (8, 0x800000000000000000),
    (25, 0x20aaaaaa22aaa2aa0000000000000000),
    (25, 0x2020a0002020a80000000000000000),
    (53, 0xaafe2222a2f62200eeeeaa00eeeea800),
    (53, 0xa2f22220a0e00000eeea0000eea80000),
    (53, 0xa0e0200000000000e8e0000000000000),
    (62, 0xccccfeeeeceefeeefeeefe88eaeaaa88),
    (62, 0xc8ccfec88ccceec8c8888000c8888000),
    (64, 0x1000000000000000000000000000000),
    (64, 0x1000000000000000000000000000000),
    (77, 0xbfaa0880bbaa8888ffaa8888aa888888),
    (97, 0x77ff0000ff7700000000000000000000),
    (97, 0x11770000117700000000000000000000),
    (118, 0xff55ff44ff40ff00ff00ff00fe00f800),
    (118, 0xff44f740bf002200fc00f000fc008000),
    (127, 0xfffffffffffffffffffffffffffffffe),
    (127, 0xfffffffffffffffffffffffffffffffe),
    (127, 0xfffffffffffffffffffffffeffffffee),
    (127, 0xfffffffffffffffffffffffeffffffee),
    (127, 0xffffffffffffffffffffffeefffffeea),
    (127, 0xfffffffffffffffeffffeeeefffeeee8),
    (127, 0xfffffffffffffffeffffeeeafffeeea8),
    (127, 0xfffffffeffffffeefffeeee8ffeeee80),
    (127, 0xfffffffefffef0e8fffce8a8ffe0c880)]

def label {T : Type} (p : Nat → T → Bool) (x : T) : Nat :=
  pack (p 29 x) (p 46 x) (p 63 x) (p 86 x) (p 101 x) (p 119 x) (p 123 x)

def terminalLabel (t : Nat) : Nat :=
  pack (bit 29 t) (bit 46 t) (bit 63 t) (bit 86 t) (bit 101 t) (bit 119 t) (bit 123 t)


def diff (test : Test) (u v : Nat) : List Tag → Nat
 | [] => 0
 | (_, c) :: xs => (if test c u = test c v then 0 else 1) + diff test u v xs

def respects (t : Nat) : Bool :=
  right.all fun p => readR p.2 (terminalLabel t) == bit p.1 t

def check : Nat → (Nat → Bool) → Bool
 | 0, _ => true
 | n+1, p => check n p && p n

theorem at_index {n i : Nat} {p : Nat → Bool} (h : check n p = true)
    (hi : i < n) : p i = true := by
  induction n with
  | zero => omega
  | succ n ih =>
    rw [check, Bool.and_eq_true] at h
    by_cases hn : i = n
    · exact hn.symm ▸ h.2
    · exact ih h.1 (by omega)

theorem boundary_data : check 8 respects = true := by decide +kernel


def flip (u i : Nat) := u ^^^ 2^i
def flipsOK (u : Nat) := check 7 (fun i =>
  decide (diff readR u (flip u i) right ≤ diff readL u (flip u i) left))

set_option maxHeartbeats 10000000 in
set_option maxRecDepth 8192 in
theorem metric_data : check 128 flipsOK = true := by decide +kernel


theorem bit_eq (u i : Nat) : bit u i = Nat.testBit u i := by
  simp [bit, Nat.testBit_eq_decide_div_mod_eq, Nat.shiftRight_eq_div_pow]
  exact Bool.eq_iff_iff.mpr (by simp)

theorem triangle (test : Test) (u w v : Nat) (zs : List Tag) :
    diff test u v zs ≤ diff test u w zs + diff test w v zs := by
  induction zs with
  | nil => simp [diff]
  | cons z zs ih =>
    rcases z with ⟨m,c⟩
    rw [diff, diff, diff]
    split <;> split <;> split <;> grind

theorem flip_at (u v i j : Nat) (hne : readL i u ≠ readL i v) :
    readL j (flip u i) = if i=j then readL j v else readL j u := by
  unfold readL at *
  simp only [bit_eq, flip, Nat.testBit_xor, Nat.testBit_two_pow] at *
  by_cases he : i=j
  · subst j
    cases h1 : u.testBit i <;> cases h2 : v.testBit i <;> simp_all
  · simp [he]

theorem decompose (u v i : Nat) (hne : readL i u ≠ readL i v) (zs : List Tag) :
    diff readL u v zs = diff readL u (flip u i) zs + diff readL (flip u i) v zs := by
  induction zs with
  | nil => rfl
  | cons z zs ih =>
    rcases z with ⟨m,c⟩
    rw [diff, diff, diff, flip_at u v i c hne]
    split <;> grind

theorem positive (u v i : Nat) (hne : readL i u ≠ readL i v) (zs : List Tag)
    (h : i ∈ zs.map Prod.snd) : 0 < diff readL u v zs := by
  induction zs with
  | nil => simp at h
  | cons z zs ih =>
    rcases z with ⟨m,c⟩
    rw [diff]
    simp only [List.map_cons, List.mem_cons] at h
    rcases h with h | h
    · subst c; rw [if_neg hne]; omega
    · have := ih h; omega

theorem has_col (i : Nat) (hi : i<7) : i ∈ left.map Prod.snd := by
  simp [left]
  omega

/-- Flip a disagreeing bit, then recurse on the strictly smaller weighted
    input distance. Thus the finite cube-edge check covers every pair. -/
theorem contracts (u v : Nat) (hu : u < 128) (hv : v < 128) :
    diff readR u v right ≤ diff readL u v left := by
  by_cases e : u = v
  · subst v
    have diag : ∀ zs, diff readR u u zs = 0 := by
      intro zs
      induction zs with
      | nil => rfl
      | cons z zs ih => cases z; simp [diff, ih]
    rw [diag]
    omega
  obtain ⟨i,hi⟩ := Nat.exists_testBit_ne_of_ne e
  have small : i<7 := by
    by_cases tmp : 7 ≤ i
    · have pow : 128 ≤ 2^i := Nat.pow_le_pow_right (by decide : 0 < 2) tmp
      exact (hi ((Nat.testBit_lt_two_pow (by omega : u < 2^i)).trans
        (Nat.testBit_lt_two_pow (by omega : v < 2^i)).symm)).elim
    · omega
  have ne : readL i u ≠ readL i v := by simpa [readL, bit_eq] using hi
  have step : diff readR u (flip u i) right ≤ diff readL u (flip u i) left := by
    have hh := at_index metric_data hu
    unfold flipsOK at hh
    exact of_decide_eq_true (at_index hh small)
  have sw : flip u i < 128 :=
    Nat.xor_lt_two_pow (n:=7) hu (Nat.pow_lt_pow_right (by decide) small)
  have pos := positive u (flip u i) i (by rw [flip_at u v i i ne, if_pos rfl]; exact ne)
    left (has_col i small)
  have hsplit := decompose u v i ne left
  have bound := contracts (flip u i) v sw hv
  have tri := triangle readR u (flip u i) v right
  omega
termination_by diff readL u v left
decreasing_by omega



theorem pack_bound (a b c d e f g : Bool) : pack a b c d e f g < 128 := by
  unfold pack
  have ha := Bool.toNat_le a
  have hb := Bool.toNat_le b
  have hc := Bool.toNat_le c
  have hd := Bool.toNat_le d
  have he := Bool.toNat_le e
  have hf := Bool.toNat_le f
  have hg := Bool.toNat_le g
  omega

theorem unpack : ∀ a b c d e f g : Bool,
    let u := pack a b c d e f g
    readL 0 u = a ∧ readL 1 u = b ∧ readL 2 u = c ∧ readL 3 u = d ∧
    readL 4 u = e ∧ readL 5 u = f ∧ readL 6 u = g := by decide +kernel

variable {T A : Type}

theorem left_trace (p : Nat → T → Bool) (x : T) (z : Tag) (hz : z ∈ left) :
    readL z.2 (label p x) = p z.1 x := by
  have h := unpack (p 29 x) (p 46 x) (p 63 x) (p 86 x) (p 101 x) (p 119 x) (p 123 x)
  simp [left] at hz
  unfold label
  grind

/-- A list of edges permits parallel edges and isolated vertices. -/
structure Edge (T A : Type) where
  src : T
  dst : T
  weight : A

abbrev Shore (T : Type) := T → Bool
def Traces (t : Fin 8 → T) (m : Nat) (s : Shore T) : Prop :=
  ∀ i : Fin 8, s (t i) = bit m i.val

theorem right_trace (t : Fin 8 → T) (p : Nat → Shore T)
    (hp : ∀ m, Traces t m (p m)) (z : Tag) (hz : z ∈ right) :
    Traces t z.1 (fun x => readR z.2 (label p x)) := by
  intro i
  have h := at_index boundary_data i.isLt
  unfold respects at h
  have hi := List.all_eq_true.mp h z hz
  have eq : label p (t i) = terminalLabel i.val := by
    unfold label terminalLabel
    rw [hp 29 i, hp 46 i, hp 63 i, hp 86 i, hp 101 i, hp 119 i, hp 123 i]
  dsimp only
  rw [eq]
  exact beq_iff_eq.mp hi

variable [IntModule A]

def copies (w : A) : Nat → A
  | 0 => 0
  | n+1 => w + copies w n

def cost (s : Shore T) : List (Edge T A) → A
  | [] => 0
  | e :: es => (if s e.src = s e.dst then 0 else e.weight) + cost s es

def score (s : Nat → A) : List Tag → A
  | [] => 0
  | z :: zs => s z.1 + score s zs

def bill (test : Test) (u : T → Nat) (es : List (Edge T A)) : List Tag → A
  | [] => 0
  | z :: zs => cost (fun x => test z.2 (u x)) es + bill test u es zs

theorem bill_nil (test : Test) (u : T → Nat) (zs : List Tag) :
    bill (A := A) test u [] zs = 0 := by
  induction zs with
  | nil => rfl
  | cons z zs ih => rw [bill, cost, ih]; grind

theorem bill_cons (test : Test) (u : T → Nat) (e : Edge T A)
    (es : List (Edge T A)) (zs : List Tag) :
    bill test u (e :: es) zs =
    copies e.weight (diff test (u e.src) (u e.dst) zs) + bill test u es zs := by
  induction zs with
  | nil => rw [bill, diff, copies, bill]; grind
  | cons z zs ih =>
    rcases z with ⟨m,c⟩
    rw [bill, cost, ih, diff, bill]
    dsimp only
    by_cases h : test c (u e.src) = test c (u e.dst)
    · rw [if_pos h, if_pos h, Nat.zero_add]; grind
    · rw [if_neg h, if_neg h, Nat.add_comm 1, copies]; grind

theorem left_optimal (es : List (Edge T A)) (p : Nat → Shore T) (s : Nat → A)
    (hp : ∀ m, cost (p m) es = s m) (zs : List Tag) (sub : ∀ z ∈ zs, z ∈ left) :
    bill readL (label p) es zs = score s zs := by
  induction zs with
  | nil => rfl
  | cons z zs ih =>
    have eq : (fun x => readL z.2 (label p x)) = p z.1 :=
      funext (fun x => left_trace p x z (sub z (by simp)))
    rw [bill, score, eq, hp, ih (fun q h => sub q (List.mem_cons_of_mem _ h))]

variable [LE A] [LT A] [Std.IsLinearOrder A] [Std.LawfulOrderLT A] [OrderedAdd A]

theorem copies_mono (w : A) (hw : 0 ≤ w) {a b : Nat} (h : a ≤ b) :
    copies w a ≤ copies w b := by
  induction h with
  | refl => grind
  | step h ih => rw [copies]; grind

theorem bill_bound (es : List (Edge T A)) (hw : ∀ e ∈ es, 0 ≤ e.weight)
    (p : Nat → Shore T) :
    bill readR (label p) es right ≤ bill readL (label p) es left := by
  induction es with
  | nil => rw [bill_nil, bill_nil]; grind
  | cons e es ih =>
    have a := ih (fun t h => hw t (List.mem_cons_of_mem _ h))
    have hu : ∀ x, label p x < 128 := fun _ => pack_bound _ _ _ _ _ _ _
    have b := copies_mono e.weight (hw e (by simp))
      (contracts _ _ (hu e.src) (hu e.dst))
    rw [bill_cons, bill_cons]
    exact OrderedAdd.add_le_add b a

theorem right_feasible (es : List (Edge T A)) (t : Fin 8 → T)
    (p : Nat → Shore T) (s : Nat → A) (hp : ∀ m, Traces t m (p m))
    (hmin : ∀ m q, Traces t m q → s m ≤ cost q es)
    (zs : List Tag) (sub : ∀ z ∈ zs, z ∈ right) :
    score s zs ≤ bill readR (label p) es zs := by
  induction zs with
  | nil => rw [score, bill]; grind
  | cons z zs ih =>
    rw [score, bill]
    exact OrderedAdd.add_le_add
      (hmin _ _ (right_trace t p hp z (sub z (by simp))))
      (ih (fun q h => sub q (List.mem_cons_of_mem _ h)))

/-- The oriented, expanded inequality in Appendix D. The hypothesis on s
    states precisely that its minimum cuts are attained. -/
theorem network_inequality (es : List (Edge T A)) (t : Fin 8 → T) (s : Nat → A)
    (nonnegative : ∀ e ∈ es, 0 ≤ e.weight)
    (minimum : ∀ m, ∃ p, Traces t m p ∧ cost p es = s m ∧
       ∀ q, Traces t m q → s m ≤ cost q es) :
    score s right ≤ score s left := by
  let p := fun m => Classical.choose (minimum m)
  have spec := fun m => Classical.choose_spec (minimum m)
  have a := right_feasible es t p s (fun m => (spec m).1) (fun m => (spec m).2.2)
    right (fun _ h => h)
  have b := bill_bound es nonnegative p
  have c := left_optimal es p s (fun m => (spec m).2.1) left (fun _ h => h)
  rw [← c]
  exact Std.le_trans a b


/-- Section 4, with cuts always oriented away from O. -/
def ju (s : Nat → A) : A :=
  copies (s 29) 5 + copies (s 46) 4 + copies (s 86) 4 + copies (s 101) 5 -
  (copies (s 2) 4 + copies (s 25) 2 + copies (s 53) 3 + copies (s 62) 2 +
    s 77 + copies (s 97) 2 + copies (s 118) 2)

/-- The strengthened witness in (D.1). The masks for O, CO, DO, GO
    are their complements 127, 123, 119, 63 in the oriented list. -/
def witness (s : Nat → A) : A :=
  ju s - copies (s 4 + s 127 - s 123) 5 -
    copies (s 8 + s 127 - s 119) 2 - copies (s 64 + s 127 - s 63) 2

def ab (w : A) (m : Nat) : A := if bit m 0 = bit m 1 then 0 else w

omit [LE A] [LT A] [Std.IsLinearOrder A] [Std.LawfulOrderLT A] [OrderedAdd A] in
theorem expansion (s : Nat → A) :
    witness s = score s left - score s right := by
  simp only [witness, ju, left, right, score, copies]
  grind

omit [LE A] [LT A] [Std.IsLinearOrder A] [Std.LawfulOrderLT A] [OrderedAdd A] in
theorem ab_response (s : Nat → A) (w : A) :
    witness (fun m => s m + ab w m) = witness s + (w + w) := by
  simp only [witness, ju, copies, ab, bit]
  simp +decide
  grind

theorem strengthened (es : List (Edge T A)) (t : Fin 8 → T) (s : Nat → A)
    (nonnegative : ∀ e ∈ es, 0 ≤ e.weight)
    (minimum : ∀ m, ∃ p, Traces t m p ∧ cost p es = s m ∧
       ∀ q, Traces t m q → s m ≤ cost q es) : 0 ≤ witness s := by
  rw [expansion]
  have h := network_inequality es t s nonnegative minimum
  grind

/-- Necessity in (4.1), expressed as a signed change w from any x on
    the equality face. Any network realizing x + w b_AB requires w ≥ 0. -/
theorem necessary_shift (es : List (Edge T A)) (t : Fin 8 → T)
    (x : Nat → A) (w : A) (sat : witness x = 0)
    (nonnegative : ∀ e ∈ es, 0 ≤ e.weight)
    (minimum : ∀ m, ∃ p, Traces t m p ∧ cost p es = x m + ab w m ∧
       ∀ q, Traces t m q → x m + ab w m ≤ cost q es) : 0 ≤ w := by
  have h := strengthened es t (fun m => x m + ab w m) nonnegative minimum
  rw [ab_response, sat] at h
  grind

end Bell.Network

-- Audit all the statements, including auxiliary lemmas.
#print axioms Bell.Network.at_index
#print axioms Bell.Network.boundary_data
#print axioms Bell.Network.metric_data
#print axioms Bell.Network.bit_eq
#print axioms Bell.Network.triangle
#print axioms Bell.Network.flip_at
#print axioms Bell.Network.decompose
#print axioms Bell.Network.positive
#print axioms Bell.Network.has_col
#print axioms Bell.Network.contracts
#print axioms Bell.Network.pack_bound
#print axioms Bell.Network.unpack
#print axioms Bell.Network.left_trace
#print axioms Bell.Network.right_trace
#print axioms Bell.Network.bill_nil
#print axioms Bell.Network.bill_cons
#print axioms Bell.Network.left_optimal
#print axioms Bell.Network.copies_mono
#print axioms Bell.Network.bill_bound
#print axioms Bell.Network.right_feasible
#print axioms Bell.Network.network_inequality
#print axioms Bell.Network.expansion
#print axioms Bell.Network.ab_response
#print axioms Bell.Network.strengthened
#print axioms Bell.Network.necessary_shift
