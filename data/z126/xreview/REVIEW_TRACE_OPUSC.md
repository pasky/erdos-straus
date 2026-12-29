# REVIEW_TRACE_OPUSC — hostile cross-lab review of TRACE R2 (§§7–11)

Reviewer: Opus (Claude) side agent z126-rtracec. Object: `notes/z126/TRACE.md` and `scripts/z126_trace_fresh.py` at
`047a33e53`. Diff checked: `6fa1d669d..047a33e53` (lane note plus script only). The work is Astra's. R1 (§§0–6) is reviewed
in REVIEW_TRACE_OPUS/OPUSB; here only the R1 parts that §10 reuses (§3 launch, singleton, no retention) were spot-checked.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES and no major flaw. Every R2 deduction I checked line by line holds.
The fixes concern framing and scope (the walk's role, search feasibility), two missing one-line justifications and the
review/label lines. Triage **METHOD-CX / BARRIER-SCOPED**, STATUS delta **none**: I agree with the note.

## 1. Coverage

**Hand-checked line by line:**
* §7 in full: the slot reflection identity `4PU(S−U)=S(S+pP)` and p-unit preservation; the initial data `S=P, T=P²`; strict
  outward growth (`U₂−U₁=Pp`); the minimum argument `p ab=2U(P−2U)` ⇒ `2U=P`; Type II `U≤p/2`; the (7T) derivation (I
  re-derived `F|4J+1` from `F|U(4J+1)` and `gcd(F,U)=1`); the middle case (`F=2U+1≡3 (4)` ⇒ quotient ≥3 ⇒ `J>U`, `L≥2U`,
  so `JL>U²`); the outer case `(F+p)²≥(3F−1)(3F−p²)` false for `F>p²` (margin `F(8F−3p²−2p−3)>0`); the field (disc
  `16pP`, versus `N(N−1)` prime to p at inverse packets).
* §8, exclusion: all four zero cases under (10)–(11): `(−ph/q)=(−Kph/q)=(−K/q)=−1`, `hF=4Kx²+r²`, and x≡r≡0 impossible.
  This is index-independent and mark-independent given OFFAXIS §3.
* §8, density: the squareclass relations among `−1,p,P,K,h`. Possible relations: only `[P]=[Kh]`, which is sign-consistent.
  `[P]≠[K]` by the p-character, `[P]≠[h]` by `v₂`, `[Kh]≠1` by coprimality. So `d∈{3}` or `{4,5}`, giving `≥1/32`. h≡3 (4)
  follows from (1) mod 4, since r must be odd. `p∤h` is needed and not stated (F2).
* §8, scheduling: (12) verified algebraically (the constant `P/4` solves the affine part; the homogeneous part is
  conjugation-symmetric); `(1+λ)²=4Pλ`; nonsquare λ ⇒ `λ^{(q−1)/2}=−1`; the lift to `q^a`; one component suffices because
  `U_m∈ℤ`; oddness of the lcm.
* §8, refinements: the nonsplit case `λ^{(q+1)/2}=(4P)^{−(q−1)/2}=−1`; the 3-attachment (`λ²≡−1 (3)`,
  `λ^{2·3^{a−1}}≡−1 (3^a)`, the CRT with an odd modulus prime to 3).
* §8, GRH range: the standard smoothed explicit formula at the level of the sketch (error `O(√Y log(fY))` per character,
  `2^d≤32` characters, `log M≪log p`, `Y=C log²p`). The "≫log p rows" count `(Y/log Y)/(log p/log Y)`. Label distinctness
  uses `(P/q)=−1` to exclude `p≡−1 (q)`, correctly attributed to (10).
* §9: the parity/odd-order subset-product lemma, including cancelling repeated primes. d letters always suffice.
* §10 in full:
  * the reciprocity signs `(q/g)=−1`, `(g/q)=+1`, `((g−1)/q)=+1` (`g−1=2d`, `(2/q)=1`, `(ℓ/q)=1` for `ℓ|d` since `q≡−1 (ℓ)`);
  * the (10) membership of each q;
  * (11) for the launch: `(h/q)=−1` from `h≡−1 (Q)`; `q∤n` from `b≢−1`; `(k/q)=((g+9)/q)(b/q)=1` with `q>g+9`; `q∤j`;
  * `p≡1 (8)` from oddness of f on primitive pairs, and `p≡1 (840)`;
  * the progression for b is reduced, and `ph+9≡0 (4)`;
  * FHRSS Thm 1.1(2) hypotheses against `sources/sieve/2504.20289.txt` lines 34–51. Here `a=1`, `(a,2D)=1`; `D=−g` is a
    nonsquare and the form is definite; `A=−g`, `B=4Q`, `gcd(A,B)=1`. `2|AB` is the branch used, which is needed since
    `D≡5 (8)`. Also `gcd(m,2DB)=1` and `gcd(l−A,m)=1` via `p+g` being a unit at the listed ℓ and at b,w;
  * the first d+1 nonresidues are exactly Q (`(Q/g)=(−1)^{d+1}=1`, `g∤f` since p≠g);
  * the blind row: primes of f are positive at g, and no `A,B` free of Q-primes can give `A≡−B` or `A≡−pB (g)`;
  * the d-exactness (`e≡d (2d)` ⇒ `|e|≥d`), and the equality case.
* §3 reuse, spot-checked only: the mod-3 data `h,n,p≡1, b≡2, k≡−1`, hence `3∥U=3kna`; `K≥w>b` for the singleton
  inequality; `h>72` for the `h/36>2` slot size; the two no-retention contradictions (`hB=9t`; `a²d=9tu` ⇒ `3|k`).

**Independent replay** (my own engine; no imports from the author scripts). Run in `mktemp -d` under `ulimit -v 1000000`,
`timeout 90`, all scripts below 1 s; the code is in the appendix.
1. The author script runs green (all six output lines as claimed).
2. §7, brute-force ES enumeration (direct y-loop): `U₀…U₄` are never ES denominators for the 19 primes `p≡1 (8)` with
   `p≤449`.
3. §7, slot uniqueness: an exhaustive discriminant search shows that every slot with `U≤1.5·U₂` lies on the walk, for p∈{17, 41, 73, 89, 97, 113}.
4. §8 exclusion: at the four old starts (20161; 2521; both 753001 packets), for every (10)+(11) prime `q<400`, Z_i was
   computed mod q over the **full period** of the state; it is never 0. This covers 4, 2, 5 and 5 primes, matching first-q
   claims 71, 43, 19, 19.
5. §8 exclusion, negative control at 20161: 9 of the 13 (10)-primes failing (11) do hit the old bank. So (11) is
   sufficient, not necessary.
6. §8 scheduling: random products of the first ≤4 R-primes with exponents 1–3, with m as specified, give
   `U_m≡U_{m+1}≡0 mod B` (fast affine matrix power mod B), also at 3m.
7. §8 refinements: for every q<2000 with `(P/q)=−1` at 20161, nonsplit (73 primes) and split, `d_q/2` vanishes both slots.
   Also `27·43|U₉₁` and `43|U₉₂` at 2521, and `29|U₁₄,U₁₅` at 3361.
8. §11: the four payment triples are verified by multiplication. `X₃=71²` at 20161. The 20161 singleton is confirmed over
   **all** `(n,h)` with `nh|115`, `h≡3 (4)` (not only the fixed h). Both 20161 launch slots are non-denominators by a
   full `(pU)²` divisor test.
9. §11 support test, own enumeration: 9 and 15 sorted triples at 2521 and 3361 (counts match), with 0 readings having both
   ratio letters (10)-supported.
10. §10 toy, outside the theorem's `g≡1 (105)` (g=11, d=5, t=2; two `q≡2`, four `q≡6 mod 11`, all `≡−1 mod 80`):
    * the reciprocity identities hold;
    * for 20 primes `p=4Qf−11` with small primitive (U,V): `p≡1 (8)`, `(p/g)=1`, `(p/q)=(P/q)=−1` for all q, every prime
      of f has `(ℓ/11)=+1`, and `X_g=Qf`;
    * the exhaustive signed-subset minimum of R-letters for `A≡−B (11)` is **exactly 5=d**.

**Not checked:**
* OFFAXIS §§1,3 and the rest of R1 beyond the spot checks above;
* the FHRSS proof (statement only);
* the comparison claims to HSUPPLY/UNROLL/TWINS in the §7 Screen;
* the GRH status itself (repo convention via LIT_SCOUT §2);
* priority;
* the §11 claims "29 divides an old modulus at index 3" and the 2521/753001 old-start slot misses and reducedness (author
  script only);
* the exactness of the GRH constants;
* any numerical instance of the actual §10 construction (infeasible: g>105 forces d+1>53 primes q).

## 2. Findings

**No mathematical error found in §§7–10.** The sharpest claims hold:
* the all-index, all-mark exclusion under (11);
* simultaneous scheduling of arbitrary R-powers at one consecutive pair;
* "no walk term is a denominator";
* the d-lower bound for R-supported ratios at §10's label.

The claims are honestly scoped in most places. The issues below are fixes, not refutations.

**F1 (substance/framing; §0 Result R2, §7 intro, §9, §10 bullet 2).** "Paid on the new walk" and "changing the real
field" overstate what the walk contributes.
* By §7's Lemma no walk term is ever a denominator, and by §8 **every** finite R-product is supplied at some pair.
* Hence "available on the walk" is *equivalent* to "R-supported". R is a set of primes cut out by 3–5 Legendre conditions,
  and the payment is the classical row-factor test (3).
* The arithmetic content of §§8–10 is therefore:
  * (a) the local character obstruction showing that R-primes never meet the old bank;
  * (b) the Davenport-type count d for R-supported ratios;
  * (c) the FHRSS construction of a row whose negative part is exactly the first d+1 nonresidues.
* The field ℚ(√(p(p+1))) plays no role beyond giving λ a nonsquare value at R-primes.

§9 says this ("important for availability, not for the last implication"), but §0 does not. Required: one sentence in §0
R2 and in §7 to this effect, so that no reader takes the field change as a new payment mechanism.

**F2 (feasibility scope; §9 "forward search", §11 Gap).** The scheduled index is `m=lcm (q−1)q^{a−1}/2`. This is generally
exponential in the number of scheduled primes, and `log U_m≈m·log(4p)`. Even in §8's GRH regime (all R-primes in
`(Y,2Y)`), m is astronomically large. So the walk is not a computable search device unless B is already known, in which
case the walk is superfluous. §9's "list the primes of (10) … schedule first and test afterwards" is a test of R-ratios
for `g|A+B`, not a walk search. Required: state that the walk provides no efficient search and no bound on m. Neither
"pays on the walk" nor §2's "Meaning"-style search termination transfers to R2.

