# Hostile cross-lab review — z136 CLIMB (`notes/z136/CLIMB.md` @ `796836a1a`)

Reviewer: Opus (Claude), side agent z136-rclimb. Author lab: Astra (GPT). Scope reviewed: the single file changed in
`fe0055107..796836a1a` (`notes/z136/CLIMB.md`, 159 lines; no scripts or data were added by the lane). Context read:
ALLOY §§0–2, HELIX §§0,2, RANKS §0, OFFSET §0 (z135).

## Verdict

**ACCEPT-WITH-FIXES.** Triage **METHOD-CX / BARRIER-SCOPED** confirmed; **STATUS delta: none** confirmed. No CLAIMED
proof of ES, no major flaw found. Every deduction in §§1–5 was checked line by line by hand; §6 was checked structurally
(all congruence bookkeeping and all BV/PNT moduli ranges; constants not tracked). The fixes below are form/scope fixes;
none changes a statement.

## 1. What the note claims (restated)

For a primitive Type I triple `Aat, Abt, pAab` (`a+b=Rt`, `4Aab=pR+1`), on each of the three first slots
(Y: L=R, Z=Aab; X: L=K=(4Aa²+1)/R, Z=Apat; extended X: L=H=(4Ab²+1)/R>p, Z=Apbt) the "opposite-ratio" method asks
for positive rationals g, M with `r=gu, s=gv`, `r²≡−M (L)` and `B(M)·lcm(B(r),B(s)) | Z`, where u/v is the triple's
reduced target ratio.

* §1: exact inversion of this to `C d² ≡ uv (L)`, `B(M)B(c) | A·gcd(d,uv/d)` and the per-prime range table for `j=ν(C)`.
* §2: exact criteria for three identity branches on Y (`g²=4AM` iff `4|A`; `Cd²=ab` iff primes with `ν_q(ab)=1` divide A;
  `Cd²=4Ab⁴` iff `b²|A` and (`2|a` or `4b²|A`)).
* §3: the 2521 triple `(658, 14946, 131876031)` is not recovered on any of the three slots.
* §§4–6 (rel. PNT in fixed APs, Bombieri–Vinogradov, divisor bound): for density-one `p≡1 (8)` there are ≥ w(p)
  (`w=o(log log p)`) triples whose whole X row at K has no funded nonunit root, whose whole Y row at R has only
  `(2a,1/A)` and its reciprocal, and on whose extended slot H the target pair is impossible.

## 2. Line-by-line audit of the deductions

**§1 table and converse.** Checked: `4/p−1/(pAab)=R/(Aab)`, `4/p−1/(Aat)=K/(pAat)`, the H analogue; `K=4Aat−p=(4Aa²+1)/R`
and `K<p<H` iff `b>a`. In all three rows `Z=A·uv` (so the converse's `A=Z/(uv)` coincides with the gcd A). Units at L:
`(R,Aab)=1` from `4Aab≡1`; `(K,p)=1` since `K<p`; `(K,t)=1` since a common prime would divide p; `p∤H` since
`p∤Abt`. OK.

**Exact inverse (3).** Per prime with `γ=ν(g)`, `n=ν(uv)`: `ν(lcm(B(r),B(s)))=max(|γ|,|γ+n|)`; with `k=clamp(−γ,0,n)`,
`h=γ+k` this equals `n−min(k,n−k)+|h|`, so the budget is `|m|+|h| ≤ α+min(k,n−k)`, exactly `B(M)B(c) | A gcd(d,uv/d)`.
Congruence: `c²u²/d² ≡ −M ⇔ Cd² ≡ −u² ≡ uv`. Disjointness criterion `|m|+2|h|>α`: correct. The four j-ranges, the
endpoint parametrisation `h=−j−α, m=−2α−j` and the squarefree/prime-A consequence `C=A^j, |j|≤2`: all correct.

*Remark (not an error):* `B(M)lcm(B(r),B(s)) | Z` does **not** imply `uv | Z` (e.g. u=4, v=1, g=1/2). The "Actual exit"
correctly says "paying its reduced ratio"; in §1 `uv|Z` holds automatically because the target is the given triple's.
Fix F5 asks to say this once.

**§2 bullet 1 (`g²=4AM` ⇔ `4|A`).** `4ACd²=1` forces `j=−ν(4)−α−2k`; against the table only `k=0` survives and needs
`ν(4)≤α`. Converse `g=4, M=4/A`: `B(M)=A/4`, `lcm(4a,4b)=4ab`, total `Aab` ✓; product of all three costs `4Aab` ✓.
All identity choices: with `d=1`, negative h overspends when n=0, and `|2h−ν(4)−α|+h≤α ⇔ ν(4)≤h≤(2α+ν(4))/3`,
i.e. `g=4z`, `z³|(A/4)²` ✓. Overlap at 2 in every case ✓ (both sub-cases of the absolute value give `>α`).
"Reserve not paying on its own" criterion (`R∤A+4` or a prime `q²|A/4` with `q²≢1 (R)`): checked both directions ✓.
Division of (1) by 4 gives a Type I 16/p solution and conversely multiplying by 4 gives `4|A` (A is the full gcd
because `(t,ab)=1`) ✓. `R≤4Aa²+1≤p²+1` ✓ (trivial).
*HELIX comparison:* HELIX §2 (3) is stated for integral roots dividing D and `M|N`; CLIMB's rational criterion does not
contradict it and no master file quotes HELIX's `A=4c²M³` surface (`git grep` on STATUS/FRONTIER/WAVES). No erratum
owed. Note CLIMB does **not** prove a rational analogue of HELIX's *forcing* statement (that large-R pairs must be
identities); its §2 is a classification of identities only, which the note says.

