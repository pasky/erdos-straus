# z113 COMMON — live cross-lab hostile review (RCOMMON, Claude Opus)

Investigator: COMMON (GPT Astra), branch `side-agent/z113-common`. Reviewer branch `side-agent/z113-rcommon`, base
`8d6d77ed1ccdd18a012cda43347bdfb4eca50356`. Cross-lab (Opus reviewing Astra). Not externally refereed.

**Status:** FINAL. Author `.done` at `9f8e7101158c64462cc8153bbdb4a1b5280e1d90`; all 19 pins reviewed; verdict
**ACCEPT** at the scopes below.
(Report-history note: commits `7742f94f3` and `b5f9760a1` of this file were accidentally empty/truncated by a
reviewer tooling race — an edit and a commit ran concurrently; content restored from `dc7c66cd0` and the lost pin 6,
12, 13 sections rewritten from the live `COMMON.review` entries, which are the primary record.)

## Standing framing (reviewer, before any pin)

* By CONTACT §11 (finite form) and its converse ("an ordinary lift supplies such pairs with fixed labels"), a deep
  (`L=2^{v₂(M)}>16(p+1)(p²+H)`) reflected pair with a **common** reduced label and `k=l` at a prescribed prime p and
  numerator h is *equivalent* to `E(h,p)`. So "supply a common label at a prescribed prime" in full generality is a
  re-encoding of ES(p); any genuine progress must be a partial supply from strictly weaker inputs, and must fail at
  `h=8, p∈{131,241}` (FRONTIER §4 F2): CONTACT §11 transfers at the given h.
* The HINGE2 nondegenerate transfers (D/E/F) at deep phase bound `k<p⁴` (and `k<p` under `4RSTZ|1+pk`, HINGE2 lead
  17:34), while every HINGE2 supply (B, B′, B″, E) chooses k **after** the common factors with `k→∞`. Any claimed bridge
  must address this quantifier order explicitly.
