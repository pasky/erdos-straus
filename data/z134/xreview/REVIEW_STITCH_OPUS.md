# Hostile cross-lab review: z134 STITCH (Astra draft) — Opus

Object: `notes/z134/STITCH.md` at `a8b8e583f`, the only file in `2585d112f..a8b8e583f` (no scripts or data were committed).
It is an interrupted draft of 128 lines with §0, §1 and §2 only. Reviewer: Claude Opus (other lab). Internal review, not a referee report.

## Verdict: **HOLD**

Results one by one:

| item | verdict |
|---|---|
| §1 parametrisation (1), exhaustiveness at z=1, Type I congruence `q ∣ 1+4F i²Z`, and the F1 sign `(F/p)=−1` | **ACCEPT** (checked by hand, plus a brute-force replay for p<400) |
| §2 Type II alternatives and their proof | **ACCEPT** (needs a one-line fix, see F5) |
| §2 Type I *statement* | **REJECT as written.** It is false: the list leaves out the pair `{q, 1/L}`, and an explicit counterexample exists for every p≡5 (8) (§B) |
| §2 Type I proof, case a<0 | ACCEPT once the missing alternative is added to the statement |
| §2 Type I proof, case a=0 | ACCEPT |
| §2 Type I proof, case a>0 | **HOLD: proof gap.** The step `K=0` is not established, and the estimate the note sketches does not suffice in the stated range (§C) |
| "In particular (B₁,B₂)>1 ⇒ H≤p^{2−γ+o(1)}" | Type II: PROVED. Type I: survives the missing alternative (`1/L` has B=1) but is **conditional on the a>0 gap** |
| §0 HUB application ("§3"), "§4's examples", F2's "§4 takes 4F=st", the CHARGE §3 / PAIR §5 reliance | **not on disk.** Nothing can be accepted, and §0 must not claim it |
| "1.842 exponent" | **absent from the note** (`git grep 1\.842` finds only unrelated log lines). It cannot be checked and must not be quoted from STITCH |

Triage: BARRIER-SCOPED (as proposed) once fixed, with STATUS delta none. No ES claim, no CLAIMED proof, and no master-file impact.

## A. Checked and correct (line by line)

* **(1) identities.** In II, `1/(pFij)+Z/(pFbj)=(b+iZ)/(pXj)`. In I, `1/(pFij)+Z/(Fbj)=(b+piZ)/(pXj)`. Both equal `q/(pX)` iff `qj=b+iZ` (resp. `b+piZ`). ✓
* **Exhaustiveness at z=1.**
  * The smallest denominator is `≤3p/4`.
  * The number of p-multiples is 1 or 2.
  * In II, `p/4<X<p/2`.
  * In I, `p∤D`, since otherwise p divides only the RHS of `(4D−1)xy=pD(x+y)`. So `4D=pL+1` with `L≡3 (4)`, `1/x+1/y=L/D`, and `X≤2D/L=p/2+1/(2L)`, hence `X≤(p−1)/2`.
  * The legs satisfy `u′v′ ∣ pX` and `q ∣ u′+v′`, using `(q,pX)=1`. ✓
* **Type I congruence.** `4Fi·qj=p+q+4Fp i²Z`, hence `q ∣ 1+4Fi²Z`. Then `(−F/q)=1`, so `(F/q)=−1` (Jacobi, with `(F,q)=1`).
  * Odd `r∣F`: `(r/p)=(p/r)=(−q/r)=(r/q)`, because `q≡3 (4)` and `r∣X`.
  * `r=2`: `8∣p+q`, so `p≡−q (8)` and `(2/p)=(2/q)` (p≡1↔q≡7, p≡5↔q≡3).
  * Hence `(F/p)=−1`. ✓ The second congruence `q ∣ p²Z+4Fb²` follows from `4Fb·qj`. ✓
* **(5).** `A_i²·4X·4Fuqj ≡ (A_iq−B_i)(W(A_iq−B_i)+A_iN) (mod H_i)`, using `A_ip≡−B_i` and `H_i∣Xj`. ✓
  * `Fuq ≤ (1+Z)X²/H ≤ p^{γ−ε+2δ}`. ✓
  * Exponents: the first term is `≤2δ+2(g+2δ) ≤ 1−2σ+2δ ≤ .70`.
  * The second term is `s_i+2g+6δ`, and `s_i+3g+6δ ≤ 1.4−2σ−1.5ε <1`. This uses ε: the inequality is tight at σ=.2. ✓
