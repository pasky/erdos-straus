# Hostile cross-lab review: RANK parity repair at c738f1fb6 (Opus, reviewer E)

Object: `git show c738f1fb6:notes/z131/RANK.md`. The diff `2c4f6acb9..c738f1fb6` changes three lines of that note (§4 t band, §4 parity paragraph after (6), §6 eligible-t count). It touches no scripts or data. The original gap is in `REVIEW_RANK_OPUSD.md` (commit d2c7e3cc2): with only `t≡3 mod 4`, `t≡7 mod 8` gives an even x and V, and §7 positivity could select such a term.

**Verdict: ACCEPT-WITH-FIXES.** The 2-adic gap is closed and the repair propagates through §§4–7. The remaining fixes are form only. Triage NULL and STATUS delta none are agreed. Nothing here is CLAIMED about ES.

## 1. The repair, line by line

* **b is even.** `n₀≡7 mod 8` gives `b=(n₀+1)/4≡0 mod 2`, so `4Hb²≡0 mod 16`.
* **The level.** From `tk=1+4Hb²≡1 mod 8` we get `k≡t⁻¹ mod 8`. With `t≡3 mod 8` this gives `k≡3 mod 8` (3·3=9). For `p≡1 mod 8` this gives `p+k≡4 mod 8`, so `x=(p+k)/4` is odd and `V=x/H` is odd (H is an odd prime). ✔
* **The excluded class.** The note's remark is right: `t≡7` would give `k≡7` and `8|p+k`.
* **No other 2-adic use, so the repair is complete.**
  * §5 uses only `k≡3 mod 4`, which still holds.
  * The initial II lift at `t₀≡3 mod 4` (not 3 mod 8) is still integral. Since `p+4H²≡5 mod 8`, `k₀≡5t₀⁻¹∈{3,7} mod 8`, so `4|p+k₀` either way. `(x₀,H)=1` follows from `t₀x₀=p(t₀+1)/4+H²` and `H>(t₀+1)/4`. Parity is irrelevant there.
  * The tail II levels have `k≡n₀⁻¹≡7 mod 8` at i=0, so x is even there. That is consistent with `x=b₀V₀` and b₀ even, and it is not touched by the sieve (9).
* **§6 eligible count.** For odd squarefree d (the primes of b and possibly t₀), `φ(8d)=4φ(d)`. CRT therefore leaves the odd exclusions unchanged, and only the constant halves compared with the 3 mod 4 progression.
  * The GRH error `O(√T L²)` is uniform in the modulus, so the inclusion–exclusion terms with modulus `8d>T` are harmless. They number `2^{ω(b)}=X^{o(1)}`.
  * The count `≫T/L²` stands.
* **(9) and the roughness implication.** For an eligible t with `t≡3 mod 8` and an actual `p≡1 mod 8`, V is odd, `t₀∤p+k` by (8), and `t∤p+k` holds via the indicator. For odd `a≤D₀<H`, `a|p+k ⟺ a|V`. The weight therefore lower-bounds `1[V is Z-rough]`, and every prime ≤Z is accounted for: 2, t, t₀ and the sieve list. ✔
* **(10)–(13) and §7.** None of these depends on `t mod 8`: they use the H-classes mod t and `t|b²−b′²` for collisions. The subtracted part of (11) is still `≥c₁W/(t₀L⁴)`, with a smaller c₁.
  * The transfer in §7 runs over all primes in `(X,2X]`, and the pointwise 2-adic step uses `p≡1 mod 8` only at the end. Restricting the exceptional count to `p≡1 mod 8` loses nothing.
  * The positive term chosen in §7 now has `t≡3 mod 8` by the summation range, which was exactly the missing point. ✔

## 2. Replay (toy; scratch `mktemp -d`, sympy, ≈20 s, not committed)

The toy draws a random even `b≤24`, a prime `t≡3 mod 4` in [11,120) with `t∤b`, and a prime H in `(t,2000)` with `H≡−(4b²)⁻¹ mod t`. It takes the least prime `p≡1 mod 8`, `p≡−t⁻¹ mod H`, `p>k`.

| t class | instances | x odd | `k≡t⁻¹ mod 8` |
|---|---|---|---|
| `t≡3 mod 8` | 374 | 374/374 | 374/374 |
| `t≡7 mod 8` | 226 | 0/226 | 226/226 |

This confirms the repair and reviewer D's gap.

For the `t≡3` instances with V odd, coprime to H and free of primes ≤b (a toy proxy for Z-roughness, 176 cases), the toy computed all lifts by brute force (both types, `G|x`, `d|x/G`, `z≤b`). The displayed lift `(I, credit H, debt b)` was the unique minimum in 175 of 176. The one exception was `p=2729, k=115, H=79, b=2, V=9`: a II lift of credit 9, taken from V, ties at debt 2. This is §5's fresh-factor mechanism at toy scale, where V has a prime 3 above the toy cutoff b=2. It is not a counterexample to the asymptotic count.

## 3. Required fixes (form; none affects the proof)

1. **§4, after (6).** "Thus `p+k≡4 mod 8`" should say "since `p≡1 mod 8`". The class of p is a theorem hypothesis, but it is the only place the sentence needs it.
2. **§4, first paragraph.** This is still garbled (D's form fix 1, not applied). "…and the direct level exhibiting debt b much smaller than the direct level exhibiting debt H" lacks a verb. "have not been compared by the large Type II lock" is unclear. Say that the I level is locked by §5's deletion, not by CHARGE §3.
3. **§0.** Add a `Scope (§§4–7)` line (D's form fix 2, not applied). It should cover: the dyadic band `(X,2X]`, almost all `p≡1 mod 8`, fixed r, `σ_r→0` as r→∞, a terminal debt `≍X^γ`, no prescribed p, and GRH.
4. **§0 Review line.** It still reads "none". Cite `REVIEW_RANK_OPUSD.md` (d2c7e3cc2, which found the gap) and this file. Note that neither review file is in the c738f1fb6 tree.

## 4. Coverage and what was not checked

Checked by hand:
* every sentence of the 3-line diff;
* every downstream use of the residue of t, k, x or V mod 2 or mod 8 in §§4–7 (grep of the note for `mod 8`, `3 mod 4`, `even`, `odd`), including the §5 case analysis I/II and its counting exponent `θ+2β=7ρ/12<ρ`.

Replayed: the toy in §2.

Not re-checked: the rest of §§4–7 beyond its 2-adic content (accepted by D), §§1–3, fundamental-lemma constants, GRH log powers, and any large-scale numerics.

## 5. Triage

NULL (partial descent, average over p), STATUS delta none: agreed. It merits a WAVES line noting the t≡3 mod 8 repair.
