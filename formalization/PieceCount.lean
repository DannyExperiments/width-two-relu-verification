import Std

namespace WidthTwo

/-- Given the geometric one-layer estimates for lines and pieces,
the merged representation has linear line count and quadratic piece count. -/
theorem count_bounds (lines pieces : Nat → Nat)
    (l0 : lines 0 ≤ 1) (p0 : pieces 0 ≤ 1)
    (lines_step : ∀ t, lines (t+1) ≤ lines t + 2)
    (pieces_step : ∀ t, pieces (t+1) ≤ pieces t + 2 * lines t) :
    ∀ t, lines t ≤ 1 + 2*t ∧ pieces t ≤ 1 + 2*t*t := by
  intro t
  induction t with
  | zero => simpa using And.intro l0 p0
  | succ t ih =>
    obtain ⟨hl, hp⟩ := ih
    have ls := lines_step t
    have ps := pieces_step t
    simp only [Nat.mul_add, Nat.add_mul, Nat.mul_one] at *
    constructor <;> omega

#print axioms count_bounds
end WidthTwo
