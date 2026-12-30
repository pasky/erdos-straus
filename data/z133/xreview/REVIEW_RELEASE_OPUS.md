# Hostile cross-lab review: z133 RELEASE (Opus, side agent z133-rrelease)

Object: `notes/z133/RELEASE.md` at `109214b5c` (diff `64dabdfcc..109214b5c` = this note only; no scripts or data were added).
Inputs read: HINGE §§1–2, 6 and EIGHTH §5 at `64dabdfcc`, HUB §5, TAIL §§1–2.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES, no major flaw. The two pointwise theorems (§2 classification, §3
small-loss criterion) and §4's exact test hold. One proof step in the §3 minimality lock is wrong as written in a case
that really occurs, but it can be repaired in one line (R1). The other fixes concern exposition and scope.
Triage: agree **BARRIER-SCOPED**, merge into the HINGE/EIGHTH line of FRONTIER §6. STATUS delta: none (agree).

## 1. Line-by-line check

### §1 set-up and (1)–(3)
* (1): `4/p−1/x=k/(pGdv)` and `kh=v+dY` give (1). `nv=hp+dY` and `nk=p+4R` hold. `(y,h)=1` comes from `(v,y)=1`.
  `y>1` holds because the start is unpaid. ✓
* (2): the split argument (two coprime factors with sum `≥n>C+1`, so one factor contains p) is ✓. I checked
  `nb=pt+a`, `x′=Fab=Ck′−R′`, `p=4Fab−k′` and the three denominators `x′,pC,pFbt` symbolically (sympy; exact fraction
  identity). The converse "`R′|C²`, `n|p+4R′` suffice" holds: reduce `R′/C=a/t`, so `a|C` from `C²/R′=Ct/a` and `t|C`; also
  `(t,n)=1`. `k′≡3 (4)` ✓. `(a,b)=1` ✓.
* (3): `gcd(C/h,C/t)=C/lcm(h,t)`, so the loss is `lcm(h,t)/h=t/(h,t)` ✓.

### §2 pointwise classification (no credit or loss assumption)
I checked every step by hand, and every intermediate inequality numerically (below).
* `p∤Cn` ✓. `R′=R⇒Y|h²G⇒Y|G` (paid) ✓.
* `R′>R`: `n|ha−dYt` (from `n|R′−R` and `(n,C)=1`) ✓. `if<h` ✓, the identity `(h−4if)C=f(dYt−i)` ✓, `d|if` ✓, the
  coefficient is nonzero ✓. `C≤f·max(dYt,i)<h³Y`, so the stated `C≤h³Y+h` holds with room. `p<4vC/h≤8Z⁵` ✓.
* `R′<R, M>0`: `R′=GdM+A` ✓, and B is integral via `d|4hR′+M` ✓. I verified both EIGHTH identities
  (`hGJ=B(dY−M)`, `J(hGL−YB)=(2MB)²`) and the two expressions for B symbolically. `L>0⇒M,B<hY/4` ✓, `J,hGL−YB<h²Y²/4`
  ✓, `d≤h²Y²/2`, `G≤hY²/2` ✓, and `p<4Gdv≤vh³Y⁴≤Z¹¹` ✓. This branch is the binding one and uses `y≤Z` essentially.
* `M≤0`: `4hR′=d(Y−4hGN)+N` ✓ (sympy). `N=0` gives the equal row. For `N>0`: `G≤Z²` ✓, `R′|h²G²N²` ✓, and
  `d≤4h³G²N²+N` in both sign cases of `Y−4hGN≠0` ✓, giving `p<20Z⁹`. So `Y=4hGN`, and `(h,y)=1` forces `h=1` ✓.
* Strict-row remarks: `m=t=C/(C,R′)>p/v²≥p/Z²` ✓. Coverage holds iff `y|C` and `16G|y` (`R′=Y/(16G)`,
  `Fa=(C,R′)`) ✓. The converse also needs `64G|N` for `R′=N/4` to be integral; this follows from `16G|y` and
  `Y=4GN` ✓.
