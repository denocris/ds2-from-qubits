import Cyclic
/- Based on the independent review of 26 December 2026. Added the indexed infimum bounds. -/
set_option linter.unusedSectionVars false
set_option linter.unusedVariables false
namespace Bell.Cyclic
open Lean.Grind
variable {k : Nat} {A : Type} [IntModule A]
namespace Entropy
variable (H : Entropy k A)

/- 1. Non-vacuity: GHZ on all 2k+2 blocks, split P=O, Q trivial. Saturates the bound for every k ≥ 1. -/
open Classical in
noncomputable def ghz (k : Nat) : Entropy k Int := fun p _ X =>
  if p then (if ∀ t, X t then 0 else 1) else (if ∀ t, ¬ X t then 0 else 1)

theorem ghz_pure (k) : PureCuts (ghz k) := by
  intro X; by_cases h : ∀ t, X t
  · have h' : ∀ t, ¬ other X t := fun t a => a (h t)
    simp only [ghz, if_pos h, if_pos h']; rfl
  · have h' : ¬ ∀ t, ¬ other X t := fun a => h (fun t => Classical.byContradiction (a t))
    simp only [ghz, if_neg h, if_neg h']; rfl

theorem ghz_ssa (k) : SSA (ghz k) := by
  constructor
  · intro X Y h
    simp only [ghz]
    have h1 : (∀ t, X t) → ∀ t, Y t := fun a t => h t (a t)
    have h2 : (∀ t, ¬ Y t) → ∀ t, ¬ X t := fun a t b => a t (h t b)
    have h3 : (∀ t, X t) → ¬ ∀ t, ¬ X t := fun a b => b ⟨0, by omega⟩ (a _)
    have h4 : (∀ t, Y t) → ¬ ∀ t, ¬ Y t := fun a b => b ⟨0, by omega⟩ (a _)
    simp only [if_true, Bool.false_eq_true, if_false]
    split <;> split <;> split <;> split <;> first | omega | (exfalso; simp_all)
  · intro X Y h; simp only [ghz]; omega

theorem W_ne (k i : Nat) (hk : 1 ≤ k) (hi : i < 2*k+1) : ∃ t, W k i t := by
  by_cases h : i < 2*k+1
  · exact ⟨⟨i, h⟩, (W_spec k i hi _).2 (by simp [wraps]; omega)⟩
  · omega
theorem V_ne (k i : Nat) (hi : i < 2*k+1) : ∃ t, V k i t :=
  ⟨⟨i, hi⟩, (V_spec k i hi _).2 (by simp [wraps])⟩

theorem ghz_term (k i : Nat) (hk : 1 ≤ k) (hi : i < 2*k+1) : term (ghz k) i = 0 := by
  obtain ⟨a, ha⟩ := W_ne k i hk hi
  obtain ⟨b, hb⟩ := V_ne k i hi
  have h1 : ¬ ∀ t, ¬ V k i t := fun h => h b hb
  have h2 : ¬ ∀ t, ¬ W k i t := fun h => h a ha
  simp [term, ghz, h1, h2]

theorem total_zero (f : Nat → Int) (n : Nat) (h : ∀ i, i < n → f i = 0) : total f n = 0 := by
  induction n with
  | zero => rfl
  | succ n ih => rw [total, ih (fun i hi => h i (by omega)), h n (by omega)]; rfl

/-- The cyclic inequality is violated by one bit, so the theorems are not vacuous. -/
theorem ghz_cyclic (k) (hk : 1 ≤ k) : cyclic (ghz k) = -1 := by
  have h : ¬ ∀ t, empty k t := fun h => h ⟨0, by omega⟩
  rw [cyclic, total_zero _ _ (fun i hi => ghz_term k i hk hi)]
  simp [ghz, h]

theorem ghz_cost (k) (hk : 1 ≤ k) : cost (ghz k) = 1 := by
  have hs := split_bound _ (ghz_pure k) (ghz_ssa k)
  rw [ghz_cyclic k hk] at hs
  have e : ¬ ∀ t, empty k t := fun h => h ⟨0, by omega⟩
  have hl : lost (ghz k) (W k 0) = 0 := by simp only [lost, ghz]; omega
  have hg : g (ghz k) (other (W k 0)) ≤ 1 := by
    obtain ⟨a, ha⟩ := W_ne k 0 hk (by omega)
    have n1 : ¬ ∀ t, other (W k 0) t := fun h => h a ha
    simp only [g, ghz, if_neg n1, if_neg e]
    simp only [Bool.false_eq_true, if_false, if_true]
    split <;> omega
  unfold cost at *; omega

/- 2. With S(∅)=0 the `remote` hypothesis follows and all split costs are nonnegative. -/
variable [LE A] [LT A] [Std.IsLinearOrder A] [Std.LawfulOrderLT A] [OrderedAdd A]

theorem g_nonneg (zero : H false false (empty k) = 0) (ssa : SSA H) (X : Region k) : 0 ≤ g H X := by
  have a := (increments H ssa (empty k) X (fun _ h => h.elim)).1
  unfold g at *; grind
theorem lost_nonneg (ssa : SSA H) (X : Region k) : 0 ≤ lost H X := by
  have a := (increments H ssa (empty k) X (fun _ h => h.elim)).2
  unfold lost at *; grind
/-- Nonnegativity of the single-split cost when S(∅)=0. -/
theorem cost_nonneg (zero : H false false (empty k) = 0) (ssa : SSA H) : 0 ≤ cost H := by
  have a := g_nonneg H zero ssa (other (W k 0))
  have b := lost_nonneg H ssa (W k 0)
  unfold cost; grind
theorem remote_redundant (zero : H false false (empty k) = 0) (ssa : SSA H)
    (independent : g H (other (W k 0)) = 0) : g H (W k k) = 0 := by
  have a := (increments H ssa _ _ (last_sub k)).1
  have b := g_nonneg H zero ssa (W k k)
  grind
theorem extracted_tight_normalized (zero : H false false (empty k) = 0) (pc : PureCuts H) (ssa : SSA H) (m : A)
    (paired : g H (W k 0) = m + m) (independent : g H (other (W k 0)) = 0) :
    cyclic H + (d H (W k 0) - (m + m)) = 0 ↔
      ∀ j, j < k → firstCMI H j = 0 ∧ secondCMI H j = 0 :=
  extracted_tight_iff H pc ssa m paired independent (remote_redundant H zero ssa independent)
/-- Without S(∅)=0 the split cost can be negative even under purity and SSA. -/
theorem bad_ok : PureCuts (fun (_ _ : Bool) (_ : Region 1) => (-1 : Int)) ∧
    SSA (fun (_ _ : Bool) (_ : Region 1) => (-1 : Int)) ∧
    cost (fun (_ _ : Bool) (_ : Region 1) => (-1 : Int)) = -1 :=
  ⟨fun _ => rfl, ⟨fun _ _ _ => by simp, fun _ _ _ => by simp⟩, by simp [cost, lost, g]⟩

omit [LE A] [LT A] [Std.IsLinearOrder A] [Std.LawfulOrderLT A] [OrderedAdd A]
/- 3. Rotation: `cyclic` does not depend on the starting block, so (6.5) holds at every window. -/
def prev (t : Fin (2*k+1)) : Fin (2*k+1) := if h : t.val = 0 then ⟨2*k, by omega⟩ else ⟨t.val-1, by omega⟩
/-- Relabel so that block i of the new table is block i+1 of the old one. -/
def rotate : Entropy k A := fun p q X => H p q (fun t => X (prev t))

theorem window_shift (i len : Nat) (hi : i < 2*k+1) (hl : len ≤ 2*k+1) (t : Fin (2*k+1)) :
    wraps k i len (prev t) ↔ wraps k ((i+1) % (2*k+1)) len t := by
  have ht := t.isLt
  by_cases h : i + 1 < 2*k+1
  · rw [Nat.mod_eq_of_lt h]; unfold wraps prev; split <;> simp only [] <;> omega
  · have : i + 1 = 2*k+1 := by omega
    rw [this, Nat.mod_self]; unfold wraps prev; split <;> simp only [] <;> omega

theorem rotate_term (i : Nat) (hi : i < 2*k+1) :
    term (rotate H) i = term H ((i+1) % (2*k+1)) := by
  have hm : (i+1) % (2*k+1) < 2*k+1 := Nat.mod_lt _ (by omega)
  have hW : (fun t => W k i (prev t)) = W k ((i+1) % (2*k+1)) := funext fun t => propext <| by
    rw [W_spec k i hi, W_spec k _ hm]; exact window_shift i k hi (by omega) t
  have hV : (fun t => V k i (prev t)) = V k ((i+1) % (2*k+1)) := funext fun t => propext <| by
    rw [V_spec k i hi, V_spec k _ hm]; exact window_shift i (k+1) hi (by omega) t
  unfold term rotate; rw [hW, hV]

theorem total_congr (f h : Nat → A) (n : Nat) (e : ∀ i, i < n → f i = h i) : total f n = total h n := by
  induction n with
  | zero => rfl
  | succ n ih => rw [total, total, ih (fun i hi => e i (by omega)), e n (by omega)]
theorem total_shift (f : Nat → A) (n : Nat) : total (fun i => f (i+1)) n + f 0 = total f (n+1) := by
  induction n with
  | zero => simp [total]
  | succ n ih => rw [total, total, ← ih]; grind

theorem cyclic_rotate : cyclic (rotate H) = cyclic H := by
  unfold cyclic
  have e : rotate H true true (empty k) = H true true (empty k) := rfl
  rw [e, total_congr _ (fun i => term H ((i+1) % (2*k+1))) _ (fun i hi => rotate_term H i hi)]
  rw [total, Nat.mod_self, total_congr _ (fun i => term H (i+1)) (2*k)
    (fun i hi => by rw [Nat.mod_eq_of_lt (by omega)]), total_shift]

theorem rotate_pure (pc : PureCuts H) : PureCuts (rotate H) := fun X => pc _

def rot (H : Entropy k A) : Nat → Entropy k A
  | 0 => H
  | n+1 => rotate (rot H n)
theorem rot_cyclic (n) : cyclic (rot H n) = cyclic H := by
  induction n with
  | zero => rfl
  | succ n ih => rw [rot, cyclic_rotate, ih]
theorem rot_pure (pc : PureCuts H) (n) : PureCuts (rot H n) := by
  induction n with
  | zero => exact pc
  | succ n ih => exact rotate_pure _ ih

variable [LE A] [LT A] [Std.IsLinearOrder A] [Std.LawfulOrderLT A] [OrderedAdd A]
theorem rotate_ssa (s : SSA H) : SSA (rotate H) :=
  ⟨fun X Y h => s.retain _ _ (fun t => h (prev t)), fun X Y h => s.discard _ _ (fun t => h (prev t))⟩
theorem rot_ssa (s : SSA H) (n) : SSA (rot H n) := by
  induction n with
  | zero => exact s
  | succ n ih => exact rotate_ssa _ ih

/-- L_V(O→W_n) written for the original labels. -/
def costAt (n : Nat) := lost H (W k n) + g H (other (W k n))
theorem rot_eq (n : Nat) (hn : n < 2*k+1) (p q : Bool) :
    rot H n p q (W k 0) = H p q (W k n) ∧ rot H n p q (other (W k 0)) = H p q (other (W k n))
    ∧ rot H n p q (empty k) = H p q (empty k) := by
  have key : ∀ (m : Nat) (H : Entropy k A) (r : Nat), r + m < 2*k+1 →
      rot H m p q (W k r) = H p q (W k (r+m)) ∧ rot H m p q (other (W k r)) = H p q (other (W k (r+m)))
      ∧ rot H m p q (empty k) = H p q (empty k) := by
    intro m
    induction m with
    | zero => intro H r _; exact ⟨rfl, rfl, rfl⟩
    | succ m ih =>
      intro H r hr
      have hW : (fun t => W k r (prev t)) = W k (r+1) := funext fun t => propext <| by
        rw [W_spec k r (by omega), W_spec k _ (by omega), window_shift r k (by omega) (by omega),
          Nat.mod_eq_of_lt (by omega)]
      have hO : (fun t => other (W k r) (prev t)) = other (W k (r+1)) := by rw [← hW]; rfl
      have a := ih H (r+1) (by omega)
      rw [show r+1+m = r+(m+1) by omega] at a
      refine ⟨?_, ?_, ?_⟩
      · show rot H m p q (fun t => W k r (prev t)) = _; rw [hW]; exact a.1
      · show rot H m p q (fun t => other (W k r) (prev t)) = _; rw [hO]; exact a.2.1
      · exact a.2.2
  have := key n H 0 (by omega)
  simpa using this
/-- The split bound at every window of the original cycle. -/
theorem split_bound_every (pc : PureCuts H) (s : SSA H) (n : Nat) (hn : n < 2*k+1) :
    -cyclic H ≤ costAt H n := by
  have h := split_bound _ (rot_pure H pc n) (rot_ssa H s n)
  rw [rot_cyclic] at h
  have e : cost (rot H n) = costAt H n := by
    unfold cost costAt lost g
    simp only [fun p q => (rot_eq H n hn p q).1, fun p q => (rot_eq H n hn p q).2.1,
      fun p q => (rot_eq H n hn p q).2.2]
  rwa [e] at h

/-- Equation (6.5) on the original labels, for every starting window i.
    The optimization data index n+1 copies. The infimum and normalization
    hypotheses refer to the cost for that same i. -/
theorem optimized_every (i : Nat) (hi : i < 2*k+1)
    (S : Nat → Type) (tables : (n : Nat) → S n → Entropy k A)
    (pc : ∀ n t, PureCuts (tables n t)) (ss : ∀ n t, SSA (tables n t))
    (C D Λ m : A) (avg : (n : Nat) → S n → A)
    (extensive : ∀ n t, cyclic (tables n t) = scale C n)
    (normalize : ∀ n t, scale (avg n t) n = costAt (tables n t) i)
    (reg : IsInf (fun j : Sigma S => avg j.1 j.2) D)
    (one : IsInf (fun t => costAt (tables 0 t) i) Λ)
    (e : S 0)
    (paired : g (tables 0 e) (W k i) = m + m)
    (independent : g (tables 0 e) (other (W k i)) = 0) :
    -C ≤ D ∧ D ≤ Λ ∧ Λ ≤ d (tables 0 e) (W k i) - (m + m) := by
  constructor
  · apply reg.greatest
    rintro ⟨n,t⟩
    apply scale_reflects _ _ n
    dsimp only
    rw [scale_neg, normalize, ← extensive n t]
    exact split_bound_every _ (pc n t) (ss n t) i hi
  constructor
  · apply one.greatest
    intro t
    have h : D ≤ avg 0 t := reg.lower ⟨0,t⟩
    rw [← normalize, scale]
    exact h
  · have h : Λ ≤ costAt (tables 0 e) i := one.lower e
    unfold costAt at h
    rw [chain]
    grind

/-- S(∅)=0 provides the missing nonnegativity in (6.2), including
    for the copy-normalized joint infimum. -/
theorem infima_nonneg (i : Nat)
    (S : Nat → Type) (tables : (n : Nat) → S n → Entropy k A)
    (ss : ∀ n t, SSA (tables n t)) (zero : ∀ n t, tables n t false false (empty k) = 0)
    (D Λ : A) (avg : (n : Nat) → S n → A)
    (normalize : ∀ n t, scale (avg n t) n = costAt (tables n t) i)
    (reg : IsInf (fun j : Sigma S => avg j.1 j.2) D)
    (one : IsInf (fun t => costAt (tables 0 t) i) Λ) :
    0 ≤ D ∧ 0 ≤ Λ := by
  have pos : ∀ n t, 0 ≤ costAt (tables n t) i := by
    intro n t
    have a := g_nonneg _ (zero n t) (ss n t) (other (W k i))
    have b := lost_nonneg _ (ss n t) (W k i)
    unfold costAt
    grind
  have sz : ∀ n, scale (0 : A) n = 0 := by
    intro n
    induction n with
    | zero => rfl
    | succ n ih => rw [scale, ih]; grind
  refine ⟨reg.greatest _ ?_, one.greatest _ (pos 0)⟩
  rintro ⟨n,t⟩
  apply scale_reflects _ _ n
  dsimp only
  rw [sz, normalize]
  exact pos n t


/- 4. (9.2) for any number n of blocks outside b (Section 9 needs n=4, which is not of the form 2k+1). -/
theorem anchor_any (n : Nat) (F : Bool → Bool → (Fin n → Prop) → A)
    (retain : ∀ X Y : Fin n → Prop, (∀ t, X t → Y t) → F false false X + F true false Y ≤ F true false X + F false false Y)
    (discard : ∀ X Y : Fin n → Prop, (∀ t, X t → Y t) → F true false X + F true true Y ≤ F true true X + F true false Y)
    (y z X Z : Fin n → Prop) (hy : ∀ t, y t → X t) (hz : ∀ t, z t → Z t) :
    let S := F; let e : Fin n → Prop := fun _ => False
    let I := fun U => S true true e + S false false U - S true true U
    I y + I z - I (fun t => y t ∨ z t) ≤
      (S true true e + S true false X - S true false e - S true true X) +
      (S true false e + S false false Z - S true false Z) := by
  let r : Region n → (Fin n → Prop) := fun X t => X ⟨t.val, by omega⟩
  let u : (Fin n → Prop) → Region n := fun X t => ∃ h : t.val < n, X ⟨t.val, h⟩
  have ru : ∀ X, r (u X) = X := fun X => funext fun t => propext ⟨fun ⟨_, h⟩ => h, fun h => ⟨t.isLt, h⟩⟩
  have re : r (empty n) = fun _ => False := rfl
  let H : Entropy n A := fun p q X => F p q (r X)
  have ss : SSA H := ⟨fun X Y h => retain _ _ (fun t => h _), fun X Y h => discard _ _ (fun t => h _)⟩
  have um : ∀ {X Y : Fin n → Prop}, (∀ t, X t → Y t) → sub (u X) (u Y) := fun h t ⟨a, b⟩ => ⟨a, h _ b⟩
  have := anchor H ss (u y) (u z) (u (fun t => y t ∨ z t)) (u X) (u Z) (um hy) (um hz)
    (um fun _ => Or.inl) (um fun _ => Or.inr)
  simp only [d, lost, g, H, ru, re] at this
  exact this

/- 5. All hypotheses of `optimized` hold together: GHZ copies, P trivial. Every bound is an equality. -/
noncomputable def ghzT (k n : Nat) : Entropy k Int := fun _ q X => ((n:Int)+1) * ghz k q false X
theorem scale_int (a : Int) (n : Nat) : scale a n = ((n:Int)+1) * a := by
  induction n with
  | zero => simp [scale]
  | succ n ih => rw [scale, ih, Int.natCast_succ]; grind
theorem total_mul (f : Nat → Int) (c : Int) (n) : total (fun i => c * f i) n = c * total f n := by
  induction n with
  | zero => simp [total]
  | succ n ih => rw [total, total, ih]; grind
theorem optimized_satisfiable (k : Nat) (hk : 1 ≤ k) :
    (∀ n, PureCuts (ghzT k n) ∧ SSA (ghzT k n) ∧
        cyclic (ghzT k n) = -((n:Int)+1) ∧ cost (ghzT k n) = (n:Int)+1) ∧
    d (ghzT k 0) (W k 0) = 1 ∧
    (-(cyclic (ghzT k 0)) ≤ 1 ∧ (1:Int) ≤ 1 ∧ (1:Int) ≤ d (ghzT k 0) (W k 0) - (0+0)) := by
  have pcT : ∀ n, PureCuts (ghzT k n) := fun n X => by
    have := ghz_pure k X; simp only [ghzT]; rw [show ghz k true false X = ghz k true true X from rfl, this]
  have ssT : ∀ n, SSA (ghzT k n) := fun n =>
    ⟨fun X Y h => by simp only [ghzT]; omega,
     fun X Y h => by
        have := Int.mul_le_mul_of_nonneg_left ((ghz_ssa k).retain X Y h) (show (0:Int) ≤ (n:Int)+1 by omega)
        rw [Int.mul_add, Int.mul_add] at this
        simp only [ghzT]
        rw [show ghz k true false X = ghz k true true X from rfl]
        exact this⟩
  have cyc : ∀ n, cyclic (ghzT k n) = ((n:Int)+1) * (-1) := fun n => by
    rw [← ghz_cyclic k hk]; unfold cyclic
    rw [Int.mul_sub, ← total_mul]
    congr 1
    congr 1
    funext i; simp only [term, ghzT, Int.mul_sub]
  obtain ⟨a, ha⟩ := W_ne k 0 hk (by omega)
  have e1 : ¬ ∀ t, empty k t := fun h => h ⟨0, by omega⟩
  have e2 : ∀ t, ¬ empty k t := fun t h => h
  have w1 : ¬ ∀ t, ¬ W k 0 t := fun h => h a ha
  have w2 : ¬ ∀ t, W k 0 t := fun h => by
    have := h ⟨2*k, by omega⟩; simp [W, segment] at this; omega
  have gz : ∀ n X, g (ghzT k n) X = 0 := fun n X => by
    simp only [g, ghzT, ghz]; simp [e2]
  have dz : ∀ n, d (ghzT k n) (W k 0) = (n:Int)+1 := fun n => by
    simp only [d, ghzT, ghz]; simp [e1, w1, w2]
  have cz : ∀ n, cost (ghzT k n) = (n:Int)+1 := fun n => by
    have := chain (ghzT k n) (W k 0); rw [dz, gz] at this
    unfold cost; rw [gz]; omega
  refine ⟨fun n => ⟨pcT n, ssT n, by rw [cyc]; simp, cz n⟩, by simpa using dz 0, ?_⟩
  rw [cyc, show -((((0 : Nat) : Int)+1) * (-1)) = -(-1 : Int) by decide]
  exact optimized (S := fun _ => Unit) (tables := fun n _ => ghzT k n)
    (pc := fun n _ => pcT n) (ss := fun n _ => ssT n)
    (C := -1) (D := 1) (Λ := 1) (m := 0) (avg := fun _ _ => 1)
    (extensive := fun n _ => by rw [cyc, scale_int])
    (normalize := fun n _ => by rw [cz]; show scale (1:Int) n = _; rw [scale_int]; omega)
    (reg := ⟨fun _ => Int.le_refl _, fun z h => h ⟨0, ()⟩⟩)
    (one := ⟨fun _ => by rw [cz]; omega, fun z h => by have := h (); rw [cz] at this; omega⟩)
    (e := ()) (paired := gz 0 _) (independent := gz 0 _)
end Entropy
end Bell.Cyclic

-- Dependency report for each named theorem.
#print axioms Bell.Cyclic.Entropy.ghz_pure
#print axioms Bell.Cyclic.Entropy.ghz_ssa
#print axioms Bell.Cyclic.Entropy.W_ne
#print axioms Bell.Cyclic.Entropy.V_ne
#print axioms Bell.Cyclic.Entropy.ghz_term
#print axioms Bell.Cyclic.Entropy.total_zero
#print axioms Bell.Cyclic.Entropy.ghz_cyclic
#print axioms Bell.Cyclic.Entropy.ghz_cost
#print axioms Bell.Cyclic.Entropy.g_nonneg
#print axioms Bell.Cyclic.Entropy.lost_nonneg
#print axioms Bell.Cyclic.Entropy.cost_nonneg
#print axioms Bell.Cyclic.Entropy.remote_redundant
#print axioms Bell.Cyclic.Entropy.extracted_tight_normalized
#print axioms Bell.Cyclic.Entropy.bad_ok
#print axioms Bell.Cyclic.Entropy.window_shift
#print axioms Bell.Cyclic.Entropy.rotate_term
#print axioms Bell.Cyclic.Entropy.total_congr
#print axioms Bell.Cyclic.Entropy.total_shift
#print axioms Bell.Cyclic.Entropy.cyclic_rotate
#print axioms Bell.Cyclic.Entropy.rotate_pure
#print axioms Bell.Cyclic.Entropy.rot_cyclic
#print axioms Bell.Cyclic.Entropy.rot_pure
#print axioms Bell.Cyclic.Entropy.rotate_ssa
#print axioms Bell.Cyclic.Entropy.rot_ssa
#print axioms Bell.Cyclic.Entropy.rot_eq
#print axioms Bell.Cyclic.Entropy.split_bound_every
#print axioms Bell.Cyclic.Entropy.optimized_every
#print axioms Bell.Cyclic.Entropy.infima_nonneg
#print axioms Bell.Cyclic.Entropy.anchor_any
#print axioms Bell.Cyclic.Entropy.scale_int
#print axioms Bell.Cyclic.Entropy.total_mul
#print axioms Bell.Cyclic.Entropy.optimized_satisfiable
