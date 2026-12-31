# Hostile cross-lab review: z136 NETWORK at `dfe5078c2` (Opus, reviewer C)

Reviewer: Claude Opus (side agent z136-rnetworkc). Author: Astra. Object: `git show dfe5078c2:notes/z136/NETWORK.md`.
Audit focus, as requested: the changes `63db67798..dfe5078c2` (the only two commits touching the note; the note is new in
`fe0055107..dfe5078c2`, and there are no scripts or data for it). These are the new subsection "Sampling cost of a return"
with (12) and Calibration, the new §0 Result sentence, and four edits to earlier claims. The rest of the note was read but
audited only by spot checks (listed in §4).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the new material. The fixes concern labels and scope, and
one point of interpretation: the new "threshold" is a coupon-collector statement about exposing one prime of the target's
own denominators, and it does not need LENS. No CLAIMED proof. ES remains open. Triage **BARRIER-SCOPED** is correct;
**STATUS delta: none** is correct. No master file quotes NETWORK (`git grep NETWORK` on STATUS/WAVES/FRONTIER/README/
paper/README/OPERATIONS at both `dfe5078c2` and HEAD is empty), so there is no consistency duty.

## 1. Edits to earlier claims (since `63db67798`)

| location | edit | check |
|---|---|---|
| §1 before (2) | donor `p′≡1 (8)` → `p′≡1 (4)` | Correct. With `R≡3 (4)`, X needs `p′+R≡0 (4)`, Y needs `p′R≡3 (4)`; `(p′−p)/4` and `(pp′−1)/4` are integers since `p≡1 (8)`. The common-exponent identities (2) are `min(ν(N),ν(N′))=min(ν(N′),ν(N−N′))` (and the same with `pN′`, using `q≠p`). Replayed numerically: 3 targets `p≡1 (8)` × 5 donors `p′≡1 (4)` × 5 labels, X/X and X-vs-Y gcd identities, 0 mismatches. The old (8) was over-restrictive, not wrong. |
| §2 | "replace J by any larger `J=Y^o(1)`" | Correct. J enters only through `b(n)=J^(5Ω(n))=n^o(1)` (needs `log J=o(log Y)`; `Ω(n)≤log n/log Y` for fresh n), the single-prime price `J⁵=Y^o(1)`, the `O(LJ)` subset/class costs, and `P^o(1)` factors in the large-allocation and §4 removal steps. Each survives. The count `J⁵` also absorbs `L≤J`. |
| §2 second bullet | retention claim restricted to "X and Y rows with labels 3 mod 4" | Correct and needed. Two row forms share a prime `q>Y` only if `q` divides `R−S` or `RS−1`, both `≤L^O(1)<Y`. The restriction matters: `p_i−p` *can* share large primes with `p_i+R` (those dividing `p+R`; that is exactly (2)), so the old wording "all large-prime occurrences across X and Y" was slightly too broad if read as covering the other listed forms. |
| §4 (9) | difference vectors counted "even over the u-dyad … since T varies by at most a factor two" | Correct. `T=4da₀u` with u on a dyad. `|i|≤F/T_min`, `|j|≤E/T_min`, and `EF/T²≍dB²V²/(16d²B²)=V²/(16d)`, which gives `O(V²/d)` uniformly. |

## 2. New subsection "Sampling cost of a return": line by line

**(a) Positive sample.** The claim is that with probability `1−o(1)`, `⌈QL³⌉` independent draws from the fixed pin W make every
prime `Y<q≤Q≤P^(η/2)` with `q∤W` available in `≥100L` draws, each spending q in an opposite-root pair at one fixed linked R.
* Refining by `q|N′` is one reduced class modulo `Wq≤P^(1/2−η/2)`, and its relative density is `1/(q−1)` by GRH. q is not a
  trial prime. `R<Y<q` makes the class reduced. ✓
* The conditional single-label coverage is `≥L^(−D_.95(x)+o(1))`. I recomputed `x₀=4/log 5=2.48534`,
  `D_.95(x₀+10⁻³)=0.8558` and `D_.95(2.5)=0.8690`. So `D<.87`, `1−D>.13>β′=.02`, `τ+β′=.99<1` and `x>.95`, as stated. ✓