* Conclusion: pointwise, with no exceptional set, for `hv,y≤Z`, `20Z¹¹<p` ✓. Compared with HINGE §6 rigidity, this drops
  the assumption `Gd|x′` at the cost of the range (`p^.0909` instead of `p^.16`). The extension is genuine.

### §3 small loss
* Normalization (4): `C=ED`, `x=Cw`, `k=w+DY` ✓. The normalized lift is the same triple, its gcd is
  `(Dy,Dw)=D` ✓, and `a/t=Y/(4E)` ✓.
* (5) `y=2αr/δ`, `E=αt/δ²`: I checked the valuations at odd ℓ and at 2 in all four 2-adic cases ✓. The descent
  `(E,D,y)→(E/s²,Ds²,y/s)` is a valid lift at the same k with debt `y/s` (gcd computed: `Ds²`) ✓, so minimality forces
  `s=1` ✓.
* `h²|t` ✓. At `2|h`, y is odd, so `δ=2` and in fact `v₂(t)≥2v₂(h)+2`. So `m=t/h`, `h|m` ✓.
  * Loss 1 ⇒ `t=1` ✓.
  * Loss 2 ⇒ `t=2,h=1` ✓ (`h=2,t=4` gives `E=α` squarefree, which is not divisible by 4).
* Criterion (6), the `m=2` iff: `t=2,h=1,δ=1`, a odd ⇒ b odd. Coverage `2|Fr` with r odd ⇒ F even. Hence `w=(a+b)/2≡3 (4)`
  automatically. `y≤p^.06` is a genuine extra condition here (`y<2w` only). ✓ At `m=1` it maps exactly to HINGE (15)
  (`A=a,B=b,t=F,g=α,b=r`) ✓.
* Necessity:
  * ✓, except that the exclusion of the strict row is **not stated**. It holds because `m>p/Z²=p^.88>p^.02` (R2).
  * `a<b` from `k<p` ✓.
* Sufficiency:
  * integrality of `G=E/h²`, `d=hD` ✓.
  * `k|p+4Gd²Y` since `p+4C(k−w)=k(4C−1)` ✓.
  * gcd equals d ✓, `(y,v)=1` ✓.
  * Directness: `Fa>p/(4tw)≥p^.92/4>w/2` ✓, `k≡3 (4)` ✓.
  * Unpaid ✓, `C<p` ✓, loss `hm/h=m` ✓.
* **Lock.**
  * The congruences I/II follow from `p≡4JlV`, `pY≡−4Ew²`, `xY≡−Ew² (mod k)` and the units `pY,4Jl` mod k ✓.
  * The case split `V≥k/(2Y)` or `l≥k/(8Ew²Y)` ✓.
  * All four size comparisons (largest ratio `≍E⁵w⁷Y/p≤p^{−.06}`) ✓.
  * The II equalities give `Y|E` (excluded) or `Y|Ez²⇒y|z` by the valuation-≤1 property ✓.
  * **Gap (R1):** "vanishing in I forces `w²|V` …, and so `w|D`". From `w²|V|x=EDw` one only gets `w|ED`. Unlike
    HINGE §2 (which assumes `(G,v)=1`), here `(E,w)` can exceed 1. Primes of α cannot divide w, but primes of t can:
    `t=hm` and `tw=a+b`. For example `m=3,h=1,t=3,w=3,a=1,b=8`, F even, which gives `y=2`, `E=3`. These tuples satisfy
    all of (6) except the asymptotic size conditions.
  * The conclusion survives, by a one-line fix: vanishing gives `x=JlV=4El²z²w²J/Y`, so `DY=4Jl²z²w` and
    `k=w+DY=w(1+4Jl²z²)`. But vanishing means `k|pY(1+4Jl²z²)`, hence `k|1+4Jl²z²`, which is impossible for `w≥3`. In
    toy replays no vanishing occurred among 2,268 constructed starts (all competitors with `z≤y`), 444 of them with
    `(E,w)>1`.
