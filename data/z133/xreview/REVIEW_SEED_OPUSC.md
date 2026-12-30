# Review C of z133 SEED at `495db1976` (independent hostile, Opus)

Target: `git show 495db1976:notes/z133/SEED.md` (178 lines; the only file in that commit). Cited inputs read at `64dabdfcc`
(byte-identical at `495db1976` for WIDE, PRIMITIVE, CORREL, DENSE, CUT, KIT, CHARGE, FORCE): PRIMITIVE §§0–6 in full,
CUT §§0–4 in full, KIT §§0–1, WIDE §§2.1–2.3, 3, and Hughes arXiv:2612.15815v1 pp. 23–28 and 32–35 from the local
`h.txt` (PDF SHA-256 `a30be129…5bda` matches WIDE §0): §4 (4.1)–(4.5), Lemmas 25–27, (U1)–(U5), (8.5)–(8.10).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–5. The new step, the code bound in §2 that replaces
Hughes (4.3) and Lemma 27's "largest excited prime" argument, is correct as written, and I replayed its central deduction
numerically. The parameter ledger closes at both uses, with the stated margins. The fixes needed are about form and
explicitness (R1–R5). No CLAIMED proof of ES, no ES coverage and no service issue. Triage NULL is correct; STATUS delta none
is correct.

## 1. What I checked line by line

### §2 Code bound (the core novelty): correct
* **Test (3) and its bad measure.** Fix I (|I|=k), the free tuple and C⊆I with k−|C|≤⌊k/10⌋. The multipliers
  `(DZ₁−D′Z₂)T_f` are nonzero integers, so each test fails on r′-measure exactly `2·100e^{−|C|W}`. The number of tests is
  at most `(J+1)^{2K}·(e^{2W})^{2(k−|C|)}`, since every band prime is `≤e^{2W}`. The exponent is
  `≤−|C|W+4(k−|C|)W≤−.9kW+.4kW=−.5kW`, and for k=1 only C=I is allowed, giving `−W`. The prefactors `(J+1)^{2K}2^k` are
  `e^{O(K log λ)}=e^{o(W)}`, since `W=l^{.01}/2` and `K=λ^{o(1)}`. Markov at `f^{−.25}` then gives `f^{−.75+o(1)}`, and
  summing over the `2^K` sets I gives `≪f^{−1/3}`. This matches the Hughes (8.5) pattern. The first test costs
  `(J+1)^K Y′^{−.5}=f^{−.5+o(1)}`. ✔
* **Injectivity.** At an excited r=b_i, `j≡P≢0 (r)`, because r∉G′ (E′∩G′=∅). With `z=jw+hz′`, the line `[z]_r=λ′_r` is
  either impossible (λ′=[z′]) or fixes `h≡x_r·P (r)`, independently of the omission and of the other entries. So two
  successes that agree on C have `h₁≡h₂ (H)`. Subtracting the windows `h+jr∈[1/16,16]` and using
  `j₁−j₂=−T_f H(D₁Z₁−D₂Z₂)` gives `‖T_f(D₁Z₁−D₂Z₂)r‖<16/H≤16e^{−|C|W}<100e^{−|C|W}`, because every band prime exceeds
  `e^W`. Then (3) forces `D₁Z₁=D₂Z₂`, and since G′ and E′ are disjoint, unique factorization gives the same omission and
  the same tuple. ✔ The projection count is `B_*^{k−⌊k/10⌋}≤B_*^{.9k+1}`. ✔
* **(5).** `B_*^{.9k}(J+1)^{−K}≤K^{.9K}λ^{(.36−.37)K}` (B_*=KR, R≈λ^.40, J+1≥λ^.37). With `(3K)^K=λ^{o(K)}`, the sum is
  `≤λ^{−.01K+o(K)}`. It is increasing in k, so k=K dominates (but see R3 on the notation). The exceptional part
  `B_*^K f^{−.25}` is negligible because `K log λ=o(W)`. Also `ν_i(q)=1/((q+1)V_i)≤1/(qV_i)`, so the free mass is
  dominated by the test measure. ✔
