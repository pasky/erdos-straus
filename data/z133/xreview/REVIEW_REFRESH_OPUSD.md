# Hostile cross-lab review: z133 REFRESH §§5–8 (Opus, reviewer D)

Object: `notes/z133/REFRESH.md` at `463c06889`. The diff `d1473cfc5..463c06889` (commits `4adc7a754`, `463c06889`) touches
only this note: the two new §0 paragraphs, the §4 "Interface" paragraph, and §§5–8. It adds no scripts or data. §§1–4 at
`d1473cfc5` were reviewed in [REVIEW_REFRESH_OPUS](REVIEW_REFRESH_OPUS.md) and [REVIEW_REFRESH_OPUSB](REVIEW_REFRESH_OPUSB.md),
and I did not re-review them. Inputs I read at `463c06889`: z129 CHARGE §3 (lock), z131 HARMONIC §2 (triple bound), z132
SMOOTH §§1–2 (medium set), and z133 ONETAG §0–§1 at `1f8b93247` (only enough to confirm the meaning of K). Author: Astra.
Reviewer: Claude Opus.

**Verdict: ACCEPT-WITH-FIXES, with R1 mandatory.** Until R1 lands, §§5–8 should not be cited, even as a conditional
reduction. Triage NULL and STATUS delta none are both confirmed. There is no CLAIMED proof. Every deduction I checked in
§§5–8 is valid *as an implication*. However, **the two open flux tests (F) and (F′) are heuristically false as stated.**
The edge weight leaves a systematic prime-density slope uncompensated, and that slope alone is larger than the required
budget (R1). Without R1 the conditional theorems of §7 and §8 rest on hypotheses that the standard random model predicts
fail. In §8, the losses the telescoping argument would actually incur diverge as well. A one-line reweighting appears to
fix this. The parent was alerted mid-run.

## 1. What is claimed (restated)

* **§§5–7.** Edges go from `b∈(Y,2Y]` to `c∈(Y/4,Y/2]`, with `s=gth`, `4bs−1=Pq` and `Pq | c²+4pgt²`. Each edge is a
  locked Type II lift with credit `bgh` and debt c. Assume (W), a one-giant-prime root-count estimate of order ≍, and
  (F), a single signed L² flux budget `∑_i Y_i(U_i+V_i*−2⟨u_i,v_i⟩)≪L^−1.05`. Then a path of `m≈(.05−ε)L/log 4` edges
  exists, which gives `Θ(L)` strict drops down to `p^ε`. Without (W) or (F), the note proves the sender fixed-`(g,t,h)`
  bound and the receiver triple bound.
* **§8.** New quotas and scales `Y≥L^{1000}`. The equal-q pairs are bounded and removed from the signed test:
  (19) under (W′), (20) using GRH on auxiliary characters. Then (F′), a `(log Y)^{1.05}`-weighted test on distinct-q pairs
  only, gives `≈.05L/log 4` drops down to `L^{1000}`.

## 2. Checks that pass (hand-checked unless marked)

**§5 arithmetic.**
* `4gt²(p+4g b²h²c²)≡4pgt²+c² mod n`, because `(4bs)²≡1`. Also `(4gt,n)=1`, so k is integral.
* `4gt(pt+bhc²)≡4pgt²+c²≡0`, so `n|pt+bhc²` and `x=bghV` is integral. `k=4x−p≡3 mod 4`.
* `(c,V)|pt`, so `(c,V)=1`. Hence `D₀=bh`, credit `bgh` and debt c.
* CHARGE §3 (2) holds with `R=g(bhc)²≤p^{.2+o(1)}`, `W=c` and `x/k≤p^{.05+o(1)}`. The larger left side is `≤p^{.7+o(1)}<k`.
  In §8 every quantity is smaller, so the lock also holds there.
* Drop factors lie in (2,8). There are m minima and m−1 drops. The endpoint lies in `(p^ε,8p^ε]`, and in §8 in
  `(L^{1000},8L^{1000}]`.

