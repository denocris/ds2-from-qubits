import Network
/- Referee additions: Table 2 as a Lean object, its minimum cuts, and both directions of (4.1). -/
set_option linter.unusedSectionVars false
namespace Bell.Network
open Lean.Grind

/-- Terminals A, B, C, D, E, F, G, O are 0..7, internal vertices a..k are 8..18.
    nb j lists the neighbours of internal vertex j with smaller label, with multiplicity. -/
def nb : Nat → List Nat
  | 8 => [0,0] | 9 => [0,0] | 10 => [0,2] | 11 => [0,2]
  | 12 => [1,3,8,10] | 13 => [1,5,9,10] | 14 => [1,6,9,11] | 15 => [1,4,8,11]
  | 16 => [1,7,8,9] | 17 => [3,4,7,8] | 18 => [5,6,7,9] | _ => []
def E : Nat → Nat → List (Nat × Nat)
  | 0, _ => []
  | n+1, j => (nb j).map (fun v => (j,v)) ++ E n (j+1)
def G := E 11 8
/-- The 36 unit edges of Table 2, printed. -/
theorem G_explicit : G = [(8,0),(8,0),(9,0),(9,0),(10,0),(10,2),(11,0),(11,2),
   (12,1),(12,3),(12,8),(12,10),(13,1),(13,5),(13,9),(13,10),(14,1),(14,6),(14,9),(14,11),
   (15,1),(15,4),(15,8),(15,11),(16,1),(16,7),(16,8),(16,9),(17,3),(17,4),(17,7),(17,8),
   (18,5),(18,6),(18,7),(18,9)] := by decide

def count (q : Nat → Bool) : List (Nat × Nat) → Nat
  | [] => 0
  | (a,b) :: r => (if q a = q b then 0 else 1) + count q r
def lvl (M : Nat) (b : Bool) : List Nat → Nat
  | [] => 0
  | v :: r => (if b = bit M v then 0 else 1) + lvl M b r
def mc : Nat → Nat → Nat → Nat
  | 0, _, _ => 0
  | n+1, j, M => min (lvl M false (nb j) + mc n (j+1) M) (lvl M true (nb j) + mc n (j+1) (M ||| 2^j))
/-- Minimum cut of Table 2 on the terminal mask m. -/
def x (m : Nat) : Nat := mc 11 8 (m % 256)

theorem count_append (q l r) : count q (l ++ r) = count q l + count q r := by
  induction l with
  | nil => simp [count]
  | cons e l ih => rcases e with ⟨a,b⟩; rw [List.cons_append, count, count, ih]; omega
theorem count_level (q : Nat → Bool) (M j : Nat) (l : List Nat) (h : ∀ v ∈ l, bit M v = q v) :
    count q (l.map (fun v => (j,v))) = lvl M (q j) l := by
  induction l with
  | nil => rfl
  | cons v l ih =>
    rw [List.map_cons, count, lvl, ih (fun v hv => h v (by simp [hv])), h v (by simp)]
theorem nb_lt (j : Nat) : ∀ v ∈ nb j, v < j := by
  unfold nb; split <;> simp
theorem bit_or (M j v : Nat) : bit (M ||| 2^j) v = if v = j then true else bit M v := by
  simp only [bit_eq, Nat.testBit_or, Nat.testBit_two_pow]
  by_cases e : v = j
  · subst e; simp
  · simp [e]; omega
theorem bit_top (M j : Nat) (h : M < 2^j) : bit M j = false := by
  rw [bit_eq]; exact Nat.testBit_lt_two_pow h