* **Is Hughes's spacing used anywhere else?** Hughes (U5) says spacing "is used only for good states". In the source it
  enters only through (4.3), Lemma 27 (via i*=max I) and the DZ count in (8.5). SEED replaces all three. The
  `V_i≍_c 1` uses (Lemma 26's `Y m(a)≪1`, the forced-prime mass Δ, the `V_1^{−1}` in (8.15) and the `∏V_i^{−2}`
  normalization) are re-ledgered in §3 as `(3K)^{O(K)}=U^{o(1)}`. This needs `K log K=o(log U)`; I verified it below. ✔
* **Comparison and clean terms.** The line-restriction prime only needs to be prime to D and larger than f. Any excited
  prime is larger than `e^W=f`, so it does not have to be the largest. ✔ `log B_*^K=o(log f)` ✔. The clean part is
  `U^{−1000+o(1)}`, since `log Y′≤λ^{.02}` and `log λ=w=o(log U)`. ✔

### §3 Transfer ledger (parameter level only)
I checked: the path-prime log `K(J+1+2R)·2W=λ^{.41+o(1)}`; the path mass `RKJλ^{.02}=λ^{.79+o(1)}` and
`R log d₀≤λ^{.79}`; the (8.11) state count, using `(d₀Y′)^{1/2R}→1` (`.39<.40`) and `KJ log λ/R→0` (`.37<.40`); the
boundary count `e^{O(KW)}=e^{o(λ)}`; and the major-arc mean value with `j≈2λ/log Y′`, where
`jK log j+2Aj log U=λ^{.99+o(1)}=o(λ)`. In CORREL §6 the conductor `4U⁴T_arc<p` (`log U≪L`) and `L≤x^{.0011}` (from Y≥X)
hold, and `N′≥x^{1/6}` gives `x^{−1/24}L²≤x^{−.015}`. The exponents `.37/.40/.39/.02` are tight but consistent: the dirty
margin is `.01` and the state-count margin `.03`. ✔ I did **not** re-derive the (8.1)–(8.4) minor-arc square sum, the
Lemma 35 cube argument or CORREL §6. They are inherited from WIDE/CUT at parameter level.

### §1 Lifts and §4–§5 launch, supply and sign
* The (2) algebra checks by hand. `4g₀(p+4H²b²/g₀)≡4g₀p+b²≡0 (m)`. All levels are ≡3 mod 4 (p≡1 (8); r≡3 (8);
  `4g₀|b` and G₂ odd force `4|d₂`). `r x₀=p(r+1)/4+H²`, and `(H,x₀)=(H,(r+1)/4)=1`. `x₁=HV₁`. The CHARGE size
  conditions hold: `G u²≤p^{.2+o(1)}` at all three levels, and `x/k≈r/4,m/4,n/4`. ✔
* §4. The bilinear identity `s n_u=u n_s+(u−s)` holds, `ν=u−s≤S≤U`, and `s<e^W`, so the band factorization of `s n_u` is
  unique. `m₀=(∑_Q 1/q)∏V_i∏(1−1/q)` is the exact-exponent-one model, and `m₀≥e^{−.01Z(1+o(1))}≥T^{−.02}`. ✔ Chebyshev
  gives `T^{−1.98}` and at least `T^{1.9}` negative s. The truncation `r=⌈100 log U⌉` works because `∑V_i≈log 2` is
  bounded and `rW=o(l)`. ✔
* §5. Reciprocity gives `(r/n_s)=1` and `(−p/n_s)=−(n_s|p)=1`. PRIMITIVE §1 applies: `K≥10⁵log Z` and `W≥Z(log Z)³`. The
  union count is `T²·2^{100Z}·T·T≤T^{75}`. The interval condition is `8YT^{−5}<Y/T²`. (1) follows the CUT §2 pattern, with
  `P<r` correctly not needed: P's primes are `≤2Z³⁰<L⁸`. ✔