**F3 (wording; §7 Screen).** "The period is chosen *before* any primes to schedule" is inaccurate as written. The walk
(N=P) is fixed before the primes, but the index m is chosen from B. Reword.

**F4 (missing line; §8 existence proof).** "p [independent] by its own valuation" needs `p∤Kh`.
* `p∤K` holds since `(K/p)=−1`.
* `p∤h` is not stated. It follows from §8's own reduced bounds: if `p|h` then `p|4Kx²+r²` and `(−K/p)=−1` force `p|x,r`,
  contradicting `Knxr<p`.

Add this. Also make explicit in §8 (not only in §10) that "n" in (11) means the squarefree-notation entry `jn`, because
`Z_i` contains the primes of j.

**F5 (label inheritance; §8 last paragraph).** "In particular one actual pair … ≫log p different additive rows" depends on
the GRH range. Prefix it "(rel. the same GRH input)", so that the PROVED-unconditional reading of §8's Theorem is not
extended to it.

**F6 (minor; §10 "Why d is exact").** "With both A and B nontrivial" is proved only for the equality case u=d. In fact it
holds for every R-supported −1 ratio at that label once `d≥3`: with all letters on one side, `e∈[−(d−1),2]` misses `±d`.
Either state the stronger fact or scope the sentence. Optionally record that FHRSS is applied in its `2|AB` branch, since
`D=−g≡5 (8)`.

