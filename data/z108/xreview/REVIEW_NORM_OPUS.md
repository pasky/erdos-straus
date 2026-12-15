# z108 hostile cross-lab review: NORM R1 (Opus)

**Reviewed:** `c43b877a3:notes/z108/NORM.md` and `c43b877a3:scripts/z108_norm.py`, extracted with `git archive`. This
review also uses `notes/z102/ROTATE.md` §§1,11–13 and the upstream ScaledFrame/PairedNorm text in `D/news/ct8`, `ct1`.
**Reviewer:** Claude Opus (author lab: GPT). This is first pass R1 only.

## Verdict

**ACCEPT as CONDITIONAL (Schinzel H, Dirichlet, QR) BARRIER-SCOPED.** I found no mathematical gap in the main Theorem.
The proof survives a line-by-line attack on H compatibility, irreducibility, the "all j/all s/all v" quantifiers and the
order of quantifiers (θ, then K, then S, then B, then the polynomial list, then the late-payment prime a, then F, then t).
I have no MUST fixes. The SHOULD items below concern wording and evidence scope. Triage BARRIER-SCOPED with STATUS delta
none is correct. NORM is the "ℓ fixed first" counterpart of z102 §§8–10, so at export it should **merge into the existing
FRONTIER §6 ROTATE line (FRONTIER.md:1558)** rather than get a new line.

This is not a CLAIMED proof or disproof of ES. Nothing in the note asserts one.

## Verdicts by claim

