import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.NormNum

namespace CreaseExtension

-- Inner products have been expanded to their scalar entries.
theorem general_jump (bi bj ni nj r : ℝ) (hi : ni ≠ 0) (hj : nj ≠ 0) :
    (-bi / ni) * (ni - r) + (bj / nj) * (r - nj) =
      -bi * (1 - r / ni) - bj * (1 - r / nj) := by
  field_simp
  <;> ring

theorem unit_jump (bi bj r : ℝ) :
    -bi * (1 - r) + bj * (r - 1) = -(bi + bj) * (1 - r) := by ring

theorem parallel_jump (bi bj lam : ℝ) (hl : lam ≠ 0) :
    -bi * (1 - 1 / lam) - bj * (1 - lam) =
      bj * (lam - 1) - bi * (1 - 1 / lam) := by ring

theorem parallel_cancellation (bj lam : ℝ) (hl : lam ≠ 0) :
    bj * (lam - 1) - (lam * bj) * (1 - 1 / lam) = 0 := by
  field_simp
  <;> ring

-- Matrix entries xij = v_i ⋅ q_j. Each row sums to zero.
theorem triangle_obstruction (x11 x12 x13 x21 x22 x23 x31 x32 x33 : ℝ)
    (d1 : x11 = -1) (d2 : x22 = -1) (d3 : x33 = -1)
    (r1 : x11 + x12 + x13 = 0)
    (r2 : x21 + x22 + x23 = 0)
    (r3 : x31 + x32 + x33 = 0)
    (p12 : x12 + x21 = -2)
    (p13 : x13 + x31 = -2)
    (p23 : x23 + x32 = -2) : False := by linarith

-- For a strict interior root, s = sqrt(alpha²+4 beta delta),
-- hence -s < alpha < s. Here those inequalities are hypotheses.
theorem quadratic_ratio_bound (alpha beta s : ℝ)
    (hb : 0 < beta) (hs : 0 < s) (ha : -s < alpha) (ha' : alpha < s) :
    0 < (-alpha + s) / (2 * beta * s) ∧
      (-alpha + s) / (2 * beta * s) < 1 / beta := by
  have hd : 0 < 2 * beta * s := by positivity
  constructor
  · exact div_pos (by linarith) hd
  · apply (div_lt_div_iff₀ hd hb).2
    nlinarith [mul_pos hb (show 0 < alpha + s by linarith)]

theorem radial_root_identity (rho alpha beta delta : ℝ)
    (h : beta * rho^2 + alpha * rho = delta) :
    (alpha + 2 * beta * rho)^2 = alpha^2 + 4 * beta * delta := by
  rw [← h]
  ring

-- A scalar derivative bound with a dominating threshold Lipschitz constant.
theorem bounded_product (x y L c : ℝ) (hc : 0 < c)
    (hx : |x| ≤ L) (hy : |y| ≤ 1 / c) : |x * y| ≤ L / c := by
  have hL : 0 ≤ L := le_trans (abs_nonneg x) hx
  calc
    |x * y| = |x| * |y| := abs_mul x y
    _ ≤ L * (1 / c) := mul_le_mul hx hy (abs_nonneg y) hL
    _ = L / c := by simp [div_eq_mul_inv]

end CreaseExtension
#print axioms CreaseExtension.general_jump
#print axioms CreaseExtension.unit_jump
#print axioms CreaseExtension.parallel_jump
#print axioms CreaseExtension.parallel_cancellation
#print axioms CreaseExtension.triangle_obstruction
#print axioms CreaseExtension.quadratic_ratio_bound
#print axioms CreaseExtension.radial_root_identity
#print axioms CreaseExtension.bounded_product
