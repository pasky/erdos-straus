# REVIEW — z136 INTERLOCK (`a572d5c3a:notes/z136/INTERLOCK.md`), independent hostile cross-lab (Opus B)

**Verdict: ACCEPT-WITH-FIXES.** Triage BARRIER-SCOPED agreed; STATUS delta none agreed. No CLAIMED proof of ES. No
major flaw in the headline (§§2–6). There is one real proof error, in the side remark "Pointwise height check" (§1):
the displayed error bound is wrong and the argument as written gives `R≪p⁴`, not `R≪p²`. Nothing else depends on it.

Commit reviewed: `a572d5c3a` (the diff `fe0055107..a572d5c3a` touches only the note; it has no scripts or data).

## Coverage
* **By hand, line by line:** §0; all of §1 (exit table, involution/sign facts, the crossing theorem and its descent, the
  same-face contrast descent, the pointwise height check); the §2 reduction (4) including `d|mn` and `R₊∤A`; the static
  target bound `T≪H⁶`; all of §3; all of §4 (the `k<0` branch, (5), the `c=db` exclusion, moderate c with (6) and the
  vanishing bracket, the Y heights (7), large c with (8), `I≠0`, the plus/minus root cases and `I=0`); all of §5 (the
  sign veto, the population/★ density, the intermediate BT range, the large-U integer count and the exponents `.94`, the
  crossing and near-crossing exclusions, the static input).
* **§6/RADIAL interface:** checked against `a572d5c3a:notes/z135/RADIAL.md` §§1,4–6 at the level of "which estimate is
  used, does the label restriction preserve it". I did **not** re-audit RADIAL internals (they have two cross-lab reviews,
  §§4–6 by RADIAL review B).
* **Not checked:** priority (the §1 descent is Vieta jumping, cf. ALLOY §1; the note makes no priority claim); effective
  constants (none are claimed); the ALLOY/BRACE/VEER cross-references beyond the static-face sign lemma and ALLOY's static
  descent.

## Replays (scratch `mktemp -d`, uv, each <45 s, one process, <1 GB)
1. **Crossing example.** `4097²−64²=16781313=111·151183=4033·4161`. `p=52441489` is prime, `≡289 (840)`, `≡1 (8)`.
   `ab=262208` divides both `N_X(111)` and `N_Y(151183)`; `k=64|ab`. `4/p−1/N_X−1/(pN_Y)=1/6193954399600`, a unit
   fraction. Signs of `a/b`: −1 at 3, +1 at 37 (mixed at R); −1 at 19, 73 and +1 at 109 (mixed at S). All as claimed.
2. **Symbolic identities (sympy).** (5) both forms; (8) `tmnΔ=(dbmn)²−(lS−dm²b)²`; the minus case
   `kbl=d²m(n−m)`: the parametrization `mda=nc−(n−m)db`, `S=kb(ma+nb)/(d(n−m))`, `t=(c−db)(n−m)/(kmb)`,
   `R=knb(a+b)/(d(n−m))` satisfies `R=S+kab/d`, `tR=D`, (5), the definition of l, and gives `Rh=n(a+b)` identically. Since
   (5) determines t and a from S, this is the whole solution set. The `I=0` formulas `a/b=(n/m)(u²−1)−u`,
   `R=C(n/m)(u²−1)` satisfy `R=S+kab/d`, `c=da−ktb` and (5). All residuals 0.
3. **Sign-veto falsifier (§5).** For p ∈ {17,41,73,89,97,113,137,193,241,281}: all p-free payments `a/b`, `ab|N`,
   `S|a+b`, on X (`S<p`), Y (`S<3000`) and static (`S<p`). 97 payments found; every one has an odd prime `q|ab` with
   `(p/q)=−1`; no p-free static payment exists. 0 violations.
4. **Height-check sanity (§1).** Y face, all `R≡3 (4)`, `R<1.2·10⁵`, p=17 and 41 (≈415p² and ≈71p²): the largest R with
   two oppositely signed involutions of cost dividing N is 7 and 15. So the claim `R≪p²` is numerically consistent; only
   its written proof fails (fix F1).

