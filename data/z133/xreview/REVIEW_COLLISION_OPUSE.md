# Review E (Opus, hostile, cross-lab) — `notes/z133/COLLISION.md` at `c94688a63`

Reviewer: Claude Opus (side agent `z133-rcollisione`), independent of the Astra author.
Object: `git show c94688a63:notes/z133/COLLISION.md`, diff `9b6622aec..c94688a63` (lane note only: §0 additions, the §2 lock condition, new §§4–7; no scripts or data in the diff).
Focus as requested: §§6–7, i.e. whether the two new signed moments (11) are enough for four strict drops; exact costs, reductions and limits. §§4–5 got a numerics and interface pass; §§1–3 were taken as inputs.

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL (a conditional reduction, like HUB §6) is endorsed, with STATUS delta none. No CLAIMED proof of ES, no claim of ES for large primes, and no major flaw. The conditional four-drop deduction (14) follows from (11) together with the stated inputs, except for one real but local error in the §6.1 spacing step (F1 below), which is easy to repair. The §0 label understates what the result depends on (F2).

## 1. What I checked and how

### 1.1 The architecture of §§6–7, against HUB §6 (read in full at `c94688a63`)
* Row 1 of (11) is HUB (5) with the same `m₁=⌊.002w/log w⌋`, `k₁=2⌈300 log w⌉`, `β₁=.131` and parent progression (multiples of `D₁` in `(X,2X)`). The differences are that s is restricted to the §4.1 subfamily (it has a prime `r(s)∈(L^.357,2L^.357]`) and the correction is twisted, `g=r(s)d`. The note is right that HUB (5) does not imply row 1; I also see no implication in the other direction.
* Row 2 is new: all s, `g=d|D₂`, `m₂=⌊10⁻⁵w/(log w)²⌋`, `k₂=2⌈2·10⁵(log w)²⌉`, `β₂=.494`, parents in `(X/4,X/2)`.
* **Chain accounting in §7. Correct.**
  * HUB §1 at `B=D₁`, `Z=1`, zero class gives `X/(B L^.13)=X L^{−.134−o(1)}` distinct b (checked in HUB §1: the count is absolute, `X/(BL^κ)`, not relative to the progression). Also `BZ=L^{.004+o(1)}≤L^.472`.
  * The row-1 exception count is `(X/D₁)L^{−.131+o(1)}=X L^{−.135+o(1)}`. This is `o` of the supply; alternatively, HUB §1's clause allowing deletion of μ-mass `O(L^−κ)` absorbs it directly.
  * The §1 pool at `M=X L^{−.134}`, `α=.357` gives `∑R²≤X L^{.22346}` and hence `≥X L^{−.49146}` distinct c.
  * Interface to (1): `q_s≥X^{1−o(1)}≥X^.9`, since `PA=X^{o(1)}` (medium primes `≤exp(L/exp(w^.98))`, band primes `≤Z₀`). Also `g=r d≤L`; d is odd, squarefree, prime to r and below `L^.1`; `2^{m₁}=L^{o(1)}` divisors; `s≤S≤L`; one unit per b.
  * The row-2 exception count is `X L^{−.494+o(1)}`, against the supply `X L^{−.49146}` (margin `.00254`). The (9) losses at z are `≤X L^{−.4999}`, using `Δ≤I`. The `I>3` profiles cost `X L^{(.58046−I)/2}≤X L^{−1.21}`.
  * All four debts strictly decrease: `H>4b`, `b>X>c`, `c>X/4>z`, `z>X/16>a`.
* **The divisibility interface `D₂|c`. Correct.** It uses the §4.2 E-option with `E=D₂≤2^{m₁/7}`: `log D₂≈2m₂ log w=.00002w/log w`, against `(m₁/7)log 2=.000198w/log w`. The covering length `8X·2^{−m₁/6}≤(X/4)/D₂` holds because `2^{m₁/42}>32` eventually. For row 2 (`D₃=1`), `2X·2^{−m₂/6}<X/16` eventually.
* **Reciprocity behind the negative bit. Hand-checked.** Each odd prime l of g divides `Bs`, so `n≡−1 mod l` and `(l/n)=(−1/l)(−1)^{(l−1)/2}=1`. If `2|g`, then `n≡7 mod 8`. Together with `(−1/n)=−1`, this gives `(−pg/n)=−(n/p)`, so `1−(n_s/p)=1+(−pg/q_s)` on a success. `g|Bs` holds in both rows: in row 1 because `d|D₁|B` and `r(s)|s`; in row 2 because `d|D₂|B`.

