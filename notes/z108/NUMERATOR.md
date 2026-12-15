## §0

Result: The single-negative-place polynomial spectrum separates ES from *every* larger standard numerator at one infinite prime, and conversely separates the whole non-4-divisible spectrum from ES; at ordinary primes this obstructs finite rational witness reductions in both directions.  Label: PROVED (A–E relative to the stated inputs, including Dirichlet, `Z73_ES_ROW_DESCENT.md` §§1–3 and compactness for A; F elementary; G relative to ADD Theorem A at `f648c888b` and its tower inputs); §5 width upper bound CONDITIONAL on Hu 1.1; finite checks CERTIFIED as scoped.
Scope: Same-prime implications in weak arithmetic and specified ordinary prime-preserving procedures. §§5–6 give restricted propagation and effective eventual-prime reduction. R2: §8 excludes even full-set two-slot transfer for close distinct prime inputs; §9 separates global eventual hypotheses **in the specified weak theory**, toward ES only, rel. z108 ADD. No decision of ES, Sierpiński or Schinzel in ℕ.
Review: Cross-model internal hostile (Opus), `b7c955544:data/z108/xreview/REVIEW_NUMERATOR_OPUS.md`, §§0–7 at `4cec7763c` and R2 at `01f5fb749`; M1–M3 and S1–S4 addressed. G depends on `f648c888b:notes/z108/ADD.md` §§2–5; its Theorem A review was preliminary at NUMERATOR review time, now accepted in `2b4ca5874:data/z108/xreview/REVIEW_ADD_OPUS.md`.
Triage: BARRIER-SCOPED
STATUS delta: none

# How much does one Egyptian numerator buy?

Write `E_m(n)` for `m/n` a sum of three positive unit fractions, repetitions allowed; `m,n` are positive integers. ES and Sierpiński ask for `E_4(n)` and `E_5(n)` respectively for every `n≥2`. Schinzel here means for each fixed `m` **eventual** `E_m(n)`, not Hypothesis H. The distinction between supplied witnesses and truth of global assertions is essential.

## 1. Separation theorem

**Theorem A (PROVED).** Let `T` be signed open induction with Bézout and internal unbounded Dirichlet as in `Z73_ES_ROW_DESCENT.md` §3. In two separate models of `T` there is a positive infinite prime `P` congruent to 1 modulo **every standard positive integer** with the following spectra:

| model | standard `m≥1` for which `E_m(P)` holds |
|---|---|
| A | exactly 1, 2, 3, 4 |
| B | exactly the `m` not divisible by 4 |

One can further require, for each successful standard `m≥4`, at least `K` distinct (up to permutation) triples of **each** type for every standard `K`. Only the *standard* spectrum is asserted. For example `P/P` poses no problem. Neither model is asserted to satisfy a global ES or other global Egyptian axiom. These are not standard zeros. At a fixed prime the alternative to B for a source list containing a multiple of 4 is trivial: `E_{4h}(p) ⇒ E_4(p)` by multiplying denominators by `h`.

**Theorem B (PROVED).** Fix a finite nonempty list of target numerators `m≥5`. No finite menu of rational functions in `p` and an **arbitrary** supplied `4/p` triple returns even one target triple (for any member of the list) at all large primes on all valid inputs. Conversely, even simultaneous arbitrary witnesses for finitely many fixed numerators not divisible by 4 do not suffice in that sense to return a `4/p` triple. In either direction, for each menu there is a reduced progression and one fixed choice of polynomial source witnesses (§2, or splitting for `m≤3`) whose evaluations give valid inputs defeating **every** output for **every** sufficiently large prime there. One can require `p≡1 mod H` for any prescribed fixed `H`, e.g. 840. §4 gives the prime-preserving extension. No restriction on degrees, rational constants, or the choice among finitely many outputs. The obstruction persists with arbitrarily many (a fixed number of) distinct supplied triples **of each type** per source `m≥4`.

This goes beyond equation scalings (`Z59_CONV2.md` Prop 4.1) and fixed ET slices (`NONCONG_LIFTS.md` §5, including its non-slice warning). The new arithmetic input is an exact test over **all** polynomial representations, not just five menus at a finite level (`SEVEN_SIBLING.md` §3). It uses neither 4-specific T1 for other numerators nor conjectures about prime tuples. No claim of external priority.

## 2. A single sign and the seven possibilities

**Priority (Assessment).** At `m=4`, (C) below is just `ℓ≡3 mod 4`: the positive direction is a classical Mordell-type family, the negative direction the square-class obstruction (Mordell, *Diophantine Equations*, 1969; Elsholtz–Tao, `arXiv:1107.1010`, p. 8 and Prop. 1.9, in particular the second Type II family). For `m/(ax+b)`, Schinzel, *On sums of three unit fractions with polynomial denominators*, Funct. Approx. Comment. Math. 28 (2000), 187–194, gives obstructions when `a>0`, `4∣m`, `(a,b)=1` and `b` is a square mod `a`, or when `a>0`, `m>3b>0` (via the zbMATH review Zbl 0974.11015 recorded in `reviews/novelty-audit-2026-10d.md` §5.1, not a full-text audit).

