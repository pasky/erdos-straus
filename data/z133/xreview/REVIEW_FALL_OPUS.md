# Hostile cross-lab review (Opus) of z133 FALL at `6ed2c7229`

Target: `git show 6ed2c7229:notes/z133/FALL.md` (the only file in `64dabdfcc..6ed2c7229`; no scripts or data committed).
Reviewer: Opus, independent of the Astra author. Internal review only; not a referee report.

## Verdict: **ACCEPT-WITH-FIXES**. Triage BARRIER-SCOPED agreed; STATUS delta none agreed.

I found no substantive error. I checked §1, the pointwise transfers in §2 and the payment and lock construction line by
line, and checked them by machine (below). I checked the seven-row mass estimates of §3 at careful-sketch level. I checked §4 at
interface and exponent level against z78 §6.2 and z79 §§8–9.2: I verified the new ingredients (preload, majorant `A₊`,
the split (2), the Bonferroni factor, terminal primes and squarefree tail) but did not re-prove the imported machinery.
The required fixes concern form, the description of the controls, and the scoping of one control. No CLAIMED proof of ES, and no major flaw.

## 1. Line-by-line checks (what holds)

**§1 chart.** I checked by hand that the I identities (`kλ=b+pah²`, `nk=1+4Ga²h²`, `nb=λ+ah²`, `4Gaλ=np+1`) and the II identities
(`kλ=b+ah²`, `nk=p+4Ga²h²`, `n=4Gaλ−1`) follow from `x=Gab`, `4x=p+k`, `(k,px)=1`. All seven rows are consequences, and I3 follows from I2
via `p≡4Gab (k)`. All are unit classes for genuine lifts (for example in II2, `(n,h)>1` would force a prime factor of n to divide p). For `h=1` the rows match z78
§6 exactly (Type I map `a,b,G,n,k,λ ↔ a,c,d,e,f,b`; the note omits `λ↔b`). **Square safety:** I rederived the lemma
(`(−r/s)=(s/r)` for `r≡3 (4)`; `r≡7 (8)` at 2) and all seven contradictions. I1/I3/II3 use `(G/k)=1` versus `(−G/k)=1`. I2/II1 use `(ab/k)=±1`. I4 uses
`(aλ/n)=−1` and II2 uses `(G/n)=1`, so `(p/n)=−1`.

**§2 pointwise transfers.** Each of the following is correct:
- χ(n)=−1 for every II complementary n.
- `n | h²+4Gpλ²`.
- The BACKBANK sign `χ(q)=(−g/q)` and the value `(−4g/·)=−1` at `−1` and at `−p` when χ(g)=1.
- The RELABEL and cancelled variants (`4gp+y²`, `4p+y`, both of the form `As²p+Bt²` with `ABst≤R`).
- The second branch `(q/k)=χ(q)`, including `q=2` via `k≡7 (8)`.
- The general `k=Bt²` claim that every lift needs `χ(G)=χ(x/G)=−1`, hence negative primes above F in both factors, distinct by the squarefree tail.

The payment algebra checks out: `j=(n+1)/b`, `4|j` from `n≡−1 (4b)`, `H=gzj`, `k₁,x₁=HV₁,(b,V₁)=1`, `a=zj`, `h=b`, `λ=1`;
`k₂,x₂=gzV`, `nV=pj+z`, `k₂j=V+z`, `4|V`, `G′=16g`, `u′=z/4`, credit `b`, debt 1, `λ=j/4`; and the explicit
`4/p=1/(gzV)+1/(pH)+1/(pgVj)`. The CHARGE §3 lock hypotheses hold at both `k₁` (`R=gU²`, `U=zjb`, `D=zj`, `W=b`) and `k₀` (`g=1`,
`D=(H,x₀)=1` from `t₀≡1` modulo the odd part of H and `t₀≡3 (8)` with `16|H`). Condition (2) holds since every quantity except k is `p^{o(1)}`.
The path claim is consistent with item 1: every period of the exhibited `h≤R` lifts at `k₁,k₂` is at least n, which exceeds F.

**§3 masses.** I1 uses the `u=ah` merge: `∑_{h|u,h≤R₀}1/a≤R₀d₀(u)/u`. The `d₀` moments are `l^{1+o(1)}` because `log R₀=O(log l)`, and the
Hölder exponents are correct. I2/II3/II2 use `R₀τ₃` and give `R₀l³`. For I3 I rechecked the root count `∏(1+χ_G(q))` and the L-average `∑_{G∼D}L(σ,χ_G)≪D`:
the tail is `O(1)` because partial sums are bounded by `4G≪D`; square v contribute `O(D)`; nonsquare odd v give `|∑_Gχ_G(v)|≤v`; even v give 0. For
I4/II1, linearity, at most one root and `(y,h)=1` hold, and the Landreau-type block argument holds. The extra prime atoms, `O(R₀log³R₀)` per q, are cleared by stepping at
`q≤Y` (square first digit) and are `≪R₀/Y` per prime above Y. All seven rows are covered.

