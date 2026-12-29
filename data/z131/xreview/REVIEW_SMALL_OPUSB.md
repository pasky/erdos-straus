# REVIEW_SMALL_OPUSB — independent hostile cross-lab review of `notes/z131/SMALL.md` at `5ef6433e8`

Reviewer: Claude Opus 5.5 (side agent z131-rsmallb). Author lab: Astra (GPT). Material: `git show 5ef6433e8:notes/z131/SMALL.md`.
`git diff a0563abc2..5ef6433e8` touches only that note (162 lines); the commit adds no scripts or data. Context read: CHARGE §§1,3
(z129) and FRONTIER §2.1 (★) at the same commit.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error. Every deduction in §§1–4 was checked by hand, line by line, and
§5 was checked by hand plus toy replays. The fixes are about exposition and scope. **No CLAIMED proof of ES**: the note correctly
stays NULL.

**Triage:** NULL, as proposed. §4 is a pointwise exit criterion and §5 a scoped obstruction. STATUS delta: none.

## 1. Line-by-line checks (all PASS unless noted)

**§1 setup.**
* `(k,x)=1` follows from `p` prime and `k<p`, so `(k,4Gd)=1`. Then `k | V+dh²` and `C=Gdλ`.
* `nV=pλ+dh²`: the difference is `dh²(4x−p)/k`.
* `(h,V)=1` follows from `d=(dh,dV)`, and then `(h,λ)=1`.
* Reciprocity: `n≡−1` modulo every odd `r|C`, and modulo 8 if `2|C`. Hence `(r/n)=1`, and the Jacobi symbols give `(p/n)=−1`.
  This is nonvanishing because `p∤n` and `(λ,n)=1`.
* The three-term identity holds, using `kC−x=Gd²h²`.
* Reduction of `n/(pC)` to (3) at `t=1`: I checked the coprime two-divisor criterion, the bound `a+b≤C+1<n`, and the explicit
  converse denominators.
* (4): `p+4wy²t²≡0 (mod n)` comes from `4wyz=4C≡1`, and `x′=wy(pz+yt²)/n`. The new `k′≡3 (mod 4)` uses `p≡1 (mod 4)`. `w|x′`
  holds, and `d′≥y` gives debt `≤t`. The squarefree reduction `w=ga²` works.
* Minor: the sentence "at a global minimum … even one (3) with `R′≤R` is forbidden" needs "with `t<h`". This is implicit from
  the preceding sentence.

**§2 Lemma.**
* `E` and `L` are integral, using `p≡−dh²/λ (mod n)` and `4Fd≡1`. The identities in (6) hold.
* `E=0` is equivalent to `R′=R`. Then `Gλ²t²=wz²h²` with `G` squarefree and `(h,λ)=1`, which forces `h|t`.
* `L=0` is equivalent to `R′=R/(4C)`. I checked this in both directions.
* `E<0`:
  * `szw≤BC/n≤B/3`, and the identity `(B−4zws)C=zw(Adz−s)` holds.
  * If the identity is nonzero, `d|zws`, so `d,z,zw≤B/3`. This gives `C≤zw·max(Adz,s)≤AB³/27+B/3`, which covers both signs of
    `B−4zws`.
  * In the zero case, `λt²=4dz²wh²` forces `h|t`.
* `L<0`: the mirror argument holds. In the zero case, `A=16FBy²w` forces `λ=1`, and that case is equivalent to `R′=R/(4C)²`.
* Positive wraps:
  * I checked `KC=w(dL²+4FE²+EL)`.
  * `da=wE·Az` and `Fb=wL·By`, so `a,b>0` and `ab=HW`.
  * `b=Hd−4wE·By` gives `λ|b`.
  * `16wE²a+K²≡−16W²+16W²≡0 (mod λ)`.
  * I re-derived the expansion `K²C=HW+4W²+4X+Y` with `XY=W³H`.
* **Gap in exposition (fix 1).** The final bound needs **both** of the following:
  * `X≥λ/(17K²)`, which bounds `Y`;
  * `Y=wL²b≥b≥λ`, which bounds `4X≤4W³H/λ`.

  The note states only `λ|b` and never says "hence `b≥λ`". With both, `C≤HW+4W²+(17+4/K²)W³H/λ≤H²/2+21H⁴/(64λ)`, as claimed.
* The final comparison with `H⁴/λ` holds since `H≥4λ`.
* The remark that the cubic exponent is "necessary" also needs boundary instances with **unbounded λ**. §5's first family
  supplies them, but §2 cites only §4 (fix 3).

