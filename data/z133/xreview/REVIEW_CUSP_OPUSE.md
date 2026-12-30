# REVIEW_CUSP_OPUSE — hostile cross-lab review of CUSP §8 at `454ed1ff6`

Reviewer: Opus (Claude), independent of the Astra author. Target: `git show 454ed1ff6:notes/z133/CUSP.md`, the §0 "Extension" paragraph and the new §8 (§§8.1–8.4). The diff `656175cea..454ed1ff6` touches only the note; there are no new scripts or data. Inputs were checked against STABLE at both the cited pin `6a5185798` and `dab8415db`.

**Verdict: ACCEPT-WITH-FIXES.** I found no substantive flaw in §8. The required fixes concern scope wording in §0, the label and pin, and terminology. Nothing here is a CLAIMED proof. Triage: **NULL** (agree). STATUS delta: none (agree).

## 1. What §8 claims, restated

The path is STABLE §§1–4,8–9 with `a=.05` and (15) through index R, so `e_R≥L^−.005`. At the last prefix step the author picks `b∈(X_R,2X_R]` in the root class modulo `q₀=k_{R−1}`, together with markers:

* Q is m=⌊L^.8⌋ primes `q≡3 (4)`, `(p/q)=1`, plus one prime `q_*≡1 (4)`, `(p/q_*)=−1`, all in `(L³⁰,2L³⁰]`;
* B consists of `r₀` and n=⌈L^.14⌉ reserve primes near `exp(10m)`;
* `Q|k`, `x=Bbv`, `V=Bv`, and `b,v,k/Q` are rough through `p^ξ`.

The result is `≥K^{1−o(1)}` levels k at which every lift with `x/G≤P=X p^ρ` is Type II with `de|B`, covers b, and has minimum debt in `(Z_−,Z_+]`. Here `Z_±=K2^{−m}e^{±30m/√w}`. There is also a Type I companion with `G≤P`, `d≤p^ξ`, on the same scale.

## 2. Line-by-line checks (hand)

**Scales (16), §8 preamble.**
* With `a=.05`, `log(1/e_R)=12^R log 20+((12^R−1)/11)log(2·10¹²)≤5.6√w` for `R=⌊log w/(2log12)⌋`. This is `≤.005w` once `w≳1.25·10⁶`, so "eventually" holds.
* `δ₀≈2.4·10⁻²⁸`, so `a_R∈(.0495,.05]`. For R≥1, `δ_R≤10⁻³⁶<99ρ`.
* `η_R≥L^−.031`, `ξ≥L^−.032` and `log Z_−≥.048L` are all fine.
* `K=K_R>K_{R−1}`, so the levels increase, consistent with STABLE.

**§8.1 (grouped CRT blocks).**
* Fourier: for `q∤j`, `𝔼cos²(πja/q)` over a≠0 equals `(q/2−1)/(q−1)<1/2` (replayed). At most `5m/(30w)` of the q divide `j≤e^{5m}`.
* Bound on `𝔼|E|`: Parseval with `|1̂_I|≤min(λ/4,1/(π|j|))` gives `λ⁻¹2^{−m′+m/(6w)}+λ⁻²e^{−5m}`. Since `m′≥m−2m/√w`, the exponent coefficient is `−20+2ln2≈−18.6` (times `m/√w`), which is ≤−16 as claimed. Markov then gives the `e^{−8m/√w}` exception.
* Structure of E: it is a union of `≤2^{m′}` gap intervals.
* Blocks: by CRT each block sum is uniform on `(ℤ/D)^×/D` with `D≥e^{30m}`. The grid-point count gives `≤(1+o(1))(|E|+2^{m′}/D)≤e^{−7m/√w}`, and the t independent blocks give `e^{−7m}`.
* Mesh: a gap of λ/4 places an arc `(t₀,t₀+λ/4)` inside any open λ-arc. The union bound `O(2^m e^{−7m})` holds.
* Independence of the blocks from μ holds because the shifts are disjoint.
* Correct as stated. The count is also consistent: `m′≥m₀−(√w+1)(m/w+1)≥m−2m/√w`.

**§8.2 (supply).**
* Marker and reserve existence: there are at most m+2 sign constraints, with main term `e^{10m}2^{−m−2}` against GRH error `O(e^{5m}L²)`. OK.
* `log B≈10L^.94=o(η_R L)` because `η_R L≥L^.969`, and `B,Q<p^ξ`. OK.
* Bound (18): the factors are `(K₀/B₀)e^{−L^.05}` × ∏ `K_{i+1}/(B_{i+1}K_iL⁴)` × `e^{−L^.04}` per step, with `R=O(log w)` and `log B_{R−1}≤L^.12`. That gives ≥`K_{R−1}e^{−L^.13}`. OK.
* STABLE (6) at index R with bank 1, `A=Q²l`, `J=BQ²l`:
  * `J≤p^{.11η_R}` because `log B=o(η_R L)`;
  * `(q₀,A)=1` because l's primes are `≤p^{η_R/10}≪p^{η_{R−1}/s}`;
  * `N≥p^{e_R−.1η_R−o(1)}` and F lie inside STABLE §8.2's window;
  * the error `p^{.34η}(X/q₀)p^{−18η}` is far below `K/(BQq₀L³)` since `K/X=p^{−δ_R}`, `δ_R=η_R²`.