* **(6), (7).**
  * `4Fij=pL+1`, `iZ+j=bL`, and `4Fb²qL=Z(p+q)²+4Fb²` all verified.
  * `a∈ℤ`, and `aP=Cb(RL−Dp−S)` verified.
  * a<0 gives `Cb>p`, `Fi<p^g` and `qL≤4(Fi)²Z`.
  * `H_i ∣ (A_iq−B_i)(A_i−B_iL)` (multiply `4M` by `4Fi` and by `A_i²`).
  * Exponent `2s_i+3g+2δ ≤ (2s_i−σ)+(σ+γ+2δ)+2γ−1.5ε <1`. ✓
* **(8), (9), (10).**
  * (8) and the formula for `KP` are verified symbolically.
  * (9) follows from (8) when K=0.
  * (10): the RHS numerator factors as `D²q³−2DSq²+S²q+DqR−SR = (Dq−S)(Dq²−Sq+R)`. ✓
  * The bounds `S≪Dq`, `R≤S²/4D` (AM–GM, *positive shifts*), `q≪max(p^.2, C√(DRZ))`, and `RZq²/p→0` all check.
  * Substituting gives exactly (4). ✓
* **Corollary mod ℓ.**
  * In I with the L-alternative, `RL=Dp+S` fails mod ℓ (`ℓ∤Dp`). ✓
  * In both rows of (4), `ℓ∣q` and `ℓ∣4Fb²`, which contradicts `(q,X)=1` directly. The note's detour via `q∣p²Z+4Fb²` is valid but longer. ✓
* **Exact exits (z=1).**
  * The II and I tests are verified.
  * In the L-test, `qj=b+pi` holds identically, and `q>0` automatically, because `4X=(pL+1)(i+j)/(jL)>p`. ✓
  * A simplification the note could state: Type I at z=1 is **equivalent** to `qL=1+4Fi²` together with `4Fi ∣ p+q`. Given the first, `4Fi∣p+q ⇔ 4Fi∣pL+1`.

## B. Counterexample to the Type I statement (replayed)

Take p≡5 (8), `q=3`, `F=2`, `i=1`, `L=3`, `j=(3p+1)/8`, `b=(p+3)/8`. This is the classical identity `4/p=1/X+1/(2pj)+1/(2bj)`.

Take the shifts `s=3` and `t=1/3`. Then:
* `P=(p+3)(3p+1)=32M`, so `H=M` and `C=32`. This gives `H ≥ p^{2−γ+ε}` for every γ>0.
* `B₁=3` and `B₂=1` are both `≤p^{.10}`, and `A₂=3=p^{o(1)}`.
* `a=−4`.

Neither the L-alternative (`(p+10/3)/1≠3`) nor any line of (4) holds. Replayed at five primes just above 10⁶: in every case `C=32`, `a=−4`, and no alternative holds. The general mechanism: `s=q` and `t=1/L` give `P=(p+q)(pL+1)=16Fi·M`, so `C≤16Fi`.

The proof (a<0 case, last sentence) actually *derives* "one shift q and the other 1/L". The statement of §2 and §0 simply dropped it.

## C. Gap at a>0: why `|K|=o(1)` is not proved

Bound the three pieces of `KP` by `P≥Dp²`:

`|K| ≪ p^{o(1)}·[ J(q+S/D)/p + J(q²+R/D)/p² + C·D·E·q/p + C·E·R/p² ]`.

Using `Eq=b·4Fbq ≤ bJ/(Da)` from (8), the critical term is `C·b·J/p`. In the a>0 case one only knows `b≪J`. Hence `CbJ/p ≤ CJ²/p = p^{3g+2σ+4δ−1}`, and under the hypothesis `γ+σ+2δ≤.5` this reaches `p^{g−ε}`, which is not `o(1)`. Example: `C=p^.1`, `R=p^.4`, `Z=1`, `F=q=a=O(1)`, `b≈p^.5` gives `CbJ/p≈p^.1`. The written estimate `J(q+p^.20+b)/p` drops the factor C on the b-term.

The note's fallback, "the sharper `4Fbq≪J/C` if available", is **not** available in general. If K=0 and `a<C`, then `4Fbq=CRZ/(Da)>J/(CD)`, so the hoped-for bound is false exactly in the case the proof aims at. "We detail this estimate below" was never written.

Evidence that the claim may still be true:
* In the `b=1` subfamily (`D=1`), an exact reduction mod `p+q` shows `p(4Fqa−CR)=RCq−4Fκ`, with κ a small constant. So K=0 is forced for large p when the parameters are bounded.
* A small exploratory search at p∈[20001,20400] (shifts `A≤4`, `B≤40`, `C≤64`) found 3 cases with a>0 and K≠0. Example: p=20113, q=3, F=107, i=47, b=1, shifts 3 and 39, C=11, K=−3. It also found 2 cases with a<0 outside the alternatives.

