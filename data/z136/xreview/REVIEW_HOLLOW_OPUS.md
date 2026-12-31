# Hostile cross-lab review: `notes/z136/HOLLOW.md` at `c3a25df3b` (Opus)

Reviewer: Claude Opus (side agent z136-rhollow). Author: Astra. Object: `git show c3a25df3b:notes/z136/HOLLOW.md`
(the only file in `fe0055107..c3a25df3b`; no scripts or data in the diff). Context read: `notes/z126/WILD3.md` (full),
FRONTIER B1 and §4 item 8.

## Verdict

**ACCEPT-WITH-FIXES.** No CLAIMED proof of ES, and no claim of one. I found no mathematical error in §§1–4. Parts A
(unconditional, all-square profile) and the identities in §§2–3 were checked line by line and replayed. B and C are
correct at argument level, relative to WILD3 Theorem A/§§3–5 and, for C, Dickson. All the required fixes are about
labels, scope and presentation. Triage: a narrow extension of B1 that answers the "canonical selection" part of
FRONTIER §4 item 8 (see §5). It is not a new FRONTIER §6 dead end.

## 1. What I checked

| item | how | result |
|---|---|---|
| Extremal rigidity (1): `k=mx−Q`, `b=gcd(k,Qx)`, `h=k/b`, `N=Qx/b`, `D=hy−N`, `D\|N²`, `D≤N`, `D≡−N (h)`, `z=(N+N²/D)/h` | hand derivation via `(hy−N)(hz−N)=N²`. Script: list all triples through (1) and compare with brute force for `m∈{1,3,4,5,8}`, `2≤Q<120` | exact match |
| `Q/m<x≤3Q/m`, `y≤2N/h`, `N≤3Q²/b`, `z≥cQ⁴ ⇒ b²hD≤18/c`, `xy≤18Q³` | by hand | correct (`z≤2N²/(hD)≤18Q⁴/(b²hD)`; `k=bh≤b²h`) |
| Top-z answers really have small `b²hD` | all 11 915 triples of `4/300010` | top 10 have `b²hD∈{4,12,…,100}`, `z/Q⁴` down to 6e-4 (sanity check only) |
| §2 plant | concrete instance `Q=(P+1)/2`, `m=4`, `ρ=11`, `h=1039`, `r=17077`, square digits at h and r, `P≡1 (840)`; five P in the class | identity, `x<y<z`, `k=gh`, `z/Q⁴→1/(m′²rh)` all hold |
| §2 side conditions | by hand | `gcd(m′,Q′)=1` always (prime-power check), so `h≡−Q′ (m′)` is a reduced class. `ρ∤h` follows from `ρ∥Cgh+B`, `ρ∤B`. The character `(−(Cgh+B)A / r)` has ρ in its conductor and `ρ∤h`, so it is nonconstant on `r≡c (h)` (CRT + Dirichlet). Then `r\|x`, `N≡−r (h)`, `N/r≡−1 (h)`, so y and z are integral. |
| §3 plant | 5 primes `r≡−1 (28)`, `t=7`, `m=4`, about 50 Q each | identity, integrality, ordering OK |
| §3 vs WILD3 (1) | algebra + script | At the same placement, WILD3's triple `(tvd,Qtd,Qvd)` holds with `v=(Q+t)/r`, `d=(r+1)/(mt)`. HOLLOW's triple is `x=rv/m`, so the only new requirement is `m\|Q+t`. This is why WILD3's digit family, progression and estimates carry over unchanged. |
| F2 numerics | script | `8/11, 8/17, 8/131, 8/241` have no solutions, consistent with FRONTIER |
| §4 freezing, blocking, ★ | by hand, against WILD3 §5 | see §2 below |

The replay scripts were run from `mktemp -d` scratch (`/tmp/tmp.kl9Z7w1OlB/{chk,plant}.py`) under `ulimit -v 2e6` and
`timeout 45`, each in under 45 s. They are not committed; their logic is described above.

**Not checked:** WILD3 internals (Lemma B, the law (5), the potential V, compactness, the PNT/Landau–Page input). I took
them as reviewed inputs and checked only that HOLLOW's §3 change leaves them unchanged: same digit `−(Ct+B)/A`, same
reduced r-progression `−1 mod mhM`, ρ still exact in `Ct+B` because `l_i≡1 (ρ²)`, and the conditions dropped are only
WILD3's strictness ones. Also not checked: Hilbert/Jordan/Chebotarev and ET Prop. 1.9 (taken as stated), the existence of
a usable ET/Schinzel citation for the all-square obstruction (I did not open the PDF), and priority.

## 2. Main deductions: line-by-line notes and stress points

1. **A: profile existence.** Each task fixes coordinates only at the fresh primes h and r (and any not-yet-fixed
   coordinates at primes of mC), always to square units. No law or compactness argument is needed, so the countable
   schedule is trivially consistent. The profile is built for all (A,B,C,m) at once, before the tree, so there is no
   circularity.
2. **A: freezing the canonical lists.** n planted answers with `z≥cQ⁴` (or `xyz≥cQ⁷`, or bounded k for least x) force
   every member of the top-n segment into the bounded `(b,h,D)` box. Inside the box, validity reduces to residue tests
   mod `mkC·bD·h` plus eventual comparisons, so the honest top-n list is one fixed list of polynomial triples on a
   refinement. Ties are broken by lex order and accidental coincidences are finite. Correct.
   - Least-x: the validity of a candidate `x=(Q+k)/m` depends on the factorisation of N. The note handles this by
     branching over the finitely many possible honest lists rather than deciding which one occurs. This is legitimate:
     only the finiteness of the set of possible register descriptions is used, and every branch is blocked. The same holds
     for the repetitions variant (an initial segment of length n is a nondecreasing word over a finite set).
