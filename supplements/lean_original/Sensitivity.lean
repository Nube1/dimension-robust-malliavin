import Mathlib.Analysis.Calculus.Deriv.Comp
import Mathlib.Analysis.Calculus.Deriv.Mul
import Mathlib.Analysis.Calculus.Deriv.Add
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

namespace Sensitivity

-- Eq. (5): scalar cancellation of the implicit optimizer term.
theorem envelope_cancel (fa fx xa lam gx ga : ℝ)
    (stationary : fx = lam * gx) (feasible : gx * xa = -ga) :
    fa + fx * xa = fa - lam * ga := by
  rw [stationary, mul_assoc, feasible]
  ring

-- Eq. (6): differentiated active affine boundary.
theorem endpoint_speed (alpha alpha' beta' s s' : ℝ)
    (hn : alpha ≠ 0) (h : alpha' * s + alpha * s' = beta') :
    s' = (beta' - alpha' * s) / alpha := by
  apply (eq_div_iff hn).2
  linarith [mul_comm alpha s']

-- Eq. (6): actual chain rule for the conditional CDF.
theorem chord_chain (Phi a b : ℝ → ℝ) (t da db pa pb : ℝ)
    (ha : HasDerivAt a da t) (hb : HasDerivAt b db t)
    (hpa : HasDerivAt Phi pa (a t)) (hpb : HasDerivAt Phi pb (b t)) :
    HasDerivAt (fun x => Phi (b x) - Phi (a x)) (pb * db - pa * da) t := by
  exact (hpb.comp t hb).sub (hpa.comp t ha)

-- Corollary 2: pointwise squared bound before taking expectations.
theorem two_endpoint_bound (x y M : ℝ) (hx : x ^ 2 ≤ M) (hy : y ^ 2 ≤ M) :
    (x - y) ^ 2 ≤ 4 * M := by
  nlinarith [sq_nonneg (x + y)]

-- Theorem 10: arithmetic step of margin stability.
theorem margin_ratio (m eps numerator denom : ℝ)
    (he : 0 ≤ eps) (hm : eps < m) (hd : 0 < denom)
    (hn : m - eps ≤ numerator) (hu : denom ≤ 1 + eps) :
    (m - eps) / (1 + eps) ≤ numerator / denom := by
  have hp : 0 < 1 + eps := by linarith
  apply (div_le_div_iff₀ hp hd).2
  calc
    (m - eps) * denom ≤ (m - eps) * (1 + eps) :=
      mul_le_mul_of_nonneg_left hu (by linarith)
    _ ≤ numerator * (1 + eps) := mul_le_mul_of_nonneg_right hn hp.le

-- Theorem 11: equivalence, given residual flux identity.
theorem flux_iff (conditional q flux : ℝ) (h : conditional = q + flux) :
    conditional = q ↔ flux = 0 := by
  constructor <;> intro he <;> linarith

-- Theorem 11: explicit half-space flux example.
theorem halfspace_flux (y phi Phi : ℝ) :
    (phi - y * Phi) / 2 - phi = y * (-Phi / 2) - phi / 2 := by ring

-- Theorem 13: exact L² remainder expansion from the moment identities.
theorem covariance_remainder (r2 t V cross meanR meanL : ℝ)
    (hr : meanR = 1) (hl : meanL = 0) (hc : cross = t * V) :
    r2 + 1 + t ^ 2 * V - 2 * meanR - 2 * t * cross + 2 * t * meanL =
      r2 - 1 - t ^ 2 * V := by rw [hr, hl, hc]; ring

-- Eq. (4): variance decomposition implies monotonicity.
theorem variance_monotone (v vc residual : ℝ)
    (h : v = vc + residual) (hr : 0 ≤ residual) : vc ≤ v := by linarith

-- Thm. 8: algebra for completing a scalar quadratic.
theorem square_completion (b z a q : ℝ) (hb : b ≠ 0) :
    b * z ^ 2 + 2 * a * z + q =
      b * (z + a / b) ^ 2 + q - a ^ 2 / b := by
  field_simp
  <;> ring

-- Eq. (10): radial derivative, given derivative of primitive.
theorem polar_chain (G rho : ℝ → ℝ) (t dG drho : ℝ)
    (hG : HasDerivAt G dG (rho t)) (hr : HasDerivAt rho drho t) :
    HasDerivAt (fun x => G (rho x)) (dG * drho) t := hG.comp t hr

-- §8.3: count-score variance algebra, given Poisson moments.
theorem poisson_score_variance (lam T EN EN2 : ℝ) (hl : lam ≠ 0)
    (hm : EN = lam * T) (h2 : EN2 = lam * T + (lam * T)^2) :
    EN2 / lam^2 - 2 * T * EN / lam + T^2 = T / lam := by
  rw [hm, h2]
  field_simp
  <;> ring

-- §9.1: independent nuisance-score variance expansion.
theorem nuisance_variance (main nuisance cross : ℝ) (hc : cross = 0) :
    main + 2 * cross + nuisance = main + nuisance := by rw [hc]; ring

-- §11: common-random-number FD squared difference bound.
theorem fd_indicator_bound (a b : ℝ) (ha : a = 0 ∨ a = 1)
    (hb : b = 0 ∨ b = 1) : (a - b)^2 ≤ 1 := by
  rcases ha with h|h <;> rcases hb with g|g <;> rw [h,g] <;> norm_num

end Sensitivity
#print axioms Sensitivity.envelope_cancel
#print axioms Sensitivity.endpoint_speed
#print axioms Sensitivity.chord_chain
#print axioms Sensitivity.two_endpoint_bound
#print axioms Sensitivity.margin_ratio
#print axioms Sensitivity.flux_iff
#print axioms Sensitivity.halfspace_flux
#print axioms Sensitivity.covariance_remainder
#print axioms Sensitivity.variance_monotone
#print axioms Sensitivity.square_completion
#print axioms Sensitivity.polar_chain
#print axioms Sensitivity.poisson_score_variance
#print axioms Sensitivity.nuisance_variance
#print axioms Sensitivity.fd_indicator_bound