**§2 bullet 2 (`Cd²=ab`).** n=1: either endpoint needs α≥1; n≥2: `k=⌊n/2⌋` interior admits j∈{0,1} ✓. With `B(M)ab|N`,
parity of m=n−2k+2h gives `sf(ab)|A` and `c=1` suffices ✓.

**§2 bullet 3 (`Cd²=4Ab⁴`).** `4Ab²≡−1 (R)` from `4Aab≡1, a≡−b`; so `4Ab⁴≡−b²≡ab` ✓. Primes of b force `k=n`,
`α≥ν(4)+2n`; outside ab `α≥ν(4)`; at 2|a use k=1 ✓. Explicit `g=1/(2b³), M=A/b²` (a even) and `g=1/(4b³), M=A/(4b²)`
(a odd, either parity of b): verified `g²≡4AM` via `16A²b⁴=(4Ab²)²≡1` and the budget equals `Aab` ✓. Genuine overlap
at b: `α+3n>α+n` ✓.

**§3 (2521 countertest).** Reduction (4): on Y `d=d₀y` gives `A^j y²≡−(a/d₀)²`; on X the inversion
`(d,C)→(uv/d,1/C)` preserves the solution set (the budget and the j-range are symmetric), so WLOG `p|d`, and
`pa≡−t (K)` gives `A^j y²≡−(a/d₀)²` ✓; H likewise with `pb≡−t (H)` ✓. Composite K, H are fine because a nonzero
product mod L excludes every factor ≡0 mod L.

**§4 extended X (parity argument).** `H=4ARt²−8Aat+K` ✓. Sharper than (6): `b²/H=R/(4A)−1/(4AH)` exactly, and
`t²/H=(1+O(a/(Rt)))/(4AR)`, so the error is `O(A/t)` (note's `O(A³/t)` is safe). "One of r₀,e ≤A²" (else sum `<1≤ℓ`
using `R≤A^.21`, `t≥A^99`) ✓; distance `≥1/(4A⁶)` (denominators ≤`4A^5.21`) ✓; other variable `>A⁶` gives `O(A^−10)`
✓; exactness with common denominator `≤4A^25.21` ✓; `Pe²+QR²r₀²≡e²+1≢0 (4)` because `P,Q≡1 (4)` (A≡1 (4)) and `r₀|t`
odd ✓. Also handles composite b (any `h|b`) ✓.