**§4.** I checked the following:
- `A₊=(1−∑I_ju_j)²` is a pointwise majorant: `A₊−A=(∑_jI_j(G_j−u_j))²`. Its excess mean is at most `n₀∑P(I_j)2^{−τ/(2l)}`, using z79 (6)'s conditional
  L² truncation bound (better than z79's `n₀²`), and its level is no larger.
- The split (2) is valid pointwise (`A₋≤A≤A₊`, `0≤B₋≤B≤B₊`). Its means give at least .97 and at most 1.03 in units of `δ𝔼B`, with `𝔼|A₋|≤δ+δ/100`.
- The Bonferroni bound `(eΛ/(J+1))^{J+1}≪e^{−2Λ}/100` holds.
- The exponents: `log D≪l(l+S)=W^{a+4c+o(1)}`, B-level `W^{a+r+o(1)}`, `log Q′=o(W)`, `M≥e^{−o(W)}`.
- The transfer needs only the coefficient supremum O(M). There is no imprimitive correction on the bump because all cell primes are below X.
- The squarefree tail: for `F<q≤U^{1/4}`, `O(MX/φ(q²))` summed against `1/F`; above `U^{1/4}`, `O(X/q²+1)` with the coefficients below q.
- The terminal primes: Siegel–Walfisz with moduli `≤4R₀=(log F)^{a/r}`; Linnik with `t₀∈(r₀−i)+r₀ℤ`, so `t₀>2F`, distinct and `log t₀≪log F`. The
  digit avoiding `q²` has fewer than q forbidden values.
- `R₀=W^a≥L^α` and `T≥exp(L^κ)` via `(CW log W+2)^c`.

Consistency check: α→0 recovers exactly z78 G / z79 F's κ<1/4. The level `R₀l⁴` agrees with z78's method ceiling
(`log D≫L⁴/log L` for II2 alone), scaled by the R₀ debts.

## 2. Independent replays (scratch `mktemp -d`, `ulimit -v 2000000`, `uv run --offline --no-project --with sympy`, each <60 s)

1. **§1 controls.** I enumerated `3≤k<p` direct, `G|x`, `a|x/G`, `h≤12`, `(b,h)=1`, both T, asserting every identity, every row congruence, `(λ,h)=(k,h)=1`,
   χ(n)=−1 and `n|h²+4Gpλ²`. Counts by p: 409: 91/178; 2521: 129/186; 3361: 179/216; 15121: 368/448; 30241: 426/554. Total
   **1,193 I / 1,582 II, exactly the note's numbers**, but only after skipping **8401=31·271** (composite; my run hit a failed assertion
   there). Square safety: I tested **3,937 atoms with m<p by direct factorisation; none is a unit square.**
2. **§2 sign transfers.** I used 40 primes `p≡1 (840)` near 1.7·10⁶. The `k=Bt²` claim (χ(B)=1, `B<60`, `t≤5`, `h<40`) held on 63,416 lifts, with 0 violations
   of χ(G)=χ(x/G)=−1. The BACKBANK `χ(q)=(−g/q)` held on 5,387 prime factors, and the second branch `(q/k)=χ(q)` on 6,479; 0 violations in both.
3. **Toy rows.** I verified all four `(p,g,z,n)` rows: primality, `n≡−1 (4b)`, both levels, `4|V`, and the Egyptian identity. **New:** CHARGE (2) fails at all
   four rows, and brute-force minimum debt at `k₁` is **below b at two rows**: a Type I debt 7 (`G=170,d=2716`) at row 2 (b=64), and a Type II debt
   107 (`G=6945,d=1456`) at row 4 (b=112). This is not a counterexample, since (2) is the lock's hypothesis. But the rows must not be read as lock examples.
4. **End-to-end chain inside the lock range.** I took `g=1,z=4,b=16,n=127,H=32,t₀=131`, with p≡1 (840), p≡−64 (127), p≡−4096 (131), and the first prime
   above 10²³ in that class: `p=100000000000000370143441`. CHARGE (2) holds at both `k₀,k₁`. Brute force over all `G|x`, `d|x/G` and both T found
   **no debt <32 at k₀, no debt <16 at k₁, and debt 1 at k₂**. So the strict path `(1,32)→(32,16)→(16,1)` is confirmed at an actual prime. The
   script follows:
