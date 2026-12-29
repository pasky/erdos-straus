# Hostile cross-lab review: z127 PARABOLA (Opus 5.5 on Astra work)

Target: `notes/z127/PARABOLA.md` at `b258956fb` (diff `446540a69..b258956fb` touches only that note; there is no script or data).
Reviewer: Opus 5.5 (side agent z127-rparabola). Scope: §§0–6 by hand, upstream interfaces CROSS (corrected, `94e2bb87b`),
TILT §§1,3, MIN §3, SEED §§1,5,6 read at the stated sections only, and independent replays (below).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error that changes a statement. There are two proof-gloss gaps (§1 p∤H and
the §5 (9) nonvanishing) and several scope and presentation fixes. No CLAIMED proof of ES and no major flaw, so no alert was sent.
**Triage:** §§1–3 NULL (method compression and positive transfer). §§4–6 BARRIER-SCOPED / METHOD-CX: one FRONTIER §6 line, merged by root cause (below).
STATUS delta: none (agree).

## 1. What was checked and how

| item | method | result |
|---|---|---|
| (3), (4) identities, `4kH²+s²=ND`, `qH+As=VN`, `4kx²+1=h(4kjx−p)`, `d=s(4kx²+1)/N`, `4kV(VQ+Uc)=DQ−Ut`, `p=4kxj−Nt/s`, the Type I sum `4/p` | sympy, symbolic in q,Q,A,k,c,U,V | all 0 |
| det of `(V,U)→(H,t)` is `qQ+4kAc=p`; `Δt=4kHn` between frames | by hand | ✓ |
| §1 j>0, p∤j, h integral and `≡3 (4)`, `(U,4kA)=1`, `(k/p)=−1` via Jacobi at h, reciprocity for the odd part of k, `h≡−p (8)` for the 2-part | by hand | ✓ |
| **Two-division rule ⇔ direct payment** | brute force over all primes `p≡1 (4)` with `p<1600`, odd `q≤15`, `A≤6`, `(q,A)=1`, **all** k, `V≤5`, every admissible U with `s>0`, every positive frame (3.28·10⁸ slope cases, 5.0·10⁸ frame evaluations) | 558 paying (q,A,k,U/V) found directly, the same 558 found by the rule, with the rule's frames ⊆ direct frames; **0 mismatches**; every direct payment was also asserted to satisfy (3), `h≡3 (4)`, `(k/p)=−1` and `4/p` exactly |
| CROSS 32089 and 7681 examples via the new rule (V=1) | script | `u=241,k=26`: `T=3, J=3879=h`, recovers `Q=19,c=44,x=338,y=3541`; `u=39,k=74`: `T=1,J=79`, recovers `Q=167,c=22,x=2,y=1025` (both match CROSS §3) |
| §1 outer sieve `s∣qN`, `e=s/b` unit class | by hand | ✓ (`(q/b,V/b)=1` by definition of b) |
| §2 depth-three state `(4,3,(p+8)/3,2)` from F=((p+2)/3), G=(1,1) | TILT (2) recurrence, by hand and script (p≡1 (24), p<3000) | ✓ |
| §2 fan matrix `AB·D·A^l=[−Q,−2;2(p−3l),−3]` | by hand (SEAM chart `N=Y⁻¹DX`, `Y=B⁻¹A⁻¹`) and script for every `Q≡3 (4), Q<p/3` | ✓; agrees with CROSS §2 `[−Q,−2w;2B,−q]` at w=v=1 |
| §2 equality with MIN's D (mate `−x≡5 (8)`), same state as the A→D straight red route `(4;3,3p)` at the same parities | by hand | ✓ |
| §2 depth-five E state `(6;5,p+4)`, labels 5,6 | recurrence | ✓ |
| §2 crossed join of two E copies by `z₀≡7 (12)`, `z₀∣p+36` | built the full 7+7-digit lists and checked `D F = (J G J) D` exactly | all 30 (p,z₀) with p≡1 (24) prime, p<3000: closure, n=m=6, winding 3 |
| §2 winding-one join of the depth-one label-6 states by a divisor `≡11 (12)` of p+36 | same check | all 42 cases with p<6000: closure, winding 1 |
| §3 (6)⇒(7): integrality of U,V,t; `4kAV−qU=1`; `H=x`; `p=qQ+4kAc`; `t=UQ−4kVc`; `y=(VQ+Uc)/t`; `D=ht`; positivity; `4/p` | by hand and an enumeration over p<6000 (q≤7, A≤3, prime k<40, h<120) | 87 constructions, all assertions pass |
| §3 sign `(−k/h)=−(−h/k)=−(k/p)=1` | by hand | ✓ |
| §4.1 table: `R≡473 (948)` ⇔ SEED (8) with r=3, h₀=79 (n≡2 (4)); 79>8·9; h≡3 (8) via 2-power trick (h≠3 ⇒ h>N₀); `(k₀/p)=−1` ⇒ least nonresidue in (b,2b]; ★ letters for w | by hand (★: `4/p=1/x+1/(px)+4/(p(w+1))`, `x=(p+1)(w+1)/(4w)`) | ✓ |
| §4.2 toy planting (k₀=11, h=59, l₀=55049, three l_i, p≈2.49·10²²) | CRT plus Miller–Rabin; all 8 subset traces checked | all 8 are genuine Type I payments with s=1; `t<2Q` and least odd U hold exactly while `4k₀x²<6p/N₀` and fail beyond that, which is consistent with the note's `x≤X^.001` hypothesis |
| (9): `j(VQ+Uc)=VQj+Act+c²s`; `A²t=(xj−Ac)s−qVj`; `(xj−Ac)(VQ+Uc)=Vj(xQ−c)+Acxt` | sympy | all 0 |
| §6 polynomial: `qH=VN−As`, `q²D=4kNV²−8kAsV+s²`, disc `−16kq²s²`, value `s²q²/N` at `As/N` | sympy | ✓ |
| §6 τ³ block lemma (≤32 large factors, ≤33 blocks, power 99), Lagrange root bound `3ℓ^{e−⌈e/3⌉}`, Euler product, the gcd averaging, the final exponent `b^{−1/4+(4+C)δ+2ε}` | by hand | ✓ (comments below) |
| §5 large-k counts `X^{.8+o(1)}` (both ranges) and the one-class-mod-M lemma | by hand | ✓ |

