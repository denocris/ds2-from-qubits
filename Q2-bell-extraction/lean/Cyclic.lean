/- Bell Extraction and the Limits of Holographic Entropy Constraints
   Sections 6 and 9. Ordered-group entropy argument for a specified split.
   This file uses Lean core. No implementation of density matrices is assumed.
-/
namespace Bell.Cyclic
open Lean.Grind

/-- The cycle is numbered from the chosen starting block. -/
abbrev Region (k : Nat) := Fin (2*k+1) → Prop

variable {k : Nat}
def sub (X Y : Region k) : Prop := ∀ t, X t → Y t
def other (X : Region k) : Region k := fun t => ¬ X t
def empty (k : Nat) : Region k := fun _ => False
def segment (k start len : Nat) : Region k :=
  fun t => start ≤ t.val ∧ t.val < start + len

/-- Consecutive windows of lengths k and k+1. For the wrapped indices we
    explicitly exclude the opposite interval. We only sum indices 0 to 2k. -/
def W (k i : Nat) : Region k :=
  if i ≤ k then segment k i k else other (segment k (i-k-1) (k+1))
def V (k i : Nat) : Region k :=
  if i ≤ k then segment k i (k+1) else other (segment k (i-k) k)

/-- Direct cyclic interpretation: the representative t or its translate by
    the period lies in the half-open interval [i,i+len). -/
def wraps (k i len : Nat) (t : Fin (2*k+1)) : Prop :=
  (i ≤ t.val ∧ t.val < i + len) ∨ (i ≤ t.val + (2*k+1) ∧ t.val + (2*k+1) < i + len)

theorem W_spec (k i : Nat) (hi : i < 2*k+1) (t : Fin (2*k+1)) :
    W k i t ↔ wraps k i k t := by
  unfold W
  split <;> simp only [segment, other, wraps] <;> omega

theorem V_spec (k i : Nat) (hi : i < 2*k+1) (t : Fin (2*k+1)) :
    V k i t ↔ wraps k i (k+1) t := by
  unfold V
  split <;> simp only [segment, other, wraps] <;> omega

theorem left_sub (j : Nat) (hj : j < k) : sub (W k j) (V k j) := by
  intro t ht
  simp [W, V, segment, Nat.le_of_lt hj] at *
  omega

theorem right_sub (j : Nat) (hj : j < k) : sub (W k (j+1)) (V k j) := by
  intro t ht
  simp [W, V, segment, Nat.le_of_lt hj, show j+1 ≤ k by omega] at *
  omega

theorem last_sub (k : Nat) : sub (W k k) (other (W k 0)) := by
  intro t ht
  simp [W, other, segment] at *
  omega

theorem opposite_zero (k : Nat) : other (W k 0) = V k k := by
  funext t
  apply propext
  simp [W, V, other, segment]
  omega

theorem opposite_V (j : Nat) (hj : j < k) :
    other (V k j) = W k (k+1+j) := by
  simp [V, W, Nat.le_of_lt hj, show ¬k+1+j ≤ k by omega,
    show k+1+j-k-1 = j by omega]

theorem opposite_W (j : Nat) (hj : j < k) :
    other (W k (j+1)) = V k (k+1+j) := by
  funext t
  apply propext
  simp [V, W, other, segment, show j+1 ≤ k by omega,
    show ¬k+1+j ≤ k by omega, show k+1+j-k = j+1 by omega]

variable {A : Type} [IntModule A]

/-- Sum over [0,n). -/
def total (f : Nat → A) : Nat → A
  | 0 => 0
  | n+1 => total f n + f n

theorem total_add (f : Nat → A) (a b : Nat) :
    total f (a+b) = total f a + total (fun i => f (a+i)) b := by
  induction b with
  | zero => simp [total]; grind
  | succ b ih =>
    rw [Nat.add_succ, total, ih, total]
    grind

/-- The two flags select P and Q. The third parameter selects cycle blocks. -/
abbrev Entropy (k : Nat) (A : Type) := Bool → Bool → Region k → A

namespace Entropy
variable (H : Entropy k A)

def d (X : Region k) := H true true (empty k) + H false false X - H true true X
def g (X : Region k) := H true false (empty k) + H false false X - H true false X
/-- I(Q:X | P). -/
def lost (X : Region k) :=
  H true true (empty k) + H true false X - H true false (empty k) - H true true X
def cost := lost H (W k 0) + g H (other (W k 0))
def term (i : Nat) := H false false (V k i) - H false false (W k i)
def cyclic := total (term H) (2*k+1) - H true true (empty k)

