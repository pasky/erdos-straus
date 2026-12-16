# z111 cross-lab hostile audit of AXIS (`notes/z111/AXIS.md`)

Reviewer: Claude (Opus), lane RAXIS. Author: Astra (director pin).
Reviewed pin: **87ffcb01635bc96e7e49d34d0c4811e09bdaf65e** (campaign/z111-axis), sole change vs base
0421c518db074e47580d6bcfcd2d5f2c0c8d274a is the new file `notes/z111/AXIS.md` (81 lines); `git show --check` clean.
Context read (design criteria only, not re-audited): GHOST at a395c3d3be3560f693f7a9859b15c28fe668b8df §§23–27;
inputs z83 `IE1_DECIDER.md` §10 (Kaye ∀E₁ conservation, Wilmers `IE₁⊢LE₁` at §4), z79 `IE1_BASE.md` §8 (Sep),
z75 `IE1_ES.md` §2 (Pell windows `W_d`). PELL.md not needed.

## Verdict

**ACCEPT** (§§1–2 as PROVED rel. the cited inputs; §3 as BARRIER-SCOPED), with non-blocking edits E1–E5 below.
No ES, IE₁ or U decision is claimed and none follows. No CLAIMED-level item.

## What was checked, line by line

**§1, statement (1) and its IE₁ proof.** Correct.
* Minimization: the predicate (2) in `B` (with `∃A≤X`, `e,c≤m`, root `<c`, Bézout rows) is bounded existential with
  parameters `X,Y,m`; `IE₁ ⊢ LE₁` with parameters (Wilmers 1985, as cited in z83 §4) supplies the least `B`. Start
  `B=Y, e=m, c=1` is valid. *The note says "LE₁ with parameters" without the citation — E4.*
* "Square or ε·square": provable in IE₁ via z75 `W_d` at `r=⌊√X⌋` (IOpen gives the integer square root); the ratio
  `γ δ̄²` is norm one with both conjugates bounded by ordinary constants, hence ordinary coordinates, hence `ε^k`,
  absorb the even part. Checked.
* Mod-4 dichotomy: for `s²−2t²=1`, `t` is even, so ordinate `2st≡0 (4)`; ε·square has ordinate `2S+3T≡2 (4)` and
  scalar `3S+4T≡3 (8)` with `S≡1 (8)`. Checked.
* Halving step: `e|2A′B′`, `(A′,B′)=1`, `e` odd ⇒ `e=(e,A′)(e,B′)`; `(2B′)²=2A′²−2≡−2 (A′)`; CRT with the old
  root mod `c` (coprime since `e₁|e`); new `B′<B`, `A′<A`, positivity of `B′` from `B=2A′B′>0` with `A′>0`. Checked.
* At the minimum: `(A−1)/2=u²`, `(A+1)/4=v²` with coprimality; justification by GCD-domain identity
  `gcd(P,n)²=gcd(P²,PQ)=P·gcd(P,Q)=P` in a Bézout domain is cleaner than "localize at each maximal" (E5). Then
  `u²=2v²−1`, `a=(e,v)`, `b=(e,u)`, roots `u` of −1 mod a and `2v` of 2 mod b. Checked.
* ∀E₁ form: antecedent open once the quotient witness for `m|Y` and the oddness witness are universally quantified;
  succedent bounded by `m`, `X`. Transfers to U by z83 §10. Checked.

**From odd divisors to ideals (d=2).** Correct. (Sep) with `p=2`, `q` odd in J: `Y=tb`, `(t,q)=1` ⇒ `t∉J`, so
odd `b∈J`. Then one of `a,b,c` lies in J. The explicit refusal to infer anything at primes properly inside `(2)` is
right (no odd `q` exists there). Without char 0 the d=2 statement is still correct (for odd characteristic it is
vacuous since 𝔽_p has one of the three roots).

**§2, general d.** Correct.
* (3) search: same descent; halving case uses `(dB′)²≡−d (A′)`. Bounds polynomial in `1+X`. ∀E₁, transfers.
* Lemma "J ⊄ ℓR": `f(x)=ℓx²+x−ℓ`, `f′≡1 (ℓ)`, lift `x↦x+uz`, `z≡−f(x)/u (ℓ)` — exactly the note's formula;
  maximal `u` by LE₁. If `J⊆ℓR` then `v∉J`, `u∈J`, so `(2ℓx+1)²=1+4ℓ²` in F, a rational nonsquare. Checked.
  The phrase "J lies under no ordinary prime (ℓ)" should read "J ⊄ ℓR" (E5).
