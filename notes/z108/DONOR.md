# DONOR — forcing joint payment by a long alternating chain

## §0

```
Result: On constructed hard primes an actual jump from one common 2/p slot to a different static 4/p anchor requires all ≫log p/log log p supplied donors, even allowing arbitrary raw powers. Every charge used overspends by a common odd factor ≥p/(log p)^O(1); the product pays exactly.
Label: PROVED (elementary fixed-input criterion and necessity; construction rel. Linnik and PNT). CERTIFIED example (Python, independently replayed by Opus). CONDITIONAL on Dickson: infinitely many misses of the starting rule.
Scope: Planted pools only, not a prime-uniform supply theorem. Minimality is among the supplied donors for this anchor, and at any slot for this output; not over the whole 2/p population or for ES at p. EVIDENCE: among 511 natural hard primes below 200000, 491 have no §1 edge, all 8 successful inputs use L=B=b=1 (§3).
R2: CERTIFIED static odd-charge miss at 3361 (Python; independently replayed by Opus with SymPy enumeration). PROVED relative to Mertens: an exceptional-set scale bound for generalized alternating jumps, not their existence (§§5–7).
Review: cross-model Opus on §§1–4 at 5b7c1cf67 (`data/z108/xreview/REVIEW_DONOR_OPUS.md`, scope fix and scan applied); §§5–7 accepted in the same file’s R2 addendum on 863c11716
Triage: METHOD-CX
STATUS delta: none
```

This changes **both** the source and the destination of `notes/z107/POTENTIAL.md` §§6–13. The overspend is not a binary or bounded-odd-parts assist, not a product of the two §13 chain rows, and not a budget for an individual charge. Different edges can also require distinct private primes of size polynomial in log p. We derive the move directly from the 2/p rows, without a list of ES targets. §4 plants the incidence by choosing the input, not by solving it for arbitrary p.

## 1. A fixed-input test

Let p be a hard prime. Run through odd m dividing `(p+1)/2`, and put

```
 k=2m+1,  V=1+(p+1)/(2m),  U=mV,   p=2mV−k.
```

Here V is even. The residual after `1/U` at `2/p` is `k/(pU)`. Since `p+V=k(V−1)`, one splitting gives a one-odd donor

```
 R₀ = (U, pm(V−1), Vm(V−1)),       charge p/V.
```

At **every** `h>1`, `h≡3 mod 4`, dividing `p−V`, try the new anchor `Z=pC`, `C=(h+1)/4`. Thus `p/V≡+1 mod h` (V<p here for hard p), and `4/p−1/Z=h/(pC)` is reduced. Choose any odd `B|gcd(C,V/2)`, set `S=C/B`, `a=2mB`. Enumerate odd `b|V/(2B)` such that

```
             L=(a+b)/k ∈ ℕ,              h | VL+B.                 (1)
```

Each gives a second one-odd donor, with `R=V/(2Bb)`:

```
 R_b = (U, a p R L, b p R L),          charge 2(b p R L)/p = VL/B.
```

In fact `abR=U`, so the last two reciprocals sum to `k/(pU)`, and `b p R L` is odd when `2∥V`. **Require `2∥V`** for this rule (otherwise discard this m). The new charge is a minus sign at h. These are precisely allowed generator shapes of z107 §6: a ratio of two slots and twice a slot divided by p. No positivity via reflection of signed unit fractions.

**Alternating criterion (PROVED).** Seek any odd list of (1)'s, length r, allowing repeated rows (generator powers), with a chain of positive integer labels `q₀=1,q₁,…,q_{r−1},qᵣ=1` such that

```
         Lᵢ = q_{i−1} qᵢ eᵢ,             eᵢ | S.
```

For each prime power `l^j|S` require the indices i with `l^j|eᵢ` to form one interval, possibly empty. Then ES(p) holds. This is a sufficient test on adjacency and incidences, not an instruction to look for an integral final ratio and work backwards. For example one can build the labelled graph by factoring each L, removing a divisor of S and using any two complementary factors of what remains as the ends of that edge. In a component containing 1 with constant removed divisor it suffices to find non-bipartiteness: take an odd closed walk via a path to an odd cycle and back, counting a loop as a cycle.