## Main deductions: findings
**§1 crossing theorem — correct.** `RS=1+kab`, `4|k` from the two budget congruences; the descent `c=a−ktb`,
`ac=b²+εt`, `0≤c<b`, alternation of ε, invariance of t and of the residues mod k, termination at `(k,1)` with `t=1`. So
`a²−b²=RS`, `k|ab`, `H=(RS−1)/4=jab | (ab)²`, and `4/p−1/N_X−1/(pN_Y)=H/(N_XN_Y)`. Note mixedness is not used; the
statement "no sign needs to be global" is accurate.

**§1 same-face contrast — correct**, and stronger than stated: the descent uses only `R≠S`, `R≡S (4ab)`, `R|a²−b²`,
`S|a+b`. (If `w≡±1` at R, `R>kab>a+b` already contradicts.) Every case (`c≥b`, `c=0`, `c<0` with `y>b`, `y<b`, `y=b`)
checks, including the needed `S≤kab/2` for the ε=−1 steps.

**§1 pointwise height check — proof error.** The identity `x+y+D²/x+D²/y=4hR²` (with `4|`) and `x≤D²/(hR²)` are right
(from `(x+y)(xy+D²)=4hR²xy`, `x≤y≤D`). But in `4hx−p²=(2pR+1+x²+x(y+D²/y))/R²` the term `xD²/(yR²)` with only
`y≥R/2` and `x≪p²` is `≍p⁴/R`, and `xy/R²≤xD/R²≪p³/R`. The displayed `≪p²/R+p⁴/R²` is false as a bound; the argument
proves `R≪p⁴`. (Check with `w=1`: then `y=D`, the error term is `2xD/R²≈2p³/R`, still not `p²/R`.)

**§2 reduction — correct.** `S|A` before cancellation; `d=T/gcd(T,N′)`, `d|mn` by valuations (`|v_q(m/n)|=v_q(mn)` as
`(m,n)=1`; p∤T because `R<p` on X and `p∤(pR+1)/4` on Y). `R₊∤A` ⇔ (3) first alternative fails, since `A≡(m+n)b (R₊)`.
p is fixed mod `4T` on either source face (`(R,T)=1`). Static target: `4T|d(S+1)`, `bh≪H²`, `a|d(nb+h)`, so `T≪H⁶`,
bounded U; moreover the sign lemma kills p-free static payments at every p (replay 3).

**§3 — correct.** `E=RS=1+kT/d`, `4|k`; `kth≪H²U²/b³` from `Eth=DA`. Fixed k: `E|(d²−k²b⁴)(−md+knb²)`, both
factors nonzero by mixedness and `R∤A`. Fixed th: `a|d(th+nb³)`. Small b, large k: `l≪H³U^.4`, the dividend after
`la≡dnb³` is `d²(d²n²b⁶−l²b²)(mdnb³+lnb)`, zero only if `l=dnb²`, which gives `nb²E=(a+b)A` and `R₊|A`. Count
`≈H⁴U^.9`, `≤U^.91`. `T≪PH` from whichever face is X.

**§4 — correct; terse in two places.** k<0: `|k|bh≤2H²`, `R|(dm+khb)²−d²n²` nonzero (zero ⇒ `hR=n(a+b)` ⇒ `R₊|n`,
or negative), `R≪H⁴`. k>0: (5), `S|m(nc+dmb)` via `(S,b)|m`; `c=db` ⇒ `bR=S(a+b)` ⇒ `R₊|S|A`. Moderate c: `S≤3H³b`; the
bound `c≪Hb³/U+H⁵` is right but not derived in the text (it follows from `c(c+ktb)=d²(tS+b²)`, i.e.
`c≤d²S/(kb)+d²b/(kt)`, with `ktb=da−c≥d(a−2b)` when `a≥4b`, and `c≤2db` otherwise). (6) correct incl. the `m²` loss.
Y height `b≪H³√P`, `T≪P^{3/2}H⁷`. Vanishing bracket: `(ma+nb)(na−mb)=mntS`, `S|4emnJ²+d(m²+n²)²`, `T≪PH¹⁰`. Large c:
`kbl<d²m(n+m/2)`, (8), `I≠0` size `H³⁰`, root cases as replayed; `I=0` gives `S≪H⁹√U`, Y height via `S|4eb²n+dm`.
All branch counts sum to `≈H⁴U^.6≤U^.61`. Every Y–Y branch carries a height bound, so arbitrarily large auxiliary shifts
(source or target above p) are genuinely covered.

