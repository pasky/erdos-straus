# Hostile cross-lab review — z133 RESONANCE (Opus 5.5)

Target: `notes/z133/RESONANCE.md` at `e49c13491` (whole note; the commit touches only this file, there are no scripts or data).
Compared with: `notes/z133/TENSOR.md` at `cfc8d4267` (its §§1–6 are unchanged at `2d8dfd6de`), and `notes/z132/KIT.md` §§1,2,4,7 at `64dabdfcc`.
Reviewer: Claude Opus 5.5, independent of the Astra author. Internal review only; no external referee.

**Verdict: ACCEPT-WITH-FIXES.** Triage NULL agreed. STATUS delta none agreed.
No CLAIMED proof, no ES claim and no major flaw. Every main deduction I checked holds relative to the stated inputs.
The required fixes concern form and scope. Above all, the note never mentions TENSOR, which supersedes its headline.

## 1. Bound, scope and overlap with TENSOR

**First bound.** RESONANCE proves that the order of χ exceeds `d^.13`. TENSOR (2), under the same inputs, proves `D>X^89900` and an order above `D^.239`. TENSOR's Hecke input is weaker: it derives a degree-linear explicit formula, whereas RESONANCE assumes KIT §7.2's log-squared form. The headline of RESONANCE is therefore **strictly superseded** by TENSOR.

**Budget.** Write `E=∑max(0,½log z−3log s_z)` and `log T=∑max(0,½log z−2log s_z)`. Then `E≤log T` term by term.
* Range `d>Y/P₀`, where `I<P₀`: TENSOR gives `log T≤.02l+log P₀−½log I≤(.02+o(1))V`, which is below `.025V`. TENSOR therefore implies RESONANCE here.
* Range `d≤Y/P₀` with `I≥P₀²`: any z with a positive E-summand has `½log z−2log s_z>log z/6≥16l`, while TENSOR caps `log T` at `.02l`. So TENSOR forces `E=0`, which is stronger.
* **Window `Y/P₀²<d≤Y/P₀`**, so `P₀≤I<P₀²`: TENSOR's cap rises to about `.01V`. RESONANCE's `E<.01l` is genuinely sharper here. For example, a single component of order at most `z^.166` is excluded for every `z≥X^100`. TENSOR gives this only for `z` above roughly `Y^.06`.

**(3) against TENSOR (6).** `J(d)` is monotone in the divisor d (I checked this). So TENSOR's `R<X^.05` gives (3) in the second range. In the first range RESONANCE's `X^.01` is sharper.

**Powers.** RESONANCE's remark on enlarged deficits and powers `j≤√(n/(16h log 4Y))` is new relative to TENSOR (2). It is an easy addition and would transfer verbatim to TENSOR.

**Method.** The proofs are simpler and partly independent:
* no ξ-twists, because the second range just pays the `P₀` loss;
* exact orthogonality at unrestricted indices, the same device as TENSOR §3's "all θ" test;
* §3 drops primality and needs no Dirichlet GRH, whereas TENSOR §5 uses it.

The two notes were written as parallel lanes and were committed one minute apart.

**Net assessment.** The new content beyond TENSOR consists of:
* the window sharpening;
* the `X^.01` form of (3);
* the power statement;
* a second, simpler route.

None of this changes the obstruction picture: a single large component of order comparable to its prime remains open in both notes. NULL is the right triage.

## 2. Line-by-line checks

