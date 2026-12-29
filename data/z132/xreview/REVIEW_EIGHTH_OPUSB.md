# Hostile review B of z132 EIGHTH at d0e2ee4bf (Opus, cross-lab on Astra work)

Target: `notes/z132/EIGHTH.md` at `d0e2ee4bf`. Underlying input: `notes/z132/FIVE.md` at `df7bb0aa9` (§§1–4). ISLAND (1) was used only for the lift definitions.
The commit adds no scripts or data. Reviewer scratch was in `/tmp/eighth_rev.*` (mktemp) and is not committed.

**Verdict: ACCEPT-WITH-FIXES (minor; no substantive gap found).** Triage NULL for STATUS is agreed. There is no ES claim and no CLAIMED proof.

## 1. What was checked, and how

**FIVE §1 necessity, re-derived by hand line by line.** EIGHTH §1 rests entirely on it, and FIVE has "Review: none". Checked:
* `n=5p+dY` and that the fraction is reduced;
* `a+b≤C+1<n`, which forces `p|ab`;
* the `R′` reformulation, and `x′=Ck′−R′`;
* `nk=p+4R`;
* exclusion of `R′≥R` (including the `C+1=dY` and `Y|G` cases);
* `M≡14 mod 20`, integrality of B, the converse, and the factorization `J₀V=(2MB)²`.

All of these are correct.

**EIGHTH §1 bounds.** `M,B<5Y/4`, `J₀,V<25Y²/4`, `d≤J₀+5M`, `m<4(V+YB)/L≤30Y²`. These give the explicit bound `p<37.5·Y³(Y+1)`, so `y>(p/75)^{1/8}`. This is correct, and so is the remark that near-sharpness forces `m,d≍√p`.

**§2 identities, checked in sympy and all zero.** Covered: (4), the level `4G(d−z)−p=e`, `5de−(d−z)=5U`, payment (5), `k=4x−p`, and `A·5k=Y((Y−1)²+T)+A`. FIVE (2) holds with `L=5` and `B=5sz`, where `J₀=20sz²`, `V=5M²s` (constant) and `d(25G−B)/M=5sd²`.

**§3 local data at 2, 3, 5 and elsewhere, checked by hand.**
* `d=6,2`, `m=1,3`, `p=1`.
* The Hensel roots are `s≡3 mod 25` and `s≡7 mod 8`.
* `M≡14 mod 20`, `W≡3 mod 4`, `Y≡9 mod 20`.
* Reductions at primes `r|M` (functions of z) and `r|s` (`p≡−e`).
* Leading coefficients at the remaining primes, and absence of a fixed divisor.

**Irreducibility.** The T-discriminant matches the note exactly, and its Y-discriminant is `−16f(M−f)²` (sympy). The case `f=−1` gives `Δ=y²·(quadratic with simple roots)`, which is still a nonsquare. The Gauss/Hilbert irreducibility logic, and positive density for squarefree s in a unit class, are fine.

**§4 cubic lock.**
* Hand checks: g is monotone, its real root lies in (−1,0), and g has no rational root.
* Embedding asymptotics: the real root tends to −1/M and the complex roots to `±i√T`. The ratio `5U/d` tends to M at the real embedding and to `M+M²` at the complex ones.
* Exponent bookkeeping in cases II and I, and the valuation arguments.
* **Exact field computation (sympy).** I reduced every entry of (7) modulo the cubic for `(M,s)=(454,23),(14,13),(34,23),(54,1),(14,1)`.
  * There is no positive-square constant, not even at s=1.
  * The only "square·Y" entries are exactly those predicted:
    * II with `b=1`: multipliers 36, 9, 4 and 1, where 1 is the given lift itself.
    * I with `l=1`: multipliers 1/4, 1/2116 and the like. These have negative 2-adic valuation, so they give no integral h when y is odd.
  * The remaining entries are 297 of degree 2 (excluded by size), 81 genuine affine, and 48+54 nonsquare-Y or constant.

**Actual prime realization.**
* Found one instance with all of m, W, U and p prime: `M=454, s=23, y=2032557`, `p≈6.77e39`.
* (1), (5), level e and FIVE (2) all check exactly, and `p/Y⁴=1/(5T)` to 10 digits.
* Exhaustive rival check over all 243 splits `x=F·a·V`, both types: since `h²<Y≪k`, `h²` must equal the least residue. This leaves no lift with `h<y`, and the II lift `F=G, u=dy` attains y.
* Here `p≡169 mod 840` (no full local preparation), so this is not the residual branch; it is an algebra and lock check only.
* The same rival check on 91 instances with W and U prime (p not required prime, `gcd(p,k)=1`) found no rival with `h<y`.

**§1 census (vacuous).** Primes `p<10⁷` in the residual branch: 1910 primes and 37159 triples `(p,m,y)`. An independent two-unit-fraction divisor test was compared with the FIVE (2) search: no mismatch, and **zero** retaining payments. This is consistent with the bound but does not test its sharpness.

**Not checked:**
* full Schinzel-H admissibility bookkeeping beyond the hand checks;
* ISLAND/FIVE §5;
* activation claims numerically, beyond the reciprocity hand-check;
* priority.

## 2. Required fixes, by location

1. **§0 Label.** §1 uses only FIVE §1 (criterion (2) and the factorization), not §2. FIVE has no review, so say this; this review re-derived FIVE §1 necessity. Also state the explicit constant `p<37.5Y³(Y+1)`, i.e. `y>(p/75)^{1/8}`. Optional: add the corollary `p≪m³` from `Y<m`, which sharpens the "small m" remark.
2. **§3, irreducibility.** Justify `M−f≠0`: `f=M` means `c=eb`, which is impossible since `e>J≥c`. Also, "leading coefficient is positive" should say "nonzero, as `(M−1)²−4>0`".
3. **§3, local precision.** `p≡1 mod N` alone need not make `(bp+c)/(b+c)` coprime to 2 when `b+c=2^v` and `2^{v+1}>2J` (e.g. J=7, b+c=8). The high local precision does cover this, so state that p is 1 to the needed precision at S, not just mod N.
4. **§4, simplify the case analysis.** A nonsquare constant, or a nonsquare times `y²`, can never equal `h²` over ℚ, so no Dirichlet or reciprocity argument is needed there. Fresh primes are needed only for a genuine `αy²+β` with `αβ≠0`.
   * State that `U≠0` in the cubic field (θ is cubic irrational and `U=0` would be a quadratic relation), which the inversion in (7) needs.
5. **Notation.** Fix these clashes:
   * j is used both as an exponent in V and in `d^iU^j` (the note's "exponent j here is local");
   * A is used both for `4M²s` and, in FIVE, for `(R−R′)/n`, with `a` as the gcd;
   * J, J₀ and D are overloaded against FIVE.

No overclaim relative to FIVE was found. The new content is the §1 upper bound and the fixed-M family. Scope, Limit and the F1–F4 screens are accurate.
