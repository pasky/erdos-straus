# REVIEW_STABLE_OPUSF — hostile cross-lab review of z133 STABLE §§8–9 at `88a5d4474`

Reviewer: Claude Opus (Pi side agent z133-rstablef). Author: Astra. Object: `notes/z133/STABLE.md` at `88a5d4474`.
The diff `0a59f1d55..88a5d4474` touches only this note (+86 lines: the §0 "Extension" paragraph and §§8–9). It adds no
scripts or data.

**Verdict: ACCEPT-WITH-FIXES** (form and scope only; I found no mathematical error). **Triage:** NULL (pointwise partial
transfer, unchanged). STATUS delta: none. No CLAIMED proof of ES; nothing here bears on payment or on ES itself.

## 1. Coverage

Checked line by line:
* the §0 Extension paragraph;
* §8 opening and (15);
* §8.1, the full Linnik/Vinogradov congruencing proof of (16);
* §8.2, the Taylor-shift reduction, the separated coordinate and (17);
* §9: Theorem, uniformity checks, the recursion for U_i, Examples and "Cost to payment".

Checked at exponent level, as interfaces used by §9:
* §1: lift algebra, the gcd, full credit, and that the debt is c;
* §2: (4)–(6), the floor and Erdős–Turán step, sieve densities, error aggregation and the dimension-three lower bound;
* §3: the rank count (7) and the inverse multiplicity bound;
* §4: thinning, the threshold, the U_i recursion, base and onset, and the launch;
* CHARGE §3 (2) at the launch, uniformly in a≤.1.

**Not checked:**
* §§5–7;
* the external inputs themselves (GRH bounds, the fundamental lemma, PNT and Mertens);
* toy tests of the asymptotic ranges, which are numerically vacuous;
* priority;
* Lean.

## 2. Replays

All replays ran in scratch `mktemp -d` under `uv`, with `ulimit -v 2e6`, `timeout` and one process, each under 5 s.

1. **Taylor coefficient** (sympy). For `f=C/(qA(n+c))` the order-m coefficient is `(−1)^m C/(qA(n+c)^{m+1})` for
   m=1..5. This matches the displayed §8.2 formula, with no factorial.
2. **Congruencing recursion exponent** (sympy). With `l=U^{1/d}`,
   `2b/d+(d−1)/2+d+(1−1/d)(2b−K*+Δ_b) = 2(b+d)−K*+(1−1/d)Δ_b` holds identically. The difference simplifies to 0.
3. **Parameter inequalities in §8.2** (mpmath, 50 digits). The grid was e=10^{−k/20} for k=20..399 (so e from 0.1 down
   to 10^{−20}), with a_i∈{.0005,.01,.05,.099,.1} and a_i≥e. With d=⌈2λ⌉+2, m=⌊λ⌋+2, r=⌈5d log d⌉, s=rd and
   η=e⁶/10⁶ I checked 13 inequalities, and none failed anywhere:
   * d≤3/e, d≥20 and m≥11;
   * 1≤m−λ≤2;
   * e/(4s)>200η;
   * s≤6d² log d≤54e^{−2}log(3/e);
   * K*(1−1/d)^r≤d^{−3} and (1−1/d)^r≥d^{−6};
   * the Taylor remainder exponent <−.1;
   * separation, .4m(e−1.1η)>3.2e;
   * the |θ_m| window, (−2.1e, −.9e).

   (A naive float run gave spurious failures below e≈10^{−14}. They were rounding artefacts and vanish at 50 digits.)
4. **Example formula.** Iterating log(1/e) ↦ 12 log(1/e)+log(2·10¹²) reproduces
   `.001w+((12^{R−1}−1)/11)log(2·10¹²)` exactly. This was for w∈{10⁶,10⁹,10¹⁵} and R∈{1,2,3,⌊log w/(2 log 12)⌋}. The
   ratio to the cutoff .005w is at most .27, at w=10⁶ and R=3.
5. **Newton/Hensel fibre bound in §8.1** (brute force). For d-tuples mod l^d with distinct residues mod l, I counted the
   maximal fibre of (Σy^j mod l^j)_{j≤d}. For (d,l)=(2,3),(2,5),(2,7),(3,5) it is 6, 10, 14 and 750. These equal
   d!·l^{d(d−1)/2} **exactly**, so the bound is valid and tight.
6. **(17) sanity check** (d=2, s=2, H=5, points one box-width apart in coordinate 2, adversarial coordinate 1). The left
   side is about 2·10^{−5} of the right side. This is a weak test that only confirms the direction.

## 3. Substance: line-by-line findings