This p is far outside the asymptotic regime: there all error terms are ≈1, and the a<0 bound `p^{2s+3g+2δ}<p` is not yet in force. So these cases are **not** a refutation. They do show that `K=0` is a size statement, not an algebraic identity, and it needs a real proof.

## D. Required fixes (director-implementable, by location)

* **F1 (§2 statement, I bullet).** Add the alternative "`{s,t}={q,1/L}`" (equivalently `A=L`, `B=1` for one shift). Fix §0's "only at one of the explicit joins" to match. Check that the corollary sentence still says why this alternative fails when `(B₁,B₂)>1`: `1/L` has numerator 1.
* **F2 (§2, a>0).** Either:
  * (i) prove `CbJ=o(p^{1−ε})`, or prove K=0 some other way. For bounded parameters, the b=1 reduction in §C is a model. Or
  * (ii) add the hypothesis **`3γ+2σ+4δ<1`**. This makes every term in §C's bound `o(1)` and closes the gap; I checked this.

  Note that (ii) cuts the range. At `δ=0`, `σ=.3` the note allows `γ≤.2` but (ii) only `γ<.133`. At `σ=.4` it is `γ≤.1` versus `γ<.067`. At `σ=.2` nothing is lost. Until then, label the Type I corollary **CONDITIONAL on the a>0 estimate** and the Type II corollary PROVED. Delete the "sharper `4Fbq≪J/C`" parenthetical, which is false in general, and the dangling "We detail this estimate below".
* **F3 (§0 Label/Scope, F2 row, Comparison).** §§3–4 do not exist. Remove "§4's examples", "the application in §3", "§4 takes 4F=st", and the PAIR §5 / CHARGE §3 / Dirichlet / GRH reliance, or write those sections. Until §3 exists, the §0 sentence about "two distinct same-debt HUB shifts p+dᵢc²" is unsupported. The note never shows:
  * that HUB shifts have `A=1`, `B=dᵢc²≤p^{.20}`, and `c>1` (which is what gives a common prime);
  * that the HUB debt satisfies `z≤p^{.05}`;
  * that "keep their uncredited factors" means `lcm ≥ p^{2−γ+ε}`, i.e. near-full shifted integers.
* **F4 (§1/§2 hypotheses).** State that the shifts are **positive**. This is used in `Cb≥p` (a<0), in `R≤S²/4D`, and in `P≥Dp²`. Also state that "upper exponents only" lets one raise any `s_i<.10` to `.10`; the proof uses `s_other≥.10`.
* **F5 (§2 corollary, II).** "impossible by (q,X)=1" also needs the case `ℓ∣z`. This is excluded because `ℓ∣q`, `ℓ∣z` and `qj=b+iZ` give `ℓ∣b`, contradicting `(b,z)=1`. In the `4Fb²/Z` case the numerator argument needs `ℓ∤Z/g`, which holds since ℓ does not divide the reduced denominator. Write both out.
* **F6 (§1, "joint multiplicities").** `(V₁,M)(V₂,M)` need not divide H (for example `V₁=V₂=M=ℓ`). Rephrase as: "if `V₁V₂ ∣ M` is required, then `V₁V₂ ∣ H`."
* **F7 (form).** Define, or point precisely to, "payment, debt, lift, credit, retained slot, uncredited factor, HUB shift". The note is unreadable without CHARGE, HUB and PAIR. Add an Exact Type I lemma: at z=1, `qL=1+4Fi²` and `4Fi∣p+q` iff Type I. Set `Review:` once reviews land. Do not quote any "1.842" exponent from this note.

## E. Coverage

**Checked:**
* All of §0–§2 on disk, line by line by hand: identities, congruences, reciprocity, every exponent inequality, (5)–(10), and the corollary.
* Replays in a scratch directory under `mktemp -d`, using uv, `ulimit -v 1e6`, `timeout 45`, one process:
  * (a) brute-force ES solutions for all p≡1 (4), p<400: 439 Type I and 208 Type II. All Type I solutions are recovered by (1) with z=1 and satisfy `q∣1+4Fi²` and `(F/p)=−1`. There were 0 failures.
  * (b) the §B family at five primes just above 10⁶.
  * (c) the exploratory a>0/K search in §C at six primes near 2·10⁴.

**Not checked:**
* the z>1 lift semantics (integrality of `pFbj/Z`), which the note does not define;
* the HUB, PAIR and CHARGE inputs;
* any §3/§4 content, which does not exist;
* any exponent 1.842;
* asymptotic existence or non-existence of a>0, K≠0 configurations;
* priority.
