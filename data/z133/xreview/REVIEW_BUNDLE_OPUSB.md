# Review B (Opus) of z133 BUNDLE §5 at `227276e5b`

Reviewer: Claude Opus (Pi side agent z133-rbundleb). Cross-lab, hostile, independent of the author's (Astra) reasoning.
Target: `git show 227276e5b:notes/z133/BUNDLE.md`, in particular the diff `0686421dd..227276e5b`. That diff touches
**only** `notes/z133/BUNDLE.md`: the new §0 "Result (§5)" paragraph and the new §5 (§§5.1–5.3). It adds no scripts or data.

**Verdict: ACCEPT-WITH-FIXES.** The only fixes needed are to wording and scope. I found no mathematical error in §5. Every
identity, Legendre-symbol exclusion, sieve interface, multiplicity bound, divisor count and norm-form deletion I checked
holds, and the count budget closes with room to spare. The main problems are in the §0 Result (§5) sentence. It is vaguer
than what §5 proves and easy to over-read as minimality of the middle lift, which is not proved.

Triage: **NULL**, as the note proposes (a partial restricted minimum at the middle level, with no downstream lemma
consuming it). STATUS delta: none.

## 1. What §5 actually proves (restated precisely)

Fix δ (depending only on the dimension-5 fundamental-lemma constant) and ε∈(0,.1). Let p be large, depending on δ and ε.
There are at least `Y/l^22` primes y with the following properties. Each has a tuple `(d,h,t,f,R)` such that §1's three rows
hold for every bank of the bundle. In addition, at the middle level `k=(1+dy²)/(2h)`, every lift (T,G,u) with
`(T=1 or p)`, `x=Gav`, `u=az`, `v/a=v₀/a₀` reduced has the following properties.
* (A) If it is in class (6), then `z≥y`. If `z=y`, then T=p and `v/a=1/d`, so `x=Gdv²`, credit `x/v`, `v²|x/d`.
* (B) If `z<y` (so it lies outside (6)), it satisfies row I or II of (7).

This is a **restricted** minimum. It says nothing about Type II lifts with `G>Y^δ` and `max(a₀,v₀)>Y^δ`, or about Type I
lifts with `G>Y^δ` or `a>Y^.25`, beyond the necessary conditions (7). The note says so in its §5 preamble and last sentence.

## 2. Line-by-line check of §5

### 5.1 Local test and markers
* `d≡17 mod 24` keeps `d≡1 mod 8`, so §2's `(d/h)=−1`, `(−d/h)=1` still holds: `(h/d)=(−1/d)(2/d)(p/d)·…=−1`. Since `d≡2 mod 3`
  and y is prime >3, `1+dy²≡0 mod 3`. Because `h≠3`, `3|k`. Then `p≡1 mod 3` gives `4x≡p≢0`, so `3∤x`. ✓
* The y mod 8 choice: y≡3 or 7 mod 8 gives `y²≡9` or `1 mod 16`. With `d≡1 mod 8` the difference of `(1+dy²)/2` is `4 mod 8`, and
  h is odd, so exactly one class gives `k≡3 mod 8`. Then `4x=p+k≡4 mod 8`, so x is odd. ✓
* f: the conditions `f≡1 mod 4`, `(d/f)=(f/d)` and `(p/f)=(f/p)` are independent nonprincipal characters, so the pool is `≫L^20/l`
  under GRH (error `L^12·L^O(1)`-ish against `L^20/l`). Also `(−d/f)=1`, so the root exists, and `f|k`. Then `4x≡p mod f`
  gives `(x/f)=(p/f)=−1`. ✓
* Markers: `(−d(2ph+1)/r)=1` gives a root with `r|8hx`, hence `r|x`. A symbol value of 1 excludes `r|2ph+1`, so the root is a
  unit class. The two characters are independent because `−d(2ph+1)f` is negative, hence not a square. The harmonic sum is
  `≥c^{m₀}/m₀! = exp(−O(w/log w)) = l^{−o(1)}`. Also `log R ≤ 200 m₀ log L = o(V)`. ✓

### 5.2 Sieve and multiplicities
* The small primes of x are d and the markers. The others are excluded: 2 (x odd), 3 (above), primes in (3, Y^δ] not dividing
  2dhtfR (sieve), h (removed by Hensel at h², unique lift since `h∤2dy`), t (`k≡α≢0`, so `t∤x`), and f (`f|k`, `(k,x)=(x,p)=1`).
  This gives (9b), `≤1+m₀`. ✓
* The small primes of k lie in {3, 5, h, f}: d and the markers divide x, and `t∤k`. The large ones number `≤2/δ`, since `k<Y²`.
  So (9a) holds; it is stated as `4+3/δ`, which is harmless. ✓
* The excluded classes number ≤5 per prime, ≤3 at 5 and 1 at 3. Each density `ω/(r−1)` is <1 (at r=7, ≤5/6). The lower
  fundamental lemma applies at level `Y^.05` with `s=.05/δ` large. The remainder is `Σ_{j≤Y^.05} j³·√Y V² ≤ Y^{.7}V²`. ✓