| claim | verdict | notes |
|---|---|---|
| §2 counts I `≪m^{2/3+ε}`, II `≪m^{2/5+ε}` | **verified by hand** | I checked all three divisor identities for I and all three for II (`k(4fxh−1)=m+4fx²`, `4fhx−1 \| mh+x`, `(4fhx−1)(4fhy−1)=4fh²m+1`), and the size reductions `dxj≤2m/3` and `fxhk≤m` for `x≤y`. The Haar sum is `o(1)`; the even-a II terms are ℓ^{a(−1/10+ε)}. |
| §2 θ exists, nonsquare, irrational | verified | The forbidden set has measure `o(1)` against `(1−1/ℓ)/2`. Rationals are a null set. |
| §3 Claim (C,N class −p; A class −1/−p; B′ class −1) | **verified, plus independent constructive replay** | ℓ∤d: χ_{−4d} is odd, all prime factors of C and N have χ=+1, and p≡1 mod 4d. ℓ\|d: a is odd and `h₀=4fhℓ^{(a+1)/2}`, which gives II with `s₀=s`. N reduces to C because `C\|p²−1` and the target is preserved under complementation. A/B′: targets are closed under complementation, `ℓ∤n` is forced when the ℓ-part is nontrivial, and `u=C/t` gives I with `θ≡−4dj²` or `−1/(4dj²)`. |
| §3 ⇒ no reflected mark with `min(ρ,σ)≤B`; at ℓ, `r,v>K` | verified | `n=dj²\|X²` ⇒ `dj\|X` ⇒ `s≡−p mod h₀`. With ρ the test is `s\|C`; with σ it is `s\|N` (from `4σ≡−p²`). |
| §4 (3) for all `s≤S` and `b=0,1,2` | **verified, plus constructive replay** | Complementation sends b to 2−b. The Π-free case reduces to §3 (needs `B≥max D_s²`). The Π¹ case: `UV\|D_s`; for ℓ∤s, `U+V≤c+1<s` or II with `y=U₀k−V>0`; for ℓ\|s, I with `(j,y)=(U,V)` in either order. |
| §4 scaled extension, `\|b\|,\|t\|≤K` | verified | `3p+b²=(12Aa−t²)D`. If `D\|H_b`, then s is bounded and is excluded by (3) with `R=a²D`. Otherwise `D≫p` gives `t=2ab`, then `b²\|3`, then `(3p+1)/4=aD(3A−a)`, which is impossible. This matches ScaledFrame's `b²+dt²=Ls`, `pL+b²=qd`, `q+t²=4AaL` (D/news/ct8). The ℓ-part of `3p+b²` is a unit because `(−3/ℓ)=1` and θ is a nonsquare. |
| §5 H list: irreducible, positive, no fixed prime divisor | **verified** | Affine/positive multiples of `p=(V²+20ℓ²)/F` are positive definite quadratics. For N, the even quartic `(V²+c)²+4nF²` would need either a factorization in V² (discriminant −16nF²<0) or a square constant; the latter is excluded by `z≡±c mod F²` and `z=O(F)`. The label discriminant `(bF−8ℓ)²−(64+80b²)ℓ²` lies strictly between consecutive squares for large F. Fixed divisors: at T every value is a unit; at F, p is affine in t with slope `2V₀J≢0`; outside T∪{F}, leading coefficients are units and the primes exceed the total degree. Contents are 1 because there is no fixed divisor. Duplicates (e.g. `3p+1` with `H₁=4` and `(3p+1)/4`) are dropped. |
| §5 local data: least nonresidue ℓ, p≡1 mod 840, p≡θ mod ℓ^K, roots primitive | verified | All primes below ℓ are in T with P=1, and p≡1 mod 8. `(p+3)/4` is prime because θ≢−3 (−3 is a square mod ℓ). |
| §5 late payment at ℓ | verified | `(−4ℓ/s_*)=(s_*/ℓ)=(−θ/ℓ)=+1` for `ℓ≡3 mod 4`. `a>` all numerators at `(p,V)=(−s_*,0)`, so no prescribed part changes. `4ℓa\|p+s_*` and `s_*\|4ℓa²+1`. |
| §5/§6 removed label parts bounded in ℓ alone; `q≫_ℓ p`; Q exhausted | verified | At T∖{2,5,ℓ,a} the label is ≡(4ℓ+b)/2 (primes ≤4ℓ+3 are in T). At 2 and 5 it is 2ℓ or 2ℓ+b. It is a unit at ℓ and at a. The identity `(2+bα+h)²=2(2+h)(2+bα)` checks, and 10 and 18 are squares. The removed primes have χ=+1. |
| §6 one-sided exclusion at `p/4<X≤p`, `q\|X` | verified | The i=0/1 lists match. s has a nonzero V-linear term while the list quadratics are even in V (irreducible because positive definite) and the quartic is irreducible, so coprimality and polynomial Bézout apply. The finitely many `(J₀,R₀)` are fixed before F (`q/p→\|b\|/(2e)`, e depends on ℓ only). |
| §6 swap to the smaller of a,z, any s | **verified, plus brute force** | `s′e=4z²D+1`, `g\|A`, `p∤h`, `h\|u+w`, `4g²hDu≤2p+2`, and the equality case is excluded mod 8. So every (1) at a large q yields a short X′ with `q\|X′` and the result above applies: q never pays, at any s. |
| §6 z102 §12 rows at large q, all j | verified | A: `(x,y,k)=(j,uv−j,v)`. B′: `(u,v,(u+v)/j)`. This gives (3) at `s=k`, `b=1`, with `X=qxy≤p/2`. N gives an actual payment, which is excluded. |
| §6 paired split, `q=ℓ` scaled exclusion | verified | `XY=3M²+p`, `\|D₀\|<M` (p is not a square), D₀ even (M even since p≡1 mod 8). `b²≡−3p mod ℓ` is a nonsquare. |
| §7 controls, F1–F4 table | replayed (EVIDENCE) | The author script is green. The F-screen asserts are only character identities, which matches the stated scope. |

## Independent replay (reviewer files in this directory)

Command: `(ulimit -v 3000000; timeout 600 uv run --offline --no-project python -B data/z108/xreview/norm_opus_replay_constructive.py)`. Each script takes about 16 s.

