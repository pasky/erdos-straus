# Hostile cross-lab review: z128 SMALL (Opus 5.5)

Reviewed object: `notes/z128/SMALL.md` at commit `78d9b4014` (Astra author). `git diff 752b47eba..78d9b4014` touches
**only** that note: the lane adds no scripts or data, so there is nothing of the lane's to replay. Everything below is
an independent hand check, plus one bounded toy replay of my own (§D).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical gap in §§1–7. Every main deduction, as stated for sufficiently
large q, survived a line-by-line check. The fixes concern scope and comparison wording (R1, which is required before
export), exposition of the (G) normalisation (R2), notation (R3) and labelling of the §7 heuristic (R4). There is
no CLAIMED ES proof, no flaw that needs an alert and no service issue.

**Triage:** RECORD (repository comparison only), confirmed. It replaces the absolute-exponent polylog log-cap
`(log U)^C` at primes `p≡1 (8)` with `log U·log₂U`, without GRH, at `U=log q`. Here q is the least prime `≡3 (4)`
nonresidue, not the least nonresidue ℓ (see R1). Under Chowla, `CAP_CONST` Q gives only `(log U log₂U)²`, so this also
beats that rate unconditionally at primes, with unrestricted root support. This result meets, exactly, the
synchronized-subset barrier of z80 (FRONTIER: "full QB support forces `log L ≫ log U·log₂U`"). That is a strong
consistency check, not a defect.

## A. Line-by-line check of the main deductions

**§1 setup.** p≡1 (8). By minimality of q, every prime `t≡3 (4)`, `t<q` has `(t/p)=1`, hence `(p/t)=1` (p≡1 (4)). By
CRTWIND L4 (proof read), `q+2≤√(p+8)`, so `U≤½log p+O(1)`. In the GRH branch, every prime `<ℓ` is a residue. ✓

**§2 donors (prioritised).**
* `z=10⁴Z`. There are `#{primes in (z/2,z]}∼z/(2log z)=5000Z/log z∼5000 log U>1000 log U`, but only for large U.
  Since `log z=log 10⁴+log₂U+log₃U`, the onset is around `log₂U≳2.6`. No onset is claimed, so this is fine.
* `binom(1000 log U,200 log U)≥5^{200 log U}=U^{321.9}≥U^200` ✓. `log D₀=a log z∼200 Z` ✓. There are a dyads, and
  `a≤log D₀` ✓.
* **(G) use.** I checked this against the exact (G0)/(G1) in H4_NOT_POLYLOG Lemma 7b, with conductor bound
  `U_G:=4D₀` and `x∈{X₀,2X₀}`, `x=U_G^{B(1+o(1))}`. The range `U_G^{6c}≤x` holds once `B>6c`. (G0) gives a total
  primitive error `≤C_G x[exp(−B/κ_G)+B²/(4D₀)]`. If an exceptional ψ exists, (G1) with `(1−β)log x≤B(1+o(1))/κ_G`
  gives `≪x·B·exp(−B)+o(x)`. This is the note's `exp(−cB)+(B+1)exp(−B)+o(1)`.
  * Orthogonality at the single modulus 4d contributes the factor `1/φ(4d)` to both the main term and the error. The
    bound is therefore **relative** to `x/φ(4d)` and uniform over all d at once, since the conductor bound is common.
  * Distinct characters mod 4d have distinct primitive inducers of conductor `≤4d≤4D₀`. Imprimitive and prime-power
    corrections are `O(ω(4d)log x+√x)`. ✓
  * The exceptional character is fixed by `U_G` before d is chosen. If its odd conductor part has a prime factor in
    `(z/2,z]`, omit that prime. Otherwise `cond|4d` forces conductor `|4`, which is not exceptional for large `U_G`. ✓
* **Pigeonhole.** The d in one dyad give `≫(U^200/log D₀)·X₀/(D log X₀)` pairs (d,t) with `t=1+2db₀`. There are at
  most `X₀/D` odd values of b₀. t determines d given b₀, so one b₀ yields `≫U^200/(log D₀ log X₀)≥U^55` distinct
  primes. Also `(t−1)/2=db₀|H=b₀∏l` ✓. H is odd ✓, `log H≤log X₀+z=O(Z)` ✓, and `X<q` since `Z=o(U)` ✓.
* This is Erdős's p−1|L construction at Linnik range. It is correctly distinguished from `CAP_CONST` Q, which needs
  `>Y^{1/2}` primes for a large sieve and hence Chowla.

