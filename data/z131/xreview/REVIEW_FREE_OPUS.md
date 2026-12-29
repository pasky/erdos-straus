# Hostile cross-lab review: z131 FREE at `99b41bc0e` (Opus)

Reviewer: Claude Opus (side agent z131-rfree). Author lab: Astra (GPT). Object: `git show 99b41bc0e:notes/z131/FREE.md`
(130 lines, the only lane file in the commit: no scripts or data). Dependencies read: COSINE §§1,3,4 at `51ae2e9cb`, plus
the `51ae2e9cb..daab2c924` diff (§1 is unchanged, only §0 wording and a new conditional §5 were added). Also read
CHARGE §§1,3 (z129) and ONE §1 at `c32a71246`.

**Verdict: ACCEPT-WITH-FIXES.** Triage BARRIER-SCOPED is right, and so is STATUS delta none. I found no mathematical
error. The fixes are about labels, scope and presentation.

## 1. What was checked line by line

**§2 lock (the common-divisor variant of CHARGE §3).** I checked every step by hand, in both types and both branches.
* Units: `(x,k)|(p,k)=1` and `k<p`. h is a unit because `k|T+4Gd²h²` with `T∈{1,p}`.
* (3), both types: multiply by v and use `4x≡p (k)`. This gives I: `k|v+pdh²` and II: `k|v+dh²`. No division.
* Reduction mod m. It uses only `Bp≡−A (m)` and never inverts B. That matters because `(g,m)>1` cannot be excluded
  a priori. **There is no denominator shortcut.**
* Dichotomy. In I, `Bv−Adh²≠0` gives `v≥m/B` or `d≥m/(Ah²)`. In II, `v+dh²≥k≥m`. The note's `m/(2B)` and `m/(2Ah²)` are
  weaker, hence valid.
* Large-v branch. I: `1+4Gd²h²≤1+16x²B²h²/m²<m≤k`. II: `|4BGd²h²−A|<m`, which forces equality.
* Large-d branch. Multiplying by 4Gv gives I: `4Gv²+p²h²` and II: `4Gv²+ph²`, both verified. Mod m with `B²` (resp. B)
  these become `4B²Gv²+A²h²` (positive and `<m`, impossible) and `4BGv²−Ah²` (equality).
* Exponent checks. `p²A²h⁴` has exponents `2.4`, `2.4+4θ` and `2.6` against `m³>p^{2.55+3ε}`, `p^{2.55+6θ+3ε}` and
  `p^{2.7+3ε}`. All verified. The large-v bound needs only `p²B²h²<m³`, which is dominated (A≥1); the note leaves this
  implicit (fix F5). `1+A²h²=o(m)` is verified in all three regimes.
* Back-substitution. The leftover multipliers `dh²`, 1 and `h²` are units, so `k|Bp+A`. Verified.

**§3 (item 1).** Odd c kills `16gGd²h²=c²`, and kills `16gGv²=c²h²` at h=1. So debt one forces I, at any credit.
* `d₀|x` in I from `4gv=c²dh²`, because `(c²,4g)|e`.
* `d₀|x` in II-b. The per-prime bound `max(a+z,2a−z−b₀)≥⌈3a/2⌉−b₀` is checked over both `z≤⌊a/2⌋` and `z>⌊a/2⌋`. It
  matches `v_r(d₀)=max(0,2a−b₀−⌊a/2⌋)` with `v_r(s₀)=⌊a/2⌋`.
* (4) is exact: `4Nx=Np+P`. The step `d₀|N+4g` uses `p∤d₀`.
* Sizes. `N≤p^{.15−ε+o(1)}` and `d₀≥c²/(16gs₀)=p^{.1−o(1)}` once `s₀≤exp(2L^.6)`, so `j≤p^{.05−ε+o(1)}`.
* Count. `#g`, `#e` and `τ(pj+e)` are each `p^{o(1)}`, because `G_*=exp((log L)L^.599)=p^{o(1)}`. The deleted c set
  depends only on `(j,g,e,N)`, not on k, F or the lift. The `s₀` discard is `O(X exp(−2L^.6))`. Correct.

