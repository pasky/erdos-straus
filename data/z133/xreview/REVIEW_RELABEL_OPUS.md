# Independent hostile review — z133 RELABEL (`notes/z133/RELABEL.md` at `292690e35`)

Reviewer: Opus (Claude), cross-lab review of Astra work. Base for the diff: `64dabdfcc..292690e35`. The only change in that
range is the 97-line note. There are no scripts or data.

**Verdict: ACCEPT-WITH-FIXES.** The fixed-p theorem (§1 Theorem, §2 lock, §3 deletion) is correct as stated in §1. I found
no mathematical gap. The fixes are scope wording in §0, one false aside in §1, exponent bookkeeping in §2, and the
scoping of the example's "unique minimum". **No CLAIMED proof of ES. No major flaw.** Triage BARRIER-SCOPED agreed;
STATUS delta none agreed.

## 1. What I checked, line by line

**(1) Incoming structure.** From `x=Gdv`, `k | p+4Gd²y²` and `p=4Gdv−k` we get `p+4Gd²y² ≡ 4Gd(v+dy²) mod k`. Also `(k,Gd) | (k,x) | (k,p)=1`, because `p∤x`. Hence `hk=v+dy²`. I re-derived `nm=4Gh²p+y²` and `nv=hp+dy²` by expansion. The denominators `x, pGhd, pGhv/y²` sum correctly: `(v+dy²)/(pGhdv)=k/(px)`. The third one is integral only when `y² | Gh`, which is why the example writes `906p/25`. This is consistent with the campaign's "debt" convention.

**Completeness of (2) for debt one.** The note does not state this, but it is needed for "any Type II payment", so I checked it. Take any Type II solution `4/p=1/x+1/(pa)+1/(pb)`. Write `t=(a,b)`, `a=tα`, `b=tβ`. Then `Ktαβ=x(α+β)`, so `αβ|x` and `Kt=w(α+β)` with `x=αβw`. From `(K,x)=1` we get `w|t`, so `t=wH` and `KH=α+β`. Also `K/x≤2` gives `x≤p/2`, so `0<K<p`. Therefore every Type II solution is a z=1 instance of (2) in **both** orientations `(D,V)=(α,β),(β,α)`. The "either p-slot" claim is sound at z=1.

**§2 lock.** Let `s=(P,r)` with `(s,p)=1`, which holds because `y<p`. From `rV=Hp+Dz²` and `Ap≡−Y` we get `ADZ≡HY (mod s)`. I re-derived all four congruences in (5):
* `×4FD` with `4FHD≡1` gives the first.
* `×4FH` gives the second.
* `AK≡Y+4AFDV` with the lock gives the third.
* Squaring and the first test give the fourth.

Nonvanishing holds as follows:
* Tests 1, 3 and 4 are odd because y and z are odd and A is even. **This is where oddness of both y and z is genuinely used.** For even z, tests 3 and 4 can vanish, so "odd" in the Theorem is necessary for this proof.
* For test 2, `F(Hy)²=gz²` with g squarefree gives `2v_q(Hy)≤1+2v_q(z)`, hence `Hy|z`. That is impossible because `z≤p^.01<X/U≤y`.

Size cases, with `A≤p^.001`, `Y≤p^.101`, `Z≤p^.02`, `FDV<p`, `K≥3`, `K<p`:
* **H≥p^.65.** Here `K≤(p+p^1.02)/p^.65≤2p^.37`.
  * If V≥H: `FD≤p^.35`, so test 1 is at most `p^{.001+.02+.70+o(1)}+p^.101`.
  * If DZ≥H: `D≥p^.63`, so `FV≤p^.37`. Test 4 is at most `p^{.02+2(.371+.001)}+p^{.001+.74+.101}`, i.e. `≤p^.842`.

  Both are below `p^.90`, so this case is impossible. ✓
* **H<p^.65.** Here `HY<p^.751<s`. If `ADZ≥s` then `FV≤p^.121`.
  * If H≤p^.25, test 2 is at most `p^{.121+.5+.101+o(1)}`.
  * Otherwise `K≤2p^.77`. Test 3 is at most `max(p^{.001+.77+.02}, p^{.101+.121+.65})`, i.e. `p^.872`.

  Both cases are contradictions, so `ADZ=HY`. ✓