theorem mc_le (n : Nat) : ∀ j M (q : Nat → Bool), M < 2^j → (∀ v, v < j → bit M v = q v) →
    mc n j M ≤ count q (E n j) := by
  induction n with
  | zero => intro j M q _ _; exact Nat.zero_le _
  | succ n ih =>
    intro j M q hM h
    rw [mc, E, count_append, count_level q M j (nb j) (fun v hv => h v (nb_lt j v hv))]
    have hM' : M < 2^(j+1) := by rw [Nat.pow_succ]; omega
    cases hq : q j
    · refine Nat.le_trans (Nat.min_le_left _ _) (Nat.add_le_add_left (ih (j+1) M q hM' ?_) _)
      intro v hv; by_cases e : v = j
      · subst e; rw [hq, bit_top M v hM]
      · exact h v (by omega)
    · refine Nat.le_trans (Nat.min_le_right _ _) (Nat.add_le_add_left (ih (j+1) _ q
        (Nat.or_lt_two_pow hM' (Nat.pow_lt_pow_right (by omega) (by omega))) ?_) _)
      intro v hv; rw [bit_or M j v]; by_cases e : v = j
      · subst e; simp [hq]
      · simp [e]; exact h v (by omega)
theorem mc_attained (n : Nat) : ∀ j M, M < 2^j →
    ∃ q : Nat → Bool, (∀ v, v < j → q v = bit M v) ∧ count q (E n j) = mc n j M := by
  induction n with
  | zero => intro j M _; exact ⟨bit M, fun _ _ => rfl, rfl⟩
  | succ n ih =>
    intro j M hM
    have hM' : M < 2^(j+1) := by rw [Nat.pow_succ]; omega
    rw [mc, E]
    obtain ⟨q0,a1,a2⟩ := ih (j+1) M hM'
    obtain ⟨q1,b1,b2⟩ := ih (j+1) (M ||| 2^j) (Nat.or_lt_two_pow hM' (Nat.pow_lt_pow_right (by omega) (by omega)))
    by_cases c : lvl M false (nb j) + mc n (j+1) M ≤ lvl M true (nb j) + mc n (j+1) (M ||| 2^j)
    · refine ⟨q0, fun v hv => a1 v (by omega), ?_⟩
      rw [count_append, a2, Nat.min_eq_left c,
        count_level q0 M j (nb j) (fun v hv => (a1 v (by have := nb_lt j v hv; omega)).symm),
        a1 j (by omega), bit_top M j hM]
    · have hb : ∀ v, v < j → q1 v = bit M v := fun v hv => by
        rw [b1 v (by omega), bit_or M j v, if_neg (by omega)]
      refine ⟨q1, hb, ?_⟩
      rw [count_append, b2, Nat.min_eq_right (by omega),
        count_level q1 M j (nb j) (fun v hv => (hb v (nb_lt j v hv)).symm),
        b1 j (by omega), bit_or M j j, if_pos rfl]

theorem bit_mod (m i : Nat) (h : i < 8) : bit (m % 256) i = bit m i := by
  rw [bit_eq, bit_eq, show 256 = 2^8 by rfl, Nat.testBit_mod_two_pow]; simp [h]

/- Every minimum used by 𝒲, evaluated by the kernel over all 2048 internal assignments. -/
set_option maxRecDepth 100000
set_option maxHeartbeats 0
theorem x29 : x 29 = 8 := by decide +kernel
theorem x46 : x 46 = 9 := by decide +kernel
theorem x86 : x 86 = 9 := by decide +kernel
theorem x101 : x 101 = 8 := by decide +kernel
theorem x2 : x 2 = 5 := by decide +kernel
theorem x25 : x 25 = 10 := by decide +kernel
theorem x53 : x 53 = 12 := by decide +kernel
theorem x62 : x 62 = 11 := by decide +kernel
theorem x77 : x 77 = 12 := by decide +kernel
theorem x97 : x 97 = 10 := by decide +kernel
theorem x118 : x 118 = 11 := by decide +kernel
theorem x1 : x 1 = 6 := by decide +kernel
theorem x3 : x 3 = 9 := by decide +kernel
theorem xCO : x 4 + x 127 = x 123 := by decide +kernel
theorem xDO : x 8 + x 127 = x 119 := by decide +kernel
theorem xGO : x 64 + x 127 = x 63 := by decide +kernel
set_option maxRecDepth 512
set_option maxHeartbeats 200000

variable {A : Type} [IntModule A]
def edges (u : A) (l : List (Nat × Nat)) : List (Edge Nat A) := l.map fun e => ⟨e.1, e.2, u⟩
theorem cost_edges (u : A) (q : Shore Nat) (l) : cost q (edges u l) = copies u (count q l) := by
  induction l with
  | nil => rfl
  | cons e l ih =>
    rcases e with ⟨a,b⟩
    show (if q a = q b then 0 else u) + cost q (edges u l) = _
    rw [ih, count]; by_cases h : q a = q b
    · simp [h]; grind
    · rw [if_neg h, if_neg h, Nat.add_comm 1, copies]
theorem copies_add (u : A) (a b : Nat) : copies u (a+b) = copies u a + copies u b := by
  induction a with
  | zero => simp [copies]; grind
  | succ a ih => rw [Nat.succ_add, copies, ih, copies]; grind

/-- 𝒲(x)=0 for the actual network: the hypothesis `sat` is discharged. -/
theorem saturated (u : A) : witness (fun m => copies u (x m)) = 0 := by
  simp only [witness, ju, x29,x46,x86,x101,x2,x25,x53,x62,x77,x97,x118, ← xCO, ← xDO, ← xGO, copies_add]
  simp only [copies]
  grind

variable [LE A] [LT A] [Std.IsLinearOrder A] [Std.LawfulOrderLT A] [OrderedAdd A]
def Realizes {T : Type} (es : List (Edge T A)) (t : Fin 8 → T) (s : Nat → A) : Prop :=
  (∀ e ∈ es, 0 ≤ e.weight) ∧ ∀ m, ∃ p, Traces t m p ∧ cost p es = s m ∧ ∀ q, Traces t m q → s m ≤ cost q es

/-- Both directions of (4.1). For the paper use unit u = 1 and signed shift w = λ - 1. -/
theorem threshold (u w : A) (hu : 0 ≤ u) :
    (∃ (T : Type) (es : List (Edge T A)) (t : Fin 8 → T), Realizes es t (fun m => copies u (x m) + ab w m))
      ↔ 0 ≤ w := by
  constructor
  · rintro ⟨T, es, t, h1, h2⟩
    exact necessary_shift es t (fun m => copies u (x m)) w (saturated u) h1 h2
  · intro hw
    refine ⟨Nat, ⟨0,1,w⟩ :: edges u G, fun i => i.val, ?_, ?_⟩
    · intro e he
      simp only [edges, List.mem_cons, List.mem_map] at he
      rcases he with rfl | ⟨_,_,rfl⟩ <;> assumption
    · intro m
      have hc : ∀ q : Shore Nat, Traces (fun i : Fin 8 => i.val) m q →
          cost q (⟨0,1,w⟩ :: edges u G) = ab w m + copies u (count q G) := by
        intro q hq
        have h0 := hq 0; have h1 := hq 1
        simp only [cost, cost_edges, ab]
        rw [show q 0 = bit m 0 from h0, show q 1 = bit m 1 from h1]
      have hm : m % 256 < 2^8 := Nat.mod_lt _ (by decide)
      obtain ⟨q, h1, h2⟩ := mc_attained 11 8 (m % 256) hm
      rw [show E 11 8 = G from rfl] at h2
      refine ⟨q, fun i => by rw [h1 _ i.isLt, bit_mod _ _ i.isLt], ?_, ?_⟩
      · rw [hc q (fun i => by rw [h1 _ i.isLt, bit_mod _ _ i.isLt]), h2]; show _ = copies u (mc 11 8 (m % 256)) + _; grind
      · intro q hq
        have := copies_mono u hu (mc_le 11 8 (m % 256) q hm (fun v hv => by
          rw [bit_mod _ _ hv]; exact (hq ⟨v, hv⟩).symm))
        rw [show E 11 8 = G from rfl] at this
        rw [hc q hq]; show copies u (mc 11 8 (m % 256)) + _ ≤ _; grind

/-- Complement symmetry is a consequence of `minimum`. -/
theorem complement {T : Type} (es : List (Edge T A)) (t : Fin 8 → T) (s : Nat → A) (h : Realizes es t s)
    (m m' : Nat) (c : ∀ i : Fin 8, bit m' i.val = !bit m i.val) : s m' = s m := by
  have cc : ∀ (q : Shore T) (l : List (Edge T A)), cost (fun v => !q v) l = cost q l := by
    intro q l; induction l with
    | nil => rfl
    | cons e l ih => rw [cost, cost, ih]; simp
  have le : ∀ a b, (∀ i : Fin 8, bit b i.val = !bit a i.val) → s b ≤ s a := by
    intro a b hab
    obtain ⟨p, h1, h2, _⟩ := h.2 a
    obtain ⟨_, _, _, h3⟩ := h.2 b
    have := h3 (fun v => !p v) (fun i => by rw [hab i, ← h1 i])
    rw [cc, h2] at this; exact this
  have a := le m m' c
  have b := le m' m (fun i => by rw [c i]; simp)
  grind
end Bell.Network

-- Dependency report for each named theorem.
#print axioms Bell.Network.G_explicit
#print axioms Bell.Network.count_append
#print axioms Bell.Network.count_level
#print axioms Bell.Network.nb_lt
#print axioms Bell.Network.bit_or
#print axioms Bell.Network.bit_top
#print axioms Bell.Network.mc_le
#print axioms Bell.Network.mc_attained
#print axioms Bell.Network.bit_mod
#print axioms Bell.Network.x29
#print axioms Bell.Network.x46
#print axioms Bell.Network.x86
#print axioms Bell.Network.x101
#print axioms Bell.Network.x2
#print axioms Bell.Network.x25
#print axioms Bell.Network.x53
#print axioms Bell.Network.x62
#print axioms Bell.Network.x77
#print axioms Bell.Network.x97
#print axioms Bell.Network.x118
#print axioms Bell.Network.x1
#print axioms Bell.Network.x3
#print axioms Bell.Network.xCO
#print axioms Bell.Network.xDO
#print axioms Bell.Network.xGO
#print axioms Bell.Network.cost_edges
#print axioms Bell.Network.copies_add
#print axioms Bell.Network.saturated
#print axioms Bell.Network.threshold
#print axioms Bell.Network.complement