**Not checked:** the analytic inputs as theorems (STEER clean scales, Theorem D's proof, Siegel–Walfisz/Linnik/Brun–Titchmarsh uses
beyond their stated form); SEED §5's no-reuse proof (read only); the geometric realization and positivity chain of TILT, SEAM and
EISEN (closure was checked only arithmetically by the two-tape matrix equation); the claim that any minimum pair actually carries D;
priority. No large-p instance of the §4 theorem can be checked, because the exclusion is asymptotic only.

Replay sketch: the scripts lived in a `mktemp -d` scratch directory and are not committed (each is under 60 lines). The brute force
needed about 300 s at under 1 GB, which is over the 90 s guideline; the rest each took under 60 s.

## 2. Substance: line-by-line findings

**§1 (two-division rule): correct.** Necessity: `(t,4kH)=1` from det p, `p∤H` and `(Q,4k)=1`. Sufficiency: `t∣D` and `(t,4kV)=1` give
y integral. The key inequality `d<M²` is in fact trivially strong (`d/M² ≤ 1/(2kN)`). Brute force confirms equivalence. The rule is
an honest simplification: for a fixed slope, `x=H/s` is fixed and the frame is a single unknown t with `th=d`. It is not a deep
fact, so NULL is the correct triage.

* **F1 (gloss, §1 proof):** "We have p∤x and if p|s then p|H, whence p|V" states the implication backwards. The intended argument
  is: if `p|H`, then `p∤x` forces `p|s`; `qH+As=VN` and `p∤N` give `p|V`; then `p|s` gives `p|qU`, so `p|U`, which contradicts
  `(U,V)=1`. Rewrite it in that order. The identity `4kH²+s²=ND` is not needed for this.

**§2: arithmetic correct.** I replayed the state, the matrix and both joins (§1). The sentence "after sign normalization the two
residues are both 5 mod 8" refers to MIN's mates `−x mod 2d`. The actual neighbors are `3 mod 8`, which is what TILT's
substitution matches.
* **F2 (clarity):** say "mates (−x, −y mod 8) are 5" so that a reader applying TILT (3) does not match 5 to 5.
* The first bullet is conditional on a minimum pair carrying D at depth three. The note says so ("Neither argument forces D"). Fine.

**§3: correct.** All seven formulas, the converse and the density paragraph are fine. The density step uses CRT plus fixed-AP
PNT, independent digits and disjoint blocks, as in SEED §6. The `2^{−m}` remark for varying k is likewise fine.

**§4 Theorem: deductions check, modulo the cited analytic inputs.**
* (a) Theorem D applies: L is 8 times an odd squarefree number (one copy of each odd prime ≤ b), `L≤X^.001`, kernels are > b by the
  nonresidue sign, and the relative cost is `b^{−1/2}`.
* (b) SEED §5 applies: R satisfies (8), K is above the explicit threshold, and the new payments have root 1, not 3.
* (c) The planted x satisfy (6) and give 2^m distinct traces. The "least odd U above 4VB/Q" remark needs `t<2Q` and holds for
  `x≤X^.001`; the toy shows it is false without that hypothesis.
* (d) The reduction to `A≤W` and `q≤AW` covers both orderings, because the roles are read off the payment: the B-role entry is at
  least k, which is greater than b, which is greater than W.

**§5: correct**, with one gap.
* **F3 (gloss, §5 (9)):** "In particular xj>Ac, so the two integers in (9) are nonzero" proves only the first integer nonzero
  (`VQj+c²s>0` is trivial anyway). For `Vj(xQ−c)` one needs `xQ≠c`. This is true, and in fact positive, by the identity
  (sympy-checked) `xQ−c = t(hqQ+1)/(4kV)`, which is equivalent to `xy−Ach=(hqQ+1)/(4k)`. Insert it.
