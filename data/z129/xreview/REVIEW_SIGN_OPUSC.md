# REVIEW_SIGN_OPUSC — hostile cross-lab review of z129 SIGN §5 (and its §0 delta)

Reviewer: Claude Opus 5.5 (side agent z129-rsignc). Author lab: Astra. Target: `notes/z129/SIGN.md` at `caf8aa316`.
Delta `d7d5ef947..caf8aa316`: a new §0 "Result (§5 …)" line and the new §5 (theorem, proof, "Scope of the logarithmic
threshold"). The delta touches no lane scripts or data (`git diff --stat` on `scripts/` and `data/z129/` outside `xreview/`
is empty). Inputs read: CHARGE §3 at `8c30c331b`, RELAY §§1–3 at `a25cbebb2`, CHARGE §6 at `ffbe2958f`.
§§1–4 were **not** re-audited, apart from the s=1, g=a=1 specialisation that §5 inherits.

**Verdict: ACCEPT-WITH-FIXES.** The §5 theorem is correct as stated. I checked every deduction by hand, and the
arithmetic and the lock are replayed numerically, including brute-force minima. The path-count moment argument is
sound: it is a clean branching-process higher-moment bound with an exact CRT transfer. The sharpness paragraph is correct,
but it is the classical primorial/residue obstruction and not a new barrier. The fixes concern form (§0 fields, screens,
an unpinned citation to an unmerged commit, notation clashes) and positioning (the power saving is for a relaxation, the
threshold has a known root cause, and the in-repo priority should be stated). **No CLAIMED proof. No major flaw. ES remains
open.** Triage NULL agreed. STATUS delta none agreed.

## 1. The arithmetic of a link, (6), line by line

Notation: level i, `b=b_i`, `c=b_{i+1}`, `m=4b−1` prime.
* Integrality: `4b≡1 (m)`. So `m|4p+c²` ⇒ `m | 4b²(4p+c²) ≡ p+4b²c²`, hence `k_i` is integral ✓.
* `k_i≡3 (4)`: `m≡3`, and `p+4b²c²≡1`, so `k≡3·1≡3` ✓. `0<k<p` holds since `b,c=U^{β+o(1)}` and `p>H^.5` ✓.
* `4x = p+k = 4b(p+bc²)/m`, so `x=bV` with `mV=p+bc²` ✓. `V` is integral since `4(p+bc²)≡4p+c²` and m is odd ✓.
* `(c,V)=1`: a common prime divides `mV−bc²=p`, and `c<p` ✓. Thus `d=(bc,bV)=b` and the lift `G=1,u=bc` has credit b and
  debt c ✓. It is Type II because `k | p+4b²c² = mk` ✓.
* Lock (CHARGE §3, `g=1`, `U=bc`, `R=b²c²`, `D=(U,x)=b`, `W=c>1`): `x/k≈m/4≈b`, so both left sides of CHARGE (2) are
  `U^{O(β)}`, while `k≥p/U^{O(1)}` with `p>H^.5`. The lock holds by size ✓. Hence c is the exact minimum over both types,
  all G, and all credits, and x is sterile (no ES completion at this x) ✓.
* **Uniqueness of the minimizer (not stated in the note, but true).** CHARGE §3 forces `G=e²`, `u=bc/e`. A minimizer
  needs `d=b/e`. Since `V≡−p (mod b)` gives `(b,V)=1`, every case `e>1` fails. So the credit of *every* minimizer is
  exactly b. The brute force below confirms this, including at non-squarefree b (12, 68, 117).
* "Multiplier 1": with CHARGE §6's `t=4Aλ−1` and `A=b`, we have `λ=1`. Indeed `k=V+bc²` follows from
  `m(V+bc²)=p+4b²c²` ✓ (replayed). With `λ=1<c`, no link is a compact II state ✓. **But** see F3: CHARGE §6 is not
  in the ancestry of `caf8aa316`.