/-- Purity for cuts with the whole split register on one side. -/
def PureCuts := ∀ X, H true true X = H false false (other X)

theorem chain (X : Region k) : d H X = g H X + lost H X := by
  unfold d g lost
  grind

/-- Entropy identity behind the last equality of (6.6). -/
theorem one_step (pureCuts : PureCuts H) (j : Nat) (hj : j < k) :
    d H (V k j) - d H (W k (j+1)) =
    term H j + term H (k+1+j) +
    (H false false (W k j) - H false false (W k (j+1))) := by
  unfold d term
  rw [pureCuts (V k j), pureCuts (W k (j+1)), opposite_V j hj, opposite_W j hj]
  grind

def jump (j : Nat) := d H (V k j) - d H (W k (j+1))

theorem sum_steps (pureCuts : PureCuts H) (n : Nat) (hn : n ≤ k) :
    total (jump H) n =
      total (term H) n + total (fun i => term H (k+1+i)) n +
      (H false false (W k 0) - H false false (W k n)) := by
  induction n with
  | zero => simp only [total]; grind
  | succ n ih =>
    rw [total, total, total, ih (by omega)]
    unfold jump
    rw [one_step H pureCuts n hn]
    grind

theorem channel_identity (pureCuts : PureCuts H) :
    total (jump H) k = cyclic H + d H (W k 0) := by
  rw [sum_steps H pureCuts k (Nat.le_refl k)]
  unfold cyclic d
  rw [show 2*k+1=k+1+k by omega, total_add, total,
    pureCuts (W k 0), opposite_zero]
  unfold term
  grind

def firstCMI (j : Nat) := g H (V k j) - g H (W k j)
def secondCMI (j : Nat) := lost H (V k j) - lost H (W k (j+1))
def endpoint := g H (other (W k 0)) - g H (W k k)

theorem sum_loss (n : Nat) :
    total (fun j => firstCMI H j + secondCMI H j) n =
    total (jump H) n + (g H (W k n) - g H (W k 0)) := by
  induction n with
  | zero => simp only [total]; grind
  | succ n ih =>
    rw [total, ih, total]
    unfold firstCMI secondCMI jump
    rw [chain H (V k n), chain H (W k (n+1))]
    grind

/-- Exact general-split slack, including the endpoint term. -/
theorem slack_identity (pureCuts : PureCuts H) :
    cyclic H + cost H =
    endpoint H + total (fun j => firstCMI H j + secondCMI H j) k := by
  rw [sum_loss, channel_identity H pureCuts, chain]
  unfold cost endpoint
  grind

variable [LE A] [LT A] [Std.IsLinearOrder A] [Std.LawfulOrderLT A] [OrderedAdd A]

/-- Two instances of strong subadditivity for nested cycle regions.
    These are the only inequality hypotheses about the entropy table. -/
structure SSA : Prop where
  retain : ∀ X Y, sub X Y →
    H false false X + H true false Y ≤ H true false X + H false false Y
  discard : ∀ X Y, sub X Y →
    H true false X + H true true Y ≤ H true true X + H true false Y

theorem increments (ssa : SSA H) (X Y : Region k) (h : sub X Y) :
    g H X ≤ g H Y ∧ lost H X ≤ lost H Y := by
  have a := ssa.retain X Y h
  have b := ssa.discard X Y h
  unfold g lost
  grind

theorem monotone_bound (ssa : SSA H) (X Y : Region k) (h : sub X Y) :
    0 ≤ g H Y - g H X ∧ g H Y - g H X ≤ d H Y - d H X := by
  have hinc := increments H ssa X Y h
  rw [chain H Y, chain H X]
  grind

theorem signs (ssa : SSA H) (j : Nat) (hj : j < k) :
    0 ≤ firstCMI H j ∧ 0 ≤ secondCMI H j := by
  have a := (increments H ssa _ _ (left_sub j hj)).1
  have b := (increments H ssa _ _ (right_sub j hj)).2
  unfold firstCMI secondCMI
  grind

theorem sum_nonneg (ssa : SSA H) (n : Nat) (hn : n ≤ k) :
    0 ≤ total (fun j => firstCMI H j + secondCMI H j) n := by
  induction n with
  | zero => rw [total]; grind
  | succ n ih =>
    rw [total]
    have a := ih (by omega)
    have b := signs H ssa n hn
    grind

