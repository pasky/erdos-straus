# REVIEW_SEED_OPUSC: hostile cross-model review of z126 SEED §7 (Theorem F) at `2a845cae2`

Reviewer: Claude Opus (side agent z126-rseedc). The note was written by Astra. The pin is `2a845cae2:notes/z126/SEED.md`.
`git diff 6b43c64b7..2a845cae2` touches only that note: §0 Result and Label (one sentence each), the new §7, and one phrase in
"What this does not exclude". No scripts or data were committed. Earlier reviews of the `6b43c64b7` pin:
`REVIEW_SEED_OPUS.md` (§§1–4) and `REVIEW_SEED_OPUSB.md` (§§5–6). Their fixes are **not** applied at this pin; see §4 for how
they carry over to §7.

## 1. Verdict

**ACCEPT-WITH-FIXES** for §7 and the changed §0 lines. I found no mathematical error. Every step of the proof of Theorem F
checks out line by line (§2). The fixes concern scope wording, effectivity, a missing screen line and attribution (§4).

* **No CLAIMED proof of ES.** No major flaw. Nothing to escalate.
* **Triage BARRIER-SCOPED / METHOD-CX is correct.** Theorem F is the unpaid, two-channel, density analogue of HSUPPLY §3. It
  rules out "repair inside the real field" strategies on a positive-density (ineffective) set. Merge it into the FRONTIER §6
  line for same-trace/field isolation (OFFAXIS §3, HSUPPLY §3, MINWIND §7); do not add a separate line.
* **STATUS delta `none`** is right.

## 2. Line-by-line check of §7

**Unit group and the power structure (proof, first paragraph).**
* The set {`u+v√R>0`, u odd, v even, norm 1} is closed under products: `u₁u₂+Rv₁v₂` is odd and `u₁v₂+u₂v₁` is even. It is
  closed under conjugation, and it is discrete. So it is cyclic, as HSUPPLY §3 "Period comparison" says (citation verified).
* Each member above 1 is `λ_m` with `m=(u+1)/2`, since `m(m−1)=(u²−1)/4=R(v/2)²`. Because `u≥3`, `m≥2`.
* Taking square roots, `√λ_N=√N+√(N−1)`, and `√N−√(N−1)` is its inverse. This gives the displayed `2√N` formula.
* For even j the right side is an integer, so N would be a square. N is excluded from being a square because `K≥2` is
  squarefree.
* For odd j, `N=m·Q_j(m)²`, where `Q_j=cosh(jt)/cosh t` satisfies `Q₃=4m−3` and `Q_{j+2}=2(2m−1)Q_j−Q_{j−2}`. Hence m and N
  have the same kernel, `m=Kb²` and `s=bQ_j`.
* `Q_j` is increasing in j, and `4Kb²−3≥Kb²`. So `s≥b(4m−3)≥Kb³` ✓.
* `Q₅=16m²−20m+5`, which gives `s≫bm²=K²b⁵` ✓.
* `O(log Y)` exponents j occur per m ✓.

**Inverse channel.**
* `F≥1` gives `h≤4Kx²+r²`. With `Knxr<p` we have `x,r<p/(Kn)`, so `h≤(4K+1)(p/Kn)²≪X²/(Kn²)` and `Ksn=Kn²h≪X²` ✓.
* With `s≥Kb³` this gives `K²b³n≪X²` ✓.
* The remark that "`Kb^{3/2}≪X` alone costs order X" is correct (`Σ_b X b^{−3/2}`). This is why (10) is needed.
* (10): we have `4Kb²−3 | s=nh` and `h | 4Kx²+r²`, so `4Kb²−3 | n(4Kx²+r²)`. Multiplying by `b²` and using `4Kb²≡3` gives
  `4Kb²−3 | n(3x²+b²r²)`. The step is valid, but it silently multiplies by `b²` (fix F4).
* `j≥5`: `K³b⁵≪X²` leaves `Σ_b (X²/b⁵)^{1/3}≪X^{2/3}` pairs `(K,b)`. Splittings cost `τ(s)` with `s≪X²`, and boxes and root
  classes cost `X^{o(1)}` ✓.
* Cubic with `K≤X^{.8}`: `Σ_{K≤X^{.8}} X^{2/3}K^{−2/3}≍X^{2/3+4/15}=X^{14/15}`, which is below `X^{.998}` ✓.
* Cubic with `K>X^{.8}`: `b≪X^{2/15}`, and `nxr<2X/K<2X^{.2}`. The quantity `n(3x²+b²r²)` is a positive integer of size
  `X^{O(1)}`, so `4Kb²−3` is one of its `X^{o(1)}` divisors. This leaves `X^{1/3+o(1)}` tuples `(K,b,n,x,r)`, and each fixes h
  and hence at most one p. This bounds the whole `K>X^{.8}` cubic contribution, not only the unit error. The note's sentence
  is correct but undersells it.