(6): `(H,z)=1` by `(V,z)=1` and `KH=V+Dz²`. Hence `z|y`, and `aD=Hb` with `(a,b)=1`, so `D=bj`, `H=aj`. Then `r=4Fabj²−1` and `(j,r)=1`, which gives `V=jM`, `rM=ap+bz²` and `K=(M+bz²)/a`. ✓ The normalisation `j→1`, `F→Fj²` leaves r, x′, both p-denominators and z unchanged, and the credit `Fj²b` is a multiple of `Fbj`. ✓

Converse: F is integral by the congruence, and `(M,z)=1` follows from `(a,z)=1` and `z<p`. K is an integer because it equals `4FDV−p`, and it is small because `r>p^.9`. `P=c(ap+bz²)` because `Y=cbz²`. ✓

**§3 deletion.** `M≡−ap (mod b)` from `r≡−1 (mod b)`, so `‖Ap/l²‖=‖ap/b‖≤M/b=(Ap/l²+z²)/r`. Explicitly this is `≤5U³z²p^{−ε}≤p^{−ε/2+o(1)}`, using `l≥X/(Uz)` and `z≤p^{ε/4}`. ✓ Dyad range: `X/(Uz)≥p^{.05−ε/4−o(1)}>p^.039` because `ε<.04`. ✓

Exponent sums. Take `k=round(1/θ−1)∈[19,25]` for `θ∈[.039,.051]`. Then `|f^{(k)}|≍iAp/N^{k+2}∈[N^−1.52,N^−.48]`, which absorbs `A,i=N^{o(1)}`. After `k−2≤23` differences with shifts at most `J=N^.005`, `λ∈[N^−1.52,N^{−.48+.115}]`, so `√λ+1/(N√λ)≤N^{−.17}`. The A-process gives `≪J^{−1/2^{23}}=N^{−.005/2^{23}}≤p^{−2.3·10^{−11}}`. Erdős–Turán with `H=p^{10^{−11}}` then gives discrepancy `≪p^{−10^{−11}}log p`, stronger than the claimed `p^{−10^{−12}}`. ✓ This is overkill but correct; the implied constants depend only on `k≤25`.

The count `≪XU^{O(1)}log p·(p^{−ε/2}+p^{−10^{−12}})≤Xp^{−δ}` with `δ=min(ε/4,10^{−13})`. ✓ The deletion depends only on `(p,g,z,l)` and is independent of `(F,D,V,H)`, so the result holds "simultaneously". ✓ For `z∤y` no deletion is needed: the lock alone gives `(P,r)≤p^.90`.

**Interfaces** (statements only; I did not re-audit their proofs).
* HUB §1 at `B=2`, odd class, `Z=1` gives `G=g` (a prime in Γ), `credit=H_hub=Gd`, `h=1`, `y=b∈(X,2X)`, `n=4H_hub−1∈(32X,64X]`, so `n=p^{.05+o(1)}` and `m=P/n=p^{.95+o(1)}`. The count is `X/(2L^.13)`. HUB's count survives any deletion of μ-mass `O(L^−.13)`, and ours has mass `≪p^{−δ}`. ✓
* COSINE §1 gives `n=4bs−1`, credit `bs`, `G=g` squarefree with `ω(g)≤w` on primes `≤exp(L^.599)`, so `g≤exp(wL^.599)=p^{o(1)}`. Also `c∈(Y,2Y)⊂[X/U,XU]`. The forbidden-set clause accepts `Xp^{−δ}≪X exp(−L^.60)`. ✓

**Novelty vs FREE.** FREE §1 item 4 bounds `(t,P)` only for covering labels `t=4cj−1` with `j≤Xp^{−ε}`. Item 1 concerns the level k. RELABEL's arbitrary-multiplier and no-coverage label bound is not contained in either. I did no external priority check.

## 2. Replays

All replays ran in a mktemp scratch directory, with `uv`, `ulimit -v 2e6`, and a single process taking under 90 s per script. The scripts are not committed, per the task constraint; their core logic is described here.