**§5 Y.** Digit uniqueness on a squarefree budget (`ρ,m` with `|ρ|+|m|≤1` ↔ `2ρ−m∈[−2,2]`) ✓. (8) derived from
`Z_h≡−a/∏_{l≠h}Z_l` and `A≡−1/(4a²)` ✓. Clearing: constants `2⁴·11⁸` and `∏Z_l^{|l−h|}<R^.16` ✓; the sign forces
exact equality `N=D` (the `+` sign would give `0<N+D<R`) and `j+h` odd ✓. Unique factorisation with the separate `2^{−2j}`
and 2∈Z_z: `z=2j+h`, `i=2j−h` in both sub-cases z=h and z≠h ✓. Digit enumeration: only `j=0,h=±1` (W=(a/b)^{±1}, unit
root) and `j=±1,h=0` (W=(A(2a)²)^{±1}, root 2a or 1/(2a)) ✓; `j=±2` impossible ✓. Unit root needs `M≡−1`, and
`1/A≡−4a²≢−1` once `R∤483=3·7·23` ✓. Non-equality case: ≤4 classes for `Z_l` (exponent `0<|l−h|≤4`, R prime);
reciprocal sum `≪R^{−.01}+log X/R` ✓; `Z_h≥b^{1/5}>R` so the `+1` is absorbed ✓; harmonic sums give (7) ✓.

**§5 X.** `pa≡−t`, `4Aa²≡−1 (K)` ✓; displayed congruence ✓; equality case forces `j=0` (2∉Z), `i=k`, k odd, all of t in
group `−k`: W=(pa/t)^{±1}, r=1 ✓. Non-equality: `≤4^{ω(K)}` classes (K odd) ✓. *Gap in exposition:* the step
`K^{o(1)}(T/(Kv)+1) ≪ K^{−.01+o(1)}T/v` needs `v≤TK^{−.01}`, which holds because the group is `≥K^.01` (fix F6).

**Consequences.** With the only funded nonunit Y roots at reserves `1/A` and `A` (neither ≡−1), no two funded roots
share a reserve with `r≡−s`; on X only unit roots exist. So both whole shifts (not just the target) carry no opposite
pair; the extended slot only excludes the target ratio. The note's wording matches this.

**§6.** Checked: mod 16a² choice of R is a unit ≡7 (8) (`485/(44t₀−p₀)≡5·3`), forces `t≡t₀ (4a)`, `2∥b`, `11∤tb`
(`b≡R≢0 (11)`); at other `q≤D`: `K≡0`, `t≡−ap₀`, `b≡−2a`, so `q∤tb` ✓; hit condition `p≡−1/R (A)` with `K≡1/R (A)`
makes `4Aa|p+K` ✓. Moduli: BR≤BY^.2, BA≤BX^.01, BAA′≤BX^.02, BAq²≤BX^.01(log X)^6, all far below `X^{1/2−ε}` ✓.
Bounded multiplicities ✓; same-A different-R hits are disjoint (R<A) ✓; mean μ, variance ≤μ+o(1), Chebyshev ✓;
small-q loss `2μΣ_{q>D}1/φ(q²)≪μ/D`, Markov `O(1/D)` with absolute constant ✓; large-q, `A|tb` and (7) losses are
`o(μX/log X)` (the `√(RT)` term sums to `X^{.5+.0061}`) ✓; squarefreeness of `Aabt` and `(t,b)=(a,b)=1` covered ✓;
`μ≍_D log log X` ✓. Diagonal in D gives density one ✓. Not checked: explicit constants and log powers.

**Screens.** F1: for `p=m²`, `(q/R)=(−R/q)=+1` at every odd `q|N` because `R≡3 (4)` is forced, and `(2/R)=1` when `2|N`
(R≡7 (8)); `r²≡−M` needs `(M/R)=(−1/R)=−1` ✓ (Y row only; note says scaled solutions not addressed). F2: 16/p ⇒ 8/p by
doubling denominators ✓; **replayed: 8/241 and 8/131 have no representation 1/x+1/y+1/z at all** (also 16/241), while
4/241 has 8 ✓. F3/F4 fine.

## 3. Independent replays (EVIDENCE; scratch `mktemp -d`, uv + sympy, `ulimit -v 2000000`, each <25 s)