theorem sum_zero (ssa : SSA H) (n : Nat) (hn : n ≤ k) :
    total (fun j => firstCMI H j + secondCMI H j) n = 0 ↔
    ∀ j, j < n → firstCMI H j = 0 ∧ secondCMI H j = 0 := by
  induction n with
  | zero => simp [total]
  | succ n ih =>
    rw [total]
    have a := sum_nonneg H ssa n (by omega)
    have b := signs H ssa n hn
    have c := ih (by omega)
    constructor
    · intro he j hj
      by_cases hjn : j = n
      · subst j; grind
      · apply c.mp (by grind) j (by omega)
    · intro he
      have last := he n (by omega)
      have prev := c.mpr (fun j hj => he j (by omega))
      grind

theorem endpoint_nonneg (ssa : SSA H) : 0 ≤ endpoint H := by
  have a := (increments H ssa _ _ (last_sub k)).1
  unfold endpoint
  grind

/-- (6.6), for any k and any chosen starting block. -/
theorem channel_bound (pureCuts : PureCuts H) (ssa : SSA H) :
    g H (W k 0) - g H (other (W k 0)) ≤ cyclic H + d H (W k 0) := by
  have a := slack_identity H pureCuts
  have b := endpoint_nonneg H ssa
  have c := sum_nonneg H ssa k (Nat.le_refl k)
  rw [chain H (W k 0)]
  unfold cost at a
  grind

theorem split_bound (pureCuts : PureCuts H) (ssa : SSA H) :
    -cyclic H ≤ cost H := by
  have a := slack_identity H pureCuts
  have b := endpoint_nonneg H ssa
  have c := sum_nonneg H ssa k (Nat.le_refl k)
  grind

theorem tight_iff (pureCuts : PureCuts H) (ssa : SSA H) :
    cyclic H + cost H = 0 ↔
      endpoint H = 0 ∧ ∀ j, j < k → firstCMI H j = 0 ∧ secondCMI H j = 0 := by
  rw [slack_identity H pureCuts, ← sum_zero H ssa k (Nat.le_refl k)]
  have a := endpoint_nonneg H ssa
  have b := sum_nonneg H ssa k (Nat.le_refl k)
  grind

/-- The extracted register's endpoint mutual informations are explicit inputs. -/
theorem extraction_bound (pureCuts : PureCuts H) (ssa : SSA H) (m : A)
    (paired : g H (W k 0) = m + m) (independent : g H (other (W k 0)) = 0) :
    -cyclic H ≤ d H (W k 0) - (m + m) := by
  have h := channel_bound H pureCuts ssa
  grind

theorem extracted_tight_iff (pureCuts : PureCuts H) (ssa : SSA H) (m : A)
    (paired : g H (W k 0) = m + m) (independent : g H (other (W k 0)) = 0)
    (remote : g H (W k k) = 0) :
    cyclic H + (d H (W k 0) - (m + m)) = 0 ↔
      ∀ j, j < k → firstCMI H j = 0 ∧ secondCMI H j = 0 := by
  have he : endpoint H = 0 := by unfold endpoint; grind
  have hc : d H (W k 0) - (m + m) = cost H := by
    rw [chain]
    unfold cost
    grind
  rw [hc, tight_iff H pureCuts ssa]
  exact ⟨fun h => h.2, fun h => ⟨he,h⟩⟩

theorem complete_implies_cyclic (pureCuts : PureCuts H) (ssa : SSA H)
    (full : g H (W k 0) = d H (W k 0)) (independent : g H (other (W k 0)) = 0) :
    0 ≤ cyclic H := by
  have h := channel_bound H pureCuts ssa
  grind

/-- (9.2) with the observed and unobserved parts represented by X and Z.
    The information form of I₃ is d(y)+d(z)-d(yz). -/
theorem anchor (ssa : SSA H) (y z yz X Z : Region k)
    (hy : sub y X) (hz : sub z Z) (h1 : sub y yz) (h2 : sub z yz) :
    d H y + d H z - d H yz ≤ lost H X + g H Z := by
  have a := (increments H ssa y X hy).2
  have b := (increments H ssa z Z hz).1
  have c := (increments H ssa y yz h1).1
  have e := (increments H ssa z yz h2).2
  rw [chain H y, chain H z, chain H yz]
  grind


/-- Multiplication by the positive copy count n+1, in additive notation. -/
def scale (a : A) : Nat → A
  | 0 => a
  | n+1 => scale a n + a

