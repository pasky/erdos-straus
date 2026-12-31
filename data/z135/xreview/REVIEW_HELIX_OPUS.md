# Hostile cross-lab review — z135 HELIX (Opus 5.5 on Astra work)

Object: `notes/z135/HELIX.md` at `41453efd9` (the only file in `f5a0ead89..41453efd9`; no lane scripts/data exist).
Reviewer: Claude Opus 5.5 (side agent z135-rhelix), internal only, not a referee.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, no major flaw. One false sentence (§5 "cubefree") whose
argument survives with the correct hypothesis; one §0/§1 framing that is literally false unless "pair" is read as
"pair with a nonunit root"; scope wording on "hard primes" and on which inputs the §3 bullets hold for.
**Triage agreed:** BARRIER-SCOPED / METHOD-CX, STATUS delta none (at most one FRONTIER §6 line).

## 1. Coverage

Checked by hand, line by line: §1 (payment dictionary, plus/minus tests, compression (1) incl. the valuation case
analysis, nested shortcut); §2 claims 1–3, (3), (5), (6), the three-row dividend table, the free-side saving
bookkeeping in every case, the divisor-moment reduction (block splitting, root counts, √(d,M) mean), the K-tail and the
`K≪X₀^{1/ε}` bound; §3 counting lemma (10); §4 construction (residues, C mod R, coprimality, squarefree sieve, the
nonconstant-word clearing, the constant-exponent system and list (11), both §3 bullets, the VEER §4 interface);
§5 construction (integrality of R, R mod 8, `pR+1=4N`, reduced class, coprimality of b, sieve and BV moduli, the
squared/unsquared exponent system, list (11), both §3 bullets, the O(1)-multiplicity density argument).

Replays (scratch `mktemp -d`, uv + sympy, `ulimit -v 2000000`, each run <45 s, one process):
* (1) valuation iff: exhaustive over `m,y,u,v∈[0,6]`, `uv=0`-support, `m+u+v≤n≤14`: 5,586 cases, 0 mismatches.
  Rational random check of `B(r′)B(s′)=UV`, `r′s′/M′=r²P/M` and the iff over actual N (131 coprime samples): 0 mismatches.
* §5 exact instances, a=13147 (R=160038152055, R≡7 mod 8) and a=385057, four t each with p≡1 (840) prime, b
  squarefree (ω(b)=1…5): **full** enumeration of all digit words `r²/J≡−1 mod R` with `B(J)B(r)|N` at the true
  budgets (ν₂=2, ν₁₁=3): exactly the six words of (11) in all 8 inputs; no nontrivial (8) pair (repetitions included);
  integral roots exactly `{ga,gb}` at `J=11`. Also confirmed the c=1 dividends of the §2 table vanish mod R.
  (These are not in the §5 size regime `R≈p^.04…p^.06`; they test the algebra, not the deletion.)
* §4 exact instances at R=211 and R=1051 (primes g,a,b,M by the stated CRT; p by the stated class): C≡2⁻²3⁻³5⁻⁴,
  G integral, `(G,y)=1`, `d(M−y²)>2`, and (11)⊆words always. **At these small R there are extra words and even
  nontrivial (8) pairs** (R=211: 396 extra words, 4 pairs; R=1051: one input clean, others with 8/62 extra words,
  one with 2 pairs). This is consistent with the note (its clearing needs `2⁴3¹²5¹⁶·R^.16<R/2` and the (10) deletion),
  but shows the deletion is essential — see fix F4.

Not checked: the asymptotic regime itself (no replay possible); SW/BV/Linnik beyond the size of moduli and
multiplicity; PUSH §1 / HINGE minimality (taken via VEER §4, previously reviewed); the LIULIFT §1 citation (only the
sign `(−A/p)=(M/p)=−1` for p≡1 (4)); the SEED §7 / GRAFT §§1–2 comparison paragraph; the VEER §6 p-letter remark;
priority.

## 2. Substance