* CRT choice `q=Σ_ℓ(∏_{ℓ′≠ℓ}ℓ′) j_ℓ` coprime to 2d; (Sep) with `p=2d`. Checked.
* Endgame: `c∈J` ⇒ `√−d∈F` excluded; `e∈J` ⇒ `B∈J`, `A=±1`, so `±ε` is a square of a norm-one element of `F[√d]`,
  giving `(2s′)²=2(1±a)`. `2(1−a)<0`. If `2(1+a)` were a rational square then `(1+a)/2=s₀²` with `s₀∈ℤ`, and
  `dt₀²=(a²−1)/(4s₀²)=(a−1)/2=s₀²−1` makes `t₀∈ℤ` (d squarefree), `(s₀+t₀√d)²=ε`, contradicting fundamentality.
  Checked. Ratio argument gives injectivity and even exclusion of coincidence up to sign. Checked.

**§3, abstract lemma.** Correct: `J=P∩R∋Y≠0`, `R/J↪D/P`, `K∩P=0` so char 0, and a square root of a rational
nonsquare in `Frac(R/J)⊆κ(P)` would be algebraic over K, hence in K by regularity. The union step is right even
with K growing by elementary extensions (each `κ(P_i)` regular over `K_i`, algebraic data occur at a finite level).

**§3, application to GHOST R5 (design criteria only).** I checked the transition types actually used in GHOST
§§23–27: P-line; polynomial lines and floors (`b=α+τ`); rows `U=hτ, V=1/h−gτ` over the open omitting `V(g,h)` of
codim ≥2; separation/digit lifts (in-ring, rows); elementary scalar extensions; §25 transporter `Y` (H-torsor,
H shown connected) and the chart (10) `B_S×T` (a torsor under the connected group `S×T` over the base) with T's
power tower; §26 norm tori `T_{d₀}` as **independent products** with coordinates adjoined, `w_N=w_{N′}^{N′/N}`,
coordinates integral at all marks (so `x₁,y₁∈R`, `y₁≠0`, `x₁>0`); `D=KR` a localization of R; `K=Frac B`,
B ⊨ TA, so `√r∉K` for rational nonsquares. Every one of these either keeps the generic point of a divisor or has
geometrically integral generic fibre over it; the identity component of `{w_{N′}^{N′/N}=1}` is the K-rational point
`(1,0)` times the chart. I found **no** GHOST transition that destroys the compatible regular branch. The
application therefore holds as a scoped barrier: a repair that only supplies the missing scalar Pell windows of
GHOST §28 while keeping this geometry cannot give U.

## Independent replay (reviewer engine, not author's)

`$D/RAXIS-scratch/descent.py` (outside repo): runs the §1/§2 halving descent on ordinary Pell units for
`d∈{2,3,5,6,7,10,11,13}`, first ≤8 powers with `Y≤10⁹`, all odd `m|Y` prime to 2d up to 20000: 472 cases, asserting
each halving split/CRT root, the final `(e,c)` certificate, and for d=2 `A≡3 (8)`, `B≡2 (4)`, `(A−1)/2=u²`,
`(A+1)/4=v²`, `B=2uv`, `e=(e,v)(e,u)` and the three roots. 0 failures. Limitation: this tests only the ordinary
algebra of the descent; the nonstandard content (IE₁-provability, transfer, ideal arguments) was checked on paper.
Author replay: on paper only (no script).

## Requested edits (non-blocking)

* **E1 (label split).** §0 gives one PROVED label. Split: §§1–2 and the abstract §3 lemma PROVED rel. inputs; the
  GHOST R5 application "PROVED rel. the GHOST §§23–27 chart operations being exactly the listed types" (the ready
  file already says "conditional on specific construction features"; put it in §0).
* **E2 (state the property actually used).** §3's last paragraph says "geometric products and **flat** changes".
  Flatness alone is not enough; the proof uses geometrically integral (nonempty) fibre over the divisor's generic
  point, or retention of that generic point. Say this per GHOST step, and mention explicitly that the chart (10)
  `B_S×T` and every level of an auxiliary torus power tower is itself a torsor under a connected group over the
  base, so the closure of the generic fibre works without choosing components (only the Pell tower needs the
  identity-component choice).