**§5 — correct.** Sign veto: on moving faces `(q/S)=(p/q)` for odd `q|N′`, `2|N′` only for `S≡7 (8)`; `w′≡−1` needs
`(B(w′)/S)=−1`; on the population all `q≤Y₀` are +1 and `B(w′)≤2UH≤Y₀`. ★ via `(u,B,C)=(1,(p+1)/f,(f+1)/4)`
(`4uBC−u−B=p`, checked). Relative mass of p≡−1 (f) for some f∈(Y₀,2Y₀] is `≍1/log Y₀` and independent by CRT.
Intermediate range: BT on the joint modulus `≤P^.5`, relative loss `2^{ω(T)}/φ(4T)`, total `≪Y₀^{−.05}=o(1/log Y₀)`.
Large range: `P·P^{−.036}+P^{.94}`, with `U_max≪P^{1.511}` (§4) and the exponents as stated. Crossing: chain ends
`(k²+1,k),(k,1)`, `k≪U^{1/3}`, and `kT≡−1 (S)` with `k|T` forces a negative prime of T. Near crossing: count `U^{.502}`.
Static input: `D=R`, `k≪√V`, `O(√V log V)` labels per dyad, `(p/R)=−1` forces a negative prime of R. All exclusions
sum to `o(1/log Y₀)` relative plus `o(P/log P)`; positivity of the remainder follows. Nonvacuity of §2 on this set is
supplied by §6 (mixed pairs at almost all p), and of the crossing by the example.

**§6 — acceptable at sketch level.** Interface items checked: RADIAL's third lower line gives `Mrs|N`, `Mrs` squarefree,
`r>P^.001`, `s>P^.004`, so `B(r/s)=rs` and `B(rs/M)=rsM` exceed `P^.005`; corrections `(log p)^γ≤T^.001`; the §5 integer
count down to `U≈P^.001` is `o(P/log P)` without any population. The label restriction: `d∈(Q^α,Q^β)` odd,
`e≡−d (4)`, `(d,e)=1` gives `R=de≡3 (4)` and `≍_{α,β}Q log Q` labels; `e>Q^{1−β}>Q^α`; Markov on `∑2^{ω}g≪Q log Q`
keeps order after `φ(R)≥c(α,β)R`. The second-moment pieces only shrink or pick up `O_{α,β}` constants by positivity.
`Q^α≥(log P)^{3α}/K^α>(log p)^γ+1` for `3α>γ`. Almost-all within the population follows. Caveat: this modification of
RADIAL's lower test (and the change of RADIAL's *absolute* c to `c(α,β)` propagating into (9), (10), (12)) is new and
not covered by the RADIAL reviews; I checked it as a sketch, not by re-deriving RADIAL §§4–6.

## Required fixes
* **F1 (§1, "Pointwise height check").** Replace "`≪p²/R+p⁴/R²`" and "require `R≪p²`" by the bound the argument gives,
  `≪p⁴/R` hence `R≪p⁴`. Alternatively supply a real argument for `p²`. Replay 4 suggests p² is true but does not prove it.
* **F2 (notation).** `H` means `(RS−1)/4` in §1 and `(2U)^.001` in §§2–6. `Y₀` (§5) collides with RADIAL's
  `Y₀=exp(w²)`, which §6 imports, and with the face name Y. Rename one of each pair.
* **F3 (§4, moderate c).** Add the one-line derivation of `c≪Hb³/U+H⁵` (above); "by (5)" alone is not enough.
* **F4 (Review/Label).** Say that §6's label restriction is a new modification of RADIAL's lower test, reviewed here only
  as a sketch, and that RADIAL's absolute c becomes `c(α,β)`.

## Advisory (optional)
* §1 same-face contrast: state that only `R≠S` is used, so mixedness is not needed (a stronger, still correct statement).
* §0 Label line: move the ALLOY/BRACE comparison to Scope or §1. "Pays both slots" → "gives an ES solution containing
  both slots, third denominator `N_XN_Y/H`".
* §2: "positive lower relative density" — say "within primes ≡1 (840), on dyadic ranges (P,2P]".

## Falsifier/scope checks
Scope is honest: an exit that is sufficient, not supplied; the obstruction varies p and refutes only uniform method
claims; large multiplicative changes, the two plus-block alternatives in (3), and unrelated solutions remain open; ES
stays open. The F1–F4 screens in the note are accurate (the sign lemma is exactly what kills odd squares; there is no
transport to 8/n, no composite claim, and no restricted-family claim).