1. **Example.** `p=32089`:
   * It is prime by trial division through 179, and `p≡169 (mod 840)`.
   * At `k=527`, `x=8154`, I looped over `G|x`, `d|x/G`, `1≤y≤5` with `(y,x/(Gd))=1`, and `T∈{1,p}`, testing `k|T+4Gd²y²`. Exactly one hit came back: `(3,9,5,p)`.
   * `n=107`, `m=3599`. All of `nm=12p+25`, `nv=p+9·25` and `hk=v+dy²` hold.
   * New payment: `r=3599≡−1 (mod 1200)`, `K=11`, `KH=V+D`, `rV=Hp+D`.
   * Exact rational check: `4/p=1/8025+1/(900p)+1/(3852p)`.
   * The other label `4FHV−1=15407` has `gcd(15407,P)=1`, while `gcd(r,P)=3599`.
2. **Congruences.** I generated 11,631 genuine Type II lifts `(F,D,V,H,z∈{1,3,5})` at 40 primes `p≡1 (mod 4)` in `(5·10⁴,2·10⁵)`, with `K<600`, `F<60`, `D<200`, and random `g∈{1,2,3,5,6,7,10}` and odd `y<400`. I checked that `s=(P,r)` divides `ADZ−HY` and all four tests in (5): **0 failures**.
3. **Converse (6).** At 60 primes in `(2·10⁴,6·10⁴)`, with `g≤7`, odd `y<60` and odd `z|y`, I took all divisors `r>√p` of `ap+bz²` with `r≡−1 (mod 4ab)`. All 2,024 instances gave valid lifts with `0<K<p`, `K≡3 (mod 4)`, `KH=V+Dz²` and `(M,z)=1`. At z=1 each is an exact ES identity. 242 of them cover y.

**Not checked.** I did not test the asymptotic size regime numerically; the lock's thresholds are vacuous at feasible p. I did not re-prove HUB, COSINE, GRH or the Hughes inputs. I did no literature or priority search and no FRONTIER placement check. Even z is outside the Theorem, as it states. Type I is outside it, as §0 states.

## 3. Required fixes

1. **§0 Result, "neither p-slot label of any Type II payment".** "Payment" is undefined. The second label is covered only at **z=1**, via the D↔V swap. For `1<z≤p^{ε/4}` only `r=4FHD−1` is covered, and the other slot `4FHV−z²` is not. Say "debt-one Type II solution (ES completion)". Also state the range `y∈[X/U,XU]` and `g≤U` squarefree there. Optionally add my completeness remark from §1 above (every Type II solution is a z=1 instance of (2) in both orientations).
2. **§1, after (1): "m need not even be 3 mod 4".** This is false for odd y: `m=4Ghv−y²≡3 (mod 4)`, as in the example, `3599`. It holds only for even y. Rephrase, e.g. "m need not have the form 4G′H′D′−1 required of a label".
3. **§2 bullets, exponent bookkeeping.**
   * Test 1 should read `.001+.02+2·.35` (plus `Y≤p^.101`), not `.001+2·.37+.101`.
   * For test 4, add the `4AFV²Y` term, `.001+.74+.101=.842<.90`. The displayed `.02+2·.371` omits it.

   The conclusions are unchanged.
4. **§2 example, "unique unrestricted minimum".** Add "at the level k=527". Unrestricted minima are per level, and debt one is attained at K=11 for the same p. Also note that the replay enumerates all lifts of debt ≤5 for both T.
5. **§2, "covers y precisely when y|Fb".** Say this F is the normalised `Fj²`.
6. **Optional, §3.** Make the `o(1)` in (7) explicit as `5U³z²p^{−ε}`, and note that `δ` absorbs `U^{O(1)}log p`.
7. **Review line.** Update it with this review.

**Triage.** BARRIER-SCOPED. It should be one FRONTIER §6 line, merged with the FREE cofactor-recycling line because the root cause (a lock plus a diophantine-approximation deletion) is the same. STATUS delta: none. Labels: §2 PROVED elementary; §3 PROVED rel. van der Corput, the second-derivative test and Erdős–Turán. The application is PROVED rel. HUB/COSINE and their inputs, including GRH and Hughes as adapted. All are appropriate as written.