**§1 compression.** Correct. With `h=(r,U)`: `h|U`, `(U,V)=1` give `B(hV/U)=UV/h`, hence `B(r′)B(s′)=UV`; both
squares are `≡−M′` iff `r²≡−M` and `P²≡1`. Valuation proof of (1): if `y≤u` both sides fit (`m+u+v≤n`, and
`|2y+v−u−m|≤n`); if `y>u` and `m≥2(y−u)` both fit; otherwise both costs equal `2y+v−u−m`. Exhaustive replay agrees.
Nested shortcut correct (`rP|r₁`, `U=1`, so `h=1`).

*Framing defect (F2).* Every payment `w≡−1`, `B(w)|N`, is trivially the disjoint unit pair `r=s=1`, `J=w` (§3 says
so for `J=a/b`). Hence "plus always converts to a disjoint signed pair, possibly with a unit root; minus need not" is
false as written: minus converts too, trivially. What is true and what §3 actually separates: in plus the pair
`(h,hP)` always contains the **nonunit** root `s′=hP` (P>1 by strict decrease), whereas in §§4–5 every (8) pair is
`(1,1)`. The note must say this in §0 and §1.

**§2.** Correct as far as I can check. (5)–(6) and the three dividends verified algebraically
(`16g⁶b⁸c²−1` from squaring `4g³ab³c≡−1`; `16b²c²M³+1` from `16a²M³c²≡−1`); all nonzero; each free variable is
linear in the shift once a is fixed. Savings: X `≥√K`; short Y `√K·K`; signed pair outside (3) `K·K^{1/6}`
(`a≥R/2`, `max(g,M,c)≫R^{1/6}` from `|16M⁴c²−g²|≥R`); claim 3 `√K·K^{1/2+ε}` with `c>R^{1/2+ε}` from the last-pair
identity `W_n=lcm(r_{n−1},r_n)∏ r_i/(r_i,r_{i+1})>(D/c)R^{(n−2)/2}`. A signed pair with `a≡b` cannot have zero
dividend (would force `R|2b`), so plus pairs are entirely exceptional — this is implicit and could be one clause.
`K≪X₀^{1/ε}` holds because the saving is at most the product of free sides, itself at most the volume `X₀K`; the note's
"from the volume" is terse but right. Type I reading of (3): `A=4c²M³`, full gcd A since `(t,ab)=1`, `p∤t`; Type I
eligibility gives `(M/p)=−1` for p≡1 (4). Consistency: §4 primes (count `≍X₀/(F log X₀)`, `F≥R⁵`) and §5 primes (on
(3)) do not contradict (2).

The real content of §2 is the closing remark of §5: outside (2), large-R VEER paths within the re-entry allowance
only reproduce an already existing Type I representation with gcd `4c²M³`. This is a clean, useful METHOD-CX.

**§3 (10).** Correct: the largest exponent group `Z_h≥Y^{1/5}>2R`, the "other big group" lies in `O(4^{ω(R)})`
classes (nonzero exponent `|j−h|≤4`, odd R), reciprocal mass and `Z_h` count as stated; no primality input.

**§4.** Correct. Residues: `(3·5)²=225≡−M`, `Mgab≡3³5⁴`, so `C≡2⁻²3⁻³5⁻⁴`; C odd by `p≡1, R≡3 (8)`, prime to
105 by `pR+1≡2`. Squarefree sieve and SW moduli `≤(log X₀)^{O(1)}` fine. Nonconstant clearing: 3/5 exponents ≤12/16,
2-exponent ≤4, groups `<R^{.16}`; equality impossible by coprimality. Constant case: 2-exponent forces h=0; system
`e_g+2e_M=0`, `e_a+e_b+2e_M=0`, `e_b+e_M` odd has exactly the six solutions (11) (I enumerated). Both bullets
follow by the squarefree digit uniqueness. VEER §4 interface: `8|M+y²` (M≡−1 mod 8), `(G,y)=1` (M prime), `d/4`
squarefree, `M≤p^.06`; credit `N/a=MgbC`.