* `χ(m)=−1`: `(−p/m)=1` and `m≡3 (4)` give `(p/m)=−1`, and reciprocity with `p≡1 (4)` then gives `χ(m)=−1` ✓. This is
  a *consequence* of the short-root condition, not an input. §1's equivalence is never used.

## 2. The probabilistic core, line by line

* **Disjoint layers.** `m_i∈(4·8^{r−i}T−1, 8·8^{r−i}T−1]`, so the factor-8 bands are disjoint ✓, and the digits at
  different layers are independent ✓.
* **At most one continuation.** Successors satisfy `c≤2·8^{r−i−1}T<m_i/16`. Distinct positive values below `m/2` have
  distinct squares mod a prime ✓. So the events `{c²≡−4p (m)}` over c are disjoint, and each has probability exactly
  `1/m` under uniform digits ✓.
* **The Bernoulli claim (the point I stressed most).** `N_i=Σ_v X_v`, where `X_v=n(w)` if v's unique successor event
  is w. A priori `X_v` need not be Bernoulli. It is, because out-degree ≤1 gives a path count `n(w)∈{0,1}` from every
  vertex ✓. The successor set of every v in layer i is the *whole* band i+1, so `E[X_v | later]=N_{i+1}/m_v` and
  `E[N_i | later]=a_iN_{i+1}` exactly ✓.
* `a_i ≍ 1/log U` uniformly: `log m_i = β log U+O(r)`, `r=o(log U)`, and PNT mod 4 applies on dyadic-ratio intervals ✓.
* `μ_0 ≥ (T/3)(c/log U)^r`. From `(log U)^r ≤ U^{(β−1)/4}` and `c^r=U^{−o(1)}` (since `r≪log U/log log U`), we get
  `μ_0 ≥ U^{1+3(β−1)/4−o(1)} ≥ U^{1+(β−1)/2}` ✓. Also `8^r=U^{o(1)}`, which keeps every b at `U^{β+o(1)}` ✓.
* **(7).** `N_i−μ_i=(N_i−a_iN_{i+1})+a_i(N_{i+1}−μ_{i+1})`. The second term contributes `μ_iD_{i+1}`. For the first,
  the conditional Bernoulli moment `≤C(√(Jλ)+J)` (via `E e^{t(S−λ)}≤e^{λt²}`, |t|≤1, and integrating the tail), together
  with `‖√λ‖_{2J}=‖λ‖_J^{1/2}` and `‖·‖_J≤‖·‖_{2J}`, gives exactly (7) ✓.
* **Induction.** `J≤U`, so each increment is `≤C√(2J/μ_0)+CJ/μ_0 ≪ U^{−(β−1)/4}`. Summed over `r≪log U`, this
  gives `D_0≤U^{−(β−1)/5}` for large U ✓. Markov then gives `Pr(N_0=0)≤D_0^{2J}` ✓.
* **Transfer.** A product of ≤2J path indicators is either one residue class mod a product of band primes or empty
  (two paths through the same m with different roots are incompatible). The interval count of a single class is
  `H/q+θ`, `|θ|≤1`. So each term has density error ≤1/H *whatever its period*, and the total is
  `≤(μ_0+P)^{2J}/(Hμ_0^{2J}) ≤ (2P)^{2J}/H`, where `P≤U^{(β+o(1))(r+1)}` counts the paths. With `rJ log U≤δU` this is
  `H^{O(βδ)−1}≤H^{−.8}` ✓. The note's "bounding the product periods" is superfluous but harmless.
* **Exception bound.** `exp(−2J(β−1)log U/5)=exp(−(2δ(β−1)/5+o(1))U/r)` ✓, uniformly in where the interval sits ✓.
  It is counted over integers, so it covers primes a fortiori ✓. It is effective: only PNT mod 4 is used. RELAY, which
  uses BV, is ineffective.