**§3 switch.**
* The second moment over integer pairs is `O(B₁²N+X⁴N²)`. Off the diagonal, `(·/tt′)` is nonprincipal with period
  `≤X²` and complete sum 0, so the incomplete sums are `≤X²` ✓. This gives `O(B₁²/N+X⁴)=o((B₁/log B₁)²)` bad
  integer pairs ✓.
* For q≡3 (4), the target is `(b/q)=+1`. Two primes of the commoner sign use only PNT mod 4, with no equidistribution
  mod q ✓.
* For q≡1 (4), we need `(b/q)=−1`, i.e. both signs among primes of size `q^{o(1)}`. That needs GRH, and GRH works
  because `log B₁≥5·200Z≫log U` ✓.
* `b≡1 (4)` ✓. `(p/b)=1` since `2X⁵<q` ✓. `|Σ_t|<N/2` implies more than N/4 minus signs, giving `≥U^50` donors for
  the `U^42×U^8` blocks ✓.

**§4 correction primes.**
* (2): the fundamental lemma / linear sieve with `s=0.2U³/(11 log U)→∞`, Mertens `∏(1−1/(l−1))≍1/log U` and the BV
  remainder at level `V^{.2}` give `|P|≫V/(U³log U)` ✓.
* (3): Bonferroni with remainder `e_j`, j≈log U, `d≤U^{11j}=exp(O(log²U))`.
  * Every twist `χ_{4d}·ψ` with `ψ(v)=χ(v²)` has a q-component of odd order >1 when q≡3 (4), so it is **nonreal**.
  * The classical zero-free region for complex characters has no exceptional zero. It gives
    `≪V exp(−c′U^{3/2})` uniformly for `log(4dq)=O(U)`. Summed over `exp(O(log²U))` moduli this is negligible ✓.
  * The remainder is `(V/log V)(log(11log U)+O(1))^j/j!+V/log^A V`. With j≈log U the first term is
    `(V/U³)·U^{−(1−o(1))log₂U}`, which is `o(|P|)` ✓. Uniform in χ ✓.
  * When q≡1 (4), ψ can be real: it is the Legendre symbol when χ is the quartic-residue character on squares. GRH is
    genuinely needed there, and the note states this only tersely (R6).
* Coverage: `E|(1+χ(v²))/2|²=½+½Re Eχ(v²)≤.51`. The sum over at most q characters of `.51^{10U}` is `e^{−5.7U}`.
  Markov and Fourier inversion then give every square ✓. Repetitions are `O(n²/|P|)` ✓.

**§5.1 (high order).**
* `|F|≥binom(U^8,U^5)/(m₀D_{i−1})≥exp(3U^5log U−21U⁴)>V²` ✓. A nonzero difference has at most `O(U^5Z/U³)` prime
  factors >V ✓.
* Hence `Σ_{v∈P}C_v≪U²Z`, and `Pr(C_v>U^9/V)≪Z log U/U⁴`, which is even better than stated ✓. Markov over blocks and
  a union over the n≈20U steps both give o(1) ✓. Good blocks have at least `V/U^9` images by Cauchy ✓.
* The order of `ξ_{v_i}`, which is >2 and divides `v_i−1=2R` with R being `U^11`-rough, forces `ord ξ_{v_i}²=R′>U^11` ✓.
* Squaring kills the later components, which have order ≤2. The old components mod `m₀D_{i−1}` are constant on F ✓.
* Arc count: a character of order m sends at most `(v−1)(δ+1/m)` units into an arc of length δ. This gives
  `≤2V(4U^{−12}+U^{−11})<V/U^9` ✓, a contradiction. Units hold since donors are `<V` and `≠v`.

**§5.2 (quadratic).**
* With the old components fixed, `‖ξ(t)‖≤U^{−17}<1/4` admits at most one sign `(t/v_i)`. By reciprocity
  (`v_i,t≡3 (4)`) that is half the units mod t ✓.
* There are `≤V2^{−100U}(1+M/V)` candidates with `M=exp(O(UZ))` ✓.
* Union: `φ(m₀)2^{i−1}·U^{42}·20U·2^{−100U}·U³log U=exp(O(Z))2^{−80U}=o(1)` ✓.
* Every block then contributes, and the two cases are exhaustive for a nonprincipal D-part ✓. The total is
  `≥½U^{42}·U^{−34}=U^8/2` ✓.