**§3 drop formula.**
* The first position is equivalent to `y/z=v²/(4Gλ²u₀²)`. The lowest-terms argument gives (8).
* I checked the valuations of `B(v)` at odd `r` and at 2, including the cases `e=1` and `e≥2` for even `v`.
* Translation to "`λ|d`, `v|2G s(d/λ)`, `v` even or `4|d/λ`": OK.
* The ratio implies (3) by `p≡−dh²/λ`, which gives `yt²(1−4C)`. This holds without any cutoff, so every drop is attained.
* Second position: `λ=1`, `w=Ga²`, `h/t=4Gya` and `ya²|d`. The converse with `y=v/(4G)` and `z=d/y` satisfies (3), via
  `yt²(1−16C²)`.
* Exactness follows from `t=hu₀/v′≥h/v`.
* Completion test at the weaker cutoff `λ³h⁸`: OK.
* Global consequences: OK, but see fixes 2 and 4.

**§4 theorem.**
* Case 1 is the explicit completion `y=1`, `z=Gλ²`. The level shift `k−k′=4(R−R′)/n=4d/λ` holds.
* Case 2: `4Gd²=B₀(n+λ²)` holds. (3) holds because `λ(pG(λ+1)+λ)≡−n`. The level shift is `4B₀`.
* Cases 1 and 2 are disjoint, since `λ∤B₀(λ+1)`.
* Necessity:
  * `4|L` holds since `n` is odd.
  * The zero cases are excluded as in §§2–3.
  * Negative `L` would need `s≥4>4/3`.
  * For `E<0`, `4λ³/27+λ/3<(λ³−λ)/4` holds for `λ≥3`. At `λ=3` this reads 5 < 6.
* Rescaling by 4: I checked `ab=λW`, `λ|b`, `λ|4X+K²` (λ odd) and identity (9).
* `a≤W` (from `b≥λ`) and `X≤W³`.
* `K≥3` branch: the numerical bound holds.
* `K=1` branch:
  * `X≥W` from `λ|4X+1`.
  * The convexity step is right. `f(X)≤f(W)` is equivalent to `(X−W)(1−4W²λ/X)≤0`, which needs exactly `X≤4W²λ`, and the note
    cites exactly this.
  * `C≤W(λ+1)(1+4W)=(λ³−λ)/4`, with equality forced.
  * Back-substitution gives `G=l/E`, `B₀=wE²`, `λ=4GB₀+1` and `d=B₀(λ+1)`.

  PASS.

**§5 examples.**
* `λ≡1 (mod 840)` when `210|G`, so `n≡−1 (mod 840)`.
* `p≡−4λ²` is the same as `pλ≡−4d`, via `λ³≡λ+1 (mod n)`.
* `V` is odd, so the debt is exactly 2.
* CHARGE §3 (2) applies with `W=2` and `D=d`, and `x/k→C` at fixed `G`.
* Second family: `n=20d−1≡−1 (mod 840)` and `n>119`, with the CRT moduli coprime.
* ★ from `r|p+1`: the FRONTIER §2.1 divisor form with `C′=(r+1)/4` and `d′=r|4C′p+1`. PASS.
* "`d≥42`" is redundant.

**Sight of actual ES.** The note's ES claims are correctly limited to "an ES completion retaining `pC`" at a given lift. Case 1
gives an explicit ES triple for `p` whenever such a debt-2 lift with `λ|d` exists. Nothing forces such a lift to exist (the note
says so). §5 shows small locks with no exit on either side and admits they are soluble elsewhere (by ★). No global claim is made.

## 2. Independent replays

Engine: fresh Python (uv, offline) in `mktemp -d` scratch, under `ulimit -v 1.5 GB`, one process, each run under 10 s. The
scripts were not committed; they are summarised here.
* The generator builds every lift from `(n,G,d,λ,h)` and the prime `p` in the class `pλ≡−dh² (mod n)`.
* Each lift is re-verified against (1): `G|x`, `k|p+4Gu²`, `gcd(u,x/G)=d` exactly, and `k≡3 (mod 4)` in `(0,p)`.
* (3) is brute-forced over all `yzw=C` and `1≤t<h`.
* Completion retaining `pC` is tested **independently of (3)**, by the divisor-pair criterion on all divisors of `pC`.
* Every found completion was turned into an explicit triple and checked with exact fractions.

