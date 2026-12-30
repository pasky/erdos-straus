# Hostile cross-lab review (Opus) — z133 SKEW §9 at 5664fa628

Object: `git show 5664fa628:notes/z133/SKEW.md`; delta `git diff 15a3fabb2..5664fa628` (only `notes/z133/SKEW.md`, +28/−2:
§0 Result/Label lines and the new §9 "Extending the other type past linear height"). No scripts or data in the delta.
Reviewer: Claude Opus (other lab than the Astra author). Scope of review: the §9 deduction line by line, its uses of
§§6.1, 6.3, 6.4, 7, 8.2, and the §0 changes. §§1–8 were **not** re-reviewed except where §9 relies on them.

## Verdict

**ACCEPT-WITH-FIXES** (form only; no mathematical gap found in §9).
Triage agreed: **BARRIER-SCOPED** (merge into the existing SKEW/INVERSE trap line in FRONTIER §6). **STATUS delta: none.**
No CLAIMED proof of ES; nothing here bears on ES beyond the H-conditional constructed traps.

## 1. Line-by-line check of §9

Setting: `5p+1=6Qm`, `m=Q+L`, `p≍Q²≍X²`, so `p^(7/6−ε)≍X^(7/3−2ε)` and `T=x/Q≪X^(4/3−2ε)=XY`, `Y=X^(1/3−2ε)`. ✔

* **Range split.** Every denominator exceeds p/4. `k≤2p ⇔ x≤3p/4` is §§6–7 (any x, not just least); §9 covers
  `3p/4<x≤p^(7/6−ε)`. Denominators that are multiples of p and contain Q are `≥pQ≍p^(3/2)`, outside the bound, so the
  claim only concerns p-free denominators. ✔ (Not stated explicitly; see fix F3.)
* **`(k,px)=1`.** `p∤x` by size; then `(k,x)|p` and `p|k⇒p|x`. ✔
* **"We need only handle I".** At x with `(k,px)=1` the split is `uv|px`, `k|u+v`, u,v coprime. If p∤uv then
  `u+v≤x+1<k` because `k=4x−p>x+1` for `x>3p/4`. So only the Type I split at x exists. (Also: a Type II *solution*
  has its unique p-free denominator `≤p/2`.) Correct, but the note gives no reason (F3).
* **(9) unchanged.** Re-derived all three offsets: `k|pA+B ⇒ k|4FA²+1` (via `p≡4x mod k`); Q|B gives c=−1, i≡3 (4);
  Q|F gives c=n (multiply by n, `nQ≡−1`), `i>0` needs `n<k` (true for Q>5) and `n≡2 (4)`; Q|A gives `c=−n²`, `4|i`. ✔
* **Sizes.** `k>2p ⇒ n>(10p−1)/Q≈12m`, so `n≫X`; `20T=6m+n ⇒ T≍n≪XY`; `k≍nX`. Outside cancellation
  `iw≪T²/k≍n/X≪Y`. ✔ Counting pairs (i,w) gives `Y^(1+o(1))`, each `X^o(1)` Q via §6.3. ✔
* **§6.3 reused at larger n.** Its nondegeneracy is purely algebraic; re-verified symbolically (sympy):
  (10) is exactly `9×` the ×100 form of (9); discriminant factors are
  c=−1: `9iL²=(5iw−6)(i−5)`; c=n: `9(5−iL)²=i²(5iw−6)`; c=−n²: `9iL²=5i²w−6i−180` — all as in the note, and the
  stated obstructions (mod 25 at i=15; parity; bracket ≡4 mod 8) hold. The conic count only needs polynomial size,
  which `n≪X^(4/3)` keeps. ✔ (Minor, pre-existing: "i>5" at c=−1 is justified by the sign of `(5s−6)(i−5)`, not stated.)
* **Cancellation.** `i<10n/Q≪Y`; `ik−n²=(nr+i)/5` ✔; `r≥0` since `i/n<10/Q<1`; `r≡2 (4)` from `4|i`, `n≡2 (4)` ✔;
  `wr≤20T²/n≪n≪XY` ✔; `#{(i,min(r,w))}≪Y√(XY)=X^(1−3ε)` ✔ (and this is exactly where 7/6 comes from: need
  `Y^(3/2)X^(1/2)<X`).
* **Fixed (i,r) divisor step.** Verified symbolically: `25(ik−n²)=irQ+5i−r²`, `100T=(30+i)Q+30L−r`, and
  `ir·100T ≡ 30r(r+iL)−5i(30+i)` modulo that divisor (remainder 0). Q recovered linearly since `ir≠0`. ✔