### 1.2 §6.1–6.2 line by line
* **Moment exponents.** `(k/2)log T=(γ_i+o(1))w` with `γ₁=.4 log 2=.277259`, `γ₂=(4/3)log 2=.924196`. Then `γ_i>β_i` and `min(.6,γ_i)>β_i` in both rows. The `.6` comes from `k²/S=L^{−log 2+o(1)}` and the double-split cost `2^{m}2^{−w}`.
* **Truncation in (13).** With `t′=w^{3/2}`, `2kw=O(w(log w)²)`: `(e·2kw/t′)^{t′}=exp(−Θ(w^{3/2}log w))=o(L^{−20k})` in both rows. Heights `Z₀^{O(t′)}=X^{O(w^{−1/2})}`.
* **Centered moment and Markov.** `L^{−.6}(2w²)^k=L^{−.6+o(1)}` because `k log w=o(w)`. The no-singleton bound `k^k T^{k/2}` holds since `T≥1`.
* **The cycle-partition lower bound.** `distinct ≥ ½S₁^k−exp(O(k²log k))U^k` with `|S₁|≥√(2k!)U` as the split point: re-derived. It also needs `k²log k=o(w)`, which holds since `k²log k=O((log w)^4 log log w)` in row 2.
* **The contradiction.** Off the exceptions, `|S₁|<T/w³`, `N≫T/w²` and at most `T/w⁸` defective successes. Every other success has `E_s=−1`, and `|E_s|=O(w²)`. Hence `S₁≤−N+O(T/w⁶)<−T/w³`. Correct.
* **Heuristic sanity of (11).** Not a proof. In the independent model the distinct moment vanishes, and the square-root (diagonal) scale is `L^{−γ_i}T^k`, below the requested `L^{−β_i}T^k`. The Hardy–Littlewood local factors for the forms `4Bs_i−1` at `l>S` are `1−O(k²/l²)`. The F1 square falsifier holds: at a square, `E_s=−Y_s` and the distinct sum is `(N)_k≥L^{−o(1)}T^k`, which contradicts (11). I found no structural bias that would make (11) false at primes. Its strength, however, is beyond current methods (F3).

### 1.3 Numerics, replayed with mpmath (30 digits; one process, <1 s, scratch from `mktemp -d`)
* `max_y 2(H₁(y)−1)−D(y)` is attained at `(3+√5)/2` with value `.5804576`, so `.58046` is a valid upper bound. `.58046−.357=.22346>.223`, and `2·.134+.22346=.49146`.
* `θ₀=D(2)=.3862944`, `B(2)=3log3−2log2−1=.9095425<.90955`, `B(2)−.455=.45454<.455`, `θ₀+.455=.841294≤.842`, `θ₀+B(2)−.113=1.182837≤1.183`. The light exponent is `−.3869<−θ₀`.
* `γ₁`, `γ₂` and the `D₂`-versus-`2^{m₁/7}` comparison are as above.

### 1.4 Toy replay of the §1 transfer and the new §2 lock clause (sympy; one process, <40 s)
* 1,921 lifts at 40 primes `p≡1 mod 4` near `10⁵`, with random `b,s` and random `g|bs`, including nonsquarefree g, and c running over the roots of `c²≡−4pg mod n`.
* All 1,921 satisfy: k is an integer and `≡3 mod 4`; `x=bsV′`; `nV′=p+(bs/g)c²`.
* The §2 normalisation gives `gcd(U,x/g₁)=a₁(bs/g)(c,a₁)`, exactly as stated. So minimality needs `(c,a₁)=1`, and the new §2 condition is right.
* By hand: `n x=bs·nV′`, and integrality follows from `(4bs)²≡1`.

## 2. Required fixes

**F1 (§6.1, spacing paragraph; a real error, local).** The step "take factorial moment `j=⌈(log w)²⌉≤k`" fails in row 1: `k₁=2⌈300 log w⌉<(log w)²` as soon as `log w>600`, which is the asymptotic regime the note works in.
* (13) is stated only for `j≤k`.
* The additive remainder `S^j L^{−20k₁}=L^{(log 2)(log w)²−12000 log w+o(…)}` then **diverges**. So the stated bound "except on probability `O(L^−2)`" does not follow as written for row 1.
* Repair options:
  * take `j=min(k_i,⌈(log w)²⌉)`, i.e. `j=k₁` in row 1. This gives `(2w⁸e^{−c·.002w})^{k₁}`, which is far below `L^−2`;
  * or use a fixed `j>1000/c` in row 1, as HUB §6 does (there the per-label cost is `L^{−.002c}`);
  * or prove (13) for `j≤max(k,(log w)²)` with remainder `L^{−20j}`.
