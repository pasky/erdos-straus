# Hostile cross-lab review — z133 `notes/z133/PIVOT.md` at `b9ac8747e`

Reviewer: Opus (Claude), independent of the Astra author. Read via `git show b9ac8747e:notes/z133/PIVOT.md`.
In `64dabdfcc..b9ac8747e` the lane added only this note: no scripts and no data. Partners read at their pins: STABLE
`dab8415db` (whole note, with §§1–4 and 8–9 in detail), the STABLE diff `dab8415db..e18693398`, RESTART `5928746c6`
(§§0–1, 5), and CHARGE §3 (z129), both statement and proof.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor and concern form and scope. I found no mathematical error in the main
deductions. **No CLAIMED proof of ES. No major flaw.** Triage: BARRIER-SCOPED for §§2–4 (agreed) and NULL for §5. STATUS
delta: none (agreed).

## 1. What was checked by hand, line by line

**§1, the interface and parameters.** These match STABLE (1) and (15) at `i=R−1`:
* `X_R/K_{R−1}=p^{δ_{R−1}/2}=p^{e_R}`, and `e=e_i^{12}/(2·10^{12})`.
* `Δ=100√e≈7.07·10^{−5}e_i^6≥L^{−.032}` (from `e_i≥L^{−.005}`), and `Δ<.001κ`.
* `D≤L^{.033}`.
* `(2W)^D≤U^{.003}`: the exponent comparison is `.2√e L+O(L^{.033})` against `.3√e L`. This is tight in its constant
  but correct.
* `ρ_i=η_i/s≥L^{−.032}` and `g≤B_i≤exp(L^{.12})`.
* `x_q=b_iV_i` is odd, and `g|B_i|b_i`.

I verified the lift reading `G=x_q/g, u=gb, d=g, T=p/α`: credit is `x_q` and debt is b. The triple matches STABLE §1.
Every even b is unpaid, because `(j,b)=1` and the numerator `(p/α)(x_q/g)j` is odd. The CRT count `≫W/B_i` holds since
`eL≥L^{.939}≫L^{.12}`.

**§2, the slot-changing tests.**
* **(2):** I checked the following.
  * `G′=4g | x′=gbv` uses `4|b`. The gcd is `(b/4, bv/4)=b/4`, so debt is 1 and credit is gb.
  * `kh=v+pb/4`, and `4gbh=pN/k+1`; the old value is `pN/q+N`.
  * Equality forces `p | N−1=gb²`, which is impossible.
  * The third denominator exceeds `p²/(4k)>p` and is prime to p.
  * Parity separates x′ (even) from x_q (odd). None of x_q and `pjx_q` survives.
  * **Necessity is correct.** Since g is odd and squarefree, `G′u′²=g(b/2)²` forces `G′=gs²`. Coverage forces s even,
    and then `4gb | p+k`.
* **(3):** I checked these points.
  * `m,n≡−1 mod 2gb` uses `N≡1 mod 2gb` when `4|b`.
  * `p=4gav−k` with `k=2(a+v)/b`, and `h=(a+v)/k=b/2`.
  * `k<p` follows from `(a+v)/(av)≤2`.
  * The p-slots are `p(m+1)/4` and `p(n+1)/4`, and `pN/q+N>N+1`.
  * "Covers b iff `2b²|m+1`" is exact, since it is `b | ga`.
* **Examples replayed exactly.** I used rational arithmetic and sympy primality in a fresh `mktemp -d` scratch, 1 process,
  under 1 s.
  * In (2), `p=231169` is prime and `≡169 (840)`. `N=106353=3⁴·13·101`, `k=303`, and `4gb | p+k`. The old slots
    `57799, 52630306565109` and the new triple `57868, 4689281658520, 44149880` are as stated, and `4/p` sums exactly.
  * In (3), `p=141241` is prime and `≡121 (840)`. `n=70655, a=32, v=1104, k=71`, and the triple
    `35328, 72315392, 2494881024` sums exactly to `4/p`.

**§3, the sparse interpolation theorem.**
* **(4)⇒(6).** `t≡−r/q mod b` uses `(b,q)=1` (r is a unit). `σs` is invertible mod b. The size is
  `≤2(D+1)KU^{−.017}<X<b`; the factor `(D+1)` is not displayed but is harmless.
* **Determinant step.** `(y,1)` lies in the kernel, so the determinant vanishes at t. Its degree is `≤2D`.
* **Pigeonhole.** There are `(KU^{.96})^{D+1}` inputs and `≲K^{D+1}p^{1.2}` values, since `q^D|t₀|^i<q^D` and
  `max(φ,σ)=p`. The fibre is `≥U^{.88(D+1)}` because `.08Δ(D+1)L≥1.6L`. Differences respect the height bounds.
* **Proportional case.**
  * Joint content is 1 and the gcd is 1, so S is integral by Gauss's lemma.
  * Both components are nonzero by the rational-root test, since the heights are `<q`. For this, `|lead|<q` with `q>K`.
  * `S(t₀)≠0`.
