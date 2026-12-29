# Hostile cross-lab review of z132 EIGHTH at `d0e2ee4bf` (Opus)

Reviewed object: `notes/z132/EIGHTH.md` at `d0e2ee4bf`. The note has no scripts or data in `471e59584..d0e2ee4bf`. Its dependency is
`notes/z132/FIVE.md` at `df7bb0aa9` (§§1–2, §§3–4 as the template). The definition of a lift and its debt is
[ISLAND](../../../notes/z132/ISLAND.md) §1 (1).
Reviewer: Claude Opus (other lab than the Astra author). The review covers form and substance.

**Verdict: ACCEPT-WITH-FIXES (minor).** There is no CLAIMED proof of ES and no major flaw. The triage NULL and STATUS delta
"none" are both right.

## 1. What was checked and how

| item | method | outcome |
|---|---|---|
| §1 bounds: `J₀,V≤25Y²/4`, `M,B<5Y/4`, `d=(J₀+5M)/L`, `20G=4(V+YB)/L`, `p≪Y⁴`, `y≫p^{1/8}` | by hand | correct (`V>0` follows from `J₀>0` and `J₀V>0`) |
| FIVE §1 criterion (2), necessity direction, which is all §1 uses | full hand re-derivation: two-unit split, `R′\|C²`, `n\|p+4R′`, `R′<R`, `A,M,B` integrality, `5GJ=B(dY−M)`, `J₀V=(2MB)²` | correct. **FIVE has "Review: none"**, so this is the first audit of that step |
| identities (4), `4G(d−z)−p=e`, `5de−(d−z)=5U`, `k=(1+dY)/5`, payment (5), `A·5k=Y((Y−1)²+T)+A` | sympy, symbolic in `M,s,y` | all identically 0 |
| (3) satisfies FIVE (2) with `L=5`, `B=5sz`, `J₀=20sz²` | sympy | holds |
| T-discriminant formula and `disc_Y=−16f(M−f)²` | sympy | both exact |
| shift form `5T(p+u)=…+(5u−1)T` | sympy | exact |
| local data at 2, 5 (Hensel roots, `s≡3 mod 25`, `M≡14 mod 20`, `Y≡9 mod 20`, `d,m,U,p` local values) | 2-adic to `2^12`, 5-adic to `5^8` | all as stated: `s≡28 mod 125`; at 5 `d=6,m=1,p=1`, U a unit; at 2 `d=2,m≡3,p=1`, U a unit |
| local data at 3 and at generic ℓ≥7 | by hand | `d=6,m=1,U=5,p=1` and `d=6,m=1,U=36/5,p=1`, as stated |
| cubic field: unique real root in `(−1,0)`, irreducible, `d=−1/Y` in K | by hand, and sympy `dY+1≡0` mod the cubic | correct |
| reduction of `d^iU^j`, `i∈[−2,2]`, `j∈[−2,1]`, in `ℚ(s)[Y]/(cubic)` | sympy at `M=14,34,514`, s symbolic | only `(0,0)` reduces to a constant and only `(−1,0)` to a pure multiple of Y. The affine cases with both coefficients nonzero are `(−1,−2),(0,−1)`. This matches §4, and for generic s, not only large s |
| §4 case analysis (II: `b=1`, multiplier `6v₀/a₀`; I: `l=1`, multiplier `v₀/(4sa₀)`) | by hand | correct |
| unrestricted minimum, replayed in the field | brute force over all `F\|x`, `a\|x/F`, `h<y`, types I and II: 19 toy instances with `M=14`, `s∈{13,103}`, `y<1.5·10⁶`, W and U prime, `(p,x)=1` | **no rival lift with h<y**; the original II lift `F=G,u=dy` is confirmed |

Scratch: `/tmp/tmp.Fn3h35lttS/{id,red,toy2,toy5,san}.py` (uv + sympy, `ulimit -v 2000000`, each run under 90 s). The scripts are
not committed, as the task instructed. The key replay is `id.py`, which checks every identity listed above symbolically.

**Not checked.**
* No instance with all of (6) prime and the full local prescriptions. The sizes involved make this infeasible.
  * The toy instances do not impose the high-precision local data, the large-s hypothesis, the Hilbert genericity, or the
    fresh-prime congruences.
  * p was not required to be prime in the toy runs. The field argument does not use the primality of p.
* No numeric test of the Hilbert step.
* ISLAND's lift framework (that every completion at x is a lift) was taken as given.
* FIVE §1, sufficiency direction: not re-checked, because EIGHTH does not need it.

## 2. Substance: attack points

**Joint admissibility of (6).** The order of choices is consistent:
1. J fixes D.
2. N and the small primes fix the local data.
3. M is chosen by CRT.
4. s is chosen in a unit progression: squarefree, Hilbert-generic and `s≥s₀(M)`.
5. The y-progression is fixed at the primes of M, the primes of s and the fresh primes of §4.
6. H is applied.