* §3's per-box bound (6) and §4's sieve apply unchanged, because they concern any single reduced packet ✓.

**Direct channel.**
* The parametrization agrees with MINWIND §6 (6) after the §7.1 squarefree normalization: `L=CD=K`, `g=s`. The expansion
  `p=4Ksxr−4Cx²−Dr²` checks (verified).
* `(K/p)=−1`:
  * `G=4Cx²+Dr²>0` and `G≡−p (mod 4K)`.
  * G is prime to `2Kxr`: r and D are odd, and every common prime of `C` and `r`, of `D` and `x`, or of `x` and `r` would divide
    `p>gKxr`.
  * `CD r²≡−4C²x²` gives `−K≡(2Cx/r)² (mod G)`.
  * `G≡D≡3 (mod 4)`.
  * Hence `(K/G)=−1`, and the even character `(K/·)` mod `4K` transports this to p ✓.
* Box sizes: `p>gKxr` (MINWIND reduction), and `p≤2μαβ=4Ksxr` gives the lower side. The ratio range `[1/(2sC), sD/2]` ✓.
* "No +1" per box is correct: in a dyadic box with `T,R≥1` the count is at most `4TR≤8X/(Ks)`.
* The perimeter is `≪√(X/(Ks)·Ks)=√X`, within the `X^{.505}` used by §4 ✓.
* The form `[−4C,4Ks,−D]` is primitive, since `(4C,D)=1`. Its discriminant is `16K²s²−16CD=16K(N−1)` ✓. So §4's local
  densities hold verbatim.

**Main summations.**
* Over j the sum is geometric, because `s=bQ_j` grows like `λ_m^{(j−1)/2}`.
* Then `Σ_{K≥B,b} (K²b³)^{−t+δ}≪B^{1−2t+2δ}` for `t>1/2` ✓.
* Large-parameter cutoff: extract `(Ks)^{−1/4}≤X^{−.0025}` ✓.

**Final deduction.**
* On a surviving prime, the prefix removes every `K<B`. Theorem F's set removes every nonminimal packet with `K≥B`. So all
  packets in one field share `N=m`.
* At that N:
  * there is at most one direct packet (MINWIND §7.1, verified);
  * direct and inverse cannot coexist (OFFAXIS §3.1, verified: it compares exponent sums and needs `hD=1`);
  * there is at most one inverse orbit (nondouble, §1).
* Hence at most one reduced packet per field ✓.
* The consequences for §6: the extra exceptional set is `O(B^{−1+ε})` relative in fixed classes, and `o(·)` at `ε=1/2` with
  `B=c log U` in the growing prefix. So both §6 conclusions survive the intersection ✓.

**Boundary cases.**
* `j` even, or N square: excluded.
* `s=1`: always minimal, since `s≥Kb³≥K≥3` is needed.
* `K=B`: the prefix and the count overlap, which is harmless.
* The `K=X^{.8}` split: both sides are covered.
* `m=2` (the field `ℚ(√2)`): the first nonminimal case is `N=50`, which has `K=2` and is killed by the prefix.
* The MINWIND example at `1209542881`, recomputed:
  * p is prime and `≡1 (840)`;
  * both triples satisfy `4/p` exactly;
  * the two traces are `1608575=47·Q₃(47)²` and `55647026207=47·Q₅(47)²`;
  * `(47/p)=−1`.

  So that prime lies in Theorem F's exceptional set, as the note implies ✓.
* Pointwise sharpness of the direct channel: MINWIND §7.2 says presence at `N′=` a power implies presence at N. So **every**
  nonminimal direct packet already forces a second packet in its field. For the direct channel, Theorem F's exclusion is
  therefore exactly "one per field", not a lossy sufficient condition. A one-line remark is optional (F6).

## 3. Challenges considered

* **Why only density `O(B^{−1+ε})` and not density zero, as in HSUPPLY §3 (`O(X^{3/4+ε})`)?** HSUPPLY counts *paid* launches,
  whose parameters are far more constrained. Here unpaid nonminimal packets at small kernels occur at positive density. In
  the replay, 354 of the 1611 primes `p≡1 (4)` below 30000 have one, mostly with `K<10`. So the reciprocity prefix is needed
  and the shape of the bound is natural. The counts of primes with a nonminimal packet of `K≥5,10,15,20,25` are
  `198,71,41,25,20`. This is consistent with the `B^{−1+ε}` upper bound (EVIDENCE only, small range).
* **Could the §5 orbits themselves be nonminimal?** On survivors, no, by definition. Pointwise this needs `s≥K`, that is
  `j₀³≳k/(nh)` with `j₀²|k`. That is rare, but it is not excluded by §5 itself. The note does not claim otherwise ✓.
* **Interaction with MINWIND's "one paid trace per field is false" (pointwise).** There is no contradiction, because F is a
  density statement and the counterexample prime is in the exceptional set. The note's "not a pointwise uniqueness
  assertion" paragraph handles this correctly.
