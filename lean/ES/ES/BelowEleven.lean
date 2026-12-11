import ES.Proth3

/-!
# The two adjacent windows below a square (z85, FACTORS §1)

ES for every `m² − 11` with `m ≥ 4`. In the hard branches `m ≡ 10,30 (40)`,
use respectively `4x − n = m − 3, m + 1`. No assumption that `n` is prime.
-/

namespace ESBelowEleven

open ES (ESProp)
open ESProth3 (ES_of_dvd ES5)

/-- Use `d ∣ x` and `4x − n ∣ n + d`, writing `x = d u` to avoid division. -/
private theorem window (n k h d u : ℕ) (hn : 0 < n) (hh : 0 < h) (hd : 0 < d)
    (hu : 0 < u) (hx : n + k = 4 * (d*u)) (hk : n + d = k*h) : ESProp n := by
  refine ⟨d*u, h*(d*u), h*n*u, by positivity, by positivity, by positivity, ?_⟩
  calc
    _ = (n+k)*h^2*d*n*u^2 := by rw [hx]; ring
    _ = (n*h + k*h)*h*d*n*u^2 := by ring
    _ = _ := by rw [← hk]; ring

private theorem atTen (a : ℕ) : ESProp ((40*a + 10)^2 - 11) := by
  have e : (40*a + 10)^2 - 11 = 1600*a^2 + 800*a + 89 := by
    rw [Nat.sub_eq_iff_eq_add (by nlinarith [Nat.zero_le a])]; ring
  rw [e]
  exact window _ (40*a+7) (40*a+13) 2 (200*a^2+105*a+12)
    (by positivity) (by positivity) (by decide) (by positivity) (by ring) (by ring)

private theorem atThirty (a : ℕ) : ESProp ((40*a + 30)^2 - 11) := by
  have e : (40*a + 30)^2 - 11 = 1600*a^2 + 2400*a + 889 := by
    rw [Nat.sub_eq_iff_eq_add (by nlinarith [Nat.zero_le a])]; ring
  rw [e]
  exact window _ (40*a+31) (40*a+29) 10 (40*a^2+61*a+23)
    (by positivity) (by positivity) (by decide) (by positivity) (by ring) (by ring)

theorem belowEleven (m : ℕ) (hm : 4 ≤ m) : ESProp (m^2 - 11) := by
  have h : 16 ≤ m^2 := by nlinarith
  have h8 : (m^2 - 11) % 2 = 0 ∨ (m^2 - 11) % 8 = 5 ∨
      ((m^2 - 11) % 8 = 1 ∧ m % 4 = 2) := by
    have hr : m % 8 < 8 := Nat.mod_lt m (by decide)
    have e := Nat.pow_mod m 2 8
    interval_cases r : m % 8 <;> norm_num at e <;> omega
  rcases h8 with even | five | ⟨one, two⟩
  · have es2 : ESProp 2 := ⟨1, 2, 2, by decide, by decide, by decide, by decide⟩
    exact ES_of_dvd es2 (Nat.dvd_of_mod_eq_zero even) (by omega)
  · let a := (m^2 - 11) / 8
    rw [show m^2 - 11 = 8*a + 5 by unfold a; omega]
    refine ⟨2*(a+1), (8*a+5)*2*(a+1), (8*a+5)*(a+1), by positivity,
      by positivity, by positivity, ?_⟩
    ring
  have h5 : (m^2 - 11) % 5 = 0 ∨ (m^2 - 11) % 5 = 3 ∨ m % 5 = 0 := by
    have hr : m % 5 < 5 := Nat.mod_lt m (by decide)
    have e := Nat.pow_mod m 2 5
    interval_cases r : m % 5 <;> norm_num at e <;> omega
  rcases h5 with zero | three | dvd
  · exact ES_of_dvd ES5 (Nat.dvd_of_mod_eq_zero zero) (by omega)
  · let a := (m^2 - 11) / 40
    rw [show m^2 - 11 = 40*a + 33 by unfold a; omega]
    exact window _ (8*a+7) 5 2 (6*a+5)
      (by positivity) (by decide) (by decide) (by positivity) (by ring) (by ring)
  · have e : m = 40*(m/40)+10 ∨ m = 40*(m/40)+30 := by omega
    rcases e with e | e
    · rw [e]; exact atTen _
    · rw [e]; exact atThirty _

#print axioms belowEleven

end ESBelowEleven