**(15) and (16).**
* `j₀=w−3w^.98−O(log w)`, because the interval is `(e^{100w}, Z^{1/(2w)}]`.
* `h∈(Z^{1/3},Z)` and `τ₀(h)=2^{j₀+1}≤L^{log 2}<L^{.71}`.
* `∑1/h=log(3/2)·exp(j₀+O(log w))=L^{1+o(1)}`.
* `∑_Pλ(P)=L^{1−η}e^{−O(w^.1 log w)}=L^{1+o(1)}`.
* The decomposition Pq is unique.
* The weight satisfies `a(b)∈[≫1/w,2]`.
* I checked the (W) scale by the standard heuristic: `Y λ(P)/(L φ(4sk₁))` per `(g,t,h,P)`. The q-interval is exactly
  the b-interval at `k₁=1`.

**(17).** `M_i=(Y/L)(∑1/h)³∑λ(P)=Y L^{3+o(1)}`. Removing `(c,t)>1` costs relatively `≤(w+1)L^{−100}`.

**§6, one P.**
* `bh=(Pq+1)/(4gt)` is constant on a group, and `h′∈(h/2,2h)`.
* `h′|bh` holds exactly when `k₁|b`, with `k₁=h′/(h,h′)`. If `(k₁,P)>1` the condition is impossible, because `(P,b)=1`.
* `φ(4s)/φ(4sk₁)≤k₁/φ(k₁)·k₁^{−1}≪w/k₁`.
* `∑(h,h′)/h′≪τ₀(h)`.
* Fourth moment: `r_j≤h′_j≤Z` (h′ lies in 𝒥), so `lcm≤Z³` is within (W)'s range. The Euler factor is
  `1+7/l+…`, giving `∏_{l≤Z}=L^{O(1)}`.

**§6, several P.**
* `O(1/ε)` giant q per `(c,g,t)`.
* HARMONIC §2 (3) transfers to the quadratic `c²+4pgt²` with class modulus gt. Its proof uses only simple roots, which
  holds because `(P,2pgt)=1`, together with the determinant `≥gt`, `ω≤2w` and `lcm≤Y^{.3}`.
* `∑_{n>x}n^{−4/3}≍x^{−1/3}`, which gives the factor `Z^{−2/9}`.
* For `N≥3`, `N(N−1)(N−2)≥(2/9)N³`.
* The Cauchy step `∑N∑m′²≤(∑N³)^{1/2}(∑m′⁴)^{1/2}≪M L^{O(1)}Z^{−1/9}` is correct.

**§6, key separation.**
* `gt²` determines `(g,t)` when g and t are squarefree, because the odd-exponent primes are exactly those of g.
* Shared q forces `q|gt²−g′t′²≠0`, which is impossible since `|·|≤Z³<q`.
* The sender bound `≤2^{ω(P)+1}≤L^{.71}` is unconditional.

**§7 proof.**
* The omitted masses, multiplied by `Y_i`, are `L^{.71−3+o(1)}`. Summed over `m=O(L)` levels this is `L^{−1.29}≪L^{−1.05}`.
* The Cauchy chain gives `∑TV≤√m·√(L^{−1.05})=L^{−.025}`.
* The flow argument holds: `u_i,v_i` are probability measures, `v(R)≥u(R)−TV`, and any outgoing edge at a reached debt
  extends a history. It is a correct, clean telescoping.

**§8.**
* `D=R(1)+2R(.5)+R(1.2)−1=2.67436`. `D−.8 log 2=2.11984>2.119`. (`τ₀=T^{.5 log 2}`.) These were also replayed numerically.
* `g,t,h≤Z^{.75}` and `q>4YZ/P>2YZ^{.75}`.
* Receiver: `gt²<q` fixes `(g,t)`, and `P≡−1/q mod 4gt` with `P<gt` fixes P. Hence (19) follows with `k₁≤Z^{.75}`.
* Sender: `s<q` is fixed. The identity `q|(t′c−tc′)(t′c+tc′)` with `t′c+tc′<q`, together with reduced fractions, gives at
  most one edge per `g|s`.