* **Truncation and simultaneity.** Dropping the first j levels of an `r_max` chain gives exactly the bands (5) for
  `r_max−j` with the same T ✓.
* **F1 consistency, a falsifier check I ran.** At odd squares n, `(n/m)=1` forces `(−n/m)=−1`, so no chain exists and
  all `≈√H` odd squares are exceptional *integers*. The integer bound must therefore allow `≥H^{1/2}`. The transfer
  needs `δ≲1/(15β)`, which gives `c_β≤2(β−1)/(75β)<1/37`, so `c_β/r<1/2` ✓. There is no contradiction, but the note
  should say this.

## 3. "Scope of the logarithmic threshold" (sharpness)

The construction is correct. For `p≡1` mod `Q=840∏_{l≤100T}l`, every prime `m≤100T` has `χ(m)=(p/m)=1`, and the last
band has `m_{r−1}≤64T`. `log Q=(100+o(1))U^β=o(log H)` for β<1. GRH in that one progression gives `H^{1−o(1)}` primes,
all of them hard (1 mod 840) ✓.

Challenges:
* **Root cause.** This is the classical residue obstruction, the same reason fixed polynomial identities fail on
  `p≡1` mod a primorial (Mordell/Schinzel). It is also the same `(log)^{1}` power-saving threshold already met in the
  repo: [EXSET_LINNIK_CAPS](../../../EXSET_LINNIK_CAPS.md) Thms 4.2/4.5, where a power saving needs ≫log X independent
  small-prime events, and z82 CAP_CONST (no fixed power saving at `E≤(log₂N)^{1+o(1)}` for prime-modulus large sieves). So
  it is not BARRIER-BROAD, and at most a merge into an existing FRONTIER §6 root-cause line. The note should cite this
  rather than present "sharpness" as new.
* The gap at `β=1` is undecided either way. Say so.
* The obstruction is specific to the bands (5), as the note says. It is not a lower bound for unrestricted minima ✓.
* "One terminal value gives mean ≤∏a_i" is a statement about *this method*, not a no-go. The note's wording
  ("This proof needs…") is fine. Debt 1 at the last link is just `m|4p+1` with `m≡3 (4)` in a band, which is the
  textbook Type II ES identity. So nothing is lost or gained ✓.

## 4. The comparison with RELAY, debated

The note claims a stronger exceptional estimate, tighter control of credit and multiplier, no arbitrary arrows, and no
debt 1. All four hold:
* The power saving `H^{1−c/r}` beats RELAY's `H exp(−U^{(3−α)/4−η})`.
* The credit equals the previous debt exactly. RELAY has `d=Da` with `a≈Z^{.01}`.
* `λ=1` corresponds to RELAY's `j=1`.

But the comparison mixes incomparable conclusions. RELAY's last arrow gives ordinary ES, and §5 never does. A reader
could misread "power-saving exceptional count" as progress on the ES exceptional set, which is internally
`N exp(−c(log N)^{3/4})` (STATUS §1A) and not power-saving. The note must say explicitly that the power saving concerns
the debt-chain relaxation only.

The novelty is modest: a fixed-depth chain of disjoint-band short-root events, a standard branching moment bound, and the
debts bottoming out at `(log H)^{β}`, β>1. Nevertheless it is a correct and cleanly scoped NULL.

## 5. Required fixes, by location

* **F1 (§0, form).** The second "Result" line embeds its label. Per AGENTS §2, put the §5 inputs in the **Label** line
  ("§5 PROVED rel. PNT mod 4 and CHARGE §3 (elementary), effective; sharpness rel. Dirichlet GRH").
* **F2 (§0 Scope).** Add the scope of §5: almost-all in every interval of H consecutive integers, counted over integers
  and asserted at primes `p≡1 (4)`. It is not pointwise, does not reach debt 1, has no compactness and no ES consequence,
  and its debts are `(log H)^{β+o(1)}`. Replace "logarithmic-scale" with "`(log H)^β`, β>1".