Indeed with `σᵢ=(−1)^{i−1}`, the product

```
        (p/V) ∏ (V Lᵢ / B)^σᵢ = (p/B) ∏ eᵢ^σᵢ
```

is −1 mod h. Every q cancels *as an integer*, and the alternating sum on each prime-power interval is in `{−1,0,1}`. Thus the product in lowest terms `A/D` satisfies **`AD|pC`**: all absolute valuations are bounded by those in `pBS`. Put `T=(A+D)/h`. The denominators

```
                  (pC, pCT/A, pCT/D)                              (2)
```

are integral and the reciprocals add to `4/p`. The point of the interval condition is that even the odd prices left over after the big cancellation cannot accumulate. No two consecutive L's have to be equal or even in a common square class.

**Screen.** This uses actual factorisations in the moving progression (1), not equidistribution, a bounded menu, a main term or a group generated without price. The fixed-p proof uses no average. Multiplication and inversion concern positive ratios, not signed solutions. A general supply proof is missing at (1), not a sign or size inference after it. This is unlike `notes/z92/COVER.md` §9 (geometric midpoints of equal square classes at a retained slot) or a pair chord (`notes/z93/DIRECT.md` §§6–8).

|`data/z58/screens`|Scope|
|---|---|
|F1 odd squares|No supply claimed there. The planted output has two p-slots with the third prime to p. Primality, the prime progression and the least-nonresidue comparison below are not square-uniform.|
|F2 C-even/8|`h=4C−1` is essential for (2); spending `pC` does not give the budget at `8C−1`. No 8 conclusion at 11,17,131,241 or the R₈ zeros.|
|F3 composite zeros|No assertion at 4545, 17401609 or the composite file; no argument by scale-down.|
|F4 restricted zeros|No positivity claimed on the fourteen (★) or 38 𝔊* zeros, 2521 or 3361. The constructed outputs are not marked words (§2).|

## 2. A long product that cannot be shortened

Here are verifiable hypotheses on an instance of §1. Take odd `r≥3`, common `eᵢ=t`, with `B,t` coprime odd integers, `t>B>1`, and `C=Btd` for `d≥1`. Write `bᵢ=kLᵢ−a`, using distinct b's. In what follows “private” means a prime dividing the named integer and dividing none of the listed other integers.

* `V` and `V−1` each have a private prime outside `2mpC`, all b's and all q's.
* Each `bᵢ` has a private prime outside `2mpC`, the other b's and the q's (not required outside V). Each `qᵢ` for `1≤i<r` has a private prime outside `2mpC` and the other q's.
* m has a prime outside `2pC`.

**Necessity (PROVED).** Allow an arbitrary monomial in all z107 §6 generators from these `r+1` rows, with inverses, **ignoring** the signs of individual generators. If its reduced ratio is −1 mod h and its price divides `pC`, it uses **all rows**, and its value is `pt/B` or the inverse. The product in §1 uses exactly one generator per row.

Proof. All raw monomials lie in the group on the following generators, since `2U/p` and the ratios to U generate each row's menu:

```
   2mV/p   (available from each row),
   p/V, V−1   (row 0),
   a/bᵢ, pLᵢ/a    (row i).
```

Here e.g. `bᵢpRᵢLᵢ/U=pLᵢ/a`. The private prime of `V−1` kills its exponent. That of V makes the exponents on `2mV/p` and `p/V` equal, say j. The residual contribution is `(2m)^j`, with j zero if row 0 is absent. Now the private prime of each b kills the corresponding exponent on `a/bᵢ`. Write `fᵢ` for that on `pLᵢ/a`. Private q primes force `fᵢ+f_{i+1}=0` for every i. Hence `fᵢ=σᵢ s` with `s=Σfᵢ`. The monomial equals

```
                      (2m)^{j−s} (pt/B)^s.
```