| Location | Claim | Finding |
|---|---|---|
| §1 append | `k` integral, `k≡3 mod 4`, `g∣H`, `B∣H`, `x=HI`, `(I,b)=1`, `G∣x`, `k∣p+4Gu²`, credit H, debt b | **Correct.** Hand-derived: `4g(p+4H²b²/g)≡−b²+(4H)²b²≡0 (mod m)` with `(m,4g)=1`; `p≡1 (8)`; and when `g=2`, H is even, so `km≡1 (4)` and `m≡3 (4)`. Note: `4g∣b`, which KIT imposes, is **not** needed, and RESONANCE silently drops it. Replay: 7,708 toy instances (60 primes in the hard classes, `g∈{1,2}`, `b<60`), of which 6,287 have `4g∤b`. All identities hold, with 0 failures. The checks were algebraic only: no test of `0<k<p` or minimality, since the lock is inherited from CHARGE §3. |
| §1 (1) | No hit implies a nonprincipal χ with deficit `≤4log4Y` | **Correct.** Odd-subset coefficient: `|(1±z)/2|²=(1±Re z)/2`. There are fewer than 2Y nonprincipal characters, each below `1/(2Y)`. |
| §2 Hoeffding/sparse | `P(Bin(h,½)<h/4)≤e^{−h/8}`; `D²e^{−h/8}≪DY^{−10}` | **Correct**, in fact `DY^{−10.5}`, using `h=100V` and `D≤2Y`. |
| §2 mean | `F̄≥1−2h log(4Y)/n>1/2` | **Correct**: `n=exp(w^1.2)≫hV`. |
| §2 unrestricted | `∑_z[(z−1)1[z∣N_a−M_a]−1]=O(U hl)` | **Correct**, and loose: at most `O(h)` primes above `X^100` divide a number whose log is `O(hl)`. |
| §2 specified | Some `q∣A_a` with `q∤s`; `[M:K]=s`; faithful nonprincipal | **Correct**: the support product exceeds `X^{.9h/4}≫2Y≥s`, and `v_q=±1` with q unramified in `ℚ(ζ_s)`. |
| §2 discriminant | `log|disc M|≤m(log m+log s+∑log q_j)` | **Correct.** Serre's bound `v_𝔓(𝔇)≤e−1+e v_r(e)` gives `∑_r(m/e)v_𝔓(𝔇)log r≤m(∑_{r ram}log r+log m)`. Ramification is only at `r∣s∏q_j`, by the binomial discriminant. Hand check: `ℚ(ζ₃,2^{1/3})` has `|disc|=2⁴3⁷≈3.5·10⁴`, against the bound `36⁶≈2.2·10⁹`. |
| §2 conductor | `φ(s)` faithful characters have equal conductors; `log N𝔣≪s(hl+log 2s)` | **Correct.** For a 1-dimensional character the Artin conductor depends only on which ramification groups lie in the kernel. The other ingredients are `disc(M/ℚ)=disc(K)^s N(disc(M/K))` and conductor–discriminant over the abelian `M/K`. |
| §2 error | `√U s²l^C` from KIT §7.2's `(log C+d log 2U)²` | **Correct**, since `(s(hl+V))²=s²·l^{O(1)}` with `h,V≪l²`. KIT §7.2 now has to cover degrees up to about `Y^{1/6}`, not just `X^.01`. That is fine if the input is uniform as stated, which is standard Lagarias–Odlyzko shape. The label covers it. |
| §2 box | Ratio to D is `∏_{unres}(hl)∏_T S_i³l^C/√U_i≤X^{o(1)}e^{−W+O(k)}` | **Correct.** The dyad rounding costs `O(1)` per index: `z≤2U_i` and `s_z>S_i`. `l^{Ck}=e^{O(w²)}`. |
| §2 e-charge | Range 1: `≤3Y/(DP₀)` per class; range 2: `2Y/D` | **Correct.** `D≤d≤Y/P₀` gives `Y/(dP₀)≥1`. Range 2 gives `Y^{.975+o(1)}` against the budget `D₀Y^{.98−O(1/w)}X^{−.005}`, a margin of `Y^{.005}`. |
| §2 corollary | One component of order `≤z^.166` kills (1) when `d≤Y/P₀` | **Correct**: `(½−.498)·100l=.2l>.01l`. It is (rightly) not claimed for the second range. |
| §3 moment | `∑_{m_i≤2U_i}J^{.9}≤DX^{o(1)}` | **Correct.** The Euler factor is `∑_a r^{−.1∑a−.9max a}`; small r cost `O(k^21)`; the single-coordinate terms cost `k loglog 4Y=O(w²)`; the rest cost `O(k²r^{−1.1})`. Truncation is valid because `a_i=0` once `r>2U_i`. Toy replay of the Euler bound: k=2, M=3000 gives an actual 3.65 against a bound of 945; k=3, M=120 gives 11.8 against 23,042. |
| §3 Markov | Losses `X^{−.009}` and `Y^{−.0225}P₀` | **Correct**: `Y^{.9775}` against the `Y^{.98}` budget. |
| §3 final | `∏s_z/lcm≤∏(z−1)/lcm`; `log ord≥(log d)/6−(4/3)W>.13 log d` | **Correct.** `f(a)=∑a−max a` is monotone. Replay: 20,000 random tuples, with 0 violations either of this or of divisor monotonicity. Margins: `.0367·100l` against `.0133l`, and `.0359V` against `.0333V`. The second margin is thin but positive. |
| §3 powers | Deficit up to `n/(4h)` gives mean `≥7/8`; `j²`-telescoping with sign `ε^j` | **Correct**: `1−Re z=|1−z|²/2` and `|1−z^j|≤j|1−z|`. |