3. **Queries are affine with `B≠0`.** Correct: dilations cannot be integral strictly below a large prime, and a
   nonpolynomial rational function is eventually nonintegral (grid argument).
4. **Blocking and ★.** As in WILD3 §5. In A the obstruction for an identically valid positive polynomial triple is the
   unit-square one: the class through π contains squares at every place. The extra conditions (derangement primes, f)
   are at fresh primes and do not affect any frozen description, since those use only residues on the through-π modulus.
   ★ was checked: `4uvd−u−v=vf−u=p`. The final progression is reduced. Correct.
5. **B.** The least nonresidue L survives because the fresh primes lie beyond L and the modulus contains all primes
   ≤ L. The least-slot oracle is honest and the WILD3 oracles are adversarial. The two sets of replies are independent, so
   there is no consistency issue.
6. **C (Dickson).** Necessary even in the all-square setting: at the minimal valid x, lex order lists D in ascending
   order, and the planted answers do not control which x is minimal. So large divisors of `(Qx)²` matter. The
   formal-prime reduction is sound because N is a bounded-b quotient of a product of two affine forms. Admissibility also
   holds:
   - the contents divide the step and the valuations are exact at content primes;
   - primes up to the number of forms are in the modulus;
   - outside the modulus each primitive form forbids at most one class, including primes dividing the slope.

   No nonlinear factor is needed. Correct at argument level.

**Stress points that held:** dependence on `gcd(m′,Q′)`; whether `h_{(1)}` equals the planted h. It does: `b=g`, so
`h_{(1)}=h` and `D=r`. The note should say this. Also held: dependence on h coprimality in WILD3 (§3 drops it safely),
and the quantifier order between profile, tree and fresh primes.

## 3. Required fixes (by location)

1. **§0 Label: split by part and make it parseable.**
   - (A) PROVED rel. the polynomial unit-square obstruction (name it exactly: ET Prop. 1.9 + `EXPONENT_COVERING.md`
     Thm 1.2, or Mordell–Schinzel via ET p. 8), Dirichlet and QR, plus Hilbert/Jordan/Chebotarev for terminal predictions.
     **A does not use WILD3.**
   - (B) additionally rel. WILD3 Thm A and §§1–5 with all their §0 inputs (BLIND, Lemma B, PNT/Landau–Page, …).
   - (C) additionally CONDITIONAL on Dickson for finite lists of affine forms.

   The current single sentence ("…WILD3 §§1–5 and their stated inputs for the least-nonresidue variant, Dirichlet and…")
   can be misread as making A depend on WILD3, or B on Dirichlet only.
2. **§0 Result: rewrite.** The sentence is ungrammatical ("…and the least first slots, unconditionally as specified in
   §1"), and "affine Dickson **alone**" is misleading because C also needs everything B needs. State plainly:
   - A: decreasing z, decreasing xyz and least-x replies, unconditional, no nonresidue register;
   - B: least-x replies plus the true least nonresidue L;
   - C: B plus the first K ascending-lex triples, CONDITIONAL.
3. **§0 Scope: add an explicit "Not covered" list.** At least:
   - decreasing-z/xyz rankings **together with** the nonresidue register (B covers least slots only; the §2 two-prime
     sparse plant is not inserted into WILD3's sterile construction);
   - the lex-least ("closest to both thresholds", the canonical choice §1 says was tried first) **unconditionally**, even
     without a nonresidue register;
   - other single-slot canonical choices (least y, least z);
   - complete lists, unbounded search, factorisation oracles, reductio from ¬ES(p).

   The fact that the most natural canonical oracle survives only conditionally belongs in §0, not only in §1.C.
4. **§0 Review** must be updated to record this review. Add a proposed FRONTIER wording (orchestrator only), as WILD3
   did; see §5.
5. **Notation (§§2–3).** The letter h denotes three objects: the fresh prime of §2, `k/b` in (1), and WILD3's multiplier
   in (8) in §3. Rename the §3 one (e.g. `h₀`) and add in §2: "here `b=g`, so (1)'s h is this h and `D=r`". This links
   the plant to the rigidity bound.
6. **§3 (recommended).** Say that the planted triple sits at the **same placement** as WILD3's (1) triple (`x=rv/m`),
   so the only new constraint is `t≡−Q (m)`. This makes "the estimates are unchanged" visibly true instead of asserted.
7. **§1, last paragraph of C** ("In particular with just the ordinary 4/Q oracle the failure of these trees is not an
   objection that some other numerator might be insoluble at a constant query"): rewrite or delete; as written it is
   unclear. Presumably it means "the defeat does not rely on empty replies at other numerators".

## 4. Falsifier screens

The F1–F4 dispositions are adequate. F2's zeros (131, 241) were replayed. F1: A's terminal ★ uses a fresh nonsquare place
(`(−u/f)=−1` for `f≡−1 (4u)`), so nothing is claimed at squares. Nothing in the note is an averaging, parity-to-class or
near-square inference.

## 5. Triage

The note's triage is "BARRIER-SCOPED (extend B1)". It should instead be **merged into the existing B1 smaller-input
sentence and FRONTIER §4 item 8**. WILD3 explicitly lists "canonical or least-witness selection" as not covered, and item
8 asks exactly this question, so the result narrows an open item rather than adding a §6 dead end. Suggested item-8 edit:

> "canonical selection: least-x, max-z and max-xyz replies do not escape (z136 `notes/z136/HOLLOW.md`, unconditional;
> least-x even with the least nonresidue); lex-least replies do not escape CONDITIONAL on Dickson".

STATUS delta: none (agreed).