* **F3 (§5, citation).** "[CHARGE] §6" is unpinned, and CHARGE §6 exists only at `ffbe2958f` (branch
  `side-agent/z129-charge`), which is not an ancestor of `caf8aa316`. Pin it, and define the multiplier in place: `m_i=4b_iλ−1`
  with `λ=1`, from the identity `k_i=V_i+b_ib_{i+1}²`, so no link is a compact II state. Alternatively, drop the remark.
* **F4 (§0 screens).** Extend the screens to §5.
  * F1: at odd squares `(−n/m)=−1`, so there are no chains. The integer exceptional budget `H^{1−c_β/r}` exceeds `√H` since `c_β<1/37`.
  * F3: the lock's coprimality `(b_{i+1},V_i)=1` uses primality of p, so there is no assertion at composites (4545).
  * F2 and F4: not applicable, no assertion.
* **F5 (§5, positioning).** State that the power saving is for the chain relaxation, not for the ES exceptional set
  (STATUS §1A, 3/4). Cite the primorial root cause and EXSET_LINNIK_CAPS / CAP_CONST as prior in-repo instances of the
  log-exponent-1 power-saving threshold. Add "β=1 open".
* **F6 (minor, §5).**
  * Notation clashes with §§1–4: H (interval length vs. the old debt), T (`U^β` vs. `1` or `p`), J and D_i. Rename,
    e.g. `N_int`, `Y` and `Δ_i`.
  * The phrase "the right increments" in the induction sentence is garbled.
  * State the uniqueness of the minimizer (credit exactly `b_i` for every minimizer, §1 above).
  * The period bound in the transfer is unnecessary.
  * The title "Iterating the sign test" overstates the link to §§1–4: only the s=1, g=a=1 table is iterated, and the bit
    is a consequence of the short root.
  * "Review: pending" should be "none" or point to this file.

## 6. Replay (scratch `mktemp -d`, uv + sympy, `ulimit -v 2000000`, one process, each run < 60 s)

* **Chain search** with r=2 and T=1 (`b_2=2`, `b_1∈(8,16]`, `b_0∈(64,128]`) over random primes `p≡1 (4)` in
  `(10²⁰,10²¹)`. Of 809 primes, 4 have chains: `[117,12,2]`, `[68,12,2]`, `[66,12,2]` and `[68,15,2]`.
  * At all 8 levels: the integrality of k and V, `k≡3 (4)`, `0<k<p`, `x=bV`, `(c,V)=1`, `D=b`, `k=V+bc²` (λ=1) and
    `χ(m)=−1` all hold. No vertex ever had two successors.
  * CHARGE (2) holds at every level i=1. At level 0 the second inequality fails at this small p, which is expected from
    the asymptotics.
* **Brute-force minimum.** Over **all** `G|x`, `d|x/G`, `h<W`, `(dh,x/G)=d` and both types, I found no lift with debt
  below W at any of the 8 levels, including the 4 where the lock inequality fails. Enumerating debt exactly W gives a
  single minimizer per level (G=1, Type II, credit exactly `b_i`).
* **Model vs. primes**, as a sanity check only: P(N₀≥1) was 0.35% in the model vs. 0.20% empirically for T=1, and
  0.78% vs. 0.60% for T=2 (3000 primes each). This is consistent within noise (expected 10.5 and 23 hits, observed 6
  and 18).

Not checked:
* CHARGE §3's proof itself. It is relied on as previously reviewed, and the brute force corroborates it on 8 levels.
* The explicit constants `C`, `δ`, `c_β`, beyond the consistency check `c_β<1/37`.
* The uniformity of the PNT error in `a_i`, beyond the dyadic-ratio argument.
* The GRH prime count in the primorial progression, beyond the standard estimate.
* §§1–4 of SIGN.
* Priority outside the repo.