* Densities at the primes of B (`l|2B`: `2/l−1/l²`) are correct.
* Inverse counts: `≤2^{1/ξ}` values of b per k, and `≤e^{L^.04}` states per b; the latter does not need `B_{R−1}|b`, which matches STABLE §3/§9. (19) follows.
* Dropping `B_{R−1}|b` at the last step is legitimate. STABLE §4 imposes no viability beyond stage R−1, and STABLE (3) gives exact debt b for any b in the root class.

**§8.3 (coefficient exclusion).**
* The necessary tests on `F∈{x/G,G}` are `−F` or `−pF` a unit square at k. The type swap between F=x/G and F=G follows from `4x≡p`, and I replayed it (below).
* For `U|bv`, U>1: roughness gives `U>p^ξ≫Q`. The signs at the m primes q are prescribed, and the same for both types because `(p/q)=1`. Periods give `O(D2^{−m})` such U per dyad.
* Small dyads: `O(K/(BQU))` levels per U, so `O(K2^{−m}/(BQ))` per dyad.
* Large dyads up to P: I recomputed the exponent window for `N_*=D/Q`, `F_*=u(p+iK)/(4BQD)`, `u≤p^{200ρ}`. `log F_*/log N_*∈[18.99999,19.203]`, inside the claimed (18.9,19.3).
  * After 18 differences with shifts `≤N^.01`, λ lies in `[N^{−1.0000004},N^{−.618}]`, inside the claimed `[N^{−1.11},N^{−.50}]`.
  * The second-derivative test saves `N^{.25}≥N^{.2}`.
  * After 18 vdC steps the saving is `N^{.01/2^{18}}≥p^{1.89·10⁻⁹}`, above `p^{1000ρ}=p^{10⁻⁹}`. The margin is only a factor ≈1.9, but it holds.
* Error terms:
  * `Dp^{−100ρ}≤Kp^{δ_R−99ρ}` is a power saving against `K2^{−m}/(BQ)`;
  * `K/(BD)≤2Q`;
  * summing over L dyads, 2 types and `2^{n+1}` values of T is negligible against (19).

**§8.3 consequences, "v and small-G" controls.**
* x/G ≤ P: `de|B`, so the lift is Type II (`−p·de` is a nonsquare at q_*) and its credit `x/e` covers b.
* G ≤ P: `G|B`, so the lift is Type I (`−pG` is a nonsquare at q_*). With `d≤p^ξ` the roughness of bv forces `Gd|B`, so the credit is `<b` and cannot cover b. Correct.

**§8.4 (rank).**
* Reciprocity: `(r/k)=(p/r)=−1` and `(r/Q)=1`, so `(r/N)=−1`.
* H ≠ N: if N is squarefree, `(r/N)=−1` rules it out; otherwise H is squarefree and N is not.
* f = min(H,N/H) has all Jacobi signs +1 or all −1 at the reserves, with `p^ξ<f≤√(2K/Q)`. Periods mod 4B need `f≫B`, which holds because `ξL≫L^.94`.
* The loss `O(KL2^{−n}/(BQ))` beats `e^{−L^.135}` only once `.693L^.14>L^.135+log L`. That needs roughly `log L≥80`: valid, but astronomically late.
* At q: `(−g/q)=(−1)(−1)(+1)=1`. At q_*: `+1`. So `r₀` must divide g, as stated.

**§8.4 (upper endpoint).**
* The CRT switch at q is `∓2z_q[(k/q)⁻¹]_q/q`; I replayed the formula. Over one period mod `4BQ²`, `k/q mod q` is an independent uniform unit for each q, so the switches are independent uniform nonzero grid points.
* The arc `(0,Z_+/(2k))` has length `≥Z_+/(4K)>λ`, since `e^{10m/√w}>4`.
* The other orientations give `2^{m−m₀}=L^{≈6.9}` distinct z.
* For any two of these z, `z−z′=(k/∏q)t` with `0<|t|<Q<p^ξ` and `(k,x)=1`. So each prime of bv (all `>p^ξ`) divides at most one z. Since `ω(bv)≤1/ξ<2^{m−m₀}`, some z avoids all of them.
* With such a z, the II lift `G=x/g`, `u=2gz` has `(u,g)=g` (g odd) and debt 2z. The I lift `G=g`, `u=z` has `d|B/g`. I replayed both identities.

**§8.4 (lower endpoint).**
* II: (14) with `Z₀=Z_−` over the `3^{n+1}` pairs `de|B`.
* I: position count (4) with `g′=4Gd²`, which is even and not squarefree; see §3 for the replay of this extension.
* Root count `≤2^{m+1}τ(N)` (k is odd and coprime to g′). With `∑τ(N)≪(K/(BQ))L` over one unit class mod 4B, the total is `≪3^{n+1}L e^{−30m/√w}K/(BQ)+3^{n+1}K^{.995}`, negligible against (19).
* Raw-root claim: an I lift with G ≤ P and root u gives `k|1+G(2u)²`, which is the II test with `(d,e)=(G,1)`, `z=2u`. So `2u>Z_−`. Correct.