The extra prime of m forces `j=s`, and the p-coordinate gives `|s|≤1`. Zero cannot give the required sign. This proves necessity, without a word test or assumptions about other outputs at p.

**Separation.** The product pays with `T=(pt+B)/h`, giving

```
                     (pBtd, BdT, ptdT).                             (3)
```

We take `p>h` and `T>1` below. Then `T` is prime to `pBt` by `hT=pt+B`. The two p-slots determine coprime reduced legs B,T; dividing one p-slot by p and its leg gives `td`, whereas the p-free entry divided by their product gives d. In the Type II marked outputs of z107 §4 (middle or endpoint mark), either these two scales coincide or one leg equals 1: the displayed formulas there give respectively `(kXY/4,pkX/4,pkY/4)` with `(X,Y)=1` by primality and `p∤XY`, or `(X(kY−1)/4,pkX/4,pkX(kY−1)/4)` up to reversal. Type I has only one p-slot. Thus (3) is not any of those outputs. If T has a prime absent from **all** donor denominators and `2pC`, the joint lcm bank cannot fund (3), and a monomial at either other distinguished slot would have to contain that missing prime (the remaining ratios are `B/T` and `pt/T` or inverses). No proper subcollection therefore supplies (3) at *any* slot.

## 3. Sharp finite tests and an infinite obstruction

**CERTIFIED, one engine.** `scripts/z108_donor.py`, output `data/z108/donor/output.txt`, constructs a prime and eight donors by exact integer arithmetic with `k=6299`, `m=3149`, `h=59`, `B=3`, `t=5`, `d=1`, intermediate labels `709,827,1063,1181,1889,2243`. All eight are necessary by §2. The prime is `1 mod 840` and `1 mod 2^285`. The certificate `11^((p−1)/2)≡−1 mod p`, `2^285>√p`, proves primality: every prime divisor has order of 11 divisible by `2^285`. The script checks residual identities as rational sums, support stripping by repeated gcd, exact signed prices and (2) independently of enumeration of any ES triples; the outside prime of T is 107. The table prints residues after support stripping, not necessarily primes. Opus independently checked these eight rows, including a rational span obstruction for each seven-row subset (`data/z108/xreview/REVIEW_DONOR_OPUS_xcheck.py`). Author replay (Python stdlib):

```
ulimit -v 900000
timeout 10 uv run --offline --no-project python -B scripts/z108_donor.py > /tmp/z108-donor.out
diff -u data/z108/donor/output.txt /tmp/z108-donor.out
```

**Adversary (PROVED elementary; CONDITIONAL on Dickson for infinitude).** If q, `q−2`, `p=2q−1` are prime with `q≡1 mod 840`, the entire §1 rule misses, *even allowing arbitrary odd lists and all B*. Example `q=7561`, `p=15121` checked by trial division. There are just two starts. At `m=q`, `V=2`, necessarily `B=b=L=1`, `h|3` but `p≠2 mod 3`. At `m=1`, `V=q+1`, `h|q−2` so `h=q−2`, and `B|gcd((q−1)/4,(q+1)/2)` implies `B=1`. Then `VL+1≡3L+1=b+3 mod h` is strictly between 0 and h in the latter representative, since `b≤(q+1)/2`. No edges. The three distinct linear forms at `q=840n+1` are admissible: at primes dividing 840 their values are units, elsewhere at most three classes are excluded. This does not exclude other donor populations, anchors or jumps.

**Natural supply (EVIDENCE, exact finite scans).** The §1 start is very restrictive. The Opus scan (`data/z108/xreview/REVIEW_DONOR_OPUS_scan.py`, run with `uv run --offline --no-project python -B`) finds **491 of 511** hard primes below 200000 have no §1 edge. Only 8 primes have a constant-e odd walk, all with `L=b=B=1` (h divides `p+1`). `scripts/z108_donor_screen.py` independently scans those same m,h,B,b loops and checks there is at most one label at each `(p,m,h,B)`. Consequently no varying-e odd list can add a success: the alternating value of the L's is that sole L, which by the interval condition must divide S, so length one works. Replay below in §5. No natural long-chain example is claimed.