Schuh, *Restrictions on polynomial solutions of diophantine equations with sums of three unit fractions*, `hal-04368730` (2024), concerns restrictions including prime moduli (HAL abstract via the same audit; full text not checked). Separately, Schuh's `arXiv:2404.01307v1`, pp. 2–3, considers a fixed modulus `n₁` coprime to `m`, with `n₁=l(mk−1)` in condition (i). The `4k−1` restriction quoted in `BRAINSTORM/ident_numerators.md` §2 is indeed printed in Cor. 2; do **not** use it or Cor. 3 as a general-`m` obstruction: the review's instance of §2's first formula, `6/(5w+4)=1/(w+1)+1/(5w+4)+1/((w+1)(5w+4))`, has prime modulus `5≡1 mod 4`. This concerns the corollaries as written, not a verdict on the HAL manuscript. The exact test (C) for arbitrary `m` at one profinite sign, allowing any congruence refinement through it, appears new in the local comparison only; overlap with the unread text cannot be excluded.

Let `ℓ` be an odd prime, `m≥4`, `ℓ∤m`, and `α` the profinite unit equal to `−1` at `ℓ` and `+1` at all other primes. All congruences involving `α` are ordinary CRT prescriptions. Call `m` soluble at `α` if some three polynomials in `Q[T]` represent `m/T` by their reciprocals and take positive integral values for all sufficiently large integers `T≡α mod D` for some positive `D`.

**Lemma C (PROVED).** Solubility is equivalent to

```
              ⟨ℓ mod m⟩ contains −1 or −2.                       (C)
```

Indeed, set `L=ℓ^j`, `j≥1`. If `L≡−1 mod m`, take `d=(L+1)/m`, `b=(T+1)/L`; then `(bd,Tbd,Td)` works on `T≡α mod L`. If `L≡−2 mod m`, take `d=(T+L+1)/(mL)`; `(Ld,Td,TLd)` works on `T≡α mod mL`.

In fact either case gives arbitrarily many distinct Type I **and** Type II triples on a common refinement through `α`. In the first case set `a=2L`, in the second `a=L`. Then `e=a+1` satisfies `ma ∣ α+e`, since `L ∣ e−1` and `ma/L ∣ e+1`. So `ma ∣ αe+1` too. Take

```
  I:   d=(Te+1)/(ma),      (Tad,ad,d),
  II:  d=(T+e)/(ma),       (ad,Tad,Td).
```

At large primes `T` in this progression, `T∤ad` by the displayed equations; these are the two types as defined below. Within each type the ratio of the two like-divisibility denominators is `a`. Take any fixed number of different exponents in the same congruence cycle; distinct ratios distinguish the unordered triples.

For necessity we derive the needed ET cases without assuming a converse classification for other numerators. Take ordinary primes `p→∞` tending to `α` modulo every fixed modulus, available by Dirichlet. A rational function integral on an unbounded sequence agrees identically with a polynomial: divide out the polynomial part with bounded coefficient denominator, and the proper fraction tends to zero. A gcd of two integer-valued polynomial outputs agrees after passing to an infinite subsequence with a polynomial: clear fixed denominators, factor the polynomial gcd over `Q`, and the evaluated coprime factors (scaled to integer coefficients) have integer gcd bounded by a fixed nonzero constant by polynomial Bézout. Take positive signs eventually.

For `p>m`, one or two denominators are divisible by `p`: at least one by clearing, not all since `m>3`. Pass to a subsequence and permute. In Type I they are `(pJ,U,V)` with `p∤UV`; in Type II they are `(J,pU,pV)` with `p∤J`. In I, `mJ−1=pe` by clearing, and in II set `e=mJ−p`. In both `e/J=1/U+1/V` is reduced. Write `U=aG, V=bG`, `G=gcd(U,V)`, `(a,b)=1`; reduction gives `G=cd`, `J=abd`, `a+b=ce` (take `c=gcd(G,a+b)`). Thus all parameters can be taken to be polynomials after subselection, by the preceding observation, and

```
                 mabd = Te+1 (I),    mabd = T+e (II).
```

These are polynomial identities. Sort `deg a ≤ deg b`. All constant parameters are positive integers. In II, if `deg(abd)>1` then `deg e=deg(abd)≤deg b`, so `a,c,d` are constant and `(macd−1)b=cT+a`, impossible. Hence `deg(abd)=1` and either `d` is linear or `b` is linear with `c` or `e` constant. In I, `deg(acd)=1`. Put `f=macd−T`; then `bf=Ta+c`, `ef=ma²d+1`, and

```
                   (macd−T)(mbcd−T)=T²+mc²d.
```

If `b` is constant then so are `a,c,e`. Otherwise `f` is constant: the first identity suffices unless `deg a=deg b=1`, in which case `c,d` are constant and two linear factors of the irreducible quadratic are impossible. In this last case `f` cannot be quadratic either, by `bf=Ta+c`.

It follows that at least one of the following congruence systems holds, with the displayed parameters positive integers (constant values). In each row substitute `α` for `T` in fixed-modulus divisibilities on the chosen subsequence:

| source of constants | necessary conditions |
|---|---|
| I or II: `a,b,e` | `e ∣ a+b`, `mab ∣ α+e` (use `α²=1` in I) |
| I: `a,d,f` or `c,d,f` | `mad ∣ α+f`, `f ∣ ma²d+1`, renaming `c` to `a` in the second case by the quadratic identity |
| I: `a,c,f` | `mac ∣ α+f`, `f ∣ αa+c` |
| II: `a,c,d` | `macd−1 ∣ αc+a` |
| II: `a,d,e` | `mad ∣ α+e`, `e ∣ ma²d+α` |

For row 5 one uses `macde=T+e+ma²d`, obtained by substituting `b=ce−a`. Here and below the bars in mathematical expressions denote divisibility. In the third row, if `ℓ∤f` reduce to row 1 (`f | a+c`); otherwise `ℓ∤mac`, so `f=macd−1` for an integer `d`, reducing to row 4 by multiplying by `α`. In the last row, if `ℓ∤e` reduce to row 2; otherwise `ℓ∤mad`, `e=macd−1`, and multiplication by `c` reduces to row 4. In row 1 or 4 one may normalize the pair to be coprime. In row 1 a common factor is prime to `e`, so divides out of `a+b` and we weaken the modulus; in row 4 absorb the square of the gcd into `d` and cancel the gcd modulo `macd−1`.

## 3. Three descents proving necessity in C

**Row 1.** If `ℓ∤ab`, then `mab≤e+1≤a+b+1`, impossible. Otherwise swap to put `a=LA`, `L` the full ℓ-part. Then `mAb | e+1`, `L | e−1`. Thus `b≤(LA+1)/(mA−1)<L` and `c=(LA+b)/e≤(LA+b)/(mAb−1)<L`. Since `ce=a+b`, we have `b≡c mod L`, hence `b=c` and `b | a`, forcing `b=c=1`. Now `mA | LA+2`, so `A=1` or `2`, proving (C).

**Row 2.** Put `Q=md`, `fg=Qa²+1`; then `g≡f mod Qa` since `f≡−α` and `α²=1`. Both are `−1 mod m`. Sort `f≤g`. If `g>f`, write `g=f+tQa`. Since `f>1`, `a'=a−tf=(f²−1)/(Qa)>0`. The integer `f'=f−Qt a'` satisfies `f'f=Qa'²+1`, hence `0<f'<f`. The pair `(f',f)` repeats the strict inequality with the same `Q,t` and both entries still `−1 mod m`. Infinite descent excludes it.

Thus `f=g`. Every odd prime of `f−1` is `ℓ`: it divides `Qa` and off ℓ would divide `f+1` too. If `f` is even, `f−1=ℓ^j≡−2 mod m`. If `f` is odd, put `k=v₂(f−1), h=v₂(f+1)`. Then `k+h=v₂(Qa)+v₂(a)`, `h≥v₂(Qa)≥v₂(a)`, so `k≤v₂(a)≤h` and `k=1`. As `a` is even, `2m | f+1` (off ℓ), so `(f−1)/2=ℓ^j≡−1 mod m`. Exponent zero cannot meet either congruence for `m≥4`.

**Row 4.** Write `Q=md`, `X≥Y` for the normalized pair, `N=QXY−1=L V` with `L` the full ℓ-part. Then `L | X−Y`, `V | X+Y`. If `X=Y=1`, then `V=1` or `2`, so `L≡−1` or `2L≡−1 mod m`; in the latter case the inverse power is `−2`.

Otherwise `X²−Y²=h(QXY−1)` with `0<h<X`. Put `Z=X−hQY=(Y²−h)/X`. This integer is nonnegative since `h<X`, and `Z<Y`. If zero, coprimality gives `Y=h=1`, `X=Q`. Else

```
Y²−Z²=h(QYZ+1),    W=Y−hQZ=(Z²+h)/Y,    Z²−W²=h(QZW−1).
```

Here `0<W<Z` since `Y>hQZ`, `Q≥4`; gcd is preserved. The new pair `(Z,W)` has the same residues modulo `Q` as `(X,Y)`. Descent to the zero case proves `h=1`, `X−Y≡−1 mod Q`. Now `LV=(X−Y)(X+Y)`, so `L=X−Y` and (C) follows. This completes the classification.

## 4. Consequences and quantifiers of the separation

For the forward separation choose a prime `ℓ≡3 mod 8` and `ℓ≡1` modulo all odd parts of a finite target list `m≥5`, avoiding all prime factors of `H`. Then (C) holds at 4 but fails at each target. Indeed any odd part greater than 1 prevents `−1`; odd `m≥5` see only 1, even `m` cannot see `−2`, and for pure powers of two `m≥8`, the powers are 1 or 3 modulo 8. For the converse take `ℓ≡1 mod 4` and `ℓ≡−1` modulo all source numerators not divisible by 4, again `ℓ∤H`. These prescriptions are compatible by CRT and Dirichlet. Numerators 1, 2, 3 always have polynomial triples by splitting. All profiles are `1 mod H`.

**Ordinary primes.** Feed the constructive polynomial witnesses from §2 to a menu. If any rational output succeeded on an unbounded sequence of primes tending to `α`, its denominators would be polynomials by division, the identity would hold identically, and integrality on a whole neighborhood of `α` would follow by taking the common coefficient denominator as modulus. This contradicts C. Thus for each output there is a neighborhood and a cutoff with no success (otherwise use modulus `j!` and a prime `>j` for each `j`). Intersect finitely many and refine to `1 mod H`. This proves B. Concrete source samples at `ℓ=11,29` are `p=4201,26041`; both targets also have solutions there. It is the **uniform transformation**, not the target's existence, which fails.