* **E3 (calibrate "forces").** Add one sentence: over ℕ, (1) holds for **every** odd m (each odd prime has one of
  −1, 2, −2 as a QR; Hensel and CRT), so the content is provability in IE₁/U, where QNR/Euler-type input is
  unavailable and the Pell divisibility supplies the roots.
* **E4.** Cite `IE₁⊢LE₁` with parameters (Wilmers 1985 via z83 `IE1_DECIDER.md` §4 / Smith).
* **E5 (wording).** "lies under no ordinary prime (ℓ)" → "J ⊄ ℓR"; "switches 2 and q" → "(Sep) with p=2 (resp.
  2d) and q"; optionally replace the localization justification of the coprime-square step by the GCD identity.

## Reviewer-originated remark (mark separately; for director's independent review)

In GHOST R5 itself the d=2 tower gives a prime `J=P∩R` with `J⊄2R` directly: by adelic genericity `y₁` has finite
internal 2-adic valuation v, and `y₁/2^v∈J` is odd. With R5's global (Sep), (1) must then **fail** in R5 at the odd
part of `y₁` (else a root of −1, 2 or −2 lies in `κ(P)`, impossible). So AXIS exhibits a concrete U-theorem failing
in R5 independently of GHOST §28's `d=2q²` window. Consistent with GHOST's "not U"; no master change implied.

## Scope / STATUS

Triage BARRIER-SCOPED is right; STATUS delta none; merge into the FRONTIER §6 Pell-screen line. No novelty
claim checked against literature (none made). Not ES, not IE₁, not U.

## Addendum — final pin 294bd544ede8cdaf601f93ff84812c3319124e4f (03:04 UTC)

Diffed against the accepted pin 87ffcb01…: one commit, `notes/z111/AXIS.md` only, 5 lines changed, `git diff
--check` clean. No change to the §§1–2 proofs.

* E1 done: §0 label now makes the geometric application conditional on the §3 chart properties.
* E2 done: §3 lists row maps retaining the generic point and connected-group torsors, including (10) with a
  separate torus copy at each power level, and states that flatness alone is insufficient.
* E3 done: (1) is noted as true over ℤ for every odd m (cyclic unit group, lifting, CRT). Correct, since the three
  quadratic characters multiply to 1.
* E4 done: Wilmers LE₁ cited via z83 §4.
* E5 partial: "(Sep) … `p=2`" fixed; "lies under no ordinary prime (ℓ)" (§2) left as is. Cosmetic only, not blocking.
* **New conditional failure (author's proof; audited separately here).** Claim: if GHOST R5 has its stated (Sep) and
  full DL⁺ together with the §3 regular identity branch, then (1) itself fails there. Check: DL⁺ (GHOST §15 (4)) with
  `b=2`, `G=X²`, `a=2`, `h∈J` positive gives `h=de`, e odd, `2x²+x≡2 mod d`. If `J⊆2R` then `e∉J`, so `d∈J`, and
  `(4x+1)²=17` in `κ(P)`. That is impossible: κ(P) is regular over K and 17 is a nonsquare in `K=Frac B` (B ⊨ TA).
  This is exactly the §2 lemma at ℓ=2. So `J⊄2R`. (Sep) with `p=2` and an odd `q∈J` puts the odd part m of `y₁` in
  J. A certificate (1) for `(x₁,y₁,m)` would then put a root of −1, 2 or −2 into `Frac(R/J)⊆κ(P)`, which is
  forbidden. **Verified.** It is conditional on R5's stated (Sep)/DL⁺ and the chart properties, as the note says.
  This replaces my reviewer remark (scalar 2-adic valuation of y₁) with an argument that uses only stated ring
  properties, so the remark no longer needs separate director review.

**Final verdict on 294bd544ede8cdaf601f93ff84812c3319124e4f: ACCEPT** (§§1–2 PROVED rel. z83 §10 conservation,
Wilmers LE₁, z79 (Sep), z75 W_d; §3 BARRIER-SCOPED, conditional on the listed chart properties). Coverage: full
paper audit of both pins, plus the independent ordinary replay (472 cases, 0 failures) as above, which is unaffected
by the diff. STATUS delta none. Merge into the FRONTIER §6 Pell-screen line. Not ES, IE₁ or U.