* The rest checks: the one-class-mod-M lemma (`(U,s)=1`, j fixed mod s), `Q≪Wc` from `y≥1` and (8), the √H choice, and recovery of
  U, s and k from either fixed letter together with t.

**§6: correct as written, but the constants are astronomically weak.**
* (10)'s local accounting is right: `2/(ℓ−1)` at QR digits, `φ(ℓ)≤ℓ` at planted digits, `M/φ(M)≤2^ω`.
* The averaging is legitimate because the candidate list (q,A,k,V,s,t) is schedule-independent. Sampling without replacement gives
  `(m/n)^j`. The multiplier `(1+2b^{C″})^{log M/log E}≪k^ε` uses `log E=b^{2δ}≫b^δ·log b`.
* In (11), using `s∣qN` before V is the key device. The discriminant is nonzero. The τ³-to-τ^99 block lemma and the root bound mod
  ℓ^e (Lagrange: four classes mod `ℓ^{⌈e/3⌉}` force content divisible by ℓ) are both right.
* **But** C comes from a Mertens exponent of about `3·2^{99}`, so the admissible δ is about `2^{−103}` and `κ=δ/2` is even smaller.
  Hence `Y=exp((log p)^κ)` is below 3 for every p one could ever write down. The "superpolylogarithmic denominator floor" is purely
  asymptotic and ineffective (Siegel–Walfisz, clean scales).
* **F4 (scope, §0/§4):** state that δ is tiny, about `2^{−100}`, and give no numerical reading. Either shrink τ^99 (for example a
  Hölder or Nair–Tenenbaum mean for τ³ at polynomial values) or simply note the size. As written, "for some absolute κ>0" is correct
  but invites a quantitative misreading of the §0 headline.

**Root cause, and the honest content of the barrier.** The exclusion in §§5–6 is driven entirely by the forced large multiplier
(k > least nonresidue ≍ log p) and the resulting `∑_{k>b} k^{−2+ε}` cost. Small-slope, small-anchor Type I searches fail generically
at large least nonresidue, while the planted rational-slope payments exist by construction (`V≥E/b`). That is the same root cause
as the familiar "small Type I parameters need a small nonresidue multiplier" obstruction. Thus §4 is a METHOD-CX against CROSS-style
integer-slope (or bounded-height) recipes on bounded anchors, not a new mechanism.
* **F5 (triage):** in the proposed FRONTIER §6 line, say "merge by root cause with least-nonresidue-driven Type I small-parameter
  failures and CROSS (integer u)". Keep "positive transfer" for §3 only. These primes are ★-soluble (w digit) and give no
  information at a Type II failure; the note says this.

## 3. Form, labels, scope, falsifiers

* §0 block: present with Result, Label, Scope, Review, Triage and STATUS delta. Labels are adequately relativized and "Ineffective"
  is stated.
* **F6 (§0 Result):** "For each slope and multiplier, two divisions cover all the frames at once" should name the fixed data,
  `(q,A,k)` and reduced `U/V`, and add "for one anchor (q,A)". "This tests the same fan as at a lone root-three inverse mark" should
  say "the (q,A)=(3,1) fan, i.e. the same Q-set as CROSS (8) at r=3, a=1".
* **F7 (replayability):** the note has no finite example, script or data, even though it introduces a computational test. Add a
  short worked example: the two CROSS examples above under (5) with their T and J values, or cite this review's replay. Do not
  certify anything numerically in the note itself.
* F-screens: F1 and F2 check (k₀ odd; `h≡3 (8)` makes `(ph+1)/4` odd at p≡1 (8)). F3: "the q-unit guard follows from (1)" is right,
  but the rule then lists `(q,4kA)=1` redundantly; harmless. F4 fine.
* Scope: "not globally minimal (a separate ★ hit)" is accurate, and "no proof or disproof of ES" is present. No CLAIMED item.
* Falsifiers: the §1 equivalence is falsifiable and survived 3.3·10⁸ cases. The §2 joins survived exact closure on 72 cases. The
  §4 claims are not numerically falsifiable at any feasible p, because κ is tiny.

## 4. Required fixes by location

1. §1 proof, `p∤H`: reorder the implication (F1).
2. §5 after (9): replace the nonvanishing justification with `xQ−c=t(hqQ+1)/(4kV)>0` (F3).
3. §0 and §4: state that δ and κ are astronomically small (about 2⁻¹⁰⁰ from the τ^99 / Mertens exponent) and ineffective, so there is
   no practical reading of "denominator floor" (F4).
4. §0 Result: name the fixed data, and identify the fan with CROSS (8) at (r,a)=(3,1) (F6).
5. §2: say "mates" for the 5 mod 8 residues (F2).
6. Triage line: merge §4 by root cause with the least-nonresidue Type I obstruction and CROSS; NULL for §§1–3 (F5).
7. Optional: a worked example or a replay pointer (F7).

None of these changes a theorem.