**§6 assembly.**
* `|cos πθ|≤exp(−π²‖θ‖²/2)≤exp(−2‖θ‖²)` ✓, which I checked numerically on a grid.
* (5): the pure-m₀ term is `≥1/(2φ(m₀)φ(D))`. The mass is in fact `≥1/φ(m₀)`, since only `φ(m₀)/2` classes have the
  right parity. The error is `≤exp(−U^8)`. With `log(φ(m₀)φ(D))≤21U⁴`, the probability is positive ✓.
* The order of choices is a → t′ → d → A, with no circularity. (4) is for all ξ.
* t′:
  * mod 4: `a≡(−1)^{size}=(−1/q)≡q`, so `qa≡1` and t′≡3 ✓.
  * Linnik in a class mod `2^e b²` with `2^e∈(4X,8X]` forces `t′>X`, `log t′=O(Z)`, `t′<q` ✓.
  * Expanding: `(t′/b)=(−1/b)(p/b)(q/b)(a/b)=1·1·(−(−1/q))·(−1)^{size}=−1`, and `(b/t′)=(t′/b)` ✓. The note silently
    uses `(−1/b)=1`.
* `p+k≡b (b²)` gives `b‖x`. `p+k≡4 (8)` gives x odd. `k≡−p (D)` with D odd gives `D|x` ✓. `gcd(k,px)=1` ✓.
* (6): `(x/q)=(p/q)=−1` and `(x/t)=(p/t)=1`. Dividing by b's signs gives `(G/q)=(−1/q)` and `(G/t)=−1` ✓.
* Funded statement: exponents `±1` or `0,2` lie inside `[−v,v]`. `G′·⟨v_i²⟩` covers the sign class `(−1/q)`, which
  contains −1 ✓.
* Capped statement: `h=H(t′−1)/2` is odd, and `h/((t−1)/2)` is odd for every t|S. So `W₊^h≡−1` mod q and every t, and
  `w≡−1 (k)` by CRT ✓. Write e∈{0,1,2,3} for W₊'s exponent at l. Then `h·e≡v_l(x) (2)`, so `den z=r²` with
  `cap≤3h/2` ✓. `log(1+cap)≪log h≪Z` ✓. `log k≪U+U^50 Z` ✓.

**§7.**
* Bounded q: `k=q`, x=(p+q)/4. At q≡7 (8), `(2/q)=1`, so the odd part keeps sign −1 and `G^{(q−1)/2}≡−1`, with
  parity matching ✓.
* GRH scale: `ℓ≪log²p` gives `U≍log₂p`, `log k≪(log₂p)^{51}=o(log p)` ✓.
* p-scale: `log(1+e*(p))≪log₂p·log₃p` for all large p≡1 (8), uniformly with the bounded-q fallback.

## B. Stress points tried and survived
1. Siegel/real-character leakage in (3). This is excluded at q≡3 (4) because the squares group has odd order, and it is
   correctly isolated to GRH at q≡1 (4).
2. Using (G) as if it gave density for arbitrary moduli. It does not: one conductor bound, a relative error after
   orthogonality, and the exceptional character removed before d is chosen. The note says so explicitly.
3. Conditioning character estimates on the thin pool P. This is avoided by Bonferroni with a pointwise remainder and
   the full twisted expansion. It is valid.
4. Dependence between steps and blocks in §5.1. Only per-step conditional uniformity of `v_i` is used, with Markov per
   step. It is valid.
5. Circularity of t′/a/d/A. There is none.
6. Unconditional "q=ℓ". This is not claimed except when ℓ≡3 (4), which is correct. It does, however, drive R1.
7. Conflict with FRONTIER barriers. The z80 BEYOND_34 §§12–13 bound `log L≫log U·log₂U` is met with equality in
   order. `CAP_CONST` P/PM concern primorial budgets, while this H is `b₀·∏_{(z/2,z]}l`, so there is no conflict.

## C. Required and recommended fixes (by location)
* **R1 (required; §0 STATUS delta, §7).** Unconditionally, U is `log q` for the least prime `3 mod 4` nonresidue, and
  q can be much larger than ℓ.
  * State that at `U=log ℓ` with ℓ≡1 (4) this does **not** supersede z85 B / z120 P. Those rates are `(log log ℓ)^C`
    and `(log log Q)^C` for any large nonresidue Q, with polynomial shift and 1–3 root primes.
  * Phrase the clean comparison at the p-scale: `log(1+e*(p))≪log₂p·log₃p` for all sufficiently large `p≡1 (8)`,
    including bounded q via §7. Under the Lean-checked GRH, `≪log₃p·log₄p` with `log(4x−p)≪(log₂p)^{51}`.
  * Per AGENTS §3, **replace/merge** this into the existing §1B log-cap row rather than adding a parallel row. Keep
    the z120 P support trade, the z127 LEAST shift trade (`≤p^{1/(4√e)+ε}`) and the z85 B GRH polylog shift, and note
    that this shift is not below p unconditionally.