* Count: `∑R₁ ≥ Y·V^{−6}·l^{−3}(d,h,t)·l^{−1}(f)·l^{−o(1)}(markers) = Y l^{−10−o(1)}`. ✓
* Second moment `∑R₁²≪Y`:
  * A shared h forces a shared d.
  * The t- and f-sums are bounded.
  * The marker lcm sum is `≤∏(1+3/r)=O(1)`, and incompatible roots give 0.
  * d is not in the modulus, so the d/t class distinction is not even needed.

  ✓ Minor omission: the "+1" per pair of tuples needs #tuples² `=Y^{o(1)}`. This is true, since the number of marker sets is
  `≤L^{200m₀}=Y^{o(1)}`, but it is not said.
* Cauchy: `Y² l^{−20−o(1)}/Y ≥ Y/l^21`. After subtracting `Y^{1−ε+o(1)}` and §3's `o(Y/l^22)`, at least `Y/l^22` remain. ✓

### 5.3 Guards
* The lift congruence mod f gives `(G/f)=(−T/f)`, since f∤u (f∤T). So Type I has symbol +1 and Type II has −1.
  * G ≤ Y^δ: every prime of G is ≤Y^δ and divides x, so `(G/f)=+1` and Type II is impossible, regardless of a. ✓
  * `max(a₀,v₀)≤Y^δ`: the exact identity is `Ga²=x a/v=x a₀/v₀`. With f∤a, `(G/f)=(x/f)(a₀/f)(v₀/f)=−1`, so Type I is
    impossible. ✓
* Divisor count: a candidate divisor of `N≤p³` has `≤m₀+O_δ(1)` primes, so there are `exp(O((m₀+1/δ)·l/1000)) = exp(o(V))`
  of them, because `m₀=o(w)`. Given (d,h), k determines y. ✓
* Bullet 1:
  * Type II, `Gu≤Y^{1−ε}`, with `N=T+4Gu²`: `O(B log B)` pairs. ✓
  * Type I triples: multiplying by v and using `4x≡p (k)` gives `k|v+paz²`. Dividing by `(a,v)` (coprime to k) gives
    `k|v₀+pa₀z²`. Triples with product ≤B number `O(B log²B)`. ✓
* `y|x` forces `y|2ph+1`, which gives `O(L)` y per (d,h). ✓
* Norm count: `(Ay)²−AB z²=AC`. If AB is a square, factor; otherwise there are `≤τ(|AC|)` ideals of norm `|AC|`. A unit ε>1
  satisfies `ε≥(1+√5)/2`, since `ε∓1/ε∈ℤ_{≥1}`, so there are `O(log Y)` positive generators below `Y^{O(1)}`. ✓
* Type I j-bullet:
  * `jk=1+4Gu²` gives `G|pj+1`, because `k≡−p mod G` (G odd).
  * Conic: `jdy²−8hGu²=2h−j`. Zero is impossible by parity (`dy²` odd, `4Gu²` even). ✓
  * Inclusions: `Gu≤Y^{3/2−ε}` gives `j≤Y^{1−2ε+o(1)}`. `G≤Y^δ`, `a≤Y^.25`, `z≤y` give `j≤Y^{.5+δ+o(1)}`. Both are `≤Y^{1−ε}`. ✓
* Type II bullet:
  * Multiplying by v and cancelling p (k<p) gives `k|v₀+a₀z²`, and `a₀|pj+v₀`.
  * Conic: `jdy²−2ha₀z²=2hv₀−j`.
  * Zero case: `dv₀y²=a₀z²`. Since y∤a₀ and y∤d, `y|z`, so `z=y`, then `a₀=dv₀` and `v₀=1` by coprimality. ✓
  * Second range at `z≤y`: `j≤Y^{δ+o(1)}`, so `v₀j≤Y^{2δ+o(1)}`. ✓
  * The claim in (7)'s remark: `a₀v₀≤Y^{1−2ε}` with `z<y` gives `j≤a₀Y^{o(1)}+v₀/k`, so `v₀j<Y^{1−ε}`. ✓
* Ties: equality within (6) is Type II with `v/a=1/d`. These ties include the lifts `(G,a)=(x/(dv²), dv)` of credit `x/v` for
  every `v²|x/d`. This is correctly stated as "these ties include the exhibited full credit". Note that it means the
  restricted minimizer is **not unique** whenever a marker or d appears squared in x. This is harmless for §5, but any later
  use of "the minimizer has full credit" must not cite §5.
