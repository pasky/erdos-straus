# DONOR — forcing joint payment by a long alternating chain

## §0

```
Result: On constructed hard primes an actual jump from one common 2/p slot to a different static 4/p anchor requires all ≫log p/log log p supplied donors, even allowing arbitrary raw powers. Every charge used overspends by a common odd factor ≥p/(log p)^O(1); the product pays exactly.
Label: PROVED (elementary fixed-input criterion and necessity; construction rel. Linnik and PNT). CERTIFIED example (one Python engine, no independent replay). CONDITIONAL on Dickson: infinitely many misses of the starting rule.
Scope: A prescribed-p sufficient condition and prime families, not a prime-uniform supply theorem. Minimality is among the supplied donors for this anchor, and at any slot for this output; not over the whole 2/p population or for ES at p.
Review: none
Triage: METHOD-CX
STATUS delta: none
```

This changes **both** the source and the destination of `notes/z107/POTENTIAL.md` §§6–13. The overspend is not a binary or bounded-odd-parts assist, not a product of the two §13 chain rows, and not a budget for an individual charge. In fact every edge can need a *different* large odd factor in the cancellation. We derive the move directly from the 2/p rows, without a list of ES targets. §4 plants the incidence by choosing the input, not by solving it for arbitrary p.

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

**Alternating criterion (PROVED).** Seek any odd list of (1)'s, length r, with a chain of positive labels `q₀=1,q₁,…,q_{r−1},qᵣ=1` such that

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

Here e.g. `bᵢpRᵢLᵢ/U=pLᵢ/a`. The private prime of `V−1` kills its exponent. That of V makes the exponents on `2mV/p` and `p/V` equal, say j. The residual contribution ` (2m)^j ` requires row 0 if `j≠0`. Now the private prime of each b kills the corresponding exponent on `a/bᵢ`. Write `fᵢ` for that on `pLᵢ/a`. Private q primes force `fᵢ+f_{i+1}=0` for every i. Hence `fᵢ=σᵢ s` with `s=Σfᵢ`. The monomial equals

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

**CERTIFIED, one engine.** `scripts/z108_donor.py`, output `data/z108/donor/output.txt`, constructs a prime and eight donors by exact integer arithmetic with `k=6299`, `m=3149`, `h=59`, `B=3`, `t=5`, `d=1`, intermediate labels `709,827,1063,1181,1889,2243`. All eight are necessary by §2. The prime is `1 mod 840` and `1 mod 2^285`. The certificate `11^((p−1)/2)≡−1 mod p`, `2^285>√p`, proves primality: every prime divisor has order of 11 divisible by `2^285`. The script checks residual identities as rational sums, support stripping by repeated gcd, exact signed prices and (2) independently of enumeration of any ES triples; the outside prime of T is 107. The table prints residues after support stripping, not necessarily primes. Replay (Python stdlib, no independent check):

```
ulimit -v 900000
timeout 10 uv run --offline --no-project python -B scripts/z108_donor.py > /tmp/z108-donor.out
diff -u data/z108/donor/output.txt /tmp/z108-donor.out
```

**Adversary (PROVED elementary; CONDITIONAL on Dickson for infinitude).** If q, `q−2`, `p=2q−1` are prime with `q≡1 mod 840`, the entire §1 rule misses, *even allowing arbitrary odd lists and all B*. Example `q=7561`, `p=15121` checked by trial division. There are just two starts. At `m=q`, `V=2`, necessarily `B=b=L=1`, `h|3` but `p≠2 mod 3`. At `m=1`, `V=q+1`, `h|q−2` so `h=q−2`, and `B|gcd((q−1)/4,(q+1)/2)` implies `B=1`. Then `VL+1≡3L+1=b+3 mod h` is strictly between 0 and h in the latter representative, since `b≤(q+1)/2`. No edges. The three distinct linear forms at `q=840n+1` are admissible: at primes dividing 840 their values are units, elsewhere at most three classes are excluded. This does not exclude other donor populations, anchors or jumps.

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