* Separation:
  * `b` lies in a unit class ✓, `w≡−1 (M)` ✓, `(8Mab,w)=1` ✓, the CRT/Dirichlet choice of u is ✓, `p≡1 (840)` ✓.
  * (6) holds at `m=2` for large u (`y=2a`) ✓.
  * A ★ with sum w would need `AB|2Ma` since primes of u exceed w and b is prime and larger than w. That would give
    `w−1≤AB≤2Ma`, which contradicts the choice of w ✓.
  * Bounded sums: `4ij|M` ⇒ `4ij|1+i+j`, which is impossible ✓.
  * The scope sentence ("not … all sums ≤p^.06") is honest.

### §4 exact test for h=1
* `n|Y+4pe` ✓.
* `n|tY−4ea ⇔ n|t−64eau²` via `16u²Y=16C²≡1` ✓.
* `a≥n/(64eu²)`, `l=C/a≤16eu²` ✓, `n|tl−16eu²` ✓, hence `tl=16eu²`.
* With `u=ts` this gives `a=y/(16es)`, so `16e|y` follows directly; the note's "so … 16e|y" is terse but true.
* Sufficiency ✓; `k′<p` ✓.
* HUB application:
  * `e≤exp(100wL^τ)=p^{o(1)}` (as integers, so they can be counted without reference to b) ✓.
  * `u<2L^{σ+θ}≤2L^.3622` ✓, `(e,u)=1`, and e is squarefree ⇒ `e|c` ✓.
  * (8) ✓, and the `p^{o(1)}` count of `(b,s)` ✓.
  * TAIL: `M_g` omits all divisors of `1+64pgj²` (`j≤L`), so a profiled `n₀` (with `j₀≥1` primes per block) cannot
    satisfy (8) at `u≤L` ✓.
  * The `u≤L` caveat is right: in TAIL `u=bs/c<8L`.
  * **Scope gap (R3):** "(7) reduces to `c|bs,16|c`" is an *exact* test only under `n>16eu³`. In HUB that condition
    reads `(b/e)s>4u³+…`, which nothing in HUB guarantees, because e may take almost all of b. My toy replay finds 2,183
    accepted starts without `16e|y` when `n≤16eu³`. The `p^{o(1)}` bound itself uses only the necessary condition
    `c|bs`, so it is unaffected.

## 2. A substantive interpretive omission (R4)
§0 sells §3 as "a different short Type II test", separated from ★. But the HINGE §6 small-nonresidue obstruction carries
over to **every** tuple of (6), for any t:
* For an odd prime `ℓ|ab`, `p≡−w (ℓ)` gives `(ℓ/p)=(−w/ℓ)=(ℓ/w)`, since `w≡3 (4)`. The same holds at 2, because
  `p≡−w (8)` when `2|ab`.
* So `(ab/p)=(ab/w)=(−a²/w)=−1`, using `b≡−a (w)` from `tw=a+b` and `(a,w)=1`.
* All primes of ab are `<tw≤p^.08`.

Numerically there are no exceptions among 135,279 prime instances with `t≤8` (Jacobi `(ab/p)=−1` and a prime
nonresidue among the factors of ab every time). Thus the released-factor-two exit, and every exit with loss
`≤p^.02`, still forces a prime nonresidue below `p^.08`. It remains in the same Burgess/B2 regime. The note should
say so next to the separation result, so that "separated from ★" is not read as "escapes the ★ barrier".

## 3. Required fixes (by location)
* **R1 (§3, lock, "Vanishing in I…")**: replace the `w|D` step with the `k=w(1+4Jl²z²)` argument above, or prove
  `(E,w)=1` (false in general, e.g. `t=w=3`).