* **Author script** `scripts/z108_norm.py` @c43b877a3 is green. Output: `finite fixed parts only: 103 3 2048 63`, the involution trap row, and screens 9/14, 20/38, 4/12, 0/285.
* `norm_opus_replay.py` A: across **8282** Type I data with `X≤p` (p<3000), the swap identities and the "smaller first
  denominator < p/2" lemma hold.
* `norm_opus_replay_constructive.py` (strongest check): this is my own fixed-part search, written independently of the
  author's code, run for ℓ=19,31,43 at **every** nonsquare θ mod ℓ², with `B=ℓ²−1` and `S=4ℓ`. This range includes
  ℓ|s, ℓ|d and depth ≥2, which the author's (103,3) control does not reach. For ℓ=103 it runs every nonsquare θ<103.
  **Every one of 1715/4872/5496/126 hits** is converted by the note's own recipe into an explicit I or II solution, with
  θ in the claimed forbidden class to the claimed depth. There is no character-case violation and no "U+V" case.
* `norm_opus_replay.py` C / `_deep.py`: an independent enumeration of the I/II forbidden lists. At ℓ=103 the forbidden
  measure is 0.311 at a=1 and 0.008 at a=2. θ=3 is not forbidden for a≤2, which agrees with the author's direct test.
  The ℓ=19 hits that looked unexplained at depth 2 are explained by II at a=3. The deep script prints the ℓ=31 and ℓ=43
  cases (needed depth 4) as "beyond depth"; the constructive replay above covers them.

## SHOULD (wording/evidence; none changes a label)

1. **Theorem item 1 / §0:** say "every payment **at ℓ** has s,r,v>K (the only payable element of Q)". As written,
   "every payment" relies on the reader combining it with the preceding sentence.
2. **Theorem item 2:** "divisible by a non-ℓ label" should read "divisible by the large prime q∈Q∖{ℓ} of a label". The
   labels themselves carry removed fixed factors.
3. **§2:** II has **no** solutions for even a. With `m=ℓ^{2b}`, every prime factor of `4fh²m+1=4f(hℓ^b)²+1` has
   `χ_{−4f}=+1`, while both factors are −1 mod 4f. So the ceil(a/2) term matters only for odd a, consistent with §3
   (a odd). This is optional, but it explains the replay's 0 II classes at ℓ=103, a=2.
4. **§7 evidence scope:** the (103,3) control never reaches ℓ|s (S=63<ℓ) or depth ≥2 (B<ℓ²). Cite this review's
   constructive replay for those branches, or extend S and B.
5. **Measure at small ℓ:** at ℓ=103 the a=1 forbidden density (0.31) is a sizable fraction of the nonsquare units
   (≈0.495). "Sufficiently large ℓ" is therefore doing real work. The note already disclaims effectivity, so add nothing
   beyond keeping the (103,3) row labelled finite-depth EVIDENCE.
6. **Export:** merge the result into FRONTIER.md:1558 (ROTATE). The quantifier contrast is "ℓ fixed before K (z108)" vs
   "K,n,J fixed before ℓ (z102 §8)". Use a WAVES `−` line. No STATUS change.

## Coverage and non-covered dependencies