* Subset count `2^{2W+O(1)}`. Joint split saving `2^{−J}`:
  * In case 1 the large-prime variables are independent.
  * In case 2 the character `(g₀g′₀/·)` is nonprincipal because `g₀g′₀` is a nonsquare. Its conductor is `≤4Z^{1/2}`
    (the note's `4Z²` is a safe overestimate), and the GRH bias on `r>T^{100}` is negligible. This gives (20)
    `=M T^{.8log2+o(1)}`.
* The equal-q mixed-pair identity `q|1+64pgt²s′²` is correct.
* The (F′)→TV Cauchy step `(∑T^{−1.05})^{1/2}≍(log L)^{−.025}` is correct.
* The `(L^{1000})`/`(log L)` constants make the onset astronomically large. No effective onset is claimed, which is
  consistent.

**§4 Interface.** Not checked beyond the meaning of K: ONETAG's K includes `≤100w` medium q-marks, so `(U,K)=1` is not
vacuous.

## 3. Findings and required fixes

### R1 (mandatory, substance): (F) and (F′) are heuristically false. The PNT slope is not compensated.

Take a fixed `(g,t,h,P)` in the random-root model.

* **Incoming at c.** The weight is `∑_{q∈(Q,2Q]}[Pq|c²+4pgt²]·a(b(q))`. Its expectation is
  `≈∑_q 2^{ω+1}/(Pq)·Pq/(4sY)∝#{q}`, which is **independent of c**.
* **Outgoing at b.** This requires `(4bs−1)/P` to be prime, which has probability `∝1/log q(b)` with `q(b)∝b`. The
  factor `b/Y` in a(b) cancels the `1/n` root density, and the l-product cancels the small-prime singular factors (both
  correctly). **Nothing cancels `1/log q`.**

Hence `Y_i v_i(b)=1−(log(b/Y_i)−μ)/log Q+O(log^{−2}Q)`, while `Y_i u_i` is flat. Per dyad this gives
`Y_i∑(u_i−v_i)²≈Var(log x)/log²Q`, with `Var(log x)=.0391` for x uniform on (1,2], and `TV_i≈.085/log Q`.

* **§7.** `∑_i≈.028(1/ε−20)/L`, which is `≍_ε L^{−1}`, against the stated budget `L^{−1.05}`. So (F) fails by `L^{.05}`.
* **§8.** The weighted sum is `≈.56(.05L)^{.05}→∞`, against the budget `≪1`, so (F′) fails. Moreover the actual TV losses
  sum to `≈.061·log(.05L/(1000 log L))≈.06w→∞`. The §8 telescoping therefore cannot close in this model at all.

  In §7 the true TV sum, `≈.061 log(.05/ε)`, is still below 1 for moderate ε. There the defect lies in the stated
  hypothesis, not necessarily in the outcome.

This is the same order, `L^{−2}` per cut, that §6's last line calls fatal at mean degree `L²`. The noise term is
`Y/M=L^{−3}`, so the bias dominates it.

**Toy replay.** I used `Y=2^14`, 53 prime multipliers in [53,300], P=1, the expected root count, and the a(b) of §5 with
`l<50` (scratch `mktemp -d`, under 10 s, one process). The binned profile of `Y v(b)` over `log₂(b/Y)` octants was
1.016 → 0.980, a slope matching `log 2/log q≈.042`. The binned `Y∑(u−v)²` was 2.2e−4 against a prediction of 1.4e−4; the
difference is bin noise. With the weight `a(b)·log q`, the profile flattened to within ±0.01 and the binned value fell
to 3.8e−5, which is noise level.

**Fix.**
1. Give each edge the weight `a(b)·log q/log Q`, where `Q=4Ys/P`. The factor lies in `[1,1+log2/log Q]`. With it,
   incoming at c is `∝∑_q log q/log Q`, still independent of c, and outgoing at b is `∝1/log Q`. Nothing else in §6,
   §8.2 or §8.3 changes beyond O(1) factors.
2. Restate (F) and (F′) with these weights.
3. Add a short "model main terms agree" paragraph to §7 and to §8.4: show `Y∑(Eu−Ev)²` is at most `L^{−2.05}` per level
   (respectively `o(T^{−2.05})`) and list the residual biases. My estimate for the residual biases is that they are
   relatively ≤`L^{−9}`: primes in `(L^{10},L^{10⁹})` dividing b, `(c,t)>1`, and shared medium primes of `gt²−g′t′²`.
4. Replace §7's sentence "No main term for either marginal is required". Its accurate meaning is that no main term is
   used in the *deduction*. But (F) is plausible only if the two marginals' main terms agree to relative `L^{−1.03}` in
   L², and that was the falsifier screen this note skipped.

### R2 (form): §0 dependencies

* The §§5–7 paragraph says the deductions use "only HARMONIC §2, CHARGE §3, …". But (16) uses SMOOTH §2's medium set
  and the MESH §2 (6) mass argument (GRH at conductor `≤4pZ`). Add both.
* `Review: none` must be updated once the reviews are recorded.
* The `Result:` sentence still covers §§1–4 only. Either say "Results:" or fold in a pointer to §§5–8.

### R3 (minor, clarity)

* §6, "Several P": state that `#q≤O(1/ε)` enters Cauchy as a constant.
* §8.3: "conductor at most `4Z²`" could be `4Z^{1/2}`; the bound as written is still correct.
* §8.4: the bounds lose `T^{o(1)}` with `o(1)=O(W^{−.02})`. The margin `D−.8log2−2.11=.0098` is therefore met only at
  astronomically large T. Note this beside "no effective onset" in §0 Scope.

### No issue found with

* the same-label and equal-giant collision bounds (the §6 bullets, (19) and (20));
* the key separation via `gt²−g′t′²`;
* the sender uniqueness at fixed `g|s`;
* the exponent budgets `.71−3`, `−1.29`, `−1.05→−.025`, and `D−.8log2>2.119`.

Unomitted same-n different-factorization sender pairs in §7 are heuristically negligible. Their expected number per edge
is `≤L^{3.3}·2^{ω(P)}/s` with `s>Z`. This is consistent with (F) after R1.

## 4. Labels, scope, falsifiers

* CONDITIONAL on (W),(F) and on (W′),(F′), each **open**. This labelling is correct, provided R1 is applied: as written,
  (F) and (F′) fail the heuristic falsifier screen.
* PROVED sub-claims (the sender and triple bounds) are correctly scoped.
* The F1–F4 screens are unaffected, since the note makes no predictions at small p.
* The scope is correct: not debt one, not ES, not paid levels, at fixed prescribed p.
* Triage NULL and STATUS delta none: confirmed. The reweighted (F) or (F′) could at most become a FRONTIER §7
  sub-problem, after its own model check.

## 5. Coverage

* **Checked:** the new §0 paragraphs; §§5–8 line by line at careful-sketch level; the CHARGE §3 lock conditions at both
  scale ranges; the transfer of the HARMONIC §2 (3) hypotheses; all displayed exponents. Numeric replay: the §8
  constants and the toy PNT-slope check (one process, <1 GB, <10 s).
* **Not checked:**
  * §§1–4, which are covered by the earlier reviews;
  * ONETAG §§5–6, beyond the definition of K;
  * the MESH §2 (6) GRH mass argument, taken at its interface;
  * any truth or plausibility of (W) or (W′) beyond scale heuristics;
  * the literature or priority.
* No sweeps were run.