* The transfer is the LENS §3 Möbius truncation with Bonferroni order 1. At `m=⌈C₀w⌉` the majorant mean
  `(1+3^m)(eλ/m)^m` with `λ=.95w` is `L^(C₀ log(2.85e/C₀))`, which is `≪L^−3` once `C₀≳30`. I checked this against LENS
  `9718ff758` §3, which uses the same majorant with `m=⌈Cwh⌉`, h=1. The moduli are `≤WqP^o(1)` with `P^o(1)` classes, so the
  relative GRH error is `P^(−η/2+o(1))`. ✓
* Discarding `q²|N′` costs `O(L/q+LWq/P)=o(1/L)`, which is below the `≥L^(−.87)` coverage mass. ✓
* Pair construction: request `(ψ/q,−ψ)` from coverage, put `r=q·r′`, and get `r≡−s`. The ratio `r/s≡−1 (R)` pays (1), and q
  survives cancellation because all primes are distinct. ✓ (Remark: M is not needed for the `r≡−s` case. Any ratio `≡−1`
  pays.)
* Counts: expected hits per q are `≥QL³·(1/q)(2/L)(1−o(1))≥2L²`. The binomial lower tail is `exp(−cL²)`, and a union over
  `≤P` primes is fine. A request `n≤P^20` has `≤20L^.98<100L` occurrences, so greedy selection of distinct draws works. Draws
  are distinct primes with probability `1−o(1)` (birthday bound `(QL³)²L/P^(1/2+η)→0`). ✓
* The draws come from the **unrefined** pin W, so q does not divide `W_i` and q is a genuine random purchase under §2's
  convention. ✓

**(b) Upper bound (12)** `P(any funded (1)-return) ≪ Kf(p)L²J²/Q_*`. Correct. A success has `n_i|Z_i` with `(n_i,W_i)=1` and
`W|W_i`, so n is admissible for `Q_*` and `q=P⁺(n)≥Q_*`. Also q divides `uv|N`, which is a denominator of the genuine
triple `(N,pcdu,pcdv)` or `(pN,cdu,cdv)` (verified algebraically). The candidate set is fixed by p: `O(f(p)L)` primes. The
per-draw conditional chance is `≤J forms × J subset × O(L(1/q+W_i/P))`. Adaptive choice is harmless because the bound is
conditional on the history. `1/Q_*` dominates `W_i/P` whenever `Q_*≤P^(1/2+η)`, so the stated `Q_*≤P^(η/2)` is more than
enough. ✓

**(c) Calibration.** On the target X row at label 3 with `u=q`, `v=1`, `q≡2 (3)` and `q|p+3`, (1) holds. Replayed: all 295
such `(p,q)` with `p≡1 (840)` prime, `p<10⁶` and `q>7` give exact triples `4/p=1/N+1/(pcdq)+1/(pcd)`. `Q_*>Y` holds
automatically because n is fresh. The Bonferroni union proportion `≫1/log Y` is fine; the moduli `≤840ℓ·4Y²` are tiny. For
the f cut, `∑_{p≤4P}f(p)≪PL³` gives `#{f>L⁸}≤PL^−5`, which is negligible against `P/(WL log Y)` with `W≍L`. ✓ So the
threshold is necessary `K≫Y^(1−o(1))` and sufficient `Y^(1+o(1))` on this family. ✓

## 3. Critique (substance and form)

**C1. The new threshold is essentially tautological and does not need LENS.** A "funded" return only needs `n_i|Z_i`, which
is pure exposure. The sufficiency direction therefore needs nothing more than one specified form `p_i+R` per draw and a
draw with `q|N′`. That holds with per-draw probability `≍1/q` by GRH (even Siegel–Walfisz at this modulus size), with no
coverage and no pair. LENS only adds the decoration that the donor also *spends* q in a genuine paying pair at its own input.
As written, though, the sufficiency is proved via LENS (pinned at `9718ff758`, "pending review"). So the §0 Result sentence
"(matching up to subpowers on the family in §5)" inherits a LENS dependence that the §0 Label attributes only to "§5's
additional LENS comparison". Relatedly, (12) shows what the threshold measures: hitting one prime of the target's *own*
denominators. The donors' solutions play no role in it.

