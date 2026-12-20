# GAIN2 — z113 cross-lab hostile review (Claude Opus 5.5, XREVB)

**Overall: ACCEPT (as scoped).** Every elementary claim I re-derived is correct; the §14 example is independently
re-certified by a different exact method; conditional sections name their inputs (unverified openai/math family-385
manuscripts B/H/A, BLIND, GRH for Dirichlet L-functions) and are not used unconditionally anywhere. This is the owed
cross-lab review (author GPT Astra; prior same-model review `REVIEW_GAIN2.md`, read after forming these verdicts).
Internal only, not externally refereed; no ES or supply claim.

* Reviewed: `notes/z112/GAIN2.md` at main `8d6d77ed1ccdd18a012cda43347bdfb4eca50356`, blob
  `a025edd8e32350411a3502116ab5e6f0f9a614e8` = final author pin `d63db5934c57ceb8d6ad7a87cce371bf03c82ba3`;
  `scripts/z112_gain2_grid.py` blob `622730fd9ab753f764c0ef9ae7077ed1f3faf869`.
* Not done: verification of the manuscripts B/H/A (their use was checked only for internal consistency of the
  displayed formulas); re-audit of BLIND §§1–3 behind (14); priority search.

## Section verdicts

| § | Label | Verdict | Checks |
|---|---|---|---|
| 1 | elementary | **ACCEPT** | Window, `gcd(k,L)=1`, both directions of the opposite-divisor criterion. |
| 2 | CONDITIONAL (B/H rules) | ACCEPT (cond.) | All five table rows recomputed numerically from formula (3) by direct maximisation over w (`scripts/z113_xrevb_gain2tab.py`): D:B/C m=1,2 (both flags), X:A m=2 quarters and row value 0.07636 all agree to 1e-6. |
| 3 | CONDITIONAL (H) | ACCEPT (cond.) | Both discriminants negative (`19.39−20`, `7.79−8`), so total target coefficient <1. |
| 4–6 | CONDITIONAL (H:V, PNT) | ACCEPT (cond.) | Derivation of (6) from (7)+(8); (7) via the parity of `Σχ(−1)Z_χ`; §4.1 share `1−(1+log 32)/32=0.860`, RHS `1.25Y+o(Y)`; §6 thresholds 1/6, 1/4 from (9) with j=3,2; the Fourier-inversion constant 8; both window constructions (`x=(p+q)/4`, `x=q(md−1)`). (8) itself not verified. |
| 7, 9 | CONDITIONAL (A) | ACCEPT (structural) | Logic of (10)–(13), (19) read; A's axioms not checked. |
| 7.2, 8, 10 | PROVED rel. BLIND, Mertens/PNT, Dirichlet GRH for (17),(21) | ACCEPT | (18) and (20) re-derived (floor counting, one residue of a per displaced digit); (14),(17),(21) structural only. |
| 11–12 | elementary in model / CONDITIONAL (H) | ACCEPT | `.16` constant: `1/(4e·.34·1.7024)=0.1589`; leading ratio `.16·6=.96`. |
| 13 | interpretation rel. Kummer ramification | ACCEPT | Different `(k−1)log r/k` (corrected value) right. |
| 14 grid theorem | PROVED (elementary) | **ACCEPT** | Full derivation below. |
| 14 example | CERTIFIED | **ACCEPT** | Independent replay below. |
| 14 supply pressure | PROVED rel. divisor bound | **ACCEPT** | Below. |
| 15 | PROVED rel. Dirichlet, Linnik | **ACCEPT** | Variance bound, Linnik example, reviewer counterexample. |
| 15.1 | CONDITIONAL as in (8) | ACCEPT (cond.) | Sign deduction and both packet options re-derived. |
| 16 | elementary | ACCEPT | Identity for `s_d+s_e` checked. |

## §14 grid theorem — hostile derivation