**Heuristic sanity.** The number of root classes over the allowed coefficients is about `3^n·2^{m+ω(N)}`, with `ω(N)≤1/ξ`. The slack `e^{±30m/√w}` absorbs `3^n=e^{O(L^.14)}`. So (17) sits exactly at the scale where k is divided by the root count; I see no hidden over-claim. The debt stays `≥p^{.048}`, so this gives no progress toward payment, consistent with the note's caveat.

## 3. Independent replays

Scratch directory: `mktemp -d`, `/tmp/cuspE.Fj47Tz`. Each script ran under `uv run --offline --no-project`, `ulimit -v 2e6`, `timeout 45`, as one process in well under 45 s.

1. `chk.py`, brute force over the first 25 primes `p≡1 (4)` above 1000 and `k≡3 (4)`, k<140:
   * all 9,688 lifts of both types satisfy the (9) parametrisation (`(z,e)=1`, `k|e+αdz²`);
   * 11,992 (G, type) sign tests confirm: lift exists ⇔ `−G` (I) or `−pG` (II) is a unit square ⇔ the swapped test on x/G;
   * 2,322 instances of the dual 1+4gz² reading (II `G=x/g,u=2gz`, gcd g, debt 2z; I `G=g,u=z`) hold;
   * 300 random CRT switch-formula checks pass;
   * the identity `𝔼cos²=(q/2−1)/(q−1)<1/2` holds.
2. `sl2.py`: the SL₂ correspondence behind (4)'s main term, for **even and non-squarefree** determinants g ∈ {4, 8, 12, 16, 20, 36, 48, 72, 300, 180, 112} and odd k<260 coprime to g, 1,093 cases. The sum over reduced classes of primitive representations/|Aut⁺| equals `#{c mod k: k|1+gc²}` exactly. This supports §8.4's claim that the position proof "never used squarefreeness or oddness" at the level of the main-term bijection.
3. `num.py`: the exponent windows above (ratio, λ, vdC margin, `𝔼|E|` coefficient, R example, and the `2^{−n}` against `e^{−L^.135}` onset).

## 4. Required fixes, by location

1. **§0 Extension (scope).**
   * "a separate opposite-coefficient companion has the same scale" should say: Type I lifts with `G≤P` **and `d≤p^ξ`**. Without the d restriction there is only the raw-root bound `2u>Z_−`.
   * State that this holds at `≥K^{1−o(1)}` selected levels, not at all k in (K,2K].
   * Say explicitly that rivals with `P<G<x/P` or `d>p^ξ` are not excluded. The body states this; §0 must too.
2. **§0 Label.**
   * Name the new internal inputs that §8 uses: the §8.1 block/Parseval lemma, the extension of (4) to nonsquarefree or even determinant g (§8.4, argued only as "verbatim"), (11) re-derived in a new D-window (§8.3), and (14) from §7.
   * Keep "PROVED internally" plus "cross-review owed" until the second review.
   * Change "Review: none" when the reviews are recorded.
3. **§8 pin.**
   * STABLE is cited at `6a5185798`. At `dab8415db` the cited §§1–4,8–9 differ only in wording ("distinct" bank primes, unpaid remarks; §13 is new and unused). The inputs used — (3), (6), (15), the §3/§9 inverse counts, the §4 threshold and the §9 initial count — are unchanged.
   * Re-pin to `dab8415db` or add a one-line note to this effect.
4. **§8.3 terminology.** "coefficient" is ambiguous between `x/G=de` and G. Define `F∈{x/G, G}` once and state the two tests: `−F`/`−pF` for II/I when F=x/G, swapped when F=G. The current sentence "the same is true if F is the complement x/G of an actual coefficient G" reads backwards.
5. **§8.4 (optional clarity).** Note that the position extension requires `(k,g′)=1`, which holds here because k is odd and coprime to B. Note also that the rank deletion's onset (`.693L^.14>L^.135+log L`) is astronomically late. This is harmless, since the result is ineffective anyway.

## 5. Coverage and what was not checked

* **Checked:** everything in §0 Extension and §8 by hand, line by line, plus the replays in §3. STABLE §§1–4,8–9 at `dab8415db` and its diff against `6a5185798`, for the interface only.
* **Not checked:**
  * a reproof of STABLE (6)/(16)/(17) (Vinogradov mean value), STABLE §4 viability or STABLE's sieve;
  * the full error analysis of (4) (Kloosterman/Erdős–Turán accounting, which I only spot-checked) and of §6's (11) beyond the exponent window;
  * §§1–7 of CUSP (earlier reviews `55c5f41a6`, `d49e3ed2f`, `14531ad27`);
  * GRH projection constants, beyond orders of magnitude;
  * no simulation of §8.1 in the asymptotic regime (infeasible);
  * no Lean, no priority or literature check.

## 6. Triage

**NULL**, agreed: a position and minimum estimate for a partial transfer, with no payment and no ES consequence. STATUS delta: none. This is not a CLAIMED proof.