1. §3 numbers: R=83, K=111=3·37, H=57263=173·331, `4Aab=pR+1`; products exactly `18,4,37,65,74 / 16,78,82,90,4 /
   15751,26013,29975,5102,19342` ✓.
2. **Direct brute force of (2)** on the 2521 triple (enumerating all per-prime `(ν(g),ν(M))` satisfying the lcm budget,
   independent of the (3)/(4) reduction): zero solutions on Y, X and H ✓.
3. §2 identity criteria vs. exact brute force over g (M determined by the identity): all 140 primitive Type I triples
   (a<b) at the 17 primes `p≡1 (8)` below 420 — 0 mismatches for bullet 1 (18 positives), bullet 2 (14), bullet 2 with
   `B(M)ab|N` (12), bullet 3 b-version (0 positives — weakly tested) and arms-exchanged a-version (31 positives).
4. §§4–5 algebra on 12 random instances of the §4 shape (a=11, A≡1 (4) prime ~10⁶, R≡7 (8) prime | 484A+1, R,K≥3000,
   t odd, Aabt squarefree, p prime) — far below the asymptotic ranges (t≥A^99 not met): the four predicted Y words and
   two predicted X words always present; 7/12 instances have **exactly** the predicted words on both rows, the rest have
   a few extras (as expected for small R, K); the H test (4) had no solution in all 12 (and in 8 smaller instances).

## 4. Required fixes (by location)

* **F1 §0 Review:** replace "none" by a pointer to this file; record coverage (hand audit §§1–5, structural §6).
* **F2 §0 Result:** AGENTS asks for one sentence; move the second and third sentences to Scope. Label in standard form,
  e.g. "PROVED (§§1–3 elementary; §§4–6 rel. PNT in fixed APs, Bombieri–Vinogradov, divisor bound)".
* **F3 §0 Scope / §4:** say explicitly that the theorem's first two bullets kill the **whole** X shift at K and Y shift at R
  (any target), while the third excludes only the triple's own target on H; and that the method at other labels/triples
  at the same primes is untouched (already partly said).
* **F4 Overlap/priority:** cite RANKS §0 / ALLOY §§3–4 / OFFSET §1, which already give almost-all-p exclusions on X and Y
  at all large R for (disjoint or mixed) pairs; state what CLIMB adds (overlap with unit roots and arbitrary rational
  sharing, the triple's own paying labels, the out-of-range slot H, and the exact rational identity criterion of §2).
  Not checked by this reviewer whether RANKS's X statement already implies §4 bullet 1 for almost all p.
* **F5 §1:** note that the lcm budget alone does not imply `uv|Z`; the exit needs it separately (here automatic).
* **F6 §5 X:** add "since the group is ≥K^.01, v≤TK^{−.01}, absorbing the +1".
* **F7 notation:** h is used for three different objects (§1 valuation of c, §3/(4) divisor of f, §5 largest digit); Y is
  both the row and the §6 dyad scale; B is both the cost function and the §6 modulus; H both a label and HELIX; N is
  used in F1 before its §2 definition; D in §3 and §6. Rename at least the §6 Y and B and the §5 h.
* **F8 §6:** state that the implied constant in `μ≍_D log log X` decays like `φ(B)^{−2}` as D grows — this is why only
  `w=o(log log p)` is claimed.
* **F9 F2 screen:** say "8/241 (and 8/131) have no three-term representation at all" (replayed here), which is what
  makes 4|A impossible at 241.

## 5. Triage and propagation

METHOD-CX / BARRIER-SCOPED: one WAVES clause; at most a merged clause in the FRONTIER §7 "Which root supply?" item
(rational identity costs `4|A`, i.e. a 16/p Type I solution; whole X/Y shifts of genuine Type I labels can be dead at
density-one primes). No STATUS change. No master-file correction owed (HELIX's integral statement is not contradicted).

## 6. Not checked

Explicit constants/log powers in (7) and §6; the claimed `exp(.05√log p)` onset beyond the inequality chain; priority
(literature on Type I parametrisations and "dead" shifts); whether RANKS/ALLOY already imply part of §4; any Lean
formalisation (none exists); ALLOY/HELIX/OFFSET themselves beyond the interfaces quoted.