| run | instances | result |
|---|---|---|
| exhaustive, `p<4000`, `n<800`, `h≤6` | 10,402 lifts | reciprocity `(p/n)=−1` all; completion ⇔ (3) at `t=1` all (3,804 true, ES triple verified); constructive drops (7) attained (`min t≤h/D`) all; §4 predicate 1,821/1,821 |
| targeted, `C>λ³h⁸` | 592 lifts | completion ⇔ `D=h` all; Lemma positions 1,796 `(t,solution)` checks |
| targeted, `C>λ³h¹⁶`, `h∈{2,3,4}` | 466 lifts | exact `min t = h/D` all |
| targeted, `C>λ³h¹⁶`, `h∈{4,6,8,9,10,12}`, `λ∈{1,3,5}`, `C` up to ~10¹⁵ | 467 lifts | exact `min t=h/D` all, including **intermediate** `D` (e.g. `(h,D)=(8,2),(8,4),(9,3),(12,4),(12,6),(10,2)`); Lemma positions 2,119 checks |
| §4, `h=2`, `λ∈{3,…,25}` odd, `λ∤d`, `(λ³−λ)/4≤C≤3λ³`, 2 primes each | 54,610 lifts | hits **only** at the boundary family (26 hits over 13 `(λ,G,d)`, every boundary instance hits); includes the extra `(w,E)=(1,2)` solution at `λ=17,B₀=4` predicted by `B₀=wE²` |
| residue-level (solvability of (3) depends only on `p mod n`), `h=2`, odd `λ≤81`, `C≤(λ³−λ)/4`, `λ∤d` | 111,667 configurations | 53 boundary hits plus **one sub-threshold hit**, `λ=29, C=1015, G=1, d=35` (`n=4059`, e.g. `p=73757`, `(y,z,w)=(29,35,1)`, `E=1,l=6,K=5`), realised as a genuine lift with a verified ES triple |
| §5 toys (G=1, outside 210·ℤ) | `p≈10⁶, 3·10¹²` | boundary family: `x` has no completion, `x−1` at `k−4` pays, `pC` pays; CHARGE (2) holds at `3·10¹²`. Second family (`λ=5,d=42`, `p≡1 (mod 840)`, `p≡−1 (mod 11)`): neither `x` nor `pC` completes (direct brute force; CHARGE (2) not yet in range there), ★ holds |

The sub-threshold hit is consistent with the note: it lies in the `K≥3` branch, whose bound ≈2290 exceeds 1015. It shows that
§4's hypothesis **cannot be dropped**. It also shows that "sharp" refers to the equality pattern, not to dense exceptions below
it, which are rare in this range (fix 5).

## 3. Required fixes (by location)

1. **§2, last paragraph.** Insert "`λ|b`, so `b≥λ` and `wL²b≥λ`". State both bounds, `4wE²a≤4W³H/λ` and
   `wL²b≤17K²W³H/λ`, before "dividing by `K²`".
2. **§3, "Global consequence", sentence "an odd prime debt dividing G pays in full when `4|d`"** → "when `4λ|d` (e.g. `λ=1`,
   `4|d`)". As written, it is false for `λ∤d`.
3. **§2, the sentence "The exponent three … is necessary already at h=2,t=1 (§4)".** Cite §5's first family, which realises
   the boundary for unbounded λ at actual primes (Dirichlet).
4. **§3, global consequence: scope.** A global minimizer with `h>1` exists only when no direct level of `p` pays. It is a
   constraint on a hypothetical unpaid minimum, not a statement about actual primes. Say so, so that readers do not read it as
   progress toward ES.
5. **§4 or §5, add a falsifier line.** "The hypothesis `n≥λ³−λ−1` is needed. For example, `λ=29, G=1, d=35, C=1015` (`p=73757`)
   completes with `λ∤d`."
6. **§0 Review line:** cite this review. Optional cleanups:
   * In §2, note that the positions are equivalent to `L=0` and `A=16FBy²w`. §3 uses those forms.
   * In §2, spell out `d,z,zw≤B/3` in the `E<0` bound.
   * In §5, drop the redundant "`d≥42`".
   * "Neighbouring level" (§0/§4) means `k−4B₀` with `B₀` up to `(λ−1)/4G`, so it is not always adjacent.

## 4. Coverage and what was not checked

Checked:
* §§1–4: every displayed identity, divisibility and inequality, by hand.
* §5: the arithmetic of both families by hand, and toys at small `G` and `λ=5`. These toys do not use the `210|G` version or
  the Mordell class for the first family.

Not checked:
* CHARGE §3 itself (relied on as reviewed).
* The claim that the debt-minimum framework captures every ES solution (SCARCITY §1).
* HEIR §3's "λ=1" remark in §1.
* Dirichlet (classical).
* Priority and literature.
* Asymptotic onset of CHARGE (2) for the `210|G` family.
* Any Lean formalisation.

No heavy computation was run. All replays are under 10 s and 1.5 GB.