* **Effectivity.** F inherits Siegel through §4's (7). So the B, and hence the positive-density set, is ineffective. §7 does
  not say so, and §0 still does not (Review A F1).

## 4. Required fixes, by location

* **F1 (§0 Result, second sentence).** "on such sets" is inaccurate, because F removes a further exceptional set. Write "on a
  set of the same kind (positive lower relative density in each hard class, ineffective)". State that this needs
  Theorem F's exceptional set removed in addition to the doubles.
* **F2 (§7 Theorem F statement).** Replace "In (3) one may add all primes having…" with "The bound (3) also holds for the
  number of primes, in the same range and class, having…". Add "ineffective (via §4)". Replace "negative K" in the last
  paragraph with "`(K/p)=−1`".
* **F3 (§0 Screening table).** Add §7 to F3 (composite zeros). The per-field conclusion uses primality twice: through MINWIND §6
  uniqueness, which fails at `p=285`, and through OFFAXIS §3. It also uses reciprocity at the actual prime.
* **F4 (§7, (10)).** Insert "multiply by `b²` and use `4Kb²≡3`" before "hence". Note that for `K>X^{.8}` the tuple count
  `X^{1/3+o(1)}` bounds the entire cubic contribution there.
* **F5 (§0 Label/Review; carry-over).**
  * Apply Review A F1 (ineffective) and F4 (`a≡1 (4)`, the sieve over all lattice points) also to §7, since §7 reuses (3) and
    §4 verbatim.
  * Apply Review B F5's split label. §7 is "PROVED rel. Theorem D's machinery (§§3–4), OFFAXIS §3, MINWIND §§6–7, HSUPPLY §3
    period comparison, reciprocity; ineffective".
  * Update `Review:` to cite the three reviews.
* **F6 (optional, §7 after the proof).** Add one line: by MINWIND §7.2, a nonminimal direct packet always has a companion
  packet at the generator. So the direct part of F is sharp pointwise. Also record the internal analogy with HSUPPLY §3
  (paid launches, density zero) as attribution, not priority.

None of F1–F6 changes the statements' truth or the triage.

## 5. Coverage

**Checked by hand:** all of §7 (algebra, the exponent counts, (10), the direct parametrization and character, the box,
perimeter and discriminant claims, and the summations), the §0 diff and the "What this does not exclude" diff.

**Upstream claims verified against source:**
* HSUPPLY §3 "Period comparison" (cyclic group, odd powers);
* MINWIND §6 (6)–(7) and §7.1–7.2 (uniqueness per N, the power structure, the `1209542881` table);
* OFFAXIS §1 (exactness, the character step) and §3.1 (direct and inverse at the same N).

These were checked as cited statements; I did not re-review their proofs.

**Not checked:**
* §§1–6 beyond the interfaces §7 uses (covered by Reviews A and B);
* the §4 sieve internals beyond confirming they transfer to the direct form;
* STEER §4.

**Independent replay** (`/tmp`, not committed; C, a single process, under 1 MB and 10 s, `ulimit -v 1e6`, `timeout 85`):
* I enumerated **all** reduced inverse packets (1) and reduced squarefree direct packets (MINWIND (6)) at every prime
  `p≡1 (4)`, `p<30000` (1611 primes).
* Engine sanity: the engine reproduces OFFAXIS's double at 733 (`K=2,s=219`, `(x,r)=(1,97),(4,23)`), the 3361 packets
  `(79,22,9,1)` and `(55,119,18,1)`, and MINWIND's direct `(g,L,D,C,r,x)=(1,155,31,5,3,2)`.
* Results:
  * `(K/p)=−1` held on every packet of both channels;
  * there were 415 nonminimal packets (180 inverse, 235 direct; `j=3`: 394, `j=5`: 21). All have `m=Kb²`, `s=bQ_j(m)` and
    `s≥Kb³`, and every inverse cubic one satisfies (10);
  * 320 same-field pairs, every one explained by a nonminimal member or by an inverse double at the same N. There were
    **zero** direct–inverse and zero direct–direct coincidences at a minimal N.
* The MINWIND `1209542881` table was replayed in Python (sympy primality, exact fractions, unit recurrence).

Engine core (the inner loops, for replay):

```c
/* inverse: K sqfree, n,x,r with p/4<Knxr<p; F=4Knxr-p; h=(4Kx^2+r^2)/F integral; (h,r)=1;
   s=nh; y=sr-x>=x; r<=2Ksx; assert 4Kxy==ph+r^2; N=K s^2.
   direct: D sqfree ≡3 (4), C sqfree coprime, K=CD; g,x,r with gKxr<p;
   4gKrx-Dr^2-4Cx^2==p; x<=gDr-x; r<=2gCx; N=K g^2.
   nonmin(N): for odd j>=3 binary-search m>=2 with N==m*Q_j(m)^2, Q_{j+2}=2(2m-1)Q_j-Q_{j-2}, Q_{±1}=1. */
```