**(15) and the exponents.**
* `e_{i+1}=η_i²/2=e_i^{12}/(2·10^{12})` ✓.
* For i≤R−1: `η_i≥L^{−.03}/10⁶≥L^{−.031}`; `e_R≥L^{−.06}/(2·10^{12})≥L^{−.061}`; `ρ_i=η_i/s≥L^{−.032}` ✓.
* `Σδ_i/2=Σ_{i≥1}e_i ≤ 2e_1 = a^{12}/10^{12}`, so `a_i>.99a` ✓.
* The cutoff with `log(1/e_{R−1})≥12^{R−1}·log 10` gives `12^{R−1}≤.001w`, so R=O(log w) ✓.
* `n_{R−1}≤(100w)^{R−1}(L^{.1}+1)=L^{.1+o(1)}`, because `(R−1)log(100w)=O((log w)²)=o(w)` ✓.
* `log B_i≤log Q+n_i(20w+1)≤31wn_i≤L^{.12}` ✓.

**§8.1 (16).** The whole recursion is correct:
* the union-plus-Hölder bound for diagonal entries (`d²U·J_t^{1−1/t}`);
* the case split `J_t≤(2d²U)^t`;
* the d³-prime cover, since the product of differences ≤U^{d(d−1)/2} has fewer than d³ prime factors >U^{1/d};
* Cauchy–Schwarz cancelling `J_t^{1/2}` and giving `4d⁶`;
* splitting `|F|^{2b}≤l^{2b}·mean_a|F_a|^{2b}`;
* translation invariance, so that the congruences hold mod l^j;
* the count of lifts, `l^{Σ(d−j)}=l^{d(d−1)/2}`;
* Newton (l>d) and the Jacobian `d!·Vandermonde`, a unit, which gives a unique Hensel lift;
* `l^d>U` for uniqueness in the range;
* dilating the residue class to length ⌈U/l⌉.

The exponent identity (replay 2) gives the factor `Δ_{hd}=K*(1−1/d)^h`. Case 1 is dominated, since `K*h/d≤hd`. The
constants come to `exp(O(r²d log d))=exp(O(d⁵))`. The prime supply holds because `log U≥d^{−6}L^{.98}−O(d)≥L^{.94}`.
This is Linnik's p-adic form of the classical Vinogradov MVT, and it is correctly carried out for this range.

**§8.2.** All the following are correct:
* Shifting by h≤H costs O(H).
* The remainder `F(H/N)^{d+1}=p^{−.18+o(1)}`.
* Coordinate m sits below 1, with no wraparound. Its spacing `≥(m+1)|θ_m|/(2N)≥p^{−3.2e}` exceeds the box side
  `1/(sH^m)`, since `H^m≥p^{.4e(λ+1)}`.
* (17): the iterated 1-D Gallagher inequality with Parseval, each differentiated coordinate costing `(2πsH^j)²`, gives
  `(16π²s)^d H^{K*}J_s`.
* The step 2s-th moment ≤ N^{−.9}, then Hölder, then `p^{−100η}`, which needs `.45(e−1.1η)/s≥100η` (true with large
  room).
* Uniformity in the frequency h≤p^{20η}, through the stated F window, so Erdős–Turán gives the discrepancy p^{−19η}.
* B enters only via `B=p^{o(η)}`, because `L^{.12}/(ηL)→0`.

**§9 uniformity.**
* §2: the aggregated error `p^{3η}·Np^{−18η}` is far below `K/(BqL³)`, since `p^{−14η+δ}≤exp(−13L^{.969})`. The sieve
  product is ≫(ρL)^{−3}≥L^{−3}, with absolute constants.
* §3: P≤exp(L^{.12}), far below the dyad scale p^{ρ}≥exp(L^{.968}). So (7) is absolute, with the factor L for the dyads.
* State multiplicity: `2^{1/ρ}`.
* Inverse multiplicity: `(n+2)^{⌈1/ρ⌉}·2^{3/ρ}·2^{1/ρ}·2≤exp(L^{.04})`. Here `1+αgc²<p³` because `g≤L^{30/ρ}=p^{o(1)}`.
* §4: the threshold is `p^{e_{i+1}−δ_{i+1}}/(B_{i+1}L⁴)≥p^{e_{i+1}/2}≥exp(L^{.939}/2)`, beating B=exp(L^{.12}). The
  last-stage CRT gives `p^{e_R}/B_{R−1}`.
* The recursion `U_i≤exp(L^{.05})[2^{−n_i}+B_iU_{i+1}]` is re-derived correctly; the parent fails, so the child is
  discarded, with absolute constants.