**F7 (form; §0 Review/Label).**
* Update "Review (R2): none" to cite this review, with its coverage (§1 above).
* §11's finite facts (triples, divisibilities, the 20161 singleton over all `(n,h)`, the 9/15 support tests) now have an
  independent replay. They may be labelled CERTIFIED (author engine plus Opus C replay).
* The "first-q rule" stays EVIDENCE about selected examples, as the note already says.
* The §0 "Label (R2)" should list "§8 density rel. reciprocity + fixed-AP PNT" separately from §10's FHRSS.

**Falsifier screen (R2).**
* F1 odd squares: R-primes are genuine nonresidues; this is not square-blind.
* F2 numerator eight: the Type II ratio at g is odd; no transfer to 4/n with 8|n.
* F3 composite zeros: the exclusion uses `(p/q)`, `(P/q)` and primality only through OFFAXIS; nothing claimed at 4545.
* F4 restricted: §11 explicitly uses letters outside (10) (27 at 2521, 29≡1 (4) at 3361), and the 9/15 tests show (10)
  alone fails there.

The screens are adequately passed. The note's own disclaimers hold: §10 is one label, not all labels; no forcing of the
short relation; no ES implication.

## 3. Bottom line
ACCEPT-WITH-FIXES. Required: F1, F2, F4, F5, F7. Recommended: F3, F6. Triage METHOD-CX / BARRIER-SCOPED; STATUS delta
none. This is not a review of OFFAXIS, FHRSS's proof, GRH's status or priority.

## Appendix: replay code (core, abridged — the walk, exclusion and scheduling checks)
```python
def walk_mod(p,i,M):          # (U_i,U_{i+1}) mod M via affine 3x3 matrix power
    P=p+1; A=[[0,1,0],[-1,4*P-2,-P*p],[0,0,1]]
    mul=lambda X,Y:[[sum(X[r][k]*Y[k][c] for k in range(3))%M for c in range(3)] for r in range(3)]
    R=[[1,0,0],[0,1,0],[0,0,1]]
    while i:
        if i&1: R=mul(A,R)
        A=mul(A,A); i>>=1
    v=[P//2%M,P//2%M,1]; return [sum(R[r][k]*v[k] for k in range(3))%M for r in range(2)]
# exclusion: for each R-prime q, iterate (x,r)->(y, 4Ks y - r) mod q until the state repeats,
# assert K n r x y h F G != 0 mod q with F=4Knrx-p, G=4Knry-p (squarefree notation, k=K).
# scheduling: B=prod q^a, m=lcm((q-1)q^(a-1)/2); assert walk_mod(p,m,B)==[0,0].
# ES brute force: for x in (p/4,3p/4], y in (px/E, 2px/E], test (Ey-px) | pxy.
```