**C2. (12) subsumes much of the Theorem on typical targets.** The same one-line union bound gives
`P(hit)≤K·#{primes >Y of the relevant periods}·LJ²/Y`. For p-free (1) and for I1 (periods `4ab`, `4ad` with `a,b,d` dividing
denominators), those primes are among the `O(f(p)L)` primes of the target denominators. So whenever `f(p)≤Y^(1−ε)`, the
p-free conclusion **and I1 including exception (4)** follow directly, with `K≤J`. By Markov over ET Thm 1.1 this covers all
but a proportion `φ(W)L⁴Y^(−1+ε)` of any pin class with `W≤Y^(1−2ε)`. The content of §§3–4 is therefore (i) uniformity over
targets with large `f(p)`, (ii) large pins up to `P^(1/2−η)` (where §4's removal of (4) genuinely needs its own argument),
and (iii) rows II2/II3/I2/I3, whose `e,f` primes need not divide denominators. The note should say so, so that a reader does
not over-weight the period machinery. This is not an error.

**C3. Draw-count regimes.** The negative Theorem allows `≤J=Y^o(1)` draws. The positive sample uses `QL³=Y^(1+o(1))` draws,
outside the Theorem's regime. For (1)-returns the gap is bridged only by (12), not for the other rows or the X p-letter. The
sentence "This counts draws, consistent with §2" is true but terse. "Purchasable" in (a) means §2's *per-draw* rules, not its
`≤J` total.

**C4. Labels and pins are stale.** LENS now has three Opus reviews at HEAD (`REVIEW_LENS_OPUS{,B,C}.md`, all
ACCEPT-WITH-FIXES) and a revised text at `cf66cc8c0`, with `D_τ→I_τ`, `λ→Λ` and clarified truncation. `cf66cc8c0` is not an
ancestor of `dfe5078c2`. NETWORK still cites `9718ff758 (pending review)`. The §3 substance used here is unchanged, as far as
I diffed it.

**C5. Readability.** The §0 sentence "For the unweighted return there is a sampling threshold in terms of the least necessary
largest prime" is opaque. Neither "unweighted" nor "least necessary largest prime" is defined in §0. The Scope line was not
updated for the new positive and threshold statement.

## 4. Required fixes (by location)

1. **§0 Label / §5 "Sampling cost" first paragraph (C1).** Either give the LENS-free sufficiency (one form, exposure only,
   GRH) and say that LENS only adds "spent in a paying pair", or state in §0 that the matching claim depends on LENS §3.
2. **§0 Result (C5).** Replace the threshold sentence with an explicit statement. For returns (1), success with probability
   `≥1/2` needs `K≫Q_*/(f(p)L²J²)` draws under the §2 per-draw rules, and `⌈Q_*L³⌉` draws suffice when `Q_*≤P^(η/2)`. On the
   §5 family (`≫1/log Y` of a class, `f≤L⁸`) the threshold is `Y^(1±o(1))`. Add the matching one-clause scope to "Scope".
3. **§0 Label (C4).** Repin LENS to the reviewed revision and drop "pending review", or say which revision the reviews cover.
   Align the notation (`D_τ`/`λ` vs LENS's `I_τ`/`Λ`).

Recommended (not required):
* add the C2 remark after (12);
* expand C3 in one sentence;
* note at the pair construction that only `r≡−s` is used, so M is not needed.

## 5. Coverage: what was and was not checked

Checked by hand:
* all four earlier-claim edits;
* every step of (a)–(c) above;
* the §1 triples for (1), including the X p-letter, and the I2 / II1 / I4 hit identifications;
* the §2 retention argument.

Replayed (one process, `ulimit -v 2000000`, `timeout 45`, `mktemp -d` scratch, uv+sympy, <1 s):
* the `D_.95` values;
* the 295 calibration triples;
* the (2) gcd identities on 75 (target, donor, label) cases.

**Not checked:**
* §3's II2/II3/I2/I3 counting and §4's I1 collision analysis (the Minkowski line count, quadratic-order generator count and
  Cauchy step), beyond reading;
* ET Prop. 1.7 line citations;
* LENS §§2–4 internals beyond the §3 truncation shape;
* §5 "Prescribing the purchase first" and §6, beyond reading;
* no large computation.