* **R2 (§3, proof, "Necessity follows…")**: state that the strict row is excluded since its loss is `>p/Z²=p^.88>p^.02`.
* **R3 (§4, HUB paragraph)**: say that (7) is exact there only if additionally `4bs−1>16eu³`, which HUB does not
  supply. Otherwise `c|bs` is necessary and `c|bs,16|c` sufficient. The `p^{o(1)}` count uses only `c|bs`.
* **R4 (§0 Result and the end of §3)**: add the `(ab/p)=−1`, primes `<tw≤p^.08` remark (proof above). The low-loss exit
  stays under the small-nonresidue barrier.
* **R5 (§0, §2)**: put the explicit range `hv,y≤Z`, `20Z¹¹<p` (i.e. `≈p^{1/11}`) into the Result line. Rewrite or delete
  "The point of the two heights is that neither row suffices as a pointwise classification with only the old shift price
  bounded". It is unproved and unclear; if it is kept, cite the actual evidence (EIGHTH review I's `p=18917` exception).

Optional:
* state that the "p sufficiently large" threshold in §3 is uniform in `m≤p^.02` (it is: all constants are absolute);
* in §4, replace "can be too small" with "is `p^{o(1)}=o(XL^{−.13})`";
* note in the Label that the HUB/TAIL paragraph uses only those notes' definitions and ranges, not their conditional
  theorems.

## 4. Independent replays (scratch `mktemp -d`, uv + sympy, one process, each <60 s, <200 MB)
* **Symbolic (sympy):**
  * EIGHTH's identities `hGJ=B(dY−M)`, `J(hGL−YB)=(2MB)²` and the B-integrality form;
  * the (2) split identities and the exact fraction identity;
  * the identity `4hR′=d(Y−4hGN)+N`.

  All are 0 ✓.
* **§2 brute force**, over all primes `p≤2500` (`p≡1 (4)`), all `k`, `G|x`, `d|x/G`, `2≤y≤60`:
  * scope: 287,169 unpaid Type II starts and all 17,327 payments retaining pC (enumerated via the split criterion);
  * every branch inequality of the proof held, with no size hypothesis: `R′>R` 330, `M>0` 4,795, equal 2,669,
    strict 734, other `N>0` 8,799. `R′=R` never occurred.
* **§3 structure** at the 865 equal-row payments whose start is the brute-force minimum (both types, all lifts, `z≤y`):
  * (5), `h²|t`, `m=t/h`, `h|m` and coverage ⇔ `2|δFr` hold in every case;
  * all `m≤2` cases have `h=1`, `t≤2`, a odd and coverage ⇔ F even.
* **§3 converse**:
  * scope: 4,201 tuples (6) with `m≤6` (sizes unconstrained);
  * every one gives a direct unpaid start with `h` as built, the payment, and loss m;
  * minimality fails in 1,379 of them, as expected outside the lock's size range. The lock cannot be tested at
    asymptotic scale.
  * In a 2,268-tuple subrun there was no vanishing of I (R1).
* **§4**:
  * scope: 9,599 constructed h=1 starts (`e≤5`, `y<130`, `u≤5`, `v<400`);
  * exact test ⇔ `16e|y` holds in all 1,163 cases with `n>16eu³` (31 positive);
  * sufficiency holds in all 135 cases with `16e|y`;
  * 2,183 acceptances occur without `16e|y` when `n≤16eu³` (R3).
* **Separation instance**: `M=840`, `a=3359`, `b=11336639`, `w=5669999`, `u=1`, `p=255896051424721≡1 (840)`. The `m=2`
  payment identity is exact. There is no ★ with sum w and none with sum ≤50. The instance is far outside the `p^.06`
  size range, so it is algebra only.

**Not checked:**
* the lock and the §2 range at asymptotic scale (they are vacuous below `p≈20·2^11`);
* completeness of the classical split criterion (taken from EIGHTH/ISLAND, reviewed earlier);
* HUB/TAIL's own theorems (only their definitions were used);
* priority.