* **R2 (§2 exposition).** Write out the (G) normalisation:
  * name the conductor bound `U_G=4D₀` (do not overload the note's U);
  * state the range `B>6c`;
  * say that the bound `C_G x[…]` is divided by `φ(4d)`, so the relative error is `O(exp(−B/κ_G)+B e^{−B}+B²/D₀)`
    uniformly in d.
* **R3 (notation).** §2 uses `D₀, D, d, B` and §§4–6 reuse `D₀′, D, d, B₁` with different meanings. The patch
  "D₀′=1 … use D_{i−1}=1" is confusing. Rename the §2 quantities, e.g. `Q₀=z^a` and a dyad `(Q,2Q]`.
* **R4 (§7 "natural order" paragraph).**
  * Label it **Assessment**.
  * Make it precise: in this architecture the primes of S are both the CRT steering slots and the Euler-synchronized
    primes, so `|S|≥log₂|target group|` with `D>q`. That is what triggers the z80 `2^{τ(h)}` bound.
  * Cite the FRONTIER barrier line, and state that the result attains it.
  * Not a lower bound on e*. This is already said and should stay.
* **R5 (§0 Review/Label).** Record this review. In the Label, state that GRH enters in §3 (switch sign) and §4 (real
  quartic-on-squares twist), not only in the switch.
* **R6 (minor).**
  * §4: name the real case at q≡1 (4) explicitly.
  * §3: write the integer-pair bound `O(B₁²/N+X⁴)` against prime pairs `≍(B₁/log B₁)²`.
  * §6: mention `(−1/b)=1` in the t′ sign computation; mass `≥1/φ(m₀)` (optional).
  * §5.1: the tail bound `Z log U/U⁴` is stronger than the stated `U^{−3}log U` (optional).

Recommendation beyond the gate: the result beats the Chowla-conditional rate and meets a recorded barrier. A second
independent check of §§4–5, for example by Astra or another Opus instance, is advisable before any HEADLINE-level
wording, but it is not required for a repository RECORD.

## D. Replay and exact coverage
I wrote an independent toy script, with scratch from `mktemp -d`, `ulimit -v 2000000`, `timeout 90`, and
`uv run --offline --no-project`. It ran in 3.4 s. It takes primes p≡1 (8) in `[10⁵,4·10⁶]` (40,000 sampled) with
q≥23. It then forms `b=rs` with r,s primes ≡3 (4) below q, `(b/q)=−(−1/q)`, and S from up to 3 donors with `(b/t)=−1`.
It requires `k=qS≡3 (8)` and `b‖x`.

| check | count |
|---|---|
| instances found | 389 |
| sign identities (6) at q and at every t\|S, G = kernel of x/b | 389/389 |
| full capped packets (details below) | 62 |
| identity `(t′/b)=(p/b)(q/b)(a/b)` for `qat′≡−p+b (b²)`, b≡1 (4) random | 2856/2856 |
| `|cos πθ|≤exp(−2‖θ‖²)` on a 10⁴-point grid | ✓ |

For each of the 62 packets the script did the following:
* took `W₊=G·∏c²` over divisor primes of `x/b` with `W₊≡−1 (q)`;
* set `h=lcm((t−1)/2)`, which is odd and `≤2500`, and `w=W₊^h`;
* checked exactly, with Fractions: `w≡−1 (k)`, `4/p=1/x+1/y+1/z`, `den z=r²` with r odd and `p∤r`, the parity of the
  excess, `rad r|y` and `cap≤3h/2`.

**Not checked:**
* the asymptotic analytic inputs themselves: (G), BV, the linear sieve, Linnik, the zero-free region, LLS, and the
  Lean GRH status;
* z81 Cor. P (bounded-ℓ GRH fallback);
* any numerical onset (none is claimed; §2 alone needs `log₂U≳2.6`);
* §§2–5 at actual scale. The probabilistic and Fourier steps were checked by hand only; toys cannot reach `V=e^{U³}`;
* external priority.

The toy omits the correction primes `v_i` (§§4–5) and Linnik's t′. It validates the §6 sign and packet algebra only.