* **Use 1.** With `T=L`, the deletion `|Ω|L^{−1.95}=o(|Ω|/L)`. The c-count follows PRIMITIVE §6 with
  `V₆/10=10¹³t(log t)²>log B+log L+2t` and `t₆ log t₆≫log B`, and `l^{O(1)}=e^{O(t)}`. ✔ The `w²≤Z` waiver (§5) is
  sound: w² is only used, as far as I can find, through `l=O(T)` and `log U≫w`, and both hold for `Z=t≥w`.
* **Use 2.** Deletions `T^{−1.95}=o(1/(l n_*))`, since `T^{.95}≫l=e^w`. The bank parameters check:
  `N D₀≍|Ω|/l`, a q lies in at most D₀ banks because banks at a given b are disjoint and each q has `≪2^{J₀}/R₀` roots,
  and at least `≫|Ω|/L` distinct b have a bank. These match KIT §1 (1) with `n=n_*`, P odd and `X^{o(1)}`, and `4g₀|b`. ✔
  Use 2 only needs Z=w⁴ to satisfy `K log λ≥10⁸ log U`, i.e. `w≳(log Z)³`. In principle Z could be much larger. That is
  not a flaw.

### Labels and scope against older results
* "Improves PRIMITIVE's `10²⁰√t log t` asymptotically" is correct. PRIMITIVE's binding constraint is
  `log B≍Z(log Z)²<log U∝w²` (spaced bands, `K∝w`). SEED's is `K log λ∝(Z/log Z)w≳log U∝Z(log Z)²`, i.e.
  `w≳(log Z)³`. The distinct-b and distinct-c counts have the same shape as PRIMITIVE (3)–(4). The §6 assertion that
  polylogarithmic l (`w=A log t`) cannot close this ledger is correct for this ledger: `m₀` forces `K log K≲Z`, the code
  margin saves only `O(K log λ)`, and use 1 needs `Z≈t`.
* The CONDITIONAL label (GRH plus Hughes internals as adapted) is equivalent in substance to PRIMITIVE's, CUT's and
  KIT's "PROVED relative to … in conventional terms conditional". Triage NULL is consistent with PRIMITIVE and KIT.
  FRONTIER quotes neither PRIMITIVE's scale nor KIT's bank size numerically, so no master file has a stale quote.
  "Review: none" was accurate at the pin.
* Use 2 is correctly scoped as a dichotomy with no claim of which branch holds. Use 1 and use 2 are flagged as different
  populations. ✔

## 2. Independent replays (all in `mktemp -d` scratch, uv, `ulimit -v 2000000`, each run under 45 s, one process)
1. **Parameter margins in log space** (`margins.py`), for use 1 at t∈{10³⁰,10³⁵,10⁴⁵}, both endpoints, and for use 2 at
   its threshold:
   * `K log λ/(10⁸ log U)=100` exactly at use 1's lower endpoint, which is the designed 10²⁴ vs 10²² slack; at the top it
     is ≥303.
   * `K log K/log U≈10^{−18}`; `log B/log U=.04`; `K log(3K)/Z≈.009<.02` (the m₀ bound).
   * The sqrt-saving ratio `.004K w/(1100 log U)≥3.6·10⁴`.
   * **Nonemptiness:** use 1's range is nonempty only for `t=log log p≳3.13·10²⁹`. Use 2 needs `w=log log X≳2.41·10³¹`.