* Induction onset: the base `U_{R−1}≤exp(L^{.05})2^{−n_{R−1}}≤e^{−.5n_{R−1}}`, because `.19n≥L^{.05}`. The step uses
  `L^{.05}+31wn_i−50wn_i≤−.5n_i−log 2` ✓.
* The launch: `U_0K_0/B_0≤e^{−.5L^{.1}}K_0/B_0` against `≫K_0/(B_0tL³)`. Dividing by the multiplicity exp(L^{.04})
  gives the stated `(K_0/B_0)exp(−L^{.05})` distinct k_0 ✓.
* CHARGE §3 (2) at the launch (R=b_0², g=1, D=1, W=b_0): both left sides are `≤O(t²b_0⁸+b_0⁶)≤p^{.8+o(1)}`, while
  `k_*≈p/t`. The margin is uniform in a≤.1 ✓.

**Adaptivity.**
* Retention is quantified over **every** (type, g, root class), so choosing these after k_i and b_i is legitimate.
* Children of one parent have distinct b, because the V-interval is shorter than 1.
* The lift algebra checks out:
  * `G=x_i/g` is an integer because `B_i|b_i`;
  * `d=(gc,g)=g`;
  * the congruence `T+pgc²` with `α=p/T` holds;
  * banks B_i and B_{i+1} sharing primes does no harm.

**Exact powers.**
* The step ratio is `>p^{δ_i/2}/2≥exp(L^{.939})/2`, which beats the claimed `>exp(L^{.93})`.
* Examples: a=exp(−.001w/12^{R−1}), so `2X_0≤exp(L^{1−.0005/12^{R−1}})`, and every k_i≤2K_i is below that too.
* For R=⌊log w/(2 log 12)⌋ we have `12^{R−1}≤√w/12`, so `a≤exp(−.012√w)→0` ✓.
* "Cost to payment": `Σδ_i/2<.01a` and the bound `aL/(δ_0L/2+log 2)` are correct.

**Debate points.** None of these is an error.
* The extension is a robustness result for a method whose total log-drop is capped at <.01·aL, and the note says so. It
  buys uniformity, not progress toward a debt of one. NULL is the right triage.
* "Length ≍ log log log p" is accurate only as "achieved length ⌊log w/(2 log 12)⌋, and (15) caps R at O(log w)". The
  lower order is a construction and the upper order is the method's own cutoff, not a theorem about all chains.
* With (15) the numerical onset is far better than with (1): a factor-2 first drop needs
  `L>2·10^{12}·log 4/a^{12}≈2.8·10^{24}` at a=.1, against ~10^{241} under (1). It is still vacuous.

## 4. Required fixes, by location

1. **§0 Extension.** State that in the growing-R and a→0 regimes the drop exponents δ_i/2 depend on p, so the steps are
   `>exp(L^{.93})` and not power factors. The first §0 Result says "power-factor" only for fixed R; make that contrast
   explicit. Replace "can have length ≍ log log log p" with "can have length ⌊log w/(2 log 12)⌋ (and (15) caps R at
   O(log w))".
2. **§0 Review line.** Replace "none" with this review and its scope (§§8–9 line by line; §§1–4 interfaces at exponent
   level; §§5–7 not covered).
3. **§8 notation.** Several symbols are overloaded and invite misreading of ρ_i and the sieve:
   * s is both the §2 sieve constant (ρ_i=η_i/s) and the §8.1 moment order;
   * d is both the degree and the gcd d of §1;
   * m is both the coordinate index and the variable of (4);
   * r is both ⌈5d log d⌉ and the primes r of §§2–3;
   * l is both the congruencing primes and the §5 prime l;
   * b is the debts b_i, the §8.1 tuple length and the box sides b_j;
   * a is both the exponent and a residue mod l.

   At minimum rename the §8 moment order and the degree; the note already flags s and F.

Recommended, not blocking:
4. **§8.1.** Add a textbook pointer for (16) as a cross-check of the self-contained proof: the classical Vinogradov MVT,
   e.g. Vaughan, *The Hardy–Littlewood Method*, Ch. 5. Note that only the exp(O(d⁵)) dependence on d is used.
5. **§3 (pre-existing) wording.** "The Legendre columns … fail to span the full binary space" should read "the bank rows
   fail to span F₂^{ω(k)} (equivalently the columns at the primes of k are dependent)". The argument that follows uses
   the correct notion.
6. **§8.2.** Say explicitly that the lower bound for |θ_m| absorbs the factor 2^{−(m+1)} from n+c≤2N, via d=o(eL).
7. **§8 opening.** Optionally record the (15) onset estimate next to the old "already a factor two" remark in §1.