* **Unit check (13).** Verified symbolically: `z²−(Di²+180i)=6·[(13) difference]`; `U²−Dz²=8100`; `N(e)=1`;
  `90(3L²+2)=30D`. Hand-checked: α=U+z√D>0 with positive conjugate; reduction into `[90/√e,90√e)` puts both conjugates
  there, AM–GM gives `U′≥90`; `90√e≈220|L|<270|L|`; constant coefficient of `e^{±1}·β` is `(3L²+1)U mod D` since the z-term
  carries a factor D; so `U′≡±90 (D)`; `D=9L²+6>270|L|+90` already for |L|≥31, forcing `U′=90`, s even, `z′=0`;
  `U=90(1+2Db²)`, `i=180b²`, `L|b` (every √D-term of `e^t` carries |L|), `b≠0` as i>0; hence `v₂(i)≥6` (20|L), RHS
  `v₂≥7` vs LHS `v₂=3` (`r≡2`, `r+iL≡2 mod 4`). ✔
* **Count conclusion.** Exceptions `X^(1−3ε+o(1))` per dyad vs the H supply `≫X/(log X)^t`: survivors remain for fixed ε. ✔
  Symmetry Q↔m, L↔−L: argument uses only |L|, `20|L`, and the residues of n, which are the same since m≡11 (20). ✔
* **Remaining slot (14).** Forward identity verified symbolically (`a+b=c(5+qQ)`, sum of reciprocals = 4/p).
  Converse hand-checked: `b=h≥a` because x₀ is least (`Fch≥Fac`); `Q|h` needs Q prime and `Q∤x₀` (§7); `a≡5c (Q)` from
  `p≡−1/5`; `c|a+h` from `p(a+h)≡0 (c)`, `c<p`; `N=(4Fa²+1)/k₀≡3 (4)` so q≥1; s=0 ⇒ `k₀=20F−p≡4 (5)` divides 5p+1,
  impossible since all its divisors are 1,2,3 mod 5; `k₀≪p^(5/6+ε)`. ✔ Correctly labelled as **not controlled**.

## 2. Independent replays (scratch `/tmp/skewrev.eMdZiy`, uv, ulimit −v 2 GB, one process each)

1. sympy identities listed above — all zero remainders / exact factorizations (≈5 s).
2. Brute force of (13) for L ∈ {±20, ±40, ±1000, 1020}, 1≤i≤2·10⁵: only solutions are L=20: (i,r)=(72000,600) and
   L=−20: (72000,1440600) — exactly the predicted `i=180b²`, b=±20, from `e⁻¹`, both with `r≡0 (4)`. **So (13) does have
   solutions; the 2-adic step is load-bearing**, and it holds. None at |L|≥40 in range (predicted first i is larger).
3. Converse of (14) by full ES enumeration (least x ≤3p/4) at the residual-shaped primes p ≡1 (20) <12000 with
   `5p+1=6Qm`, Q,m primes ≡11 (20): p=2521, 6481, 11161 (both orientations). Only two Type I solutions retain Q/m with
   Q∤x₀ (p=6481, one per orientation); both decompose as (14) with q>0, s≠0, b≥a. Weak coverage, consistent.
   (Type II retainers seen at p=14401 — not survivors, no contradiction with §8.2, which is after deletion.)

**Not checked:** §§1–5, §7 admissibility/inactivity, §8 (only used as stated), the §6.3 ideal-count uniformity in
detail (accepted as previously stated), any numerical test of an actual trap survivor (none constructible without H).

## 3. Required fixes (form)

* **F1 §0 Scope:** still reads "§§1–5 …, §6 …, §7 constructed primes". Add: "§§8–9 further power-saving deletions on §7's
  family (fixed ε, X^(1−3ε+o(1)) per dyad); no claim on Type I Q/m-slots above p^(7/6−ε) (test (14) open)".
* **F2 §0 Triage/Review:** Triage should read "§§4–9 BARRIER-SCOPED"; Review should cite this file.
* **F3 §9 para 2:** add the one-line reasons: (i) k≤2p is §§6–7 and p-multiple denominators containing Q are ≥pQ;
  (ii) "need only handle I" because a Type II split at x needs `k≤u+v≤x+1`, false for k>2p.
* **F4 §9 notation:** D, s, a, b, c, F are reused with different meanings (§1/§3 credit D; §6.3 s=iw and conic a,b;
  Pell exponent s and `a+b√D`; (14)'s signed s, a, b, c and F). Rename in the unit check (e.g. Δ, j, α₀+β₀√Δ) and in (14).
* **F5 (optional, pre-existing §6.3):** justify "i>5" at c=−1 by the sign of `(5s−6)(i−5)`.
* **F6 (optional):** `O_ε(X^(1−3ε+o(1)))` → `X^(1−3ε+o(1))`; state `r>0` via `i/n<10/Q`.