* **Height inequality.** `H(J)H(S)≤2^D√(D+1)H(F)` follows from Mahler measure, Landau and Parseval. It gives (7) with
  `H(S)≤U^{.865}`, since `2^D=U^{o(1)}` because `D log 2≪Δ L`.
* **§3.2 case analysis.** I re-derived all three cases.
  * `h>j` gives `q|a`, which is impossible.
  * `h=j` gives `q | φa−σsc` and `s|a`. The dividend is nonzero, since `|sc|<p`.
  * `j>h` gives `q | sc` and `c=fC`. Multiplication by `q^{j−1}` gives `s|C` when `j>h+1`, a contradiction. When
    `j=h+1` it gives `s | φa+σrC`, and with `1+αgr²≡0 (s)` this yields `s | αgφ²a²+σ²C²>0`.
  * The root r is eliminated in every case.
* **Toy replay.** `/tmp` scratch, 1 process, <45 s each. Take `q=13·17`, `p:=101`, `α∈{1,101}`, two roots, both `(φ,σ)`.
  I searched exhaustively over small exact solutions of `φA₀(−r/q)=σsB₀(−r/q)`:
  * 2608 instances of `(deg A₀,deg B₀)=(1,2)` satisfy `f|c`, `s | φa+σrC` and `s | αgφ²a²+σ²C²`, with 0 failures;
  * 28644 instances of `(1,1)` satisfy `q | φa−σsc` and `s|a`, with 0 failures.
* **Exceptional count.** `O(K/U^{.76})·exp(O(L^{.04}))·4·exp(L^{.12})≤K/U^{.08}` since `.68ΔL≥.68L^{.968}`.
* **Application to (2).** The allocation exists prime by prime. The smaller `y≤√(N/q)≈2√g·√K·W≤K/U`, because `e,Δ≪κ`.
  From `b|p+k` and `N≡1 (b)` we get both requests, giving `≤4Dτ(q)≤exp(L^{.04})` candidates.

**§4, the inverse branch.**
* Coverage on one side transfers to the other mod b², since `N≡1 mod b²`.
* `u=(m+1)/b^j≤3K/(Zs₂)` (generous).
* `s₁ | u²+pg` (`j=1`) and `s₁ | u+pg` (`j=2`) follow from `ub^j≡1 (s₁)` and `pgb²≡−1 (s₁)`.
* The count is `Σ_{s₂}Σ_u exp(L^{.04})·#g ≪ K/√Z`, even with all `g≤exp(L^{.12})`.
* The optional `(N/q,q)=1` Hensel step is one t-class per `l|q`, which is correct.

**Compatibility with STABLE.**
* The states per q are `≤exp(L^{.04})` (STABLE §9).
* The added normalized loss is `≤exp(L^{.12}+L^{.04})(U^{−.08}+Z^{−.5})=o(exp(−L^{.2}))`.
* At `R−1` this keeps `exp(L^{.05})2^{−n}+o(e^{−L^{.2}})≤exp(−.5n_{R−1})`, since `n_{R−1}≤L^{.11}` and
  `n≥L^{.1}≫L^{.05}`. STABLE's backward induction `U_i≤exp(−.5n_i)` and the launch counts are therefore unchanged.
* **STABLE `dab8415db→e18693398` diff:** it changes nothing PIVOT uses ((15), banks, `exp(L^{.04})` multiplicities and
  §4 thresholds are the same). The changes are wording, the Vinogradov notation (d→κ) and §§5–13 guard statements.

**Compatibility with RESTART `5928746c6`.** RESTART pins the same STABLE `dab8415db` and continues with STABLE §9 at
`a=.05`. Its bank B₀ consists of odd primes, including ℓ₀ and Q. It quotes only `U₀≤exp(−.5n₀)` from the backward proof.
PIVOT's stage‑`R−1` deletion leaves that bound intact (above), and `x_q` stays odd, so §§1–4 apply on RESTART's terminal
progression as well. PIVOT does not say this; see fix 6. There is no conflict: RESTART's c replaces only the launch debt.

**§5, the small-label transfer.**
* **Algebra.** `H=(m+1)/4≡0 (g)`; `4H≡1 (m)` makes `k′` and `V` integral; and `x′=HV`. `(w,V)=1` and `(w,m)=1` (m odd,
  coprime to g, `<p`), so `d_lift=d`, credit is H and debt is w. The moduli for u are pairwise coprime, and the count is
  `≫W^{.5}`. `m|N` follows from `bw≡2 (m)`.
* **Toy replay.** For 40 hard primes near 10⁶, `g∈{1,3,5,7,15,21}` and prime `m<400`, all 3244 instances confirm:
  * k′ is integral and `≡3 (4)`;
  * `x′=HV`;
  * the lift congruence holds;
  * credit is H and debt is w.
* **CHARGE §3 applicability.** I read its statement and proof. Take `R=gd²w²=g(dw)²` with g squarefree, `g|x′`,
  `D_CH=(dw,dV)=d`, `W_CH=w>1`. Both inequalities in CHARGE (2) are `O(m^{14})=o(k′)`. The minimum debt is therefore w,
  attained in II with `Gu²=R`; uniqueness is not claimed and is not needed. At `w=1` one gets `h=1`, and the p-slots are
  `pH` and `pgV`, as stated.
