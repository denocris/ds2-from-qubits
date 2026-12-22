/-
  Formal statements accompanying
  "Quantum Clocks, Chiral Entanglement and Gravitational Time Dilation in AdS3".

  Toolchain: Lean 4.24.0, core library only (no Mathlib).
  Section A: identities proved for ALL values of the variables (kernel-checked, tactic `grind`).
  Section B: exact rational statements checked on bounded ranges of the integer labels
             (`decide +kernel` asks the kernel to reduce each finite decision problem).
-/

namespace Clocks

/-! ## A. Identities valid for all values of the variables -/

/-- Eq. (3.2), second equality, with denominators cleared by `t (t-1)`. -/
theorem eq_3_2_cleared (a s t : Int) :
    -8*a*s^2*(t-1) - 4*a*(a-1)*s*(s+1)*t - 4*a*(a + (a+1)*s)*t*(t-1)
      = -8*a*s*(s+t)*(t-1) - 4*a*(a-1)*s*(s+t)*t - 4*a^2*t*(t-1) := by
  grind

/-- Eq. (3.2) as written, over the rationals, away from the poles. -/
theorem eq_3_2 (a s t : Rat) (h0 : t ≠ 0) (h1 : t - 1 ≠ 0) :
    -8*a*(s^2/t + (a-1)/2 * (s*(s+1)/(t-1))) - 4*a*(a + (a+1)*s)
      = -8*a*s*(s+t)*(1/t + (a-1)/(2*(t-1))) - 4*a^2 := by
  grind

/-- Appendix A: `T Q` for `Q = 16 Q₂ + (16/3) Q₃`, i.e. the bracket
    `Q(t)(t-1) - t Q(t+1) = (2a/3)[(a+1)(t-1) - 6]` (times 3). -/
theorem appA_TQ (a t : Int) :
    3*((12*a + a*(a+1)*(2-t))*(t-1) - t*(12*a + a*(a+1)*(1-t)))
      = 3*(2*a*((a+1)*(t-1) - 6)) := by
  grind

/-- Sec. 9, "second witness": the algebraic core of the Cauchy–Schwarz step.
    With unit Bloch vectors this gives `(x₁ z₂ + z₁ x₂)² ≤ 1`. -/
theorem second_witness_core (x1 z1 x2 z2 : Rat) :
    (x1^2 + z1^2)*(x2^2 + z2^2) = (x1*z2 + z1*x2)^2 + (x1*x2 - z1*z2)^2 := by
  grind

/-- Eq. (9.3): two interval widths reconstruct the clock statistic.
    `B(1) = M`, `B(1/2) = M - S/8`  ⇒  `g₀ B(1) + 8 (g₁-g₀)(B(1)-B(1/2)) = g₀ M + (g₁-g₀) S`. -/
theorem eq_9_3 (g0 g1 M S : Rat) :
    g0*M + 8*(g1-g0)*(M - (M - S/8)) = g0*M + (g1-g0)*S := by
  grind

/-- Sec. 7.1: stationarity of `2 (h + d c) √(1-c²)` is `2 d c² + h c - d = 0`;
    here the equivalent polynomial statement `d (1-c²) = (h + d c) c`. -/
theorem stationarity (h d c : Rat) (hc : 2*d*c^2 + h*c - d = 0) :
    d*(1 - c^2) = (h + d*c)*c := by
  grind

/-- Eq. (6.2)/(6.4): the Chu–Vandermonde identity for the weights at `D = 20`, `j = 0`,
    for every `t`.  It is `Σ_k w_k (2)_k/(t)_k = -(24/9240) (t-24)_3/(t)_3` multiplied through by
    `385 · t (t+1)(t+2)` (note `385 · 24 = 9240`): the weighted sum vanishes at `t = 22, 23, 24`
    and equals one at `t = 2`. -/
theorem weights_D20 (t : Int) :
    -1*(t*(t+1)*(t+2)) + 36*2*((t+1)*(t+2)) - 300*(2*3)*(t+2) + 650*(2*3*4)
      = -((t-24)*(t-23)*(t-22)) := by
  grind

/-! ## B. Exact rational checks on bounded ranges -/

/-- rising factorial `(x)_n` -/
def rf (x : Rat) : Nat → Rat
  | 0 => 1
  | n+1 => rf x n * (x + n)

def fact : Nat → Rat
  | 0 => 1
  | n+1 => fact n * (n+1)

def choose : Nat → Nat → Nat
  | _, 0 => 1
  | 0, _+1 => 0
  | n+1, k+1 => choose n k + choose n (k+1)

def sumTo (n : Nat) (f : Nat → Rat) : Rat := (List.range (n+1)).foldl (fun acc k => acc + f k) 0

/-- generalized-free coefficient `p_n`, eq. (4.2) -/
def p (n : Nat) (a : Rat) : Rat := rf 2 n * rf a n / (fact n * rf (a + n + 1) n)

/-- `[z^k] K_n(z)`, eq. (4.2) -/
def kap (k n : Nat) (a : Rat) : Rat :=
  if k < n then 0 else rf (n+2) (k-n) ^ 2 / (rf (a + 2 + 2*n) (k-n) * fact (k-n))