## 4. Forcing all the hypotheses while the levels grow

**Theorem (PROVED rel. Linnik's least prime theorem in reduced progressions and PNT).** For arbitrarily large hard primes p with least quadratic nonresidue tending to infinity there is a §2 system with

```
     r ≫ log p / log log p,      h,B,t,d,k → ∞,
     common unpaid odd factor ≥ p/(log p)^O(1).
```

The last factor is common to the individual prices of **every** charge in the §1 product, after stripping all primes of `2pC`. T has a prime missing from the entire supplied bank. The order of r is sharp under the private-b hypothesis: the b's divide V<p, so even the product of their distinct private primes bounds `r!` from above by p. This is not a bound for unrestricted other systems.

**Choosing the small data.** Let r run through large odd integers. “Polynomial” below is in r with absolute exponents. Put `M=∏_{3≤l≤log r, l prime} l`, polynomial by PNT. Choose polynomial primes successively by Linnik: `B≡1 mod rM`, `t≡1 mod 2BM`, `h≡−1 mod 4Btr`. Thus `t>B>r` and `C=(h+1)/4=Btd` with `d≥r`. Then `h>3t+B`. Choose a prime `F>2h` of polynomial size, and a polynomial k by CRT:

```
    k≡3 mod 8,    k≡−1 mod MB,   k≡1 mod F,
    k(t+B)≡2B mod h,    k≡0 mod l for each prime l|C not dividing 2MB.
```

These are compatible since `F>2h`, `C<h`, `h>t+B`. Thus `m=(k−1)/2` is odd and has the extra prime F. We will take `q₀=qᵣ=1`, all other labels `1 mod h rad(2C)` (rad is the product of distinct prime factors). Hence `Lᵢ=t q_{i−1}qᵢ` is odd and

```
    bᵢ = k t q_{i−1}qᵢ − (k−1)B ≡ B(3t−B)/(t+B) mod h.
```

These positive odd integers are coprime to h and k (mod k they are B). They are also coprime to C: at B use `k≡−1`, giving `−t`; at odd primes of M use `k≡−1` and `t≡B≡1`, giving 1; at all remaining odd primes of C use `k≡0`, giving B.

**Private divisors at polynomial cost.** Take `2r−1` distinct primes `P₁,…,Pᵣ, Q₁,…,Q_{r−1}` in `[R,2R]`, `R=(10rkth)^4`. Prescribe each internal q label `qᵢ` to be `1 mod h rad(2C)` and `0 mod Qᵢ`. At `Pⱼ` prescribe the endpoint labels of edge j with product `w=(k−1)B/(kt) mod Pⱼ`: at a boundary edge take 1 and w with 1 the fixed endpoint, and at an internal edge take 2 and `w/2`. Each variable uses at most two P primes, so each CRT modulus is polynomial. This forces `Pⱼ|bⱼ`.

Independently choose each variable from the first `⌈2R⌉` positive members of its own progression. At an unprescribed P or Q prime the probability of any given residue is at most `2/R`. Thus `Qᵢ` divides any *other internal label* with probability at most `2/R`; `Pⱼ` divides any label with probability at most `2/R` (or zero). At a different edge i the product prescribed to make `Pⱼ|bᵢ` is nonzero. If either endpoint is free there, condition on the other and use the same bound. The only other case is a boundary edge whose sole variable was fixed by its neighbour j. Here neither 2 nor `w/2` equals w at `Pⱼ`, since `0<(k−1)B<kt` and `Pⱼ>2kt`. This case cannot collide. The union bound costs `O(r²/R)<1`; the desired polynomial labels exist. This simultaneous step avoids a product of all private moduli in *each* label.

**The actual prime.** Put `V₀=2BM lcm(b₁,…,bᵣ)`, prime to kh, with `2∥V₀`. Here and below `lcm` is the least common multiple. Select three different polynomial primes `J,W,H` larger than all the individual labels, b's, `2kthB`, M and F. Impose

```
 V≡V₀ mod V₀ rad(2C),     V≡0 mod J,     V≡1 mod W,
 V≡−B/t mod h,     2mt V≡kt−B mod H.
```

The moduli are coprime. This gives a reduced progression for `p=2mV−k`: at primes of `2m` use `k=2m+1`; at factors of `V₀J` use coprimality with k; at additional primes of C use `k≡0`, `V≡V₀≠0`; at W one has `p≡−1`; at h one has `p≡V≡−B/t` by the k prescription; at H one has `p≡−B/t`. It forces `p≡1 mod 8M`. Linnik supplies a prime in this class. For positive p the corresponding V is a positive multiple of `V₀`, hence `log p ≫ r log r` by the private primes. Conversely the progression modulus has logarithm `O(r log r)` since each b is polynomial. Linnik gives `log p ≪ r log r`. In particular p dwarfs all individual labels, constants and reserved primes. The supplementary law for 2 and quadratic reciprocity give the least-nonresidue claim.

Now `VLᵢ+B≡0 mod h` on *all* rows, J and W are private for V and `V−1`, and `H|T` because `H|pt+B`, `H∤h`. At H neither V nor `V−1` vanishes (use `kt−B` and `t−B`), and H is absent from every donor. Finally each of the charges `p/V, VLᵢ/B` has price divisible by the part of V outside `2pC`. The multiplier `V/V₀` is prime to `2C`, as is the lcm of the b's, and `V<p`. Consequently at most the initial factor `2BM` of V is lost. Since `V=(p+k)/(2m)` and `m,B,M` are polynomial in r, this proves the size assertion.

**Scope.** This proves actual, arbitrarily high minimum joint arity in the stated input pool, not that any prime needs a long chain among *all* donors. The construction of §4 engineers h and the signs by CRT. It is not a proof of supply at an adversarial prime, and the obstruction of §3 precludes simply iterating the same start under Dickson. The missing step is to force enough compatible adjacent unpaid labels from more general U, rather than choosing p to support them.

## 5. R2: starters `p/(cV)` and an all-generator test at 3361

Let `p=2mV−k`, `U=mV`. To start with ratio `p/(cV)` from the complementary pair at U (`p∤U`), the reduced split requires `c|m` and `k|2m+c` (here take `p∤c`). Indeed `k/(pU)` is reduced and the price is `pcV`; the split integrality condition is `k|p+cV`. Thus replacing `(m,V)` by `(m/c,cV)` reduces this whole extension to **`k|2m+1`**, not `k=2m+1`. After this normalization the primary row has other slots `p m(p+V)/k, V m(p+V)/k`. Try both signs at the new static level h and include the cheap seed `k=1`, `U=(p+1)/2`. No initial word success is assumed.

**Cheap-seed recovery at 15121.** For `U=(p+1)/2`, the residual `1/(pU)` has the two splittings `(U(p+1),pU(p+1))` and `(pU+1,pU(pU+1))`. Both give one-odd donors. At any `h≡7 mod 8` dividing `p+2` the second gives `pU≡1` and the first gives `(p+1)≡−1` (ratio to U). Their quotient `p/2` pays because C is even. At `15121` take `h=71`; both overspend the whole odd prime `U=7561`. This recovers a cheap output despite §3, not a way to force h, and uses a ratio to U rather than only the `2·slot/p` assists counted in §6.

**Sharp failure (CERTIFIED, Python; independent Opus replay in `data/z108/xreview/REVIEW_DONOR_OPUS_R2_screen.py`).** Even release common U, the starter form and every bound on arity. At `p=3361` take all 99 distinct one-odd 2/p triples. At **any** static `Z=pC`, `h=4C−1`, `p∤h`, try arbitrary signed products and inverses as in z107 §6. Call a generator cheap if its reduced price `ab/gcd(ab,pC)` for ratio `a/b` has no odd prime outside p. Then:

* Using only noncheap generators, **no** payment is possible. This includes arbitrary odd closed walks made entirely of odd overspends, and includes the cheap *source* `k=1` on exactly the same terms.
* Even adding all cheap assists, **every** reachable payment at any such Z is available using cheap generators alone. Up to inversion the complete `(h,ratio)` list is `(99,5/p),(679,34/p),(1159,1/(10p))`. At 679 use `680/67220`, and at the others use the listed generator directly.

This says nothing about other anchors, and does not require the cheap generators to come from a common U. In particular 3361 is not an ES failure.

**Proof by support.** Enumerate from the smallest slot x as in z107 §2: `p/2<x≤3p/2`, `N=px`, `(ky−N)(kz−N)=N²`, `k=2x−p`, positive factors. The program uses divisors of x paired with each other and `1,p,p²`, checks order, the equation and parity, and deduplicates. Use all pair ratios and twice every slot over p. For each reduced `a/b≠1` use every `h≡3 mod 4` dividing `a±b`, excluding multiples of p. There must be a minus generator; also some generator must involve p since otherwise the final numerator times denominator divides C, and their sum is at most `C+1<h`. Of 920 noncheap bands, 578 survive these checks. Let K be the part of `pC` on the prime support of eligible generators, by gcd stripping. Every possible paid value is `d/K` with `d|K²`, `h|d+K`. In the noncheap scan not one such d exists. In the full scan only the three stated possibilities remain, and the exhibited generators verify reachability. No ES output was needed to select the rows.

```
ulimit -v 900000
timeout 15 uv run --offline --no-project python -B scripts/z108_donor_screen.py > /tmp/z108-donor-screen.out
diff -u data/z108/donor/screen.txt /tmp/z108-donor-screen.out
```

## 6. R2: how much room is there for genuine chains?

**Scale theorem (PROVED rel. Mertens).** Set `𝓛=log X`, `K₀=exp(𝓛^.1)`, `H₀=K₀^10`, `Y=exp(𝓛^.2)`, `T₀=exp(𝓛^.5)`. For all but `O(X exp(−c 𝓛^.1))` hard primes in `(X,2X]`, with an absolute `c>0`, the following holds simultaneously.

Use the normalized starter of §5, odd m, `V≥2`, `k|2m+1`, and allow either

* `2∥V`, `α=2`, or
* `k=1`, V odd, `α=1` (the inherited cheap seed).

Put `δ=2/α`, fix odd `B|gcd(C,V/α)` and allow every odd `b|V/(αB)` with

```
        L_b=(αmB+b)/k integral,       g_b=δ V L_b/B.
```

These are actual one-odd rows: use `a=αmB`, `R=V/(αBb)` and complementary slots `a p R L_b, b p R L_b`. For `α=1` both are even and U is odd. At `h=4C−1`, `p∤h`, require `p/V≡s=±1`, and `g_b≡τ_b=±1` for every used b. Consider **any** paying product

```
           (p/V) ∏ g_b^{f_b},            f_b∈ℤ,   Σ f_b=1.             (4)
```

For `k=1`, also allow the reciprocal orientation of the V factor: use `pV` as starter (`pV≡s mod h` in place of `p/V≡s`) and `Σ f_b=−1`. This is again a one-odd donor, with other slots `m(pV+1), mpV(pV+1)`. For both variants require sign minus and reduced numerator times denominator dividing `pC`. This includes the §1 criterion and drops both its interval and walk restrictions. Call b used only if its net exponent is nonzero. If **any** used `b≠B`, then

```
       k≤K₀,     h≤H₀,     m≤T₀,    every used b≤T₀,     V>X/(2T₀).
```

So a long alternating cancellation at polynomial auxiliary scales cannot be forced at arbitrary p. Almost everywhere it must be near the cheap end in *all* these coordinates despite the huge common V. This does not exclude short exits, the inherited equality `b=B`, or unbounded subpower chains. The upper count for locally clearable packets of `notes/z108/REFINE.md` §2 at `2fdf63b92` (conditional on Hu) would not force an edge or a cycle; here we instead control the coincidences required to clear the actual prime valuations.

**Counting convention.** All parameters are polynomial in X: `mV≤p+1` since `V≥2`, `k≤2m+1`. In dyadic boxes of product `O(X)` for `(m,b,B,R)` we may charge polynomial logarithms for the number of boxes. We use this elementary mean divisor lemma: over a box with integer variables of dyadic sizes ≤X, the sum of `τ(|F|)` over nonzero values of any fixed nonzero integral polynomial F is at most the product of the sizes times `log(2X)^{O_F(1)}`. The same holds for any fixed power of τ.

To see this, induct on the number of variables. In the largest variable of size D remove the content of the polynomial after specialization; the divisor function of that content is bounded by the sum of divisor functions on nonzero coefficients, handled by induction. Ignore the identically zero specialization. For the primitive part of degree ≤d (take `d≥1`) its absolute nonzero values n are at most `D^{O_F(1)}` for D≥2. Then `τ(n)^A ≪ ∑_{u|n,u≤D} τ(u)^{A'}` for fixed sufficiently large A′: discard the bounded number of primes >D, greedily group remaining prime factors into products ≤D, noting consecutive groups have product >D, and take the largest divisor count. The number of roots modulo `l^j` of a primitive polynomial is at most `d l^{j−⌈j/d⌉}`: otherwise interpolate at d+1 roots pairwise distinct modulo `l^⌈j/d⌉`, so each Lagrange denominator has l-valuation <j and all coefficients are divisible by l. Counting residue classes for u≤D and using CRT gives an Euler product bounded by `∏_{l≤D}(1+O_{A',d}(1/l))`, as required. Bounded boxes are harmless.

**First two switches.** Use any `b≠B`. Since `k|b−B` (automatic at `k=1`), `k>K₀` implies at least one of b,B exceeds K₀. Fix the others and list `k|2m+1`, costing a polynomial logarithm on average by the lemma. The large variable is in one class modulo k, saving `O(1/K₀)` including rounding. All these counts bound the projection to p since the tuple fixes p.

Next take `k≤K₀`. Write `τ=τ_b`, `ε=2m(1−τ)+τs`. The two signs imply

```
  h | E=(2m−s)V−k,         h | F=δ b+ε B,          V=α B b R.
```

Indeed multiply the second sign by k and substitute `k≡(2m−s)V`; V is a unit. F is nonzero by `b≠B` for α=2 and oddness for α=1. For `h>H₀` one of m,b,B is `≫√H₀`. Eliminate that variable to list h from a nonzero multiple independent of it:

|variable|multiple of h|congruence fixing variable|
|---|---|---|
|m|`V(δ b+s B)+(1−τ)kB`|E|
|b|`(2m−s)α B²R ε+δ k`|F|
|B|`(2m−s)α δ b²R+ε k`|F|

The first uses `VF−(1−τ)BE`. It is nonzero for α=1 by parity, for α=2 and `τ=1` by `b≠B`, and otherwise vanishing would require `k=(B−b)bR`, impossible by parity. The others are odd since m,B,b,R,k are odd. In the B row ε is a unit by F. Thus counting in the specified class saves `O(H₀^{-1/2})` including rounding. The lemma, including k as a box variable, costs only polynomial logarithms besides the extra `O(K₀)` choices of k. This finishes the two switches for (4).

**Reverse V seed.** At `k=1` with starter `pV`, only the large-h switch needs changing. Here `α=1`, `V=BbR`, all four variables m,B,b,R odd. We have

```
    h | E=2mV²−V−s,        h | F=2V(mB+b)−τB.
```

As before `V,B,b,R` are units modulo h. Assume `h>H₀` and again count boxes for these four parameters (m,B,b,R); there is no cost for k. Whenever `DV≡N mod h` with D,N independent of a variable among B,b,R, list h by the mean lemma on the resultant `2mN²−ND−sD²` if nonzero. The variable is in one class modulo `h/gcd(h,D)`.

1. For `m≥H₀^.05`, `VF−BE=2bV²+(1−τ)BV+sB` is odd and independent of m, and E fixes m. For `R≥H₀^.05` take `D=2(mB+b)`, `N=τB` by F; D is a unit modulo h and divisible by 4, so the resultant is 2 mod 4. In each case save `O(H₀^{−.05})` before logarithms.
2. Otherwise, when `b≥H₀^.15`, use `mBR F−E` to take `D=2m²B²R+1`, `N=τmB²R−s`. D is odd and N even, so the resultant is odd. Also `gcd(h,D)` divides `D−2mτN=1+2mτs`, of size `O(H₀^.05)`. Thus counting b saves `O(H₀^{−.15})`.
3. Otherwise set `J=2b²R−τ>0`. Then `F/B=2mBbR+J` is at least H₀, so `B≫H₀^.75`. Take `D=2m`, `N=−J`; in place of the resultant use `J²+J−2ms` by multiplying E by `2m`. If nonzero this saves `O(H₀^{−.75})` since `D≤2H₀^.05`. Even if zero we can exclude the case directly: `j=(2mBbR+J)/h` is positive, `h≡−1 mod B` gives `B|j+J`, and `h≥B` gives `j+J≤2mbR+2J≪H₀^.35`, a contradiction.

## 7. A large edge must share a large prime

We now have `B≤H₀`, `k≤K₀`. Consider any used b with `max(m,b)>T₀`. Put `N_b=αmB+b`. We have `N_b≤mV+V` since `αB b|V`. In fact `N_b<p`: for `m≥3` use `p≥2mV−2m−1` with `V≥6` when `α=2` (V=2 has no `b≠B`), or `p=2mV−1` for `α=1`. For `m=1` use `αB+b≤V+1`, `p≥2V−3` and `V≥b>T₀`. Each prime `l>Y` of `N_b` must divide some **different** `N_{b'}` with `b'|V`. Indeed it divides neither `2kBC` nor p, and after the exact V cancellation in (4) or its reverse V variant its valuation cannot be left over. Unlimited exponents make no difference.

We detail the exceptional costs. In the counts below summing k and B costs at most `K₀H₀`; we may drop any congruences not explicitly used. Polynomial logarithmic factors are harmless. Use the elementary smooth count

```
  #{n≤D : all prime factors ≤Y} ≪ D exp(−log D/log Y) (log Y)^O(1),
```

by Rankin with exponent `1−1/log Y` and Mertens. Thus if `M=max(m,b)>T₀`, the case `N_b` Y-smooth costs `O(X exp(−c' 𝓛^.3))`: in each box fix all but a largest of m,b, use injectivity in that variable and `N_b≪H₀M`. The same estimate removes smooth b when `b≥m`.

If `m≥b`, hold V fixed and choose `b,b'|V`, `b'≠b`. Then `l|b−b'`, giving `O(log X)` choices, and `l|N_b` fixes m modulo l. This saves `O(1/Y)` as m>T₀; the divisor choices cost only logarithms by the mean lemma on V.

If `b>m`, take a prime `P>Y` dividing b. Discard V divisible by a square of any prime >Y, costing `O(X log X/Y)` per k by summing `O(X/V)` over V. Also discard cases with `l|m`: then `l|b` and `l|V`, costing `O(X log X/Y)` per k by summing over `mV≤2X+1`. Write `V=P W`, `b=P u`, `u|W`. The other divisor is either `v|W`, or `P v` with `v|W`, `v≠u`. In the first case l divides `αmB+v`; in the second it divides `u−v`, since l does not divide `αmB`, so `l≠P`. In either case `l|αmB+Pu` fixes P in a single class modulo l. In boxes for `m,W,P` with product `O(X)`, the two divisor choices of W and the list of l's cost only logarithms on average. Counting all integers in place of primes P saves `O(1/Y)` since P>Y. This completes the theorem.

**Decision.** This is a restriction on where to look, not pointwise existence. The small box still grows, contains the planted examples, and cannot be thrown out by a fixed-class obstruction. The method does not handle different B's mixed in a single product, `pV` at arbitrary k, or every possible choice of anchor.