## 3. Required fixes, by location

1. **§0 Result/Scope (required).** Add an overlap sentence: TENSOR (`cfc8d4267`) (2) gives `D>X^89900` and an order above `D^.239` under the same inputs, so the `d^.13` headline is superseded. List the parts not implied by TENSOR: the window `Y/P₀²<d≤Y/P₀`, the `X^.01` form of (3), the power statement, and the twist-free proof route. Restate the result so that the window sharpening leads rather than `d^.13`.
2. **§0 Scope (required).** State, as TENSOR does, "no claim that the banks outcome occurs". The KIT §1 dichotomy's diffuse branch uses adaptations of Hughes. The current wording, "No use of Hughes for the implication from the bank and arrival supply", is correct but easy to misread.
3. **§0 Label (minor).** Add KIT §4, for the Fourier product and coverage, to the cited sections. Note also that the KIT §7.2 input is now used at degrees up to about `Y^{1/6}` rather than `X^.01`.
4. **§1 (minor).** Say explicitly that `4g∣b` is not used: the append and the `k≡3 (4)` check go through via `g∣H` and `p≡1 (8)`. Otherwise a reader comparing with KIT and TENSOR may suspect an omission.
5. **§3 powers (minor).** "The claims of §§2–3 hold with … increased": (3) is purely arithmetic and does not depend on (1). Say "§2's claim".
6. **Notation (minor).** Several symbols are overloaded:
   * `k` is both the level and the support count;
   * `T` is both `T=p` and the index set;
   * `m` is both the label and `sφ(s)`;
   * `D` is used next to `D₀`.

   Rename or flag these.

## 4. Coverage and what was not checked

* **Checked:** every displayed deduction and inequality in §§0–3, by hand, including the numeric margins; the toy replays in §2 above (scratch `mktemp -d`, one process, each under 90 s, `ulimit -v 1e6`); and the overlap with TENSOR §§1–2, 4–5 at the level of the stated bounds.
* **Not checked:**
  * the TENSOR proofs themselves, which I took as stated for the comparison only;
  * the KIT §§1–2 and §7.1 supply, budget and multiplicity, which were inherited and reviewed elsewhere;
  * the CHARGE §3 lock and minimality, and `0<k<p` at real scale;
  * the Hughes adaptations;
  * the GRH and Dedekind ERH inputs and the uniform Hecke explicit-formula source, including its theorem numbering;
  * the Kummer degree-one symbol identification beyond KIT §7.2's reviewed argument;
  * external Lean claims;
  * effective onset and priority.
* **No numerical check of Hecke sums was possible:** neither PARI nor sympy was available.