/-- `π_{kn}`, eq. (5.1) -/
def pi' (k n : Nat) (a : Rat) : Rat := p n a * kap k n a / (k+1)

/-- eq. (1.1) -/
def gammaE (n m : Nat) (a : Rat) : Rat :=
  let r : Nat := min n m;
  (-8 : Rat) * (r+1) * (a + r) * (1 - (if n = m then 1/(a + 2*r + 1) else 0))

/-- return matrix element, eq. (5.1) -/
def v (k j : Nat) (a : Rat) : Rat :=
  sumTo k fun n => sumTo j fun m => pi' k n a * pi' j m a * gammaE n m a

/-- weights, eq. (6.2) -/
def w (d k : Nat) (D : Rat) : Rat :=
  (if (d - k) % 2 = 0 then 1 else -1) * (choose d k : Nat) * rf (2 + k) (d - k) * rf (D + 1 + d) k / rf D d

def all (lo hi : Nat) (f : Nat → Bool) : Bool := (List.range (hi + 1 - lo)).all fun i => f (lo + i)

/-- `Σ_n π_{kn}(a) = 1`  (below eq. (5.1)), for `a = 2..25`, `k = 0..10`. -/
theorem pi_normalised :
    (all 2 25 fun a => all 0 10 fun k => sumTo k (fun n => pi' k n a) == 1) = true := by
  decide +kernel

/-- The Casimir identity (C.4), for `a = 2..25`, `j = 0..10`. -/
theorem casimir_C4 :
    (all 2 25 fun a => all 0 10 fun j =>
      sumTo j (fun m => p m a * (m+1) * ((a:Rat) + m) * kap j m a) == (a:Rat) * (j+1)^2) = true := by
  decide +kernel

/-- Examples (4.4): `γ₀₀ = -8a²/(a+1)`, `γ₁₁ = -16(a+1)(a+2)/(a+3)`. -/
theorem examples_4_4 :
    (all 2 40 fun a => gammaE 0 0 a == -8*(a:Rat)^2/(a+1) &&
                       gammaE 1 1 a == -16*((a:Rat)+1)*(a+2)/(a+3) &&
                       gammaE 3 0 a == -8*(a:Rat) && gammaE 5 1 a == -16*((a:Rat)+1)) = true := by
  decide +kernel

/-- Sum rule (6.3) for the Einstein tower: `Σ_k w_k f_{kj} = -8 (j+1)`,
    for `D = 2..20`, `j = 0..4`. -/
theorem sum_rule_einstein :
    (all 2 20 fun D => all 0 4 fun j =>
      sumTo (j+3) (fun k => w (j+3) k D * (v k j ((D:Rat)+1) - v k j D)) == -8*((j:Rat)+1)) = true := by
  decide +kernel

/-- Contact-independence, in the form actually used: the weights annihilate the
    contribution of EVERY block `(n₀,m₀)` with `n₀ ≤ j+1`, `m₀ ≤ j`, in either branch.
    Hence any change of `γ_{nm}` on those entries (in particular the contact terms,
    supported on `|n-m| ≤ 1`) drops out of (6.3).  `D = 2..20`, `j = 0..4`. -/
theorem sum_rule_kills_low_blocks :
    (all 2 20 fun D => all 0 4 fun j => all 0 (j+1) fun n0 => all 0 j fun m0 =>
      sumTo (j+3) (fun k => w (j+3) k D * (pi' k n0 D * pi' j m0 D)) == 0 &&
      sumTo (j+3) (fun k => w (j+3) k D * (pi' k n0 ((D:Rat)+1) * pi' j m0 ((D:Rat)+1))) == 0) = true := by
  decide +kernel

/-- Eq. (6.4): the four weights at `D = 20`. -/
theorem weights_6_4 :
    (w 3 0 20 == -1/385 && w 3 1 20 == 36/385 && w 3 2 20 == -300/385 && w 3 3 20 == 650/385) = true := by
  decide +kernel

/-- App. E: closed form of `f_{k0}` for Einstein exchange, `D = 2..20`, `k = 0..12`. -/
theorem f_k0_closed :
    (all 2 20 fun D => all 0 12 fun k =>
      v k 0 ((D:Rat)+1) - v k 0 D + 8
        == 8 * rf 2 k / (((D:Rat)+1) * rf ((D:Rat)+2) k) * ((1 - (D:Rat)*k) / ((D:Rat) + 2 + k))) = true := by
  decide +kernel

#print axioms eq_3_2_cleared
#print axioms eq_3_2
#print axioms appA_TQ
#print axioms second_witness_core
#print axioms eq_9_3
#print axioms stationarity
#print axioms weights_D20
#print axioms pi_normalised
#print axioms casimir_C4
#print axioms examples_4_4
#print axioms sum_rule_einstein
#print axioms sum_rule_kills_low_blocks
#print axioms weights_6_4
#print axioms f_k0_closed

end Clocks