A collision `i+qj=i′+qj′` forces both differences nonzero; their positive representatives `d₁t₁`, `d₂t₂` have
`χ=+1`, while `χ(q)=−1` and `χ(−1)=−1` (k≡3 mod 4, Jacobi, also composite), so the ratio is `−q`. Writing
`t_i=u_i/v_i`, `q=u₃/v₃`: `−1≡(d₁u₁v₂v₃)/(d₂v₁u₂u₃)` with numerator and denominator both dividing
`D₀D₁D₂D₃∣L` — a genuine opposite pair, the single reserve D₀ being used once on each side. Test 1: pigeonhole; `ab=k`
impossible (prime: a,b≥2; composite: `a,b≤ℓ_min`, `ℓ_min²<k` as k is not a square). Test 2: for injective projection,
`P_A(ω^h)P_B(ω^{qh})=−P_C(ω^h)` at all h≠0 (also imprimitive h), q permutes h, Parseval+AM–GM give
`N(C)≤|C|(k−|C|)/(k−1)`. Test 3 (Rédei): F monic of degree k in X, total degree ≤k; `F(X,y)=X^k−X` at each injective
slope; `F(X,0)` has a roots of multiplicity ≥b, nonzero derivative (a≥2 distinct roots), so some coefficient of `X^l`,
`a(b−1)+1≤l<k`, is a nonzero polynomial of degree ≤`k−ab+a−1` vanishing on the 2|Q| injective slopes ±q (distinct:
χ separates q from −q′). All correct.

**Supply pressure.** `m≤1+2τ(L²)`, `|Q|≤τ(L²)` (every ratio class is `d/L` with `d∣L²`). Tests 1, 3 give
`k≤m²+2τ(L²)`. Test 2: `EV=a(k−a)/(k−1)`, fourth moment counts diagonal + transposed pairs; I checked
`Var V≥3a²/8` for all a≥2 when `a²≤k/8` (for a=2 it needs the exact `(EV)²`, giving `(2k−12)/(k−1)≥1.5` for k≥21; the
crude `EV≤a` is not quite enough at a=2 — harmless, the inequality holds); `z−1−log z≥(z−1)²/(2max(1,z))` (derivative
`(z−1)²/(2z²)`), so `N(A)≤a e^{−3/(16a)}` and test 2 forces `k≪m³`. With `L≤p²`, `k=p^{o(1)}`. Correct.

**§14 example, independent re-certification** (`scripts/z113_xrevb_gain14.py`): instead of the circulant determinant,
I computed the exact resultant `Res(Φ₆₇, P_A)` by a Euclidean remainder sequence over ℚ: **67840874791**, equal to the
author's norm (float product 67840874790.998 agrees). `N(A)²·66³³/(192)³³=2.29·10⁶>1`, so test 2 applies; the eight
positive lifts `1,4,33,35,36,37,64,65` lie among the 16 squares mod 67 generated by `19,83,37,71`; each difference has
exactly one positive sign representative; `x=(p+67)/4=41·D₀`, `χ(p)=−1`. Author script also re-run: passes, and the
direct solution `4/p=1/x+1/y+1/z` with `(x,y,z)=(169853939, 1722409417836982, 6896177066153313275636054014)` holds.

## §15 and §15.1

(30): distinct sums under injectivity, `Var≥((ab)²−1)/12`, independence. Example: `k≡−1 (4D)` gives `(ℓ/k)=1` for
every ℓ≤m and `(2/k)=1`; `r>k` since `k−m` is even >2; `p≡1 (4D)` gives the hard class; variance sum
`(4m²+2m)/12<(4m²+8m+3)/12`; a subbox hit needs the rational identity `mu=v` (as `mD<k`), so J twos plus r. The
correction (scaled differences, not q) and the reviewer's a=b=2 counterexample are right. (31): `pw+u`/`p(a+h)+b=4xh`
with all small primes in x makes `−W` a square at odd ℓ≤m off W; the odd Kronecker character mod 4W then contradicts
(8) at `Y=c²log²(4W)≤m`. Packet version: without a p-factor `k≤2mx/D` (impossible since `log D∼m`); with it,
`w=(tR/S)(1+p/k)+u/k` and the bound on `R/S` follows. Correct conditional on (8).

## Optional clarifications

1. §14 supply pressure: one sentence noting that `Var V≥3a²/8` uses the exact value of `(EV)²` at a=2.
2. §0 Label is very dense; a per-section table (as in DRIFT's review) would make the CONDITIONAL/PROVED split easier
   to audit. Not a correctness issue.

## Master-file quotes

FRONTIER (z108 POWER bullet) and WAVES z112 quote GAIN2 §§4–6, 13–15 accurately: the two-band test as CONDITIONAL,
the grid tests as PROVED (elementary), the subpower restriction as PROVED rel. the divisor bound for §14's three tests
only, the §15 escape on programmed examples (Dirichlet/Linnik), the §14 example as CERTIFIED. No ISSUE filed.

Replay:
```
(ulimit -v 450000; timeout 12 uv run --offline --no-project python -B scripts/z112_gain2_grid.py)
uv run --offline --no-project python -B scripts/z113_xrevb_gain14.py
uv run --offline --no-project python -B scripts/z113_xrevb_gain2tab.py   # ~1 min
```