Each prescribed prime has all values ≡1 (or units). At new `r|M` the reductions `4sz², z/5, 4sz−1, ((4sz−1)4sz²−1)/5` are
correct, and the excluded z-classes number fewer than r. At remaining primes the leading coefficients in y are
`1/(6A), 1/M, 1/(20Ms), 1/(5T), b/(5T(b+c))`. These are units, and `ℓ>D` rules out a fixed divisor. Integrality of the
progression polynomials holds because the step contains `r^{v_r(M)}`, `2^3`, 5, 3, the primes of s and those of `b+c`.

**One genuine (easily fixed) gap.** At a new prime `r|s`, `p≡−e mod r`. The text requires s to be a unit only at the primes
of M and of the `be−c`. The shifts are listed with `(b,c)≠(5,1)` and `c>0`, so p itself, which is `(b,c)=(1,0)`, is not among
them. If `r|e` then r is a **fixed divisor of p**. Adding `(s,e)=1` (equivalently `(s,M+1)=1`) is one more unit-class
condition on s, so nothing downstream changes.

**Hilbert irreducibility.** The argument holds:
* For m, W, U: linear and monic in T, irreducible in `ℚ[T,y]`, content 1 in y.
* For p and the shifts: the T-quadratic has discriminant quadratic in Y with `disc_Y=−16f(M−f)²≠0`. Here `f=0` is exactly the
  excluded pair (5,1), and `f=M` would need `c/b=e>J`. The leading coefficient `(M−1)²+4f>0`.
* For `f=−1` (p) one root is `Y=0` and the other, `−4/(M−3)`, is simple and nonzero. So the discriminant is not a square in
  `ℚ(y)`.

Gauss's lemma applies. Thinness of the exceptional s (`O(X^{1/2})`) gives density zero inside the positive-density set of
squarefree s in a unit class. The y-progression depends on s only through an affine substitution, which preserves
irreducibility.

**Fixed divisors.** None, apart from the gap above. I also checked prime 3 (`y≡0`, `s≡1/100`, `M≡5`; W=d/6 is a unit) and
prime 2 (`v₂(M)=1`, `v₂(4Ms)=3`, z odd, U odd).

**Local precision equations.** Re-solved numerically at 2 and 5 (table). The simple-root claims hold: the derivatives are
`62−80s≡2 mod 5` and `3−8s`, which is odd.

**Main deductions of §4.**
* The congruence `k\|B₀(r(Y)−h²)` is legitimate. The cubic is monic, and the multiplier `a(4sdU)^δ` divides a power of x,
  which is coprime to k.
* Coprimality of k with `B₀` is **not** needed, because `|B₀(r−h²)|<k`.
* The sign argument at the real embedding (`d→M`, `5U→M²`) is correct.
* The complex-embedding asymptotics are correct: `Y≈±i√T`, `|d|,|U|≍T^{−1/2}`, and `|5U/d|→M+M²` against `M` at the real
  embedding. They exclude every `d^iU^j∈ℚ*` with `(i,j)≠0`.
* The 2-adic and squarefree valuation arguments are correct.

**Sharpness.** p is of order `Y⁴/(5T)` and `y≍p^{1/8}`, with constants depending on M and s. That is, the dependence is on N, J
and the choice of s; the note says "N,J". The lower bound of §1 is unconditional and elementary. The match is genuine: in
the family, `MB=5(Y−1)/4`, essentially at the ceiling `MB<5Y/4`.

**Falsifiers and scope.** F1–F4 are fine. The scope is properly narrow: one retention problem, a conditional family, a fixed
level e. The "Limit" paragraph is honest.

## 3. Required fixes

1. **§3, "Require also that s be a unit…":** add the primes dividing `e=(M+1)/5`. Without this, p can have a fixed divisor at
   a prime of s. Alternatively, state that p counts as `(b,c)=(1,0)` in "any be−c".
2. **§0 Label:** say that §1 rests on FIVE §1 (2), whose own Review field is "none". The necessity direction has now been
   hand-checked here and is correct.
3. **§4, nonsquare constant cases:** a nonsquare constant, or a nonsquare constant times `y²`, is impossible over ℚ outright.
   No Dirichlet or reciprocity step is needed; simplify. Only `r₀+r₁y²` with `r₀r₁≠0` needs the fresh-prime character-sum
   step. By the replay these are the exponent pairs `(−1,−2)` and `(0,−1)`.
4. **§1, last sentence:** spell out the consequence. Retention plus `Y<m` gives `p≪Y⁴<m²Y²` and `d≪Y²<m²`, so `m≫p^{1/3}`.
   Otherwise "small-m transfers cannot pay this way" is an unquantified assertion.
5. **Form.**
   * The Theorem should read "assuming Schinzel H" rather than "Under the inputs in §0".
   * Cite ISLAND §1 (1) for "lift", "debt" and "unrestricted minimum".
   * List the quantifier order (J→D→local data→M→s→y-progression→H) in one line.
   * Remove the symbol overloads within the note: `j` is both a monomial exponent and the "local" exponent in §4; `J`/`J₀`;
     A and T differ from FIVE/ISLAND; U is used for the prime and in ISLAND for the bound.
   * The constants depend on s as well as on N and J.

None of these affects the result. Triage NULL, as proposed. No STATUS or FRONTIER delta is warranted.