2. **Lift identities** (`lifts5.py`): random primes `p∈[10¹²,10¹³)` in the six classes, g₀∈{1,2}, toy D and E divisors,
   m from the divisors of `b²+4pg₀` with `m≡−1 (4g₀)` and `m>16b`, launch r≡3 (8) with `(H,(r+1)/4)=1`, and toy third
   lifts with `n|c²+4pea²`.
   * Checked: integrality, ≡3 mod 4, `0<k<p`, `r x₀` and `x₁=HV₁`, the coprimalities, the exhibited (credit, debt) pairs
     `(1,H),(H,b),(bs,c)`, and the debt being unchanged in the reduced form `(e,au₂)`.
   * Result: **1,235 level-0/1 pairs and 600 level-2 lifts, 0 failures.** These are identities only; no minimality or
     lock check was possible at toy size.
3. **Code-lemma deduction** (`code2.py`): k∈{2,3} toy bands of primes in [7,97), J=2, 4–6 excited primes per band,
   z′=e₁, random real r (denominator 10¹²) and random lines λ′. I enumerated all omissions × tuples × admissible h.
   * Over **1,883 pairs** of successes agreeing on a nonempty C: `h₁≡h₂ (H)` held in every case. Whenever
     `D₁Z₁≠D₂Z₂`, `‖T_f(D₁Z₁−D₂Z₂)r‖<16/H` held in every case. `D₁Z₁=D₂Z₂` never occurred with different
     (omission, tuple).
   * Result: **0 violations.** This validates the signs and the division by H in §2. It is not a test of the measure
     bound, which was hand-checked above.

## 3. Required fixes
* **R1 (§0 Scope).** Add the numerical-vacuity statement used in PRIMITIVE, CUT and KIT §0: use 1's range is empty
  unless `t≳3·10²⁹`, and use 2 needs `log log X≳2.4·10³¹`. Only "no effective onset" is stated now.
* **R2 (§6).** The link `[RESONANCE](RESONANCE.md)` (`49e340ed9`) does not resolve at the pin. RESONANCE.md is absent from
  `495db1976`, and `49e340ed9` is not an ancestor of it. Mark it as a pin on a separate branch that resolves on
  integration, as KIT §0 does.
* **R3 (§2, (5)).** The exponent `.9K+1` should be the per-I bound `B_*^{k−⌊k/10⌋}≤B_*^{.9k+1}`, with one clause saying
  the sum is increasing in k, so k=K dominates. As written, K and k are conflated.
* **R4 (§3).** Add one sentence stating that every K-dependent factor used from Hughes §§5–8 is
  `≤exp(O(K log(Kλ)))`. Here `K²≫log U` (K≍Z/log Z, log U≍Z(log Z)²). So WIDE's ledger, where `K²=w=o(log U)` silently
  absorbed any `e^{O(K²)}`, does not transfer automatically. I found no such factor; this is an explicitness fix.
* **R5 (§0/§1 use 2).** Define "a changed tag count": `D₀=C2^{J₀}/R₀` with `J₀=⌈10⁹Z log Z⌉` at `Z=w⁴`, in place of KIT's
  `C2^J/R` at `Z=w^{1.2}`.

Recommended, not required:
* Rename the §2 locals that collide with §1 (H the common product vs the first debt H; P=Da vs the launch product P;
  S the sector index vs ⌊T²⌋).
* Write "as cited there" for HARMONIC §3 (via PRIMITIVE §6) and BIT §2 (via DENSE §2) in the label inputs.
* Note that `w²≤Z` is stronger than the §§1–4 uses need (`w≤Z` suffices for `l=O(T)` and `log U≫w`).

## 4. Not checked
* A reproof of Hughes §8 minor arcs (8.1)–(8.4), Lemmas 31 and 35, or (8.12)–(8.15) beyond the parameter level.
* The proofs of CORREL §6 and WIDE §§2.2–2.3, the GRH inputs, PRIMITIVE §1's lemma, DENSE §2 and CHARGE §3. These are
  inherited, with their own reviews.
* The E-test draws and the Erdős–Turán/CRT discrepancy argument beyond its sizes.
* Minimality at toy size, onset, priority and external formalization.
* Downstream value of the larger banks for KIT §§2–7. SEED claims none.