This also excludes finite, loop-free decision procedures with rational registers, comparisons, integer quotient/remainder, gcd and fixed-modulus tests and adaptive queries to an arbitrary-witness prime oracle for the supplied numerators, if every call is guaranteed a prime argument in the asserted range on every legal run. More precisely, require legality on large prime inputs given any locally valid preceding answers; an oracle for a universal problem must not be used by assuming illegal calls return a sentinel. On a tail of a neighborhood of `α` each register is rational in `p`: comparisons stabilize; a rational floor is polynomial there by freezing the fractional part of the polynomial quotient and sign of the proper fraction. Integer registers are polynomial by division. For gcd the residual bounded gcd in §2 is fixed on a refinement by the Bézout constant. A rational query guaranteed prime on this progression is polynomial, and can only be constant or `p`. Indeed any polynomial not a monomial has, after removing powers of its variable and clearing denominators, a nonconstant factor with nonzero constant term. Infinitely many primes divide its values (Schur's elementary lemma: for `F(0)=b≠0`, `F(bMt)/b≡1 mod M` escapes every finite list with product `M`). Pick one outside the primes of the constant term, denominators and progression modulus. A nonzero root mod this prime and Dirichlet force arbitrarily large composite outputs on the progression. A monomial giving primes there must be `p` or constant: any fixed reduced coefficient denominator must divide a prime power of `p` for unbounded primes, hence equal 1. Thus use a fixed legal answer at each constant (or the reduction lacks its premise), and the same polynomial answer every time at `p`. This argument does **not** cover unrestricted primality testing and branch-on-failure, variable-length loops, or calls at arbitrary composites. Calls at multiples of `p` can separately be answered by scaling when the multiplier is an integral rational-function register.

**Models.** Use the arbitrary unit profile construction of `Z73_ES_ROW_DESCENT.md` §3, relative to its ordered tower and references. In the resulting model the infinite prime with mark `α` has `E_m(P)` exactly for polynomial solubility at `α`: §§1–2 there apply verbatim with `m/P` as the constant reciprocal sum. In a new polynomial variable the top-degree coefficient forces the constant denominators alone to give the whole sum, and positivity excludes all others. The two polynomial charts of a coprime row descend through their intersection; the pullback on `Q[P]` tests integer values by CRT. This uses the arbitrary-profile Bézout construction, **not** an external PID. Impose on one prime symbol all the numeral conditions in A, including its size, residues and every finite multiplicity requirement. The formulas of §2 witness those requirements in each needed finite fragment: `P` does not divide `ad` by primality and `P>e`, and the ratios still distinguish triples. Every finite part is realized by the corresponding choice of `H,ℓ` above. First-order compactness proves A. For clarity, in Model A keep `ℓ` as an extra prime constant with `ℓ≡3 mod 4`, `ℓ` above every numeral, and `ℓ ∣ P+1`: each finite fragment can still use a sufficiently large ordinary `ℓ` as above. In the limit it is **nonstandard**, and §2's first witness uses `L=ℓ` (`j=1`). This is **not** the z73 marked-generator construction at the fixed profile 1: the sterility of that profile for standard polynomial witnesses is consistent with `P≡1` at every standard modulus here. In particular, even adding any fixed ordinary lower cutoff for the prime does not yield the named same-input implications in `T`.

## 5. What *does* propagate: an exact balance, and its size

**Inputs and overlap.** Xiyu Hu, *Counting Egyptian fractions over all numerators via a truncated Vojta inequality*, Hexagon `2612.02171v1`, (1.3), compresses the sum over numerators to divisor weights at 1. The equality is elementary and unconditional. The subpower bound below is **conditional on Hu Theorem 1.1**, not a claim that the preprint or its truncated Vojta input is verified. Also compared `cktang88/erdos-strauss-conjecture` at `0b5819dc`, `research/Numerator.md` (z108 `D/news/ct4`), mathematical text only. Its `larger_iff` under Type II exclusion follows already from `Z69_TWIST.md` T10 and gcd scaling; the extra divisor criterion is not needed for this implication. No Lean replay here.

For prime `p≡1 mod 4` write `χ` for its Legendre symbol, `W(p)` for sorted triples for `4/p`, and `W_I(p)` for those with exactly one denominator divisible by `p`. Let `f(m,p)` count all sorted triples at `m/p`, and `f_I(m,p)` count those with exactly one denominator divisible by `p`. Put `d(w)=gcd(x,y,z)`.

**Theorem D (PROVED, rel. quadratic reciprocity).** At **each** such prime,

```
  Σ_{s≥1, χ(s)=+1} f_I(4s,p) = Σ_{s≥1, χ(s)=−1} f_I(4s,p)
                            = (1/2) Σ_{w∈W_I(p)} τ(d(w)).             (1)
```

In particular, at every such prime with no Type II triple, ES is equivalent to a representation at `4q/p` for some **prime** `q` with `χ(q)=−1` (hence `q≥11` on the hard classes). It even implies a *primitive* representation at `4s/p` with `χ(s)=−1`, not necessarily prime `s`. This latter assertion and the prime lift hold whenever a Type I solution is supplied, regardless of Type II. Conversely any such larger-numerator solution goes back to ES by scaling. The signs in (1) count representations, not distinct numerators.

*Proof.* The version of Hu (1.3) anchored at 4 is the bijection

```
       solutions at 4s/p  ↔  {w∈W(p): s divides d(w)}, via w=s·triple.
```

Always `p∤d(w)` since `4>3`, so this respects type. For `w∈W_I(p)` use §2's elementary decomposition at `m=4` (no polynomial hypothesis): `(pabd,acd,bcd)`, `4abd=pe+1`, `ce=a+b`, `(a,b)=1`. Then `d(w)=d` since `(ab,c)=1` and `p∤c`. As in T10, `f=4acd−p>0`, `ef=4a²d+1`, so the Jacobi symbol `(-d/f)=1`. But `f≡−p mod 4d`, `f≡3 mod 4`; reciprocity gives `(d/f)=(d/p)=−1` (the Kronecker character of positive `d` is even of period dividing `4d`). Thus `s↔d/s` pairs opposite signs among the divisors of **every** Type I gcd, proving (1). Take `s=d` or a negative prime factor of `d` for the two lifts. No analogous assertion for every Type II witness: e.g. the source example `p=4201` in the replay has gcd 3, a residue there. No argument here forces Type I from ES.

**Widths (conditional upper; proved lower rel. Linnik and fixed-AP PNT).** Even if ES holds, one cannot have propagation to a power-sized set of numerators at a fixed large prime under Hu 1.1:

```
  #{s: E_{4s}(p)} ≤ Σ_s f(4s,p) = Σ_{w∈W(p)} τ(d(w)) ≪_ε p^ε.
```

This controls the **union over every supplied triple**, without rationality or computational restrictions, at every prime. For example from any successful `m/p` and any step `a>0`, an immediate chain of successive `m+ja` must encounter a failure within `O_ε(p^ε)` steps (use Hu's full bound). Thus even a one-step permanence principle on represented multiples of 4 up to `p^δ` with step `4` fails for each sufficiently large soluble `4/p`, any fixed `δ>0`; there are unconditionally infinitely many soluble hard primes by the construction next. This is stronger at prescribed denominators than merely finding some exceptional prime for each large numerator. Also among negative integers in the character sense, `1≤s≤p^δ`, `1/2<δ<1`, all but a vanishing fraction fail at `4s/p` (Pólya–Vinogradov gives `(1/2+o(1))p^δ` negatives). It does not decide the first one or two negative primes, or any fixed finite propagation.

In the other direction the width need not be polylogarithmic, even counting **distinct** successful `s` of negative character in Type I. Take `R` the product of the first `j` primes `r∤840·88·23` with `(-23/r)=−1`, and choose by Linnik a prime

```
          p ≡ 1 mod 840,       23p ≡ −1 mod 88R,        p ≪ R^L
```

for any admissible Linnik exponent `L`. The classes agree mod 8 and are reduced. Then `(a,b,c,e)=(1,22,1,23)` in I gives `d=(23p+1)/88`, divisible by `R`. Each `χ(r)=(p/r)=(-23/r)=−1`. Thus `2^(j−1)` distinct negative squarefree `s | R` work; `p≥(88R−1)/23` and `log R∼j log j` by fixed-AP PNT. This gives at least `exp((log 2/L−o(1)) log p/log log p)` such `s` infinitely often. This is a divisibility supply at **selected** primes, not an all-prime lower bound; compare the Linnik spikes for a different count in `BM_CORRECTED_COUNT.md` Prop 3.1.

## 6. Eventual prime versus eventual integer, effectively

**Proposition E (PROVED, rel. Dirichlet and quadratic reciprocity).** For fixed positive `m`, `E_m(n)` eventually on primes iff eventually on all integers. Given a valid prime cutoff, an integer cutoff is computable uniformly in it and `m`. This is not just the usual prime-divisor argument: exceptional small primes may divide arbitrarily large integers with no large prime factor.

For each prime `p` one can compute a positive exponent `a_p` with `E_m(p^{a_p})`. Remove `p^v` from `m`, writing `m=p^v b`. If `b≤3`, use numerator `b` at `p` and take `a_p=v+1`. Otherwise pick an odd prime `r≡−1 mod b` with `(p/r)=−1`. For odd `p` prescribe `r≡−1 mod 4b` and the appropriate nonzero character mod `p` by reciprocity; for `p=2` prescribe `3 mod 8` as well as `−1 mod b`. These are reduced CRT classes, so enumeration terminates. Choose `t≥(r−1)/2` divisible by `φ(b)`. Put

```
   N=p^t,    x=(N+r)/b,    B=Nx,    D=p^((r−1)/2).
```

Then `D | B`, `r | 1+D`, so `b/N = 1/x + 1/[B(1+D)/r] + 1/[B(1+D)/(Dr)]`. Take `a_p=v+t`. Every multiple of a successful denominator works by scaling. If all primes above `P₀` work, every exception therefore divides `∏_{p≤P₀}p^(a_p−1)`, an effective if impractical cutoff. Alternatively compute exponents only for the actual exceptional primes at or below the given cutoff. No efficiency claim. For a finite test, success of `m/n` is decidable: loop over `n/m<x≤3n/m` and split the reduced residual `a/b` by the factorization `(ay−b)(az−b)=b²`.

Thus any eventual result for a fixed multiple of `m` gives the eventual result for `m`, retaining effectivity if supplied. In particular Schinzel implies eventual ES and eventual Sierpiński, even dropping 4 and 5 from its quantifier (use 8 and 10). A supplied numerical cutoff plus a **successful** finite check gives the all statement; an unspecified eventual cutoff does not complete this inference. Full ES and full Sierpiński separately reduce to all primes by scaling. Neither an unqualified implication between these two nor a converse to Schinzel is proved. In particular no threshold-free assertion uniform in larger multiples could be correct, by §7. Pomerance–Weingartner Theorems 1.1–1.2 (`sources/pw.txt`) give much stronger necessary growth of any uniform Schinzel threshold than subpower sparsity alone.

## 7. Self-attack, screens and replay

| screen (`data/z58/screens`) | result / guard |
|---|---|
| F1 odd squares | Neither A nor B specializes prime input to square input. Squares admit mixed/scaled triples (e.g. scale from a divisor); no Type I/II forcing on them. D requires a prime and a genuine negative sign; E's large prime powers use *extra* powers of `p`, not a square-class Type II identity. |
| F2 numerator 8 | Full failures at `11,17,131,241` independently reproduced, while `4,5` work; `8` works at adjacent primes `127,137,239,251`. C with ℓ=11 permits 4, excludes 8. `r8_zeros_1e10.txt` excludes a line, not all even-gcd triples, so no inference about the latter. |
| F3 composites | The 285 composite word zeros, including `4545` (even full II absent), need no word or II witness here. E uses a multiple of a successful divisor, not a pure type; e.g. scale `4/3` by 1515. The prime-preserving obstruction does not treat general composite oracle inputs. |
| F4 supplied-prime tests | `5/p` witnesses found at all 14 `star_prime_zeros.txt`, and `193,2521,3361`; no claims on the restricted `gstar_zeros.txt` line. At `3361`, 15 sorted ES triples but just one `8/p` triple. Genuine other zeros: `12/p` fails at `1873,2593` while `4,5` work. |

**CERTIFIED, finite only.** `scripts/z108_numerator.py` → `data/z108/numerator/check.txt`: one Python exact engine, primality by trial division, each positive witness checked independently by `Fraction`. For zeros enumerate every smallest `x`, and all divisors `≤px` of `(px)²` as `p^i d` with `i=0,1,2`, `d | x²` (here `p>m≥4`, so `x<p`); reduced residual `(mx−p)/(px)` and the §6 factorization recover every sorted triple. Comparison with `AMPLIFY_EXCEPTION.md` Thm 2.5, `BRAINSTORM/ident_numerators.md` §4 and `ct4`. Opus reproduced the output and independently checked the six numerator-8/12 zeros, 4 and 5 there, the four adjacent numerator-8 positives, and the sample primes' residues. The separate engine did not complete the four `ct4` controls or its large grid for C's sufficiency; the latter formulas were checked algebraically (review §2). In particular independent of `ct4`'s code, the first negative prime `q` fails for `4q/p` and the second works at `120121,196081,349801,1672609`; the larger-numerator **existence** equivalence under no II does not give a least-prime rule. None of these four controls is a simultaneous failure. Replay from root:

```
(ulimit -v 900000; timeout 90 uv run --offline --no-project python scripts/z108_numerator.py) | diff -u data/z108/numerator/check.txt -
```

**Assessment (other `FRONTIER.md` §4 checks).** The source is not an averaged, signed or local proxy: it is an actual integral solution, but in B one legal easy source suffices to refute a universally valid transformation. The hard residue is `1 mod H` for arbitrary *fixed* `H`, not a statement that `p` lies close in size to a square. No result needs a family transfer from near-squares or a class/group pigeonhole. Linnik changes `p` only for an explicitly existential lower example. No `IE₁` model is claimed; the obstruction does not use a bounded-exponent Brauer group. A surviving prime-preserving attack has to go beyond these finite transformations, e.g. select a different source using information about the **whole** witness set and prove the required divisor occurs, rather than assuming an arbitrary source has it. The fixed-prime estimates do not supply that information.

## 8. R2: vary the prime and use **all** witnesses

A particularly cheap way a global implication might work is to tune a source fraction so that the discrepancy is a single unit, then merge (or subtract) that unit at the best slot of the best triple. For instance at `Q≡1 mod 5`, `P=(4Q+1)/5`, one has `5/Q=4/P+1/(PQ)` (sign `5P−4Q=+1`, excluded by F in its prime and size range, **not** the exception). No requirement that a map work on every witness is warranted if one has the whole solution set. Nevertheless:

**Theorem F (PROVED, elementary).** Let `P,Q` be primes with `min(P,Q)≥10⁶` and `0<|5P−4Q|≤√min(P,Q)/10`. Some triple for `4/P` and some triple for `5/Q` share two denominators (with multiplicities) **iff `5P−4Q=−1`**. This last case has `P≡3 mod 4`, already easy. There is no assumption on the answer-selection procedure, or even on which of the two problems is the source. In particular at hard `P`, varying over the whole stated interval of prime `Q` and trying every pair from every witness cannot work.

*Proof.* Write the smaller fraction `m/q`, the larger `k/p` with `{m,k}={4,5}`; thus `s=kq−mp>0`, `s≤√p/10`, `q=(mp+s)/k`, `0.79p<q<1.26p`. Suppose the shared sum is `A/B` reduced. The remaining slots have denominators `qB/f, pB/g`, where

```
  f=mB−qA>0,  g=kB−pA>0,      sA=mg−kf,   sB=qg−pf.
```

Since `(f,B) | q` and `f | qB`, one has `f | q²`; likewise `g | p²`. The common pair gives coprime `u≤v` with `uv | B`, `u+v=AC` for a positive integer `C` (reduce `1/(uG)+1/(vG)` as in §2). In particular `v≥AC/2`, `u≤2B/A`, `C≤(B+1)/A`.

* `g=1`: necessarily `f=1`, `m=5,k=4,s=1`. This is the stated exception. Here `A=1`, `B=q−p`; split `1/B` into two equal terms and use the indicated remaining slots. Conversely `5P−4Q=−1` gives exactly these parameters.
* `g=p`: positivity of `B` forces `f=1`. Then `T=(q−1)/s` is an integer since `s` is prime to `p`; `T>100`, `B=pT`, `A=kT−1`. We must have `v=pt`, `ut | T`: without a factor `p`, the sum is at most `T+1<A`, and the smaller entry is `<p` by `u≤2B/A`. Now `A | m u+k t` by `mp=sA+k`. This is impossible. If `t=T` the sum is `A+m+1`; if `u=T` it is `mT+k`, strictly between zero and `2A` and different from `A`. Otherwise `u+t≤T/2+2` (if both at least 2 use `(u−2)(t−2)≥0`), again too small.
* `g=p², f=q`: `T=(p−1)/s` integral, `A=mpT−1`, `B=pqT`. Thus `v≥A/2>max(p,q)T`, forcing `pq | v` (here `T<p` and `T` could contain `q`, but omitting either prime would still give at most `max(p,q)T`). Then `p | u+C`, impossible since `u+C≤(3B+1)/A<p`.
* `g=p², f=q²`: `p>q`, so `m=4,k=5`. Since `s | p−q` and `s | 5q−4p`, `s=1`. Put `T=p−q=(q−1)/4`. Then `A=5qT−p`, `B=pqT`, and `v≥A/2>pT` forces `pq | v`, `u≤T`. Reducing `AC=u+v` gives `C≡4u mod q`, `C≡−5u mod p`. But `0<4u<q` and `0<C≤(B+1)/A<q`, so `C=4u` and `p | 9u`, impossible.
* `g=p², f=1`: `T=(pq−1)/s` integral, `B=pT`, `A=(mp²−k)/s`. Again `v≥AC/2>T`, so `v=pt`; put `J=T/t`, an integer multiple of `u`. We have `J≤2B/(AC)<0.52p/C`, using `q=(mp+s)/k`. Define the positive integer `h=(s u+k C)/p` by reducing `s(u+pt)=(mp²−k)C`. Thus

```
   s t=mpC−h,     A(Jh−1)=p(1+m u J).
```

The second equality follows from `k(pq−1)=k J s t` and `kq=mp+s`. Since `p∤A`, `Jh≥p+1`, giving `h≥C`. Now `h C≤0.52s+5h C/p`, hence `h C<s`. The integer `st=mpC−h>3p` divides `pq−1`, so divides

```
       h²+s h C−mk C²
```

by reducing `mk C²(pq−1)`. This expression has absolute value at most `22s²<p`, so vanishes. The rational `r=h/C` is therefore a positive integer, `r²+sr=mk`. But

```
   u=C(rp−k)/s,    J=(p+k/r)/(Ck)
```

by factoring `k(pq−1)=(mp−r)(p+k/r)`. Thus `u | J` implies `rp−k | s(rp+k)` and hence `rp−k | 2sk`, again impossible. This exhausts the possibilities. ∎

**CERTIFIED checks (one exact engine).** `scripts/z108_numerator_slots.py` uses the full §7 enumerator and intersects literal denominator pairs; `data/z108/numerator/slots.txt` has `(P,Q)=(1013041,1266301)` with 182 and 181 sorted triples, none sharing two slots, `(1008001,1260011)` with 158 and 220, also none, and `(1008407,1260509)` in the exceptional case with 14 shared pairs. Replay: `(ulimit -v 900000; timeout 300 uv run --offline --no-project python scripts/z108_numerator_slots.py) | diff -u data/z108/numerator/slots.txt -`. Opus reproduced this output and independently tested a separate small range (`3001≤P<9000`, outside F's size hypothesis; see the pinned review's R2 addendum), not these three pairs with a second engine. This theorem concerns **prime** queries; it does not assert an abundance of prime pairs or cover arbitrary composite `q`, exchanges altering two or three slots, or an algorithm synthesizing a fresh target witness from global statistics. The obstruction uses the actual divisibilities, not rarity at one or both primes.

## 9. R2: global implication toward ES in weak arithmetic

**Theorem G (PROVED relative to `notes/z108/ADD.md` §§2–5 at `f648c888b` with its dependencies, including the z73 tower, Chebotarev and square obstruction, plus ordinary Dirichlet).** Use the base `B` of ADD §1 (signed open induction, Bézout, prime divisors, Bertrand, internal unbounded Dirichlet, true universal pure-ring sentences). Write `Ev_m := ∃N ∀n>N E_m(n)` and use any fixed finite list `S` of positive ordinary numerators. Then

```
              B + {Ev_m : m∈S}  ⊢  Ev_4     iff     some m∈S is divisible by 4.
```

The negative direction extends to the scheme of **all standard** `m` not divisible by 4 by compactness, not a single internal quantification over nonstandard `m`. In particular `B + full Sierpiński ⊢ Ev_4` iff Sierpiński is false in ℕ, also with full ES as conclusion. Failure at a standard input contradicts the premise already in `B` by finite bounds (sort `x≤y≤z`, then `x≤3n/m`, `y≤2nx`, `z≤nxy`). Neither assertion adjudicates Sierpiński. This is a global separation **toward** ES, not one from ES to Sierpiński. No inference to ordinary truth, PA or `IE₁` is made.

*Proof.* For the easy implication scale denominators by `m/4`. Otherwise put `M=lcm({3}∪S)`, so `4∤M`. It suffices to realize `E_M` at every infinite integer and `¬E_4` cofinally. We give the changes to ADD's simultaneous prescription; no Goldbach failures are requested. Use only its square-unit marks `P` (bit zero, empty forbidden sets), with a new one in every positive-ray interval of infinite length. Keep all normalized horizontal primes, the interval/tuple steps needed for the prime axioms, and the same integral pullback. Instead of steering the other primes to the numerator-four word, steer **every** infinite prime `Q` including marks to

```
          Q≡−u mod d,    d≡−1 mod Mu,
```

where `u≥1` is ordinary and `d` an ordinary prime, selected separately per label. Then `v=(Q+u)/d`, `C=(d+1)/(Mu)` are positive integers of the model, `Q=MuCv−u−v`, and `(uvC,QvC,QuC)` represents `M/Q`. The modifications at the three kinds of births are:

1. At a square mark `P` settle one additional fresh large prime `d≡1 mod 4`, `d≡−1 mod M`; CRT is compatible because `4∤M`. Set `P≡−1 mod d`, still a square unit by Hensel. Use `u=1`. This is an extra settled column at birth, unrelated to the protected ordinary congruences, which can still include `1 mod 840`. At its old parameters use the ordinary choices of ADD §3; the new free mark is independent. A new arbitrary-large mark can also just be scheduled above each old bound, since cofinality suffices.
2. At a tuple of prime lines `a_i+b_iY`, replace `4u` in the shift-collision argument of ADD §4 by `Mu`. Choose `u` avoiding its finitely many proportional-shift identities; at a separate fresh `d≡−1 mod Mu` set `Y≡−(a_i+u)/b_i` there. The same nonvanishings protect the other lines and earlier frozen elements while the old mark parameters remain square units. No square requirement on these new lines.
3. For any remaining horizontal prime `f`, in ADD §5 step 2 choose its fresh residue place `d≡−1 mod M` instead of `3 mod 4`, unramified in the field of the chosen content point. The disjointness with `Q(ζ_d)` uses only unramifiedness at this prime. With `c` the already-settled content, choose the new content place `l` splitting completely there and congruent to `−φ_d(f/c) mod d`. Thus `f/(cl)≡−1 mod d` as required. All previous square marks are nonzero squares at the special reduction by inclusion of their square roots in that field, exactly as in ADD. No additive target exclusions are needed.

Each label costs only finitely many fresh places. The unchanged protection, fair scheduling, primality, PID, integral approximation and square-pullback arguments of ADD §§3–5 therefore give the base axioms and `¬E_4(P)` at every mark, not merely failure of a fixed line. Every infinite integer has an infinite prime divisor by **external finite** factorization in this model, so scaling supplies `E_M` and then all the requested numerators. Thus all requested `Ev_m` hold with an **infinite** threshold, while `Ev_4` fails even for nonstandard thresholds. No standard cutoff is obtained: one could use a standard `N` here only if the corresponding ordinary instances above `N` hold in ℕ. If ordinary Sierpiński is true, choosing `S={5}` gives its full version in the model as well, since all other inputs are standard. This proves G.

**Screens and surviving issue.** F1 is essential to G: the `M`-word and the square mark coexist precisely because of the compatible `−1` at `d`, impossible by this prescription for a multiple of 4. F2–F4: G plants no numerator-8 word on square marks, changes no bounded tests and needs only scaling at composites. F is elementary for prime inputs, at the two numerators specified, without restricted-line hypotheses; known zeros cannot imply positive supply. In particular by G there can be no deduction of eventual ES in B even from all the standard non-4-multiple eventual assertions together. The reverse global direction cannot simply substitute §2's `α` as an ADD mark: `P−1` would have infinitely many ordinary prime factors, contrary to finite factorization. It remains open here whether there is a compatible generic profile allowing polynomial ES but avoiding *all* numerator-5 classes while the other primes are steered. No ordinary global forcing was found.
