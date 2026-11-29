import Std

namespace WidthTwo

def relu (x : Rat) := if 0 < x then x else 0

/-- Every clipped image of a rational affine line belongs to the horizontal
axis, the vertical axis, or the single affine image of that entire line. -/
theorem one_line_or_axes (x y dx dy a b c d e f t : Rat) :
    let u := relu (a * (x + t*dx) + b * (y + t*dy) + e)
    let v := relu (c * (x + t*dx) + d * (y + t*dy) + f)
    u = 0 ∨ v = 0 ∨
      (u = a*x + b*y + e + t*(a*dx + b*dy) ∧
       v = c*x + d*y + f + t*(c*dx + d*dy)) := by
  dsimp [relu]
  split <;> split <;> grind

#print axioms one_line_or_axes
end WidthTwo