* The 17:36 "two-exponent bridge": with fixed residuals `R₀,S,T₀,Z,Q`, `R₀(T₀/Z)^m≡−S≡R₀(T₀/Z)^n` gives
  `(T₀/Z)^{m−n}≡1`; with `gcd(m−n,k−1)=2` this is *equivalent* to `T₀/Z≡±1 mod k`. The second exponent is only a
  congruence, not a second marked row; so the bridge is a restatement of the sign condition unless an independent
  mechanism supplies it (reviewer observation, unverified against the investigator's eventual formulation).

## Pins

### Pin 1 — `8f4d851c0fa90ab1447eeda4e7b1766cc4434a88` (§§0–4): ACCEPT-WITH-FIXES (minor)

Scope reviewed: `notes/z113/COMMON.md` §§0–4 only (no script). Theorem 1 PROVED (elementary); Theorem 2 PROVED rel.
CONTACT §11.1, MIRROR §7.1, §11 (number-field Subspace); Theorem 3 PROVED rel. HINGE2 §5 prime inputs (+ Thm 2,
ineffective, for B/B′).

* **(1)–(2), character.** From (1), `W²≡1`, `μ²k²≡ν² mod hAB`, `k≡−1 mod h` (since `W≡1 mod 8`). The halves of
  `(μ²k²−ν²)/4` are coprime (gcd | ν, p∤k), the first odd. On `ab` (μk≡ν) `W≡−1`; on `a′b′` `W≡1`. At odd `q|AB`,
  `−pk≡∓1`, square because negative primes have `4|ord_q p` (even M) — so `q≡1 (4)`. Jacobi reciprocity with
  `k≡3 (4)` gives `(q/k)=(q/p)`; at 2, `8|hAB` forces `k≡7 (8)`. `AB≡−B² (k)` gives `χ(AB)=−1`; `4euAB=μ²k²−ν²`
  gives `χ(H)=−1`. For μ=p, `H≤p²` would force `p²≤p²(A−B)²≤F²≤H≤p²`, i.e. `F=p`: excluded.
* **(5).** `(Fua′−μb)(Fub′−μa)=F²u(Y−μk)+μ²ab=(μ²−H)ab`, independent of the choice n=±ν; reverse signs give
  `μaa′<Fua′b′<μbb′`, i.e. `A<B`. Checked.
* **§2.** Reviewer re-derivation: `D=(ν²F²−μ²B²)/A=μ²(A+2B)−4HB` (from (4)); `D<ν²F²/A<p²(A+B)²/(4A²B)≤p²/B`
  using `μ²k²>4AB` and `μν=p`; `D−μ²B=F(μ²k−4euFB)≠0` (odd); hence `F≤|D−μ²B|<max(p²/B,p²B)`. Identities
  `ra=μB−nF`, `ua′r=μeb²−nd`, `nμd=ebc+ur²`, the two lines of (6), (7) verified **identically** by sympy on the
  (5) parametrisation (`RCOMMON-scratch/ident.py, ident2.py`). Case analysis: `c>μ²b` ⇒ `r<0` ⇒ `nd>μeb²` (so
  n>0), `ua′<nd`, `db′<μa′<μνd` ⇒ `b′<p`; `c<−μ²b` ⇒ `r>0`, `uFr>μ²b` ⇒ `|c|>uFr`, and `cb′=nμF+(positive)`
  ⇒ `|c|b′<pF` ⇒ `b′<p`; `|c|≤μ²b` ⇒ `a≤(2νμ⁴+μ³)b²`. Final constant `3μ(μ+νp²)p⁴<4p⁷` (needs p>3 at μ=p).
* **Independent replay (reviewer).** All actual pairs (1) at `p∈{17,41,73,89,97,113}`, `h∈{4,8}`, both orientations,
  `k<300`, even M tested by order enumeration of `p²` mod `hAB`: 161 pairs, of which 124 do not pay the ordinary mark
  on their own labels. In every one `d,s>0`, `ds=H−μ²`, and (3) hold; worst `max/min³=4266` (p=113)
  (`RCOMMON-scratch/thm1.py`).
* **Thm 2.** CONTACT §11.1's `H≤p⁴/16` (μ=1) and MIRROR §7.1 (μ=p) are phase-free. Reviewer explicit form of the
  latter: `log H ≤ 8log p+√(8 log p·log B)+O(1)`, so `log H=o(log k)` at fixed p. All four split factors are
  `k^{1/2+o(1)}`. For S-unit a,b the constant term of (7) cannot sit in a minimal vanishing subsum (ratio heights ≍
  log k). Sum version: discriminant/4 = `H(H−μ²)`, coprime factors, nonsquare by `χ(H)=−1`; conjugation fixes the
  (rational) Laurent coefficients and swaps the unit factors, so both exponents vanish. Correct; ineffective.
* **Thm 3.** B″/E: Q is the only alphabet prime that can be negative at an even delay (others ≡3 mod 4); whether Q
  is negative or positive, one of `a,b` is 1, so `T=1` and Q<4p⁷, contradiction for `2^w>4p⁷`. B/B′: V has
  `v₂(ord_V p)=1` (χ(V)=−1, V≡3 mod 4), always positive; equal `v₂(ord_q p)` (pigeonhole, legal after U,V) makes
  all q share a sign; U retained ⇒ `v₂(M′)≥w` ⇒ q positive ⇒ Thm 2 with S=primes of U. Correct.
* **Fixes (minor):** (i) For B/B′ the theorem is an **existence** statement (a modified choice of q, ineffective
  bound): the B/B′ conclusions do not imply a recyclable alphabet; it is not "every B-instance is unrecyclable".
  (ii) wording "count 2 on the positive side". (iii) §0 should headline Theorem 1 (the reusable elementary
  comparability at any even delay); Thms 3–4 are BARRIER-SCOPED/METHOD-CX.

### Pin 2 — `6a5805e125eae1a5690207001723d37d09ffe2b5` (§5, Thm 4): ACCEPT (CONDITIONAL on Dickson)

Adds U/g and V as Dickson forms to HINGE2 C (ten forms), or eight forms with `v₂(M′)≥v₂(M)`. Checked:
`x≡3g mod 32` gives `v₂(x)=3`, `x/g≡3 (4)` for g=24,120; exact valuation one at 3 (and 5); the 7-cells
`pa=2(n+p)+1, pb=t−1, p(c/2)=(2n+1)/2, pd=t+p−1 ∉{0,p}` for `p≡1..5 (7)` with the listed (n,t) and x=1 (reviewer
script `RCOMMON-scratch/cells7.py`, all pass); ten exclusions at r≥11, `(R−1)/2>10` at the sign primes; new roots
`0,−1/L` are limits of the old roots, not values. Only V can be negative (5 has `ord₅p≤2` as p≡±1 (5)); `χ(UV)=−1`,
`χ(g)=1` force a large χ=−1 prime, impossible by (3). Eight-form variant: `W≡1 mod 4hUV` bounds `v₂(ord)` on UV.
Same existence-form caveat as pin 1 (i).

### Pin 3 — `13a938a6620c2b74883c061af99d1a48075af06b` (§§6–9, Thm 5): ACCEPT-WITH-FIXES (framing)

Theorem 5 PROVED rel. Siegel–Walfisz, BV, Brun–Titchmarsh, QR, linear lower and dimension-2/3 upper sieves (as
labelled); p fixed throughout, averaging only over auxiliary k and tuple primes (no almost-all-p leakage). Also
§0/§1/§3 wording fixes from pin 1 adopted (existence-form caveat, "counting the prime 2", rational coefficients).

* **Marks.** On `pk+1=hD₀Z₀` (incl. `q_i^{s_i}`): `W≡1`; on Y: `pk≡1`, `W≡−1` (exact dyadic order `2^{w+1}` from
  `χ(Y_j)=−1`, `v₂(Y_j−1)=w+1`, `v₂(M)=w`); extra `v^{m−1}` (row 1) and `q^{z(m−1)}` (row 2) by principal-unit lifting
  from targets that are 1 at precision `s`; the other row needs only precision `s`. Exact failure at `2h`:
  `1+pkW≡W+pk≡h mod 2h`.
* **Sums/characters.** `g=−V/U=−V²/P`, `P≡Y/h (k)`, `(Y_j/k)=χ(Y_j)=−1`, `(h/k)=1` (k≡7 (8) at h=8) ⇒ g square;
  `(q_i/k)=1`; `χ(P)=−1` (`χ(Z₀)=χ(h)χ(D₀)=1`) ⇒ p-unit sums. `v^{m−1}≡g`, `q^z≡v` with g,v,q generators;
  `gcd(m²−1,k−1)=2` from avoiding the classes of 1 and `v^{−2}` at every `r|N`.
* **Delay.** `B₀` avoids every `q_i`: `q_j∤q_i−1` inside `(Hλ,2Hλ)`; (14) on `Z₀`; tuple restriction on Y; `J<q_i`.
  Hence `v_{q_i}(p^{B₀}−1)=s_i` and the lifts at v,q are compatible with odd j.
* **Analytic.** Lower linear sieve s=4 on `k−1`; BV moduli `DLd≤X^{1/2−7δ+o(1)}` with bounded multiplicity;
  collision deletion `X^{1−δ/4+o(1)}` against `X/(log X)^{O(1)}`; (14) losses `O(n/H+1/λ)` (r≤√X, BT) and
  `O(n/log X+∑q_i^{−1}+2^{−w})` (r>√X via `t=Z₀/(ℓr)`; the k-increment of r is `2p∏q_i Y`, `v₂=1`); progression
  lengths `≥X^{17δ−o(1)}`; Fourier/Hölder cosine bound for the random partition. No gap found.
* **Fixes (framing):** (i) P is provably too small to contain any common pair at this k: in μ=p, `AB=(p²k²−1)/(4eu)`
  with `eu=k^{o(1)}`; in μ=1, `H≤p⁴/16` gives `AB≥4(k²−p²)/p⁴` at **any** phase (the note's "μ=1 … deep phase"
  understates this). So "one identical label + two prime changes" is not proximity to a common pair (≥`k^{1/2−o(1)}`
  of label mass must come from outside P). Triage METHOD-CX. (ii) Make the bridge paragraph a numbered proposition
  and retire the HINGE2 17:36 lead: one instance plus the second-exponent congruence gives the common pair
  `(R₀T₀,SZ)` at the same k; nondegenerate ⇒ `k≤4p⁴+1` (HINGE2 §10, phase-free); degenerate ⇒ a residual pair is
  itself a common pair (product `k^{2−o(1)}`). (iii) F2: Theorem 5 runs verbatim at `h=8,p=241` (supply only).

### Pin 4 — `00968b934c895c349232b9eba018f670f11709e4` (§0, §6 Proposition 6): ACCEPT

Framing fixes of pin 3 adopted (§0 Result 2 now states P is provably too small; F2 row "numerator-blind supply
only"). Proposition 6 (PROVED rel. HINGE2 §10, MIRROR §7.1, CONTACT §11.1): one instance plus a second congruence (9)
with `gcd(m−n,k−1)=2` gives `T₀/Z≡±1`, opposite sign on `R₀/S`, hence the common pair `(R₀T₀,SZ)` (primitive as
divisors of coprime A,B; marks by divisibility); nontrivial ⇒ `k≤4p⁴+1` (phase-free); trivial ⇒ the other residual
pair is the common pair; at `k→∞` the common pair needs product `k^{2+o(1)}` in either orientation, phase-free. This
**retires the HINGE2 17:36 two-exponent bridge** for k chosen after fixed residuals (Assessment: correct).

### Pin 5 — `61a017843f32692e6b019ba7b73ebcb2ac35a370` (§§10–11, Thm 7, `scripts/z113_common_transfer.py`): ACCEPT

Theorem 7 PROVED (elementary rel. QR, DEDEKIND_ES §4 Thm 4.5 + boundary 4.2, HINGE2 §11); §11 finite example
elementary; infinite family CONDITIONAL on Dickson for five forms.

* (16) in both orientations; `χ(C)=−1` from the single odd-order mark (`−pk≡p^M` square; `k≡3 (4)`, `k≡7 (8)` if C
  even); `χ(r)=(−F/r)` at odd `r|C`; (17) via `n₀≡2^{−b} mod F₀` and Jacobi reciprocity. Test 1: words
  `p=Ftg−F−g` and `p=Fts−t−s` with `χ(Tr−1)=χ(f)=−1`, so Thm 4.5 (n≡1 (4)). Test 2: from `xn≡n−1 (F)` and
  `2v(n−1)≥v(4F)` one gets `2v_ℓ(f+1)≥v_ℓ(4F)` at each `ℓ|F` provided `v₂(F)≥2` (this is why `4|F`); then HINGE2
  §11 with D=F. Determinant form `G=F+fj`; size bounds `F≤p+2` (test 1), `√F≤p` (test 2, first orientation).
* **Replay.** Pinned script passes (from repo root and from `scripts/`). Independent reviewer replay
  (`RCOMMON-scratch/ex241.py`, sympy primality/factorisation, modular powering on the full moduli): k prime,
  `(A+1)/k=104`, `(C+1)/k=35`, both marks hold modulo `8A`, `8C` **and even** `16A`, `16C` (so "at least eight", as
  the pin now says); `v₂(M)=36`; `gcd(A,C)=69`, W≡1 on it; `A−C=69k`; `8/241` has no 3-term solution, `4/241` does.
* **Dickson family.** Slope primes ⊂ primes of L (`276=4·3·23`, `416=2⁵·13`); after division by 175, 35 the steps
  still contain every prime of L; five distinct r-roots; `(−35/r)=(r/35)=1` from `4r≡1 (35)`; `s≡11 (13)`, `s≡7
  (8)` give `(−104/s)=1`; `276|p+35`, `345|p+104`, `pk≡−1 mod 32`. Correct.
* **Hostile scope (adopted in the note).** The output datum `f|p+F, f≡−1 (F), χ(f)=−1` *is* an HJ certificate;
  the 241 family is built **from** the known 4-certificate `4·69=241+35`. Full overlap collapses to Thm 1 (bounded).
  Result 3 = nonvacuous four-only extraction, **no supply**: METHOD-CX. Minor: put "numerator four only; the test
  is itself an HJ certificate" into §0 Result 3.

### Pin 6 — `f863b06047f326fa10169d8ad1e1a0b50dcb9630` (§§12–13, Thms 8–9): ACCEPT (minor wording)

Theorem 8 PROVED (elementary; transfer rel. QR, CONTACT §11, DEDEKIND_ES §4). Theorem 9 PROVED rel. the prime ideal
theorem in ray classes of `ℚ(√−Q)` and Dirichlet.

* **Thm 8.** Pairwise-coprime gcds give `P=abuv` and square remainders; `AD≡BC (k)` gives `(uxt/vyz)²≡1`, and
  times `axz/(byt)` it is `A/B≡−1`, so opposite signs at each prime power. Gram identity
  `(A+B)(C+D)=ab(uxt−σvyz)²+uv(axz+σbyt)²` checked by expansion; `i=0` ⇒ identical, `j=0` ⇒ swapped labels;
  `AB=P(xy)²` ⇒ `χ(P)=−1` ⇒ `ab+uv≥Q+1`. Composite k via a unitary `d≤√k`. Boundary `FG≤Q+1` with a unit label:
  `{ab,uv}={1,Q}`, `W=+1` at Q once `v₂(M)≥v₂(Q−1)`, `Q|p+F` (or `pF+1`), `F|Q+1`, `χ(Q)=−1` ⇒ §10 HJ exit (four).
* **Thm 9.** `C+D=(Q+1)k`, `ABCD` square, `P=Q` in all Q-valuation cases, primitivity (common prime of `x−y,Qx+y`
  divides `Q+1` and k), `k≡7 (8)`; ray-class generator lies in `ℤ[√−Q]` with the m-classes (`2O⊂ℤ[√−Q]`);
  `M≡2 mod l_i`, `M≡0 mod l_i−1` (no cross-divisibility, l's within a factor 2) make `x↦x^{M±1}` automorphisms;
  overlap `8Q` consistent; `(Q/p)=(−1/Q)(y²/Q)=−1` and all smaller primes residues; l-tests kill both ordinary
  marks on both rows; no common pair over Q (W=+1 at Q, multiplier `k′|Q+1` excluded by the y-choice). Correct.
* **Minor.** Theorem 9 is existence with p chosen **last** (Q is p's least nonresidue): sharp as an implication, not
  at a prescribed p (adopted in §0 at pin 7). Theorem 8 is a coincidence lemma; no existing supply meets its
  hypotheses (HINGE2 C: `F=G=1` but no square classes and composite k; Thm 5: square classes but huge FG).

### Pin 7 — `eec7296cd1e779ef5739be487b12e7af6ca05d74` (§13 fixed-prime boundary witness at 8/241): ACCEPT

Independent replay (`RCOMMON-scratch/ex241b.py`, sympy `isprime/factorint/n_order`): `k=833957231` prime; `A+B=k`,
`C+D=8k`; primitive rows; `gcd(AB,CD)=7`; `ABCD` square; least nonresidue of 241 is 7; both marks hold at h=8 with
`v₂(M)=56` (row 1 exact at 8; row 2 also modulo `16CD`); all p-units; neither row pays `1+pk` or `p+k` on its own
labels; the maximal dyadic part of the order of 241 over all prime powers of `8AB·8CD` is `2³` (the note's "≤`2^15`" is
true but loose). No common pair over 7 (multiplier would divide 8 and be ≡3 (4)). Pinned script passes. The scoped
conclusion — the non-strict boundary `FG=Q+1` admits no numerator-uniform transfer without an extra input (e.g. the
unit-label-mod-Q condition), even at a fixed prime and deep phase — is correct (finite witness + period extension).

### Pin 8 — `afe03d29c5fa6bcbc51857ff4fba69cec8d1a3f4` (§14, Thm 10; §0 framing): ACCEPT-WITH-FIXES (wording)

§0 now states the domain, a split triage line and a contentful F4 row (reviewer 17:01 pass adopted). Theorem 10
PROVED (elementary lower bounds; sharpness rel. prime ideal theorem in ray classes and Dirichlet, p chosen last;
finite 8/241 witnesses elementary).

* **Lower bounds.** `d|c` by putting L in the `k/d` part; `d²=ab i²+uv j²` gives `c≥√(Q+1)`. Coordinatewise agreement
  makes u,v squares, `χ(ab)=−1`, `(d−J)(d+J)=ab i²`. Aligned parity: both factors even; the one divisible by the odd
  nonresidue prime `q≥Q` is `≥2q`, so `d≥Q+2` (fix: the note's "sum ≥2Q+2" needs this sentence). Crossed parity:
  `a≡b≡3 (4)`, `ab≥3Q`; odd factors give `d≥(Q+3)/2`, and even factors (i even) give `d≥Q+1` (fix: the note only
  treats odd factors).
* **Constructions.** Sum identities `(Q+2)(b²+2Qm²)` and `((Q+3)/2)((b²+3Qm²)/2)` verified; dyadic valuations and
  `k≡7 (8)` from `b≡m≡1 (8)`; `(−k/Q)=−1` in both columns; `ℤ[√−3Q]` maximal with 2 ramified, `(α)/𝔭` device fine.
* **Replay.** Both 8/241 rows independently (`RCOMMON-scratch/ex241d.py, ex241e.py`): L prime, exact sums, primitive,
  `P=14` resp. `56`, both marks, `v₂(M)=58` resp. `56`, no own ordinary mark; c=3 row has only product-square
  agreement, c=9 row coordinatewise. Brute force over **all** coprime pairs with product dividing 14 or 56, every
  multiplier dividing the sum, both orientations, even delay: no common pair. Pinned script passes.

### Pin 9 — `5b724aa00f340434b4955535eb81c4297a70df47` (§§15–16, Thms 11–12): ACCEPT

Pin-8 wording fixes adopted (aligned case: the nonresidue-carrying even factor is `≥2Q`; crossed case: `u` is an
even square, so J is even and both factors odd — this settles the reviewer's "i even" point exactly). Theorem 11
CONDITIONAL on rational truncated Vojta (V) (DRIFT §4 form) on two **fixed** varieties over ℚ (`ℙ¹×ℙ¹` with six
coordinate sections; `ℙ¹` with four fixed points); Theorem 12 PROVED rel. Siegel's theorem on integral points,
CONTACT §11.1, MIRROR §7.1 (self-contained Padé lemma).

* **§15.** `rt^m≡rt^n≡−1`, `gcd(m−n,λ(k))=2` ⇒ `t²≡1`, `rt≡r/t≡−1`: two common pairs `(R₀T₀,SZ)`,
  `(R₀Z,ST₀)`, distinct unless r or t is rationally 1. Correct.
* **Thm 11.** (20) from (4); distinct pairs/orientations give distinct `c=−ν²/(H−μ²)` (cross-orientation equality
  forces `H₁≡1 (p)`, contradicting `χ(H)=−1`). `x_i=k²/c_i` has height `(2+o(1))log k`; the primes meeting 0,1,∞
  in either coordinate have weight `≤(3+o(1))log k` (k, `A_i−B_i`, small fixed data) against `h_{K+D}=(4+o(1))log k`.
  Escape from proper closed sets checked (a fixed curve contains finitely many lines `x₂=bx₁`). Correct under (V).
* **Thm 12.** Siegel step (quartic with four simple roots) and the bounded-N case fine. Padé lemma checked on paper
  (residue structure, integrality denominators, contour inside the branch point, determinant
  `c·t^{3n−3}(1−a₁t)(1−a₂t)` via residue-sum orders `3n−1−j` and the `t=0` minor). **Reviewer replay**
  (`RCOMMON-scratch/pade.py`, exact sympy series): at `(n,r,s,N,p)=(2,5,3,10³,17),(3,5,3,10³,17),(4,7,2,5·10³,17),
  (5,11,4,3·10³,17)` the scaled matrix `[4N(r−s)²]^n U` is integral, `det U≠0`, `max|u|≤(Nr⁴s)^n C^n` with `C≈3`;
  at `N=10⁸`, `n=2..6` the unscaled residue sums are `≤t^{3n−3}`. Application: the γ-window is nonempty iff `w>7`;
  `|A_i−B_i|/(kF_i)` is within `O(k^{−2})` of `α_i`. Correct.
* **Scope.** BARRIER-SCOPED (uniqueness/separation of common pairs at fixed p); no supply. Theorem 11 is the only
  (V)-conditional item and must stay out of unconditional summary lines.

### Pin 10 — `de78a3eccd8d08491e700a6e849636dca6569c1d` (§§17–18, Thms 13–14): ACCEPT-WITH-FIXES (citation precision)

Theorem 13 PROVED rel. Evertse's quantitative Subspace Theorem (Compositio 101, 1996) and the §3 estimates;
Theorem 14 PROVED rel. Thms 2, 13 and the HINGE2 §5 prime inputs; its C part CONDITIONAL on Dickson (ten forms).

* **Thm 13.** Projective `X=(μda²,−2ds ab,−μsb²)` determines the triple (`ds`, then `eab`, k, then the pair by (4)).
  Archimedean product of `X₁,X₂,ΣX` is `k^{2+o(1)}`, S-product `≤(ab)^{−3}`, gcd divides `ΣX=nF²u`, so the
  normalised product is `H(X)^{−4+o(1)}`, saving 1/2 with room. Within a plane: normal of height `≤k₂^{2+o(1)}` forces
  `k≤k₂^{6+o(1)}`; band covered by `C^{|S|}` cells of ℓ¹-diameter `Z/100`; two solutions in one cell give an integer
  quadratic in `(a,b)` with coefficients `exp(4Z/100+o(Z))`, impossible unless identical. The `k^{o(1)}` estimates
  depend only on p (MIRROR §7.1), so uniform in S. Correct.
* **Thm 14.** One-depth blocks are safe above a Theorem-2 threshold fixed before the primes; in the U∪V block U must
  be negative, so the negative side is supported on U and Theorem 13 gives `≤C_p^{1+ω(U)}=U^{O(1/w)}` offending
  triples, each killed by deleting one V; `U^{1−o(1)}` eligible V remain in `(U,(1+ε)U)`. Later blocks (q's; Q; pool
  primes; k) and the countable union are fine. C modification (`V≡l mod l²`, `l>10pL`, `V/l≡3 (4)`) checked.
* **Fixes.** (i) Cite the exact Evertse theorem/number used and state that the subspace count is exponential in the
  number of places while the height threshold depends only on `(n,δ,H(L))` — the reviewer relied on this at
  statement level and did not re-derive it. (ii) Theorems 3, 4, 14 are one barrier family ("no recycling of the
  supplied alphabets"); export as one FRONTIER §6 line with Theorem 13 as the reusable statement.

### Pin 11 — `a34ffed4805ad0b4ded03ecd924fdbe536dd5bbd` (§19, Thm 15; Evertse citation): ACCEPT

Pin-10 citation fix adopted (Evertse 1996, Thm 3, large solutions; C and `H₀` independent of the place set). Theorem
15 PROVED rel. Theorem 13 and the inputs of Theorem 5 (paper-level review; intricate, no gap found).

* Sieve re-preparation `D′=D∏_{3≤r≤R}r`, `k≡2 (3)`, `k≢0,1,−1/p (r)`: all primes `≤R` of `Z₀` lie in S (only 3,
  pre-seeded when `p≡1 (3)`, `χ(3)=1`). Pool, Y-block (single depth `w+1`) and ℓ added by the one-block rule with
  `O_{p,S,n}(1)` deletions via Theorem 13.
* Offenders avoiding k: outside primes from `Z₀/ℓ` only; per squarefree m at most `C_p^{O(1)+ω(m)}` candidates;
  loss `(log R)²(t/φ(t))²/t ≤ (log R)²R^{−1/4}m^{−3/2}` (reviewer checked both regimes `m≥R`, `m<R`), summable;
  large-t regime and endpoint `X^{1/2+o(1)}·D′L/X→0`.
* Offenders using k: k is the largest alphabet prime and positive; negative outside-S primes share one depth ≥2 and
  (14) separates Y (depth `w+1`) from `Z₀` (depth `≤w`), so their radical is `≤X^{1−4δ}`; at most `X^{1−4δ+o(1)}` bad k.
* Order `R→H→X` explicit; lower constant of (13) independent of R,H; upper losses gain `(log R)³`, absorbed by H.
* **Framing.** Theorems 3/4/14/15 form one "no recycling of supplied alphabets" ladder (BARRIER-SCOPED); it does not
  touch supply of a common label by new primes.

### Pin 12 — `16fd93baf0fb5c535ba3aa3cce82200492de7244` (mark-gcd closure, (22), external-prime corollary): ACCEPT

* **Mark gcd.** Primes of `gcd(1+kp^{M+1},k+p^{M−1})` divide `p²k²−1` and `p^{2Ly}−1`; with y prime to every
  `ord_r(p)` they divide `p^{2L}−1`, whose unadmitted primes `≥5` are avoided by `k≢0,1`, `pk≢±1`; at 3, `k≡2 (3)` and
  even M exclude 3 when `p≡2 (3)`, and 3 is pre-seeded when `p≡1 (3)`. Unit lift classes make the y-conditions
  compatible. (22) `gcd=hP` for Theorem 5 via `Y_i∥pk−1` and no `r≡1 mod 2^{w+1}` on `T=(pk−1)/(2Y)`, sieve costs
  `O(X/(D′LY_i))` and `O((log R)³2^{−w})`. Correct.
* **External-prime corollary.** Each `(k′,b)` with `|b|≤(2X)^α` excludes `O(log X)` primes k; with the sparsity count
  (pin 13) the total is `X^{α+O_p(√c)}log X≤X^{(1+α)/2}` for small c. Correct. Reviewer recommended promoting the
  sparsity count to a numbered lemma (done at pin 13).

### Pin 13 — `ced29b20f34c3e5e9e1f558598cc1263321bf08f` (Lemma 16, (23)): ACCEPT

Lemma 16 PROVED rel. CONTACT §11.1 and MIRROR §7.1 (elementary). Re-derived: `z=log H ≤ 8L+√(32L²+8L log k)`
(`L=log p`) from `ρ≥H/p²`, `i≥z/(8L)`, `log B≥(i−1)(z−4L)`, `B<√H k`; per `(H,μ)` and dyad, the values
`|A−B|/(Fk)=√((H−μ²)/H+ν²/(Hk²))` are strictly monotone in k, lie in an interval of length
`≤ν²/(2√(H(H−μ²))Y²)` and are spaced `≥1/(4HY²)`, so at most `1+2ν²√(H/(H−μ²))` multipliers (O(p) for μ=p,
O(p²) for μ=1); `(H,k)` fixes the pair through (4). The unmarked `H=1` family `A,B=(k±p)/2` (μ=1) is excluded only
via the marks (`χ(H)=−1`), as the note says. Bound (23) correct.

### Pin 14 — `1e69bad9145dd94e6c2776956dd63d0a496b09cf` (§12 control at 2521; §0/F4): ACCEPT

Unequal case: `ord₁₁(2521)=ord₁₁(2)=10`, so `W≡1 mod 11` at even delay; the single-row marks force
`F≡−p≡9` or `−1/p≡5 (11)` while `F|12` — impossible. Coincident case: `B=1`, `A=kF−1`, `F≤3`, `A|μ²−ν²F²`.
Independent brute force (`RCOMMON-scratch/c2521.py`): both orientations, `F∈{1,2,3}`, every divisor A with
`k=(A+1)/F` an odd prime power, both h, even delays by order enumeration — no common pair `(A,1)`; the `(2,p)` divisor
list `29, 229, 192589` and `Q=11` confirmed. Correctly scoped as a failure of the sufficient unit-label input at a
prescribed prime (2521 has ordinary solutions, e.g. `A=29,k=15`), not of ES.

### Pin 15 — `bc6ac204baad8eabfb55819efc5f287470334578` (§0 finite-controls/review lines, remaining-gap Assessment): ACCEPT

Notes only. The CERTIFIED line for the four 8/241 row pairs (§§11, 13, 14) and the 2521 control is accurate; all
were independently replayed by the reviewer. Whole-note §0 consistency checked at this SHA.

### Pin 16 — `af29a31ded12c621b25b1a086f34e11b3cb56667` (end §10: common pair → RAW §14 exit; `raw_exit()`): ACCEPT

For a common pair with `μ=1, n=p, s=1`, F even: `a=Fub′+b`, `d=H−1` and `p=u(H−1)b′²−eb²` expand to
`p=2euF·ab′−ea²−ub′²`, i.e. RAW (16) with `x=eu(F/2)ab′`, `U=ea²`, `V=ub′²`, `q=a`, `r=b′`, stripped labels e,u,
`J=F/2`, `H_RAW=euF/2`. Under `2euF>p` the Vieta descent with invariants `(e,u,J)` ends at `qr=1`, giving
`2euF=p+e+u` and the 4-triple `(euF/2,peF/2,puF/2)` (checked exactly). Independent replay
(`RCOMMON-scratch/raw4328641.py`): at `p=4328641≡121 (840)` both μ=1 marks hold at h=4,8 and fail at 16, `v₂(M)=2`,
no own ordinary mark, and the HINGE2 A test `D|p+r` fails for every divisor r of H. Scope: the output identity is the
ordinary certificate itself and the control is reverse-built from it (stated); the special case of RAW §14 needed
is plain Vieta jumping, re-checked here, so the pending cross-lab review of RAW does not create a hidden dependency.
METHOD-CX alongside Theorem 7.

### Pin 17 — `ead8f13d69dcb693dca457b30a6352eb0d81ed55` (labels only): ACCEPT

Review/Triage/F2 lines match the reviewed content. Off-note lead (s>1 control at p=28097) replayed
(`RCOMMON-scratch/lead28097.py`): both μ=1 marks mod `4AB` with `v₂(M)=1`, `ps=2euF−e−u`, `s|Fe−1,Fu−1`, and
`x=7031`, `4x−p=27` has no pair of divisors summing to 0 mod 27 — retirement correctly scoped.

### Pin 18 — `23b756862798a5da50d54744b7442b1c1771ef76` (F4 correction): ACCEPT

`2euF=p+e+u` is `4uBC−u−B=p` with `(u,B,C)=(e,u,F/2)`, a (★) solution (FRONTIER §2.1); hence the §10 RAW exit
cannot occur at any (★) prime zero in the domain, e.g. 5569 (`data/z58/screens/star_prime_zeros.txt`). The author's
self-correction of the F4 row is right; the reviewer had accepted pin 16 without flagging this F4 consequence.

### Pin 19 (FINAL) — `9f8e7101158c64462cc8153bbdb4a1b5280e1d90` (§6 deep-bridge finite check, `deep_bridge()`): ACCEPT

Under the stated cutoff the order of p on the residual product is below `2^{v₂(M)}`, so `W≡1` and
`RSTZ|(pk+1)/h|N=(pk+1)/4`; `R+S≥k` gives `RS≥k−1`, `T≥Z+k` gives `TZ≥k+1`, so `k²−1≤N` and `k≤⌊p/4⌋`.
Independent exhaustive replay without the `TZ≤N/(k−1)` pruning (`RCOMMON-scratch/bridge.py`, all divisor splits of N
for prime `k≡3 (4)`, `k≤p/4`): no `(R,S,T,Z)` at 241 or 5569; the reviewer's unpruned candidate lists contain the
note's. Pinned script passes. Scope (nondegenerate prime k, deep phase; not degenerate projections, shallow phase or
ES) is stated. (Reviewer side observation, unverified beyond the run: also no hits at 17, 41, 73, 89, 97, 113.)

## Final verdict at `9f8e7101158c64462cc8153bbdb4a1b5280e1d90`

**ACCEPT** (cumulative; all 19 pins reviewed; every ACCEPT-WITH-FIXES item was fixed in a later pin). Coverage: the
whole diff `8d6d77ed1..9f8e71011` — `notes/z113/COMMON.md` §§0–19 and `scripts/z113_common_transfer.py`; no other
files changed; final script replayed (passes). Cross-lab (Opus on Astra), live, not externally refereed.
Labels as in the note's §0 are correct: PROVED rel. named inputs (QR, Dirichlet/PNT/SW/BV/BT, linear and upper
sieves, number-field and Evertse quantitative Subspace, Siegel, CONTACT §11, MIRROR §§7,11, HINGE2 §§5,10,11,
DEDEKIND_ES §4, RAW §14); CONDITIONAL on Dickson for Theorem 4, the §18 C part and the §11 family; CONDITIONAL on
rational truncated Vojta for Theorem 11 only; CERTIFIED finite controls (8/241 ×4, 4328641, 2521, §6 bridge at
241/5569), all independently replayed by the reviewer.

## Overall assessment

* **No CLAIM, none warranted.** Nothing in the note supplies a common label at a prescribed prime; the programme's
  decisive step is untouched. The note says so in §0 and in each section.
* **What is new and reusable (BARRIER-SCOPED):** Theorem 1 (phase-free polynomial comparability `max<4p⁷min³` of the
  four sign factors of any common pair, so one empty sign column forces all label primes `<4p⁷`); Theorem 2
  (Subspace finiteness with one sign side on a fixed S); Proposition 6 (the HINGE2 two-exponent bridge produces a
  common pair at the same k, hence `k≤4p⁴+1` or residual product `k^{2+o(1)}`: **retires the HINGE2 17:36 lead**);
  Theorem 8 (square-class Gram coincidence `FG≥ab+uv≥max(2√P,Q+1)`); Theorem 10 (exact-sum cofactor bounds
  `√(Q+1)`, `(Q+3)/2`, `Q+2`, sharp); Theorem 11 (uniqueness of the common pair at large k, CONDITIONAL on (V));
  Lemma 16 (phase-free sparsity: at most `Cp^{10}log(2Z)exp(√(32log²p+8log p·log Z))` common-pair triples with
  multiplier `≤Z`, the most reusable statement); Theorem 12 (unconditional power separation `r>H₁^{1/(8+η)}` of two
  common pairs, via Padé + Siegel); Theorem 13
  (at most `C_p^{|S|+1}` common pairs with one sign side on S, rel. Evertse's quantitative Subspace Theorem).
* **Scoped no-gos / constructions (METHOD-CX):** Theorems 3–4, 14–15 (the HINGE2 and Theorem 5 supplies' conclusions
  do not imply a recyclable alphabet, even jointly over infinitely many supplies incl. multiplier primes and the
  whole unchosen cofactor; existence form); Theorem 5 (prime k below a `k^{3/2−ε}` shared product, one identical label —
  provably too small to contain any common pair at that k); Theorem 7 (four-only partial-overlap extraction whose
  output is itself an HJ certificate) with the 8/241 controls; the §10 RAW exit for shallow μ=1 common pairs
  (output is a (★) certificate, so impossible at the (★) zeros such as 5569; control at 4328641); Theorem 9 and the 8/241 boundary witness (sharpness;
  no numerator-uniform transfer at the non-strict boundary); the §14 exact-sum witnesses at 8/241.
* **Screens.** F2 respected throughout: every supply runs at 8/241 and is labelled supply-only; the only payments
  (Thms 7, 8-boundary) go through the numerator-four HJ/Thm 4.5 step and are shown not to pay eight at 241.
  Quantifier order explicit (k after factors in HINGE2; p last in Thm 9). No almost-all-p leakage (Thm 5 averages
  only auxiliary k at fixed p). No conditional input silently unconditional: Dickson (Thm 4, §11 family) and (V)
  (Thm 11 only) labelled; no Kummer/Dedekind ERH, EMW or openai family-385 used.
* **Proposed export:** one FRONTIER §6 line merged into the existing CONTACT/HINGE2 entry (the author's `.done`
  text is acceptable; reviewer would add "Theorem 1 comparability; Lemma 16 sparsity of common multipliers;
  HINGE2 two-exponent bridge retired (Prop 6; §6 finite check at 241/5569)"), plus a WAVES line; STATUS delta none.
  Keep Theorem 11 (the only (V)-conditional item) out of unconditional summary text.
* **Process note (reviewer).** The reviewer missed the (★)/F4 consequence of the pin-16 RAW exit; the author caught it
  at pin 18. Two intermediate commits of this report were truncated by a reviewer tooling race and restored (see
  Status); the live `COMMON.review` file is the primary timestamped record.

## Leads inventory (author `.leads`, checked)

All retired or recorded with exact scope: direct recycling of HINGE2 alphabets (superseded by Thms 3/4/14/15);
composite-k/Kummer-ERH construction (15:50, unpinned, no consumer; would be CONDITIONAL on Kummer ERH); shallow μ=1
`s=b=1` signed word (retired, signed five-slice positivity); MIRROR §18 D=2 branch (retired); §10 partial quotient
test (kept only with a new small-F supply); §12 unit-label route (fails at 2521); §§15–16 composite bridge (open
only in the escape regime `gcd(H₁,H₂)<max(H₁,H₂)^{7/8+o(1)}`); §§17–19 extension to all of `pk−1` (retired, no
consumer); RAW s>1 scaling (28097 control replayed by the reviewer; retired). No unpinned near-result is lost.