* Interfaces with §§1–3: §5 keeps (2), `y≡3 mod 4`, roughness of `(y−1)/2` to `L³` (needed for §3's index argument), and
  `0<k<p`. §3's exceptions are counted on the full dyad, so subtracting them stays valid. ✓

## 3. Independent replay (toy scale; identities only)

Scratch dir: `mktemp -d` (`/tmp/tmp.t1Y2lJbstK`). Run with `uv run --offline --no-project --with sympy`, `ulimit -v 2e6`,
timeout 45 s, one process.
* Setup: primes `p∈[10⁹,10⁹+2·10⁶]` in the six classes mod 840. I built 41 tuples (d,h,t,f,y) meeting every §2/§5.1
  congruence, except that markers, the sieve and the asymptotic sizes are absent.
* Asserted for each tuple: k integral, `k≡3 mod 8`, `k<p`, x odd, `3∤x`, `3|k`, `d|x`, `f|k`, `t|p+4x²`, `(x/f)=−1`, and the
  exhibited lift with `a=d`. Also `(−d/h)=1`.
* Enumeration: all 60 lifts with `u≤2dy` (both types, all G|x, roots mod k).
* Asserted on every lift: `(G/f)=(−T/f)`; `Ga²v₀≡xa₀ mod f`; Type I: `G|pj+1`, its conic and `k|v₀+pa₀z²`; Type II:
  `k|v₀+a₀z²`, `a₀|pj+v₀` and its conic; zero RHS ⇒ `z=y, v₀=1, a₀=d, Ga²=xd`. All assertions passed.
* Results: 41 zero-RHS ties (the exhibited lifts) and 2 cheaper Type I lifts. At toy scale Y is tiny, so the asymptotic
  deletions cannot be tested; this is expected and is no counterexample.

**Not checked:**
* Any run at the asymptotic parameters, which is impossible: Y=exp(10⁸ l w).
* The sieve constants.
* GRH inputs.
* §§1–4, except at the interfaces listed above (they predate this commit and are outside this diff).
* The CHARGE lock.
* SCALE §4 beyond the self-contained norm-count argument reproduced in §5.3.
* Priority.

## 4. Critique, interpretation, falsifiers

* **Over-readable §0 sentence.** "the middle lift can minimize over both types at small coefficient and gcd, or small
  reduced complementary ratio, simultaneously, with many actual eligible divisors" is imprecise in three ways:
  * "can minimize" reads as a minimizer claim;
  * "simultaneously" is ambiguous: it means jointly with the bank hits, not jointly over the two ranges;
  * "many actual eligible divisors" asserts nothing provable about lifts. It only means x has `m₀` marker primes, a
    non-vacuity device for the first range, and gives no lift at those divisors.
* **(6) is not the natural class** and undersells what §5.3 proves:
  * Type II is excluded or tied for `G≤Y^δ` (any a), and also for `a₀v₀≤Y^{1−2ε}`, via the (7) remark plus the zero-RHS
    analysis at z=y.
  * Type I is excluded for `Gu≤Y^{3/2−ε}` (any G) and for `max(a₀,v₀)≤Y^δ`.

  The asymmetric "G≤Y^δ, a≤Y^.25" is an artefact. This is optional, but stating the per-type classes would be both stronger
  and clearer.
* **The real gap.** Heuristically, cheaper lifts are rare: per divisor triple, the chance of a root `z<y` mod k is about `y/k`,
  roughly `L^52/Y`. So the unrestricted minimum likely holds for almost all y. Proving it needs control of divisors of the
  quadratic `x(y)` in the intermediate range together with a conic condition, which is not available here. The note
  correctly does not claim it.
* **Downstream value.** No lemma in KIT, CUT or CHARGE consumes a *restricted* middle minimum, and the lock is applied only at
  the third row. So §5 does not move any barrier, and NULL is right.
* **Screens F1–F4:** §5 adds no prediction at odd squares, 8/131, 8/241, 4545, 409, 2521 or 3361; p stays fixed. ✓ No
  CLAIMED proof, and no major flaw.

## 5. Required fixes (by location)

1. **§0 "Result (§5)":** replace the sentence with the precise statement of §1 (A)+(B) of this review. Specifically:
   * "the exhibited middle lift has minimal debt y among lifts in class (6)";
   * ties are exactly Type II with `v/a=1/d`, which includes non-full-credit ties `x/v` for `v²|x/d`;
   * any cheaper lift satisfies (7);
   * the unrestricted minimum is not proved.

   Drop "can minimize" and "many actual eligible divisors". Use "norm-form count" instead of "Pell deletion".
2. **§5.3 j-bullet:** rewrite "this includes Gu≤Y^(3/2−ε) since …, hence also G≤Y^δ, a≤Y^.25, z≤y" as "the condition
   `j≤Y^{1−ε}` is implied by `Gu≤Y^{3/2−ε}`, and also by `G≤Y^δ, a≤Y^.25, z≤y`". Delete the dangling "The price equals the
   credit times z."
3. **§5.2, second moment:** add that #tuples² `=Y^{o(1)}` (marker sets `≤L^{200m₀}`), so the `+1` terms are negligible.
4. **§5 preamble:** state that δ depends only on the dimension-5 fundamental-lemma constant, and that the onset and implied
   constants depend on (δ, ε).
5. **§0 Review line:** record this review and pin `227276e5b`.

Optional: give per-type classes instead of (6) (see §4); write `ω(k)≤4+2/δ`; note that the restricted minimizer is not
unique.