**§4 (item 2).**
* `Fc=gU|hx` in all three equalities, using g squarefree (`Gd²h²=gU²⇒G=ga²`). Item 2 needs no credit or payment
  hypothesis, as claimed.
* `4Fc|h(N+1)` uses `Fc|R` (`R/(Fc)=U`) and `(p,4Fc)=1`.
* (5): `16F²c²=16gR≡−4gp (N)`, verified.
* Bounds: `N≤p^{.15−2θ−ε}`, and `j≤p^{.05−θ−ε}` from `Fc≥XY`. The count `p^θ·p^{.05−θ−ε}·p^{o(1)}` is verified.

**§5 (items 3 and 4).**
* `w|1+64pgj²`, verified by multiplying `c²+4pg` by `16j²`.
* `(w,4j)=1`, and the sum `≤Xp^{−ε/2+o(1)}` is verified.
* Every j is covered for `w|n`, via `n≤8XL`. With ε/2 the range needed is `j≤8XLp^{−ε/2}≤Xp^{−ε/4}`, inside the ε/2
  deletion.
* Item 3:
  * `t=K/k≡−1 (4c)` from `c|x`, `c|R` and `k≡−p (4c)`. This holds for either type, since it is a statement about the
    integer quotient.
  * `b′|n` uses `(a,b′)=1`.
  * `a≤p^{.05−ε+o(1)}`, from `k₂≤p^{.95+o(1)}` and `m₀>p^{.9+ε}`.
  * Then `j≤wp^{−ε+o(1)}`, so `w>jp^{ε/2}`, which contradicts item 4 at ε/2. The case `w=1` is impossible directly.
* Item 4's tail ("any II lift paying c has label ≡−1 mod 4c") is verified: `Gu²=Cdh²≡0 (c)`. This is specific to II.
  A Type I label is `≡−p^{−1} (4c)`, which the note correctly does not claim.

**Parameter interfaces with COSINE §1, verified against (1) there.**
* `n=4bs−1∈(4X,8XL)`.
* `n|P=c²+4pg`.
* `K=p+4gu²=nk₂`, with `u=(F/g)c` equal to FREE's U.
* g squarefree, `g|b`, `g≤exp((log L)L^.599)`.
* `D₀=2` is admissible, since `D₀≤L^.0002`, so c is odd.
* The magnitudes `q,k₂=p^{.95+o(1)}` and `R=p^{.2+o(1)}` are correct.

**Sanity consistency.** At `k=k₂`, item 2 says the minimum debt is `>p^θ`. This agrees with COSINE's minimum c. Item 3
at `k=k₂` would conflict with the exhibited `(F,c)` lift only if `c|F`. But then `n=4c(F/c)−1` would be a large common
divisor of t and P at `j=F/c≤2L^{1.0002}`, which is exactly what item 4 deletes. This is consistent, not a contradiction.

## 2. Independent replay (scratch `mktemp -d`, uv + sympy, `ulimit -v 2000000`, each run <85 s, one process)

All lifts were enumerated exactly over `G|x`, `d|x/G`, `h≤h_max`, `(h,v)=1` and both T. I used primes
`p≡1 mod 4` in `[10⁶,10⁸]`, levels `k≡3 mod 4` that are multiples `rm` of divisors `m>p^.8` of `Bp+A`, and random small
(A,B). In place of the asymptotic exponents I used an explicit sufficient condition that I derived from the proof:
`m³>64B³x²A²h⁴` and `m>2A²h²+2`.
* **Lock (2):**
  * 324 levels.
  * 125 lifts found. All satisfy one of the (2) equalities and `k|Bp+A`.
  * 180 levels with `k∤Bp+A` but a large gcd. All have **zero** lifts, as the lemma predicts.
* **§3/§4 consequences**, regimes `(c²,4g)` and `(4gU²,1)`, with `U=(F/g)c` and c odd:
  * 17 §3 lifts (I, or II paying c): `d₀|x`, `d₀|N+4g`, (4) and `c²j=e(N+4g)` all hold.
  * 8 §4 lifts: `Fc|hx`, `4Fc|h(N+1)` and `N|h²+4gpj²` all hold.
