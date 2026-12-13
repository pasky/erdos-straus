import Mathlib.Tactic

/-! Positive-remainder eliminations from `notes/z99/ENDPOINT.md`.
The preceding size estimates (including the use of integer abc), unit
conditions and integrality of the inputs are *not* formalized here. -/
namespace ES.RationalEndpoint

private theorem small_factor {x y z : ℤ} (hz : 0 < z)
    (h : x * y = z) : y ≤ z :=
  Int.le_of_dvd hz ⟨x, by rw [mul_comm, h]⟩

/-- The two remainders in (10) control the *larger* contact index
using only the smaller one. All quantities are ordinary integers. -/
theorem bound_P {a r I u q H J Z Δ : ℤ}
    (hi : 0 < I) (hu : 0 < u) (hq : 0 < q) (hh : 0 < H)
    (hj : 0 < J) (hz : 0 < Z) (hd : 0 < Δ)
    (carry : I * a = J * Z + q^2 * H) (defect : Δ = r * H * J - u * a) :
    max H J ≤ I * Δ + u * (Z + q^2) * min H J := by
  have h₁ : (r * I * J - u * q^2) * H = I * Δ + u * J * Z := by
    linear_combination u * carry - I * defect
  have h₂ : (r * I * H - u * Z) * J = I * Δ + u * q^2 * H := by
    linear_combination u * carry - I * defect
  rcases le_total H J with h | h
  · rw [max_eq_right h, min_eq_left h]
    have hb := small_factor (by positivity) h₂
    linarith only [hb, show 0 < u * Z * H by positivity]
  · rw [max_eq_left h, min_eq_right h]
    have hb := small_factor (by positivity) h₁
    linarith only [hb, show 0 < u * q^2 * J by positivity]

/-- The Q closing step. No inequality for `a` or `m` is assumed.
The hypotheses encode `H`, `f`, the complementary slot, and the second
contact quotient `R`. -/
theorem bound_Q {p q a b c m F H f R : ℤ}
    (hp : 0 < p) (hq : 0 < q) (hc : 0 < c)
    (hh : 0 < H) (hf : 0 < f) (hr : 0 < R)
    (height : F * H = p * a + q * b) (link : b * f = F * a + c)
    (shift : m * a * c = F + f) (contact : F * R = p * f^2 + q * m * c^2) :
    let L := H * f - q * a
    F * L = p * a * f + q * c ∧ a ≤ q * c * H + L^2 ∧ m ≤ f * R + p * f^2 := by
  let L := H * f - q * a
  have lift : F * L = p * a * f + q * c := by
    dsimp [L]
    linear_combination f * height + q * link
  have mulA : (m * c * L - p * f) * a = q * c + L * f := by
    linear_combination L * shift + lift
  have mulA' : ((m * c * L - p * f) * H - q * L) * a = q * c * H + L^2 := by
    have hL : H * f - q * a = L := rfl
    linear_combination H * mulA + L * hL
  have mulM : (a * c * R - q * c^2) * m = f * R + p * f^2 := by
    linear_combination R * shift + contact
  exact ⟨lift, Int.le_of_dvd (by positivity) ⟨_, mulA'.symm.trans (mul_comm _ _)⟩,
    Int.le_of_dvd (by positivity) ⟨_, mulM.symm.trans (mul_comm _ _)⟩⟩

end ES.RationalEndpoint