The review covers the whole of NORM.md §§0–7 at c43b877a3 and the whole of z108_norm.py. It does not cover:
* re-review of z102 §12 itself, which was already cross-reviewed (only NORM's use of it is checked);
* the correctness of upstream ScaledFrame/PairedNorm Lean files beyond the equations NORM quotes;
* the asymptotic constants in the §2 counts (only their form is checked);
* Schinzel H itself, which is the only conjectural input. Dirichlet, QR and CRT are standard.

There is no priority problem for a BARRIER-SCOPED internal note. ScaledFrame's "Paper theorem" (D/news/ct8) is a related
H/CRT "unbounded" construction, but for a different object (unscaled representation length of one triple).

No STOP present at any checkpoint. No provider errors.

---

## Addendum R2 (2026-12-15): final `28d02174b`

**Reviewed:** `git diff c43b877a3 28d02174b`, which covers NORM §0 (the R2 result and scope lines), the revised §6
"Paired input" paragraph, the new §§8–11, and the new `scripts/z108_norm_moving.py`. The R1 §§1–7 mathematics is
unchanged apart from §6.

### Verdict

**ACCEPT all R2 amendments and new claims at their stated labels.** I have no MUST fixes. Verdicts by item:

| item | verdict | evidence |
|---|---|---|
| §6 Paired-input correction (confinement only, **not** `¬ScaledFrame.At p 3 2`; no unrestricted-b claim at other labels) | **correct and needed.** The narrowing matches what §1 item 3 actually proves (`\|b\|,\|t\|≤K` at arbitrary D, all b,t only with q∈Q dividing D). | read against D/news/ct1 and ct8 |
| §8 identity (4): payment at ℓ with `W=aA`, `r=a²`, `v=A²`, `0<s<p`, all ≍p (no H) | **PROVED. Verified symbolically.** | `norm_opus_r2_sym.py`: `(eV+t)²−y²=eF(pe+1)`, `4ℓaz=pe+1`, `s=(4ℓa²+1)/e`, `s′=(4ℓz²+1)/e`, `s/p→F/(eℓ)`, `4ℓA²/p→(F+eℓ)²/(Fe²ℓ)` all hold identically |
| §8 local construction (e, r₀, τ, y-progression) | **verified by hand.** The local inverse is consistent with (4): I checked `y²−t²+H₀=2etV` from `4ℓaz=ep+1`. z≡0 at ℓ needs `e≡−θ⁻¹ mod ℓ²`. At 2, `4\|z`, `v₂(t)=1`. At e, `(−ℓ/e)=(e/ℓ)=+1`. The r₀∥H₀ trick makes `(−H₀/τ)=+1` attainable with τ free at r₀. Varying the next y-digit at τ makes V free mod τ. | — |
| §9 irreducibility after composition | **verified.** By Capelli, the obstruction is `t²+2eαt−H₀` being a square in ℚ(α). The norm in t is monic and squarefree (shared roots force H₀=0; repeated roots force `α²=−C−F/e`, which is avoided for large e). The "square root polynomial plus O(1/t)" argument rules out rational-square values at large t. The forms `(Y²+H₀)²+ct²` for s, s′, (s+1)/4 hold, with `c=4e²ℓ`, `4F²/ℓ` (up to the overall factor ℓ) and `4e²ℓ(1+e)`. The `z≡±H₀ mod τ²` size argument is valid because H₀ is a unit at τ. H admissibility: total degree ≤2D₀+40 is below the T cutoff 2D₀+100; local parts are removed at T, F, e, τ; outside those, primitivity plus the degree bound give no fixed prime divisor. | `norm_opus_r2_sym.py` (forms); `norm_opus_r2_poly.py` (s, s′, (s+1)/4 are irreducible quartics; a, A irreducible quadratics at three parameter sets) |
| §10 N at `j=A`: exactly the two divisors s,s′ | **verified.** `p²+4ℓA²=ss′` identically. `a=(y+eFA)/B` and the A formula check. p is nonconstant mod A, so constants and κ≠1 are excluded. | sym and poly replay: N(A) factors as `[4,4]` |
| §10 at the paid s: unique reflected mark; `s∤X+R`; dual test misses | **verified.** In ℚ[y]/(s), `a²=−1/(4ℓ)`, the minimal polynomial `y²+2ty+(H₀+t²−4eℓta)` has trace −2t, and `Tr(A)=2(Ba+t)/(eF)≠0`, so `A,A²∉ℚ(a)`. | poly replay: among all 27 monomials `ℓ^h a^i A^j`, the only one with s \| 4R+1 is `(1,2,0)`; none satisfies `s\|X+R` |
| §10 other two rows at `j=a,A` | **verified line by line.** Quadratic divisor `λj−1` ⇒ p constant mod `j−c`. At `j=a` this fails because z is linear in y there. At `j=A` it forces `c=2t/(eB)`, which exceeds `min A=t/(eB)+BH₀/(4e²ℓFt)`, giving real roots: contradiction. The whole-polynomial case at `j=a` gives `κ=e>1`. The quartic pair: the coefficient comparison gives `k=4ℓ/e∉4ℓℤ`. | sym replay confirms `A_min`, `p₄`, `p(0)/p₄` and `k=4ℓ/e`. Poly replay: the only constant-class subproducts are the whole polynomials, exactly the cases the note disposes of (`κ=e`, or the complement is a constant) |
| §11 density-one moving-prime payment (rel. BV, Mertens, QR) | **verified by hand.** Moduli are `≤LX^.38`, with bounded multiplicity. Equal s with distinct j is incompatible because `j<s`. Equal j with distinct s costs `O(loglog X)`. Chebyshev gives an exceptional proportion `O(1/μ)=O(1/loglog X)`, so density one with no rate. The discards depend only on (s,j) and cost o(1) in μ. The row exclusion holds because u lies in a fixed class, `u≥log⁵X` via `s mod j`, s does not divide the polynomial values (`s\|4ℓj²+1` or `s\|1+64ℓ³j⁶`, both too small), and the total is `o(X/log X)`. The direct-test box count holds: middle variable `≥X^.01` in both cases, `≤2` residues, total `X^{.99+o(1)}`. | not numerically replayed (asymptotic) |
| `scripts/z108_norm_moving.py` | **green** (and `z108_norm.py` is still green) | `p=1349401`, `a=179`, `A=103`, `s=51811`; at A the N hits are `[51811, 35144735]` |

### SHOULD (R2, optional)

1. **The §10 finite control is outside the §8 regime.** At `(ℓ,F,e)=(19,6650253221,47)` we have `F/(eℓ)≈7.4·10⁶≫1`
   (the asymptotic `s/p→F/(eℓ)<1` needs `e>F/ℓ`). Also `t≡0 mod 4` (not `2τ`) and `y<0`. Say explicitly that it checks
   only the decoder identity and the local miss pattern. My `norm_opus_r2_poly.py` gives polynomial-level controls in the
   regime (`e>F/ℓ`, `t=2τ`).
2. **§11:** state that `s≡3 mod 4` follows from `s≡−b mod 4ℓ` with `b≡1 mod 4`. This is used for `(−ℓ/s)=(s/ℓ)`.
3. **§8:** the role of `F>16ℓ` is not stated. Nothing in §§8–10 appears to need more than `F>ℓ` and large e. Either
   justify it or drop it.
4. **§0:** triage should read "BARRIER-SCOPED (§§1–7); scoped positive (§§8–11)", as z102 does. The `Review:` line is
   still "none". Suggested export: a WAVES `+` line for §11 (unconditional density one in a fixed AP, PROVED rel. BV) and
   a `−` line for §§1–7. STATUS delta none (by analogy with z102 §13, which stayed out of STATUS).
5. **R1 SHOULD 1, 2 and 4** (wording "every payment **at ℓ**", "large prime of a label", and evidence scope) were not
   applied in R2. They are still optional.

**Scope check.** Nothing in R2 claims full Type II failure, full scaled-frame failure, all V, all p, or ES. The R2 scope
lines ("infinite integer subfamily inside each indicated progression", "relative density one in each fixed admissible
AP") are accurate. No CLAIMED proof.

**Housekeeping.** Trailing whitespace is removed from the reviewer scripts (`git diff --check 89752005d HEAD` is clean).
Replays: `uv run --offline --no-project --with sympy python data/z108/xreview/norm_opus_r2_{sym,poly}.py` (≈1 min).
There was no STOP and no provider errors.
