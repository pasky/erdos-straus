import Mathlib.Tactic

/-! The two-slot split in `notes/z108/REFINE.md`. All data here are rational.
    Integrality via the overflow lcm and all counting inputs are on paper. -/
namespace ES.Refine

/-- The extra pair, read in reverse, recovers the *original* last reciprocal. -/
theorem split {m n x y D Z L : ℚ} (hn : 0 < n)
    (hx : 0 < x) (hy : 0 < y) (hd : 0 < D) (hz : 0 < Z) (hl : 0 < L)
    (packet : m / n = 1 / x + 1 / y + D / Z) :
    let T := m * Z - n * D
    let b := L * x * T / D
    let c := L * y * T / D
    0 < T ∧ 0 < b ∧ 0 < c ∧ b * y = c * x ∧
      D / Z = n * L * (1 / b + 1 / c) ∧
      m / (n ^ 2 * L) = 1 / (n * L * x) + 1 / (n * L * y) + 1 / b + 1 / c := by
  let T := m * Z - n * D
  have ht : T = n * Z * (1 / x + 1 / y) := by
    dsimp [T]
    field_simp at packet ⊢
    linarith only [packet]
  have hp : 0 < T := by rw [ht]; positivity
  change 0 < T ∧ _
  have h : D / Z = n * L * (1 / (L * x * T / D) + 1 / (L * y * T / D)) := by
    rw [ht]
    field_simp
  refine ⟨hp, ?_, ?_, ?_, h, ?_⟩
  · change 0 < L * x * T / D
    positivity
  · change 0 < L * y * T / D
    positivity
  · ring
  · have eq := congrArg (fun q : ℚ => q / (n * L)) packet
    rw [h] at eq
    change m / (n ^ 2 * L) = 1 / (n * L * x) + 1 / (n * L * y) +
      1 / (L * x * T / D) + 1 / (L * y * T / D)
    field_simp at eq ⊢
    linarith only [eq]

#print axioms split
end ES.Refine