* Also correct the closing remark: a fixed order suffices in row 1, and the growing order is needed only in row 2.

**F2 (§0, the Label of §§6–7).** "CONDITIONAL on two open … (11) … relative to HUB §§1–4, TAIL §3, the adaptations below and their inputs as above" is too vague for the master files. State explicitly:
* the fourth arrow uses TAIL §3 (9), which is itself CONDITIONAL on the THREE stack: INTERSECT (1),(9), SIDESTEP (4) and the Hughes v1 proof internals as adapted. So (11) is **not** the only non-classical input to (14);
* §§6–7 also use COLLISION §1 (the pool), §4.1 (8) and the §4.2 covering with the E-option, the HUB §6 unsigned and spacing machinery, MANY §§3–5 and the SIDESTEP §2 inversion;
* the Result line should give the count and its scope: `≥X L^{−.49146−o(1)}` distinct second debts c, not distinct z or a.

**F3 (§6, after (11)).** Add a "Strength (Assessment)" paragraph like HUB §6's, saying:
* each row involves prime-weighted twists by `(∏_i(4Bs_i−1)/p)` of degree up to `k_i` (`≍(log w)²` in row 2) over B-intervals of length `p^.05`;
* there is no route from GRH, Burgess or Weil;
* row 2 implies a prime-cofactor drop for all but a proportion `L^{−.494}` of the `D₂`-progression;
* the independent model saves `L^{−γ_i}` with `γ_i>β_i`, and that is the only evidence;
* neither row is implied by HUB (5).

**F4 (form, §§6–7).** Fix the notation collisions:
* in §7, e is used both for the incoming coefficient `e|D₂` and, in the same paragraph, for the final coefficient (the latter as in §5). Rename the incoming one, e.g. `g₂`;
* `k` means both the lift k and the moment order `k_i`; `T` means both the lift type and the mean scale; `I` means both the profile rate and `I_s`; `N` means the block count, `∑Y_s` and `N_t`; `D` means `D(·)` and the banks `D_i`;
* add a short notation line, as HUB §1 has.

**F5 (form, §0 screen table).** In the F1 row, cite the §6 square falsifier for (11): `E_s=−Y_s`, so the distinct sum is a falling factorial.

Optional:
* In §7, cite HUB §1's deletion clause, μ-mass `O(L^−κ)`, rather than relying only on the plain count with its `.001` exponent margin.
* In §6.1, say why "min `a_s≥(1−o(1))` max `a_s`" holds per block with **relative** error `O(L^{−100}/(hw))` raised to the power `j₀`, not just additively.

## 3. Attempts to break the argument that failed
* **Could the uniform-B hypothesis fail to transfer to the sparse supplies (densities `L^{−.134}` and `L^{−.49}`)?** No. The transfer is deterministic: exception counts are compared with supply counts, and both margins are positive.
* **Could `D₁=L^{.004}` eat the row-1 margin?** No; see the HUB §1 scaling in §1.1.
* **Are the c's that row 1 produces, inside the progression divisible by `D₂`, eligible row-2 parents?** Yes: they lie in `(X/4,X/2)` and are divisible by `D₂`, and their minimality comes from the §1 lock.
* **Is row-2 inversion double counting?** No. There is one history per c, and the multiplicity per `(z,e)` is `≤L^{Δ+o(1)}` without a residue price.
* **Can the success indicator be biased by its dependence on g?** No. `q_s` and the bit do not depend on which g succeeds, and `a_s` is uniform under GRH (the conductor has `log=O(L)` and all primes are `≥L^{10⁹}`).

## 4. Not checked
* TAIL §3 (9) at the new scale `X/16` with incoming `e|D₂`. I checked only the arc-length inequality: `(X/2)L^{−.0000667}<(X/16)L^{−.00005}` eventually.
* MANY §5's covering at the tiny bank `m₂`. I checked only the parameter compatibilities: `w^.98,w^.9=o(m₂)` and `100w^.9/m₂=o(w^{−.04})`.
* Full audits of the SIDESTEP §2 inversion and of the (13) label-comparison constants; I checked them at order of magnitude only.
* §§1–3 proofs. §4.1's sieve and bounded differences, and §4.2's adaptation of MANY, beyond the numbers.
* (11) itself, which is open. HUB §1 beyond the statement used. All upstream inputs: Hughes internals, GRH, INTERSECT, SIDESTEP, CHARGE.
* Priority, Lean, and any asymptotic-scale computation. The results are vacuous numerically: F1's own crossover is at `log w>600`.
