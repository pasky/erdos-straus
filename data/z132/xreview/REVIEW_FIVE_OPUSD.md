# Hostile review of z132 FIVE at `19688fb61` (Opus, reviewer D)

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL agreed; label and scope are fine. No CLAIMED proof, no major flaw.
Reviewed `git show 19688fb61:notes/z132/FIVE.md`. The diff `471e59584..19688fb61` touches only that note: there are no
lane scripts or data.

## 1. Is it a new conditional residual family, or a standard exit?
It is not a bounded-price standard exit. The payment (4) is a Type II solution at the level `e=(M+1)/5≍y²≍p^{1/3}`, which
grows. It is therefore not a fixed-modulus Mordell identity. It is also none of the campaign's small exits:
* H≤4 and price five outside the residual case are excluded by the prime list (5).
* NF1 at Q=m (WILD §2.1) is excluded. By my own size estimate `m≈y⁴/(4sz²)` and `400W²≈0.69y⁴/(s²z²)`, so
  `m>400W²` once s>2.78. NF1 at Q=W is not excluded, but (4) is not that test.
* The PUSH §6 19-mod-20 payment and the quotient-two payment fail, because `(2p+1)/3` is prime and ≡1 mod 8.

In ET normal form (my derivation, not machine-checked), (4) is Type II with `a=5U/g, b=(d−z)/g, c=5d/g, D=sg²/5`, where
`g=(5U,d−z)` and `5|d−z` on the family. So the identity itself is a specialisation of the classical 4-parameter Type II
parametrisation. The novelty is only where it lands: the residual all-one branch, with the retained `pC=5px`. The note
should say so in one line. It makes no priority claim, which is correct.

## 2. Line-by-line audit (all by hand, the identities also by sympy)
* §1: the reduction to `R′|C², n|p+4R′`, the exclusion `R′<R` (both the strict and the equality case), and the formulas
  for `A, M, R′, B`. Also the integrality of B, both directions of (2), `M<5Y/(4B)` (so no solution at y=3), and the
  factorization `J(5GL−YB)=(2MB)²`. All correct.
* §2: (3)⇒(2) holds with `L=5, B=5sz, J=20sz²`. Also `A=zG`, `x′=G(d−z)`, `C²/R′=5sd²`, `M=d−Q`, and (4). Exact.
* §3, local preparation: all four local points are correct (at 5: `s≡3 mod 25`, `U≡3 mod 5` a unit). The total degree 64
  and the four Y-identities are right. The irreducibility argument is right: monic or `Z[1/3]` cubics, roots within 1/4 of
  `−P,−T,0`, the magnitude bounds, the values at the centres, and the Capelli step via a negative real conjugate. Sympy
  `factor_list` confirms that all 12 polynomials are irreducible in `a` for (s,z) = (101,1), (103,7), (107,2), (113,3).
* §4: (6), the reduction in `D H(D)+1=0`, the formula for U, the discriminant sitting between consecutive squares,
  `D₊∈(Q−½,Q)`, the conjugate-ratio bounds ⇒ i=j=0, and the II and I valuation cases are all correct.
  * The II multipliers are `6v₀/a₀ ∈ {1,4,9,36}`, all ≥1.
  * The I case has negative 2-valuation.

## 3. Numeric replay (uv/sympy, ulimit 3 GB, <90 s each, scratch `mktemp -d`)
* Family (3) with `asz≤20000`: 1979 congruence-admissible tuples. Six of them have prime `p≡1 (24)` and lie in the
  residual branch. On all six:
  * (4) holds exactly;
  * brute force over all `R′|C²` with `n|p+4R′` gives exactly one completion, the planted M, with `R′<R`;
  * criterion (2) matches the brute force (full check on 3, the other 3 skipped because Y is too large);
  * the exact minimum debt at k over all `F|x`, all `A|x/F` and both types is **y**, even without the §4 congruences.
* Generic residual lifts (`p≡1 mod 120`, all the §1 hypotheses, p up to about 10⁷): 72,306 lifts. Criterion (2) equals the
  brute force on all of them, and there are **0** completions. The family is therefore genuinely special.
* A direct search of (2) over y<373, ignoring primality, gave 1351 solutions. 469 of them have `L≠5`, i.e. they are not of
  shape (3). The only prime residual instances found with L≠5 have `p≡4 mod 5`, which is outside the §1 hypothesis and is
  the immediate Type I exit of WILD §2.1. This is consistent with the Scope's "one family".

**Not checked:**
* an actual instance with the full 12-prime list and s>100 (infeasible at this size);
* the §4 fresh-prime congruences numerically;
* the §0 citations beyond WILD §2, PUSH §§1 and 6, and SMALL §§1–2;
* priority.

## 4. Required fixes
1. **§1 and §0, broken link.** `PUSH.md` is not in the tree at `19688fb61`; it exists only on the unmerged branch
   `side-agent/z132-push`. Land PUSH first, or cite it by commit.
2. **§3, "no local obstruction".** Say explicitly that the remaining primes are >100>64, the total degree. That is what
   turns "no polynomial vanishes identically" into "no fixed prime divisor of the product".
3. **§2 or §0.** Add a one-line remark that (4) is a classical Type II (ET) specialisation at the growing level
   `e≍p^{1/3}`, so the novelty is its location (residual branch, retained `pC`), not the identity.
4. **§4, minor.** No congruence is needed for a nonsquare constant, or a nonsquare constant times a square: these are
   impossible over Q already. Simplify the text. This does not affect correctness.
5. **Review line.** Update it after cross-review.