* **Control:**
  * At levels `p^{.5}<k|Bp+A` where the size condition fails, 6 of 201 lifts violate (2). Example:
    `p=93670217`, `k=11479`, `A=262440`, `B=1`, II lift `(G,d,v,h)=(1,411,56984,1)`.
  * So the size hypotheses are not vacuous, and the lemma's content is real.
* A first run with `p≡3 mod 4` gave spurious "violations". This was a bug in my script (x was not an integer), not in
  the note.

**Not checked:**
* No toy reaches the asymptotic regime of the theorem, i.e. exponents `.85/.90`, `ε`, and the deletion counts as
  functions of p.
* COSINE's supply theorem and its analytic inputs (GRH, the Hughes adaptation, CORREL, COVER), which I did not re-prove.
* No priority search.
* The CHARGE §3 two-divisor reduction, accepted as reviewed there.

## 3. Critique and required fixes

**F1 (label, required): the dependence on COSINE is overstated in one direction and understated in the other.**
* None of §§2–5 uses COSINE's minimality, GRH or Hughes. The theorem holds verbatim, and unconditionally, for every odd
  `c∈(Y,2Y)` and every squarefree `g≤exp((log L)L^.599)` and `n|c²+4pg` with `4X<n≤8XL` (F = (n+1)/4 with `F≥X`,
  `g|F`). The deleted set has absolute size `≤Xp^{−ε/4+o(1)}+O(Xexp(−2L^.6))`.
* COSINE enters only to make "almost all **of the COSINE supply**" non-vacuous. But COSINE is `Review: none`, and at
  `99b41bc0e` it is **not an ancestor** (`git merge-base --is-ancestor` fails). Its notes, ONE and BACK, are also absent
  from that tree, so the links `COSINE.md`, `ONE.md` and `BACK.md` are dead there. They resolve on main for ONE and
  BACK, but not for COSINE.

Restate the label as follows.
* Elementary PROVED: the deletion statement, in absolute terms.
* "Almost all of the COSINE supply": relative to the **unreviewed** COSINE §1, with its GRH/Hughes inputs.

State the explicit deletion size.

**F2 (scope wording, required).** §0 Scope says "Generic selected second exits", while §1 calls the same object "the
third site" and COSINE calls it the second transfer's endpoint. Use one term. Also say plainly that minimality of the
COSINE lifts is not used, so the realizations are arbitrary.

**F3 (§0 Result precision, required).** "a sufficiently large factor" should give the thresholds:
* `(k,q)>p^{.85+ε}`, i.e. all but `p^{.1−ε}` of q;
* `(k,k₂)>p^{.90+ε}`, i.e. all but `p^{.05−ε}` of k₂;
* "cheaply" means `h≤c` and paying c (item 1 also covers Type I at any credit and debt one at any credit).

As written, a reader could take it to mean any moderate common factor.

**F4 (theorem bookkeeping, minor).** Item 4 is stated at ε, but item 3 needs it at ε/2. Say in the theorem that the
deletion includes the ε/2 instance, which costs `Xp^{−ε/4+o(1)}`. Also say that the deleted set depends on (ε,θ).

**F5 (§2 size line, minor).** Add the large-v inequality `16x²B³h²<m³`. It is implied, but it is not the quantity
listed. Also note that the dichotomy in II comes from `v+dh²≥k`.

**F6 (significance, Assessment, optional).** Item 1 is an exclusion at levels that, after the lock, are exactly the
divisors of P with cofactor `N≤p^{.15}`. Item 3's real content is the congruence `K/k≡−1 (4c)` together with item 4.
The note's **Limit** paragraph is honest: small overlaps, Type I with a different rational residue, and exceptional c
all remain open. No descent is claimed. I see no overclaim beyond F1–F3.

## 4. Falsifier screens

* F1–F4 in the note are adequate. The result is elementary, and primality enters only through units mod k and `p∤d₀`.
* There is no ES claim, no claim of a restricted solution and no numerical onset. Nothing here is a CLAIMED proof.

## 5. Triage

BARRIER-SCOPED (a no-go against wholesale cofactor recycling at COSINE endpoints). If it is recorded at all, it gets one
FRONTIER §6 line, merged with the CHARGE/ONE/BACK lock family. STATUS delta: none.