* **GRH supply.** I checked the supply of prime m: `log Y₀≥L^{.93}`, the twist is ramified at p, and the main term is
  `Y/(2φ(4g))`.

## 2. Plausible failure points examined and found not to fail

* A pair with one component zero is excluded by the rational-root test.
* Rationality of `t₀` and integrality after `q^D` are handled.
* The deletion count does not need the lower coefficients or the root r: all three cases use leading coefficients only.
* The `j=h+1` divisibility needs the root relation, and the root relation is available (`s|q|1+αgr²`).
* The (8) bound is uniform in b because the deleted q's are determined by `(s₂,u,g)` alone.
* There is no averaging over p and no uniformity assumption on roots, as claimed.

## 3. Required fixes (minor; form and scope)

1. **§2, (3) slot claim.** The parity separation of x′ from x_q holds only in the covering orientation, where
   `b|ga, 4|b` gives `4|a`. The note says "In this case", which is correct, but §0 calls both tests "exact
   slot-changing". In the non-covering orientation x′ can be odd (e.g. `b=4, a=1, v=5, k=3` is algebraically consistent).
   There `x′=x_q` cannot be excluded when `k=q`; only the p-slots provably change. State this in §2 and in §0.
2. **§2 examples.** In the (3) example `x_q=(141241+23)/4=35316` is **even**. That example therefore does not illustrate
   the parity separation, which needs a STABLE-type odd x_q. In the (2) example `q=27` is not rough. Add one clause
   saying that the examples check the identities only and are not STABLE states. Also say that "9 from q enters N/k"
   refers to one allocation `(s₁,s₂)=(3,9)`; in fact `27 | N/k`.
3. **§5: say "α=p" (incoming Type I at q) explicitly.** The note uses `N=1+pgb²` throughout §5 but never names the type.
4. **§3.1 (6): show the factor `(D+1)`** in the size bound, i.e. `|yA(t)+B(t)|≤2(D+1)KU^{−.017}<b`. Cosmetic.
5. **§0 Label: STABLE `dab8415db` itself is not separately re-audited.** STABLE's review line at `e18693398` says so
   explicitly. Add that proviso, and record that the parameters PIVOT uses are unchanged at `e18693398`.
6. **Compatibility sentence (optional but recommended).** Add one line saying that the §4 deletion also applies on
   RESTART §5's continuation, since the same STABLE pin is used and `U₀≤exp(−.5n₀)` is preserved. Otherwise readers
   cannot tell whether PIVOT bears on RESTART's chain.
7. **Name collision.** `notes/z121/PIVOT.md` (and `notes/z129/PIVOTS.md`) are already quoted in WAVES and FRONTIER as
   "`PIVOT`". At export, cite this note as `notes/z133/PIVOT.md` so that AGENTS §5 grep-based consistency stays
   unambiguous.

## 4. Assessment of substance and triage

* **§3 is a real, clean argument.** It is a two-relation Siegel-type interpolation with a leading-coefficient deletion.
  It shows that on all but `K/U^{.08}` final STABLE progressions, the same-integer II→I payment (2) has at most
  `exp(L^{.04})` candidate debts among `≫W/B_i`. It does not decide existence on that list. The note says so correctly
  ("existence on the resulting list ... Neither follows from sign rank"), and this is the tied-modulus wall (FRONTIER B2)
  again.
* **§4 is a scoped no-go**: (3) needs two large fresh cofactors.
* **§5 is a partial power-factor transfer** to an unrestricted minimum at a small label. It is not coverage and not
  payment.

Triage BARRIER-SCOPED is appropriate for §§2–4. At export, merge it as one FRONTIER §6 line with the existing B2 or
STABLE-path entries rather than a new barrier, because the root cause is the same tied last divisor. §5 is NULL. There is
no HEADLINE or RECORD content, and STATUS delta is none.

## 5. Exact coverage and what was not checked

**Checked:** all of §§0–5 line by line, by hand; the exponent bookkeeping; the slot algebra; both worked examples
(replayed); the §3.2 congruences (toy exhaustive replay); and the §5 lift algebra (toy replay). For partners:
* STABLE §§1–4 and 8–9 at the level of the interfaces PIVOT uses;
* the STABLE pin diff to `e18693398`;
* RESTART §§0–1 and 5 for the interface;
* CHARGE §3 statement and proof, as applied in §5.

**Not checked:**
* the proofs inside STABLE (I relied on its reviews A–H at earlier pins);
* the GRH prime-character and Ankeny inputs;
* the HOP, FREESLOT, ROUTE and RELABEL comparisons in §1 (cited only for comparison);
* RESTART §§2–4 and 6–7;
* any asymptotic-scale computation (vacuous at computable sizes);
* priority/literature;
* formalization.

The Mahler/Landau height inequality was taken as standard.