```
from sympy import divisors,isprime; from sympy.ntheory.modular import crt; from math import gcd
g,z,n,t0=1,4,127,131; b=4*g*z; H=(n+1)//4
r,M=crt([840,n,t0],[1,(-4*g*z*z)%n,(-4*H*H)%t0]); r,M=int(r),int(M); p=r+M*(10**23//M)
while not isprime(p): p+=M
def md(k,x,hm):
  for h in range(1,hm):
    for G in divisors(x):
      for d in divisors(x//G):
        if (1+4*G*d*d*h*h)%k==0 or (p+4*G*d*d*h*h)%k==0: return h
k0=(p+4*H*H)//t0; k1=(p+4*H*H*b*b//g)//n; k2=(p+4*g*z*z)//n
print(p, md(k0,(p+k0)//4,H), md(k1,(p+k1)//4,b), md(k2,(p+k2)//4,2))   # -> None None 1
```

## 3. Stress points and challenges (none fatal)

- **Transferred inputs carry the theorem.** These are ET Prop 1.4 in the dyadic form of z78 §6.2, z79 §9.1's late-load regrouping and §9.2's energy inequality, and the
  §8 clean-scale lemma. I did not re-prove them. The new uses are within their stated hypotheses: unit atoms, fewer than `T²` of them, safe at squares, and polylog high
  moments with `C₀` independent of K once `a/c` is fixed. One point needs a sentence: `C₀` now depends on `a/c`, because `N_m²∼R₀²=l^{2a/c}`. This
  is harmless because K is chosen after C₀, but the note says only "fixed C₀ independent of K".
- **Lock range.** CHARGE §3 is asymptotic. Replay 3 shows that failure of (2) is not academic at 10⁹. The note's §2 sentence "Thus b is the
  unrestricted minimum…" is correct only under its stated `p^{o(1)}` sizes, so the controls paragraph must say so.
- **Quantifier over (g,z).** One b can have several decompositions `b=4gz`. Item 3 and §4 prescribe one n per **pair** (g,z) (the count
  `O(R₀log R₀)` agrees with this). State it.
- **"First loss … when h≤R".** χ(n)=−1 holds for every h. Only the item-1 and item-2 consequences need `h≤R`, respectively `4Gλh≤R`. At CUT (2) the
  conclusion applies only when `4gb≤R`, far below CUT's own scales. "At this smaller scale" should say this explicitly.
- **ρ<κ clause.** The words "use ρ=κ for the whole statement" read as if the hypothesis changed. In fact `F=T≥exp(L^κ)≥exp(L^ρ)` and `α+κ<1` follow from `α+4κ<1`. Say so.
- **Novelty.** At α→0 there is nothing new beyond z78 G / z79 F. The gain is the uniformity in debts up to `L^α`, the simultaneous small-support sign
  obstruction, and the planted positive control at the same p. The §0 wording is consistent with that. No priority claim is made, which is correct.

## 4. Required fixes by location

1. **§2 "Small controls".** Replace "the primes from 409,2521,3361,8401,15121,30241" with "p=409,2521,3361,15121,30241 (8401=31·271 excluded;
   409≢1 mod 840, used for the algebra only)". Commit the enumeration as `scripts/z133_fall_controls.py` with output in `data/z133/`, or label it
   explicitly non-replayable (AGENTS §2: scripts and data go in the repo).
2. **§2 "Small controls".** State that the four rows lie **outside** CHARGE (2), and that at rows 2 and 4 the true minimum debt at `k₁` is 7 and 107, below b.
   Optionally add the replay-4 prime as an in-range lock and chain control.
3. **§0 Result/Scope.** Add file pointers or one-line definitions for "BACKBANK", "RELABEL test", "standard branch" and "second slot". The note
   currently does not define them.
4. **§1 notation.** T is used both for `1/p` (type) and for the threshold, and n for three objects. Rename the type parameter (for example `ϑ∈{1,p}`). Add the missing
   `λ↔b` to the z78 Type I correspondence.
5. **Theorem.** Quantify item 3 and §4 over pairs (g,z). Clarify the ρ<κ clause as above.
6. **§2 "First loss".** Drop "when h≤R" from the χ(n)=−1 sentence. Make clear that the CUT (2) remark applies only when `4gb≤R`.
7. **§4.** Note that C₀ depends on `a/c` (through `R₀²`) and that K is chosen afterwards.
8. **§0 Label (optional).** Split it: §1, the §2 pointwise transfers and the payment/lock are elementary PROVED (the lock rel. CHARGE §3); the Theorem is PROVED rel. the
   listed analytic inputs.

## 5. Triage

BARRIER-SCOPED: a single FRONTIER §6 line, merged with the seven-chart/short-period line if that has the same root cause (square-safe atom
avoidance plus a planted terminal label). No STATUS change: this is a method obstruction at selected soluble primes, with no statement about ES or a minimum.

## 6. Not checked

- I did not independently re-prove ET Prop 1.4, z79 §9.1–9.2 or §8 (4), Siegel–Walfisz, Linnik, or Landau–Page/Montgomery density.
- I did not check z131 SMALL §3 (7) or the z132 HINGE §6 and FORCE §4 comparisons beyond the cited formulas.
- I made no numerical test of any asymptotic range or of the existence of the sieve fibre.
- I made no priority/literature audit.