theorem scale_reflects (a b : A) (n : Nat) (h : scale a n ≤ scale b n) : a ≤ b := by
  induction n with
  | zero => exact h
  | succ n ih =>
    rw [scale, scale] at h
    by_cases hab : a ≤ b
    · exact hab
    · exact ih (by grind)

omit [LE A] [LT A] [Std.IsLinearOrder A] [Std.LawfulOrderLT A] [OrderedAdd A] in
theorem scale_neg (a : A) (n : Nat) : scale (-a) n = -scale a n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [scale, scale, ih]; grind

/-- Order definition. No optimizer is assumed to exist. -/
structure IsInf {ι : Type} (f : ι → A) (a : A) : Prop where
  lower : ∀ i, a ≤ f i
  greatest : ∀ z, (∀ i, z ≤ f i) → z ≤ a

/-- Order argument in (6.5). S n indexes the allowed splits of n+1
    copies. C is the one-copy cyclic expression. We assume extensivity of
    C and the defining equations of the per-copy costs and infima.
    The existence and physical interpretation of these data are separate. -/
theorem optimized (S : Nat → Type) (tables : (n : Nat) → S n → Entropy k A)
    (pc : ∀ n t, PureCuts (tables n t)) (ss : ∀ n t, SSA (tables n t))
    (C D Λ m : A) (avg : (n : Nat) → S n → A)
    (extensive : ∀ n t, cyclic (tables n t) = scale C n)
    (normalize : ∀ n t, scale (avg n t) n = cost (tables n t))
    (reg : IsInf (fun i : Sigma S => avg i.1 i.2) D)
    (one : IsInf (fun t => cost (tables 0 t)) Λ)
    (e : S 0)
    (paired : g (tables 0 e) (W k 0) = m + m)
    (independent : g (tables 0 e) (other (W k 0)) = 0) :
    -C ≤ D ∧ D ≤ Λ ∧ Λ ≤ d (tables 0 e) (W k 0) - (m + m) := by
  constructor
  · apply reg.greatest
    rintro ⟨n,t⟩
    apply scale_reflects _ _ n
    dsimp only
    rw [scale_neg, normalize, ← extensive n t]
    exact split_bound _ (pc n t) (ss n t)
  constructor
  · apply one.greatest
    intro t
    have h : D ≤ avg 0 t := reg.lower ⟨0,t⟩
    rw [← normalize, scale]
    exact h
  · have h : Λ ≤ cost (tables 0 e) := one.lower e
    unfold cost at h
    rw [chain]
    grind

end Entropy
end Bell.Cyclic

-- Audit all the statements, including auxiliary lemmas.
#print axioms Bell.Cyclic.W_spec
#print axioms Bell.Cyclic.V_spec
#print axioms Bell.Cyclic.left_sub
#print axioms Bell.Cyclic.right_sub
#print axioms Bell.Cyclic.last_sub
#print axioms Bell.Cyclic.opposite_zero
#print axioms Bell.Cyclic.opposite_V
#print axioms Bell.Cyclic.opposite_W
#print axioms Bell.Cyclic.total_add
#print axioms Bell.Cyclic.Entropy.chain
#print axioms Bell.Cyclic.Entropy.one_step
#print axioms Bell.Cyclic.Entropy.sum_steps
#print axioms Bell.Cyclic.Entropy.channel_identity
#print axioms Bell.Cyclic.Entropy.sum_loss
#print axioms Bell.Cyclic.Entropy.slack_identity
#print axioms Bell.Cyclic.Entropy.increments
#print axioms Bell.Cyclic.Entropy.monotone_bound
#print axioms Bell.Cyclic.Entropy.signs
#print axioms Bell.Cyclic.Entropy.sum_nonneg
#print axioms Bell.Cyclic.Entropy.sum_zero
#print axioms Bell.Cyclic.Entropy.endpoint_nonneg
#print axioms Bell.Cyclic.Entropy.channel_bound
#print axioms Bell.Cyclic.Entropy.split_bound
#print axioms Bell.Cyclic.Entropy.tight_iff
#print axioms Bell.Cyclic.Entropy.extraction_bound
#print axioms Bell.Cyclic.Entropy.extracted_tight_iff
#print axioms Bell.Cyclic.Entropy.complete_implies_cyclic
#print axioms Bell.Cyclic.Entropy.anchor
#print axioms Bell.Cyclic.Entropy.scale_reflects
#print axioms Bell.Cyclic.Entropy.scale_neg
#print axioms Bell.Cyclic.Entropy.optimized
