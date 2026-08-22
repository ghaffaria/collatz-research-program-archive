import Std

namespace CollatzAutonomy

/-- A smoke-test definition only; no termination claim is encoded here. -/
def collatzStep (n : Nat) : Nat :=
  if n % 2 = 0 then n / 2 else 3 * n + 1

theorem collatzStep_zero : collatzStep 0 = 0 := by
  native_decide

end CollatzAutonomy