**§5.** Correct except one false sentence. Checked `4A≡−2`, `2·14²≡1 (23)`, `16|4A` ⇒ `R≡7 (8)`, `pR+1=4Aab`,
`p≡−23≡1 (8)`, `4Aafb=p(4Aa²+1)+f` ⇒ b prime to 3,5,7, `R≡1 (11)` ⇒ `b≡−1 (11)`, BV moduli `≤X₀^{.04}` with a recovered
as the largest prime of the modulus. Exponent system: squared test gives `2e₂=4k`, `2e_M=3k` (and `(−1)^k=1`),
`k=2j`, `|j|≤1` from `|e₂|≤4`; unsquared gives `e_b+j` odd; solutions exactly (11). Pair exclusion: canonical words
force `ν(J)=2ν(r)` at 2 and 11, so two words cost `4|ν|`, exceeding `ν₂(N)=2`, `ν₁₁(N)=3` unless ν=0; noncanonical
words take the whole 2-budget on r and put a or b on r.

*False sentence (F1).* "impossible since N is cubefree": `N=2²·11³·a·b` is **not** cubefree. The argument needs only
`ν_ℓ(N)≤3` (fourth-power-free). Note also that single nonunit roots do exist here (e.g. `r=11`, `J=11²b/a`, cost
`11³ab|N`), so the pair statement genuinely needs this budget count — replay confirms no pair.

*Scope (F3).* §0 says "positive lower relative density of hard primes". The population is `p≡1 (840)`, every member
has `11|p+1` and is ES-soluble by the exhibited Type I witness (§5 admits this). "Hard" must be scoped as "in the
Mordell-hard class 1 mod 840", not "hard".

## 3. Required fixes

* **F1 (§5, "Elsewhere the required zero digit…")**: replace "since N is cubefree" by "since every exponent of N is
  at most 3 (`ν₂=2`, `ν₁₁=3`)".
* **F2 (§0 Result sentences 1–2; §1 "Thus even using cancellations…")**: state that every payment is trivially the
  unit pair `r=s=1, J=w`; the claim is that plus yields a pair containing the nonunit root `hP` (P>1), and minus need
  not yield any pair with a nonunit root (§3 bullet 2).
* **F3 (§0 "hard primes")**: "primes `p≡1 (840)`" (all with `11|p+1`, soluble by construction).
* **F4 (§3 bullets / §4 "Keep any remaining p")**: say explicitly that the bullets hold for the **retained** inputs
  after discarding those counted by (10) (and, in §4, for R beyond an absolute bound making the 2,3,5 clearing valid),
  not for every member of the CRT family; small-R replays show extra words and nontrivial pairs otherwise.
* **F5 (Review line)**: cite this review with its scope.

Optional: in §5 the roots satisfy `gb>ga` (b≫a), opposite to the `a>b` naming of (3) — say "after swapping a,b";
in §2 add the clause that a `+1` signed pair never has zero dividend.

## 4. Falsifiers / screens
F1–F4 screen lines are accurate for what is claimed (no square, eight, composite or restricted-line claims). The
separation is a statement about one test architecture (disjoint signed pairs vs overlapping minus pairs), proved at a
thin (§4) and a positive-density (§5) set of already-soluble inputs; nothing about ES at a prescribed p.

## Appendix: replay commands
`replay.py` (A: exhaustive valuation iff + rational compression check; B: §5 instances a=13147, 385057 with full word
enumeration over digits `2x−y`, `|x|+|y|≤ν_ℓ(N)`, pair check with shared J and summed budgets) and `sec4.py` (§4 CRT
construction at R=211, 1051, same enumeration plus VEER §4 conditions) were run as
`ulimit -v 2000000 && timeout 45 uv run --offline --no-project --with sympy python …` in a `mktemp -d` scratch.
Outputs are summarized in §1; scripts were not committed per instructions.
