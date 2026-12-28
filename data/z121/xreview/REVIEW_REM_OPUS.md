# REVIEW — z121 REM (hostile cross-lab audit, Claude Opus)

Reviewed: `notes/z121/REM.md` at author pin **`a9ee07be0`** (diff `11bdbc0f9..a9ee07be0`, the note is the only file; no lane scripts or data were committed).
Author: Astra (GPT) lane. Reviewer: Claude Opus, independent; no contact with the author. Date: **Mon 28 Dec 2026**.
Scope of review: all of §§0–3, form and substance, with independent algebra and the decisive finite checks replayed (Appendix). I did not re-audit the inputs UNWIND §§9,12 and EISEN §§5–6,8. They carry an earlier Opus review (`data/z120/xreview/REVIEW_UNWIND_OPUS.md`: §9 and §12 ACCEPT by reading).

## Verdict: **ACCEPT-WITH-FIXES** (BARRIER-SCOPED; STATUS delta none, which I agree with)

No mathematical error found in any deduction. Every identity in §§1–2 was re-derived by hand and confirmed numerically. I re-derived the §3 reduction (8)–(10), every case of the §3.2 count and the §3.3 lift count by hand, and the §3 conclusion holds under an independent direct test with a positive control. The fixes are about form, prior art and scope wording: F1–F6 below. None changes a theorem.

**Exact scope I would sign:**
* §1 (PROVED, elementary given UNWIND §12.1/EISEN (7)): the algebra of fresh run pairs at a prescribed diagonal m and defect R (reset (1)); the sign identity (2); and the "solved class" (3) at fixed (q,z): reachable R are exactly r−4iJ₀, with floor 1+4(h mod J₀).
* §2 (PROVED rel. UNWIND §§9,12 incl. its short quadratic-twist bound): there is an explicit J-step family (4) obtained by rescaling (s,t,u,w) by powers of 4 at **fixed (q,z)**, in which each literal excess is the next defect and both B exponents change. At every sufficiently large p≡1 (4) these occur with J≍ε log p, ε=10⁻⁵. The family's bottom has h<J₀, so the chain stops at r>1. **Every step is a move of the solved class (3)** with i=4^{j−1}gcd(w,t). This is a construction inside a class that is already understood, not a new descent mechanism, and it is ineffective (see F4).
* §3 (PROVED rel. Dirichlet, PNT in fixed APs, divisor bound, Pell units): fix J. For almost all primes f in the progression (6), the bottom data (q=f, s=(f+1)/4, t=1, v, w=(f+5)/(4v)) are fixed first, with r=5 and excess 1. Then for every H≥f there are infinitely many p≡1 (840) with least nonresidue f at which (4) is a signed active descent with these data, (★) holds, and **no Type II solution has either diagonal 4dD₀a−1, 4dD₀b−1 ≤ H**. This kills any bound on the terminal diagonal in terms of the small descent data. It says nothing about bounds involving u or p, nothing about the other six ET families, and it is not an ES statement.

## 1. Core deductions: what I checked and how

**§1.** By hand: r=4vw−q=qQ−4vtp; integrality of I ⇔ 4z≡−p (mod m) via 4ST≡1; at R=1, BW=ST, W≡−I (mod T), T|BI and pT=4IBW−I−W. That last identity is EISEN (7), so R=1 data are exactly Type II, with no site condition. Sign (2): (p/q)=(−1/q)(w/q)(t/q)⁻¹ with (t/q)=1 from q≡−1 (mod 4t), including even t through (2/q)=1 at q≡−1 (mod 8). Then (ℓ/q)=(−q/ℓ)=(r/ℓ)=(ℓ/r) and r≡1 (mod 4); (w,q)=(w,r)=1 holds because q<p. (3): J₀=z/gcd(z,U)=w/gcd(w,t), and a split with S|U, W|V′ exists iff J₀|V′. Correct.
*Numerical:* (2) holds at 3000 random sites (p∈[10¹¹,10¹²], v up to 2 above its minimum). At p=409, 577, 1201, 1801, 3361, 5569, the R=1 reset diagonals equal the diagonals 4dD₀a−1 from a direct Type II enumeration, as sets (12, 14, 7, 20, 4, 20). Brute force over all splits at 400 random sites gives exactly the reachable-R set (3), with its floor.

**§2.** By hand: integrality of v_j from v≡−(M−1)/3 (mod M); v_j≤v; r_j<4w_j ⇔ v_j minimal; r_j−r_{j−1}=w_j, ⌈w_j/r_j⌉=1 for j≥1 (r₁=r+w₁) and the excess equal to r_{j−1}; v_{j−1}=4v_j−1; v_J=2. In the supply proof I re-derived the following with step L=4tvM≪p^{3ε}: the vdC second-derivative size ≍|k|ptL²/Z³ (normalized saving ≥p^{−0.2}); the Taylor error |k|pt(LN)³/Z⁴≈p^{−0.089+10ε}; the reduction of χ(Ln−1) to a translate of χ, so UNWIND's short quadratic-twist bound applies to n-intervals of length N; ET at K=p^{0.001}, with discrepancy O(p^{−0.00015}log p)=o(p^{−ρ}); and h≍vqp^{−ρ}<w/t≤J₀ ⇔ v²t=o(p^ρ), true by 3ε<ρ.
*Numerical:* I ran 60 chains, J∈[1,5], at random primes p∈[10⁴⁰,10⁴¹]. Bottoms come from a widened window (1/(4v)+δ, 1/(4v)+2δ), δ=1/(100v²t), and χ(q)=−1. Every assertion of (4) holds at every level: ceiling u_j=4^j u, minimal v_j, a_j=1, excess r_{j−1}, unchanged q and z, and p>200v_j²q². Also 1<h<J₀ held at the bottoms, and in 11 of them a brute force over all splits confirmed that no smaller R is reachable at fixed (q,z).

**§3.1.** By hand: (5/f)=1, (v/f)=−(f/v)=(5/v)=1, so the digit −5/(4v) is a nonsquare. Also w≡−1 (mod 5), r=5, excess 1; χ(Q)=χ(q)=−1 from qQ≡5 and (5/p)=1. A Type II diagonal m≤H must have χ(m)=−1, hence an odd power of f, because p≡1 modulo every other prime ≤H. Every divisor of U² is a²D with U=abD; the target is −a/b. The relation p≡1 (mod z) gives c with a+b=cz. I derived (9) myself: E(a+b)=c(4Da²+1), giving E|4Da²+1, (E,4Dc)=1, E≤F+2 using a≤b, and Dca≤F. The other diagonal 4IB−1 is covered because the test ranges over all Type II tuples, whose two diagonals 4dD₀a−1, 4dD₀b−1 swap under a↔b. Correct.

**§3.2 (k=1).** I checked each branch by hand.
* The case Ab=Ba is excluded by z|4v+5 against 5z≡1 (mod v).
* (10): both integers are nonzero.
* The bound |j|≪a/E≪X^{2η}. For E=1 this needs c≪X^η from the first branch. It holds, but it is implicit in the note.
* K=0 is excluded by f's congruences mod 16 and mod v.
* For K≠0, D>X^{10η}: |K|D≪X/D, using Dca≍f and E≪a. The relation E|4DK²+A² holds.
* Pell branch: Δ=(4jDc+B−A)²+4AB checks out; the classes mod |N| work; units ≥2+√3; total X^{19η}log X.
The branches are exhaustive.

**§3.3 (k≥3).** By hand: one pair product is ≤F^{2/3}. I checked the three divisor identities. The tail sum Σ_{k≥5} f^{1−k(1/3−δ)} is o(1). In the k=3 large-product case each of a, D, c is ≤f^{1.1}, D is fixed mod f by (10), so there are f^{1.2+o(1)} data among f² lifts. Correct. Appending L>H, L≡3 (4), p≡−1 (mod L) gives the (★) triple (u,B,C)=(1,(p+1)/L,(L+1)/4). That is the c=1 Type II line, and its diagonal L>H. Consistent.

*Numerical (decisive for §3, and independent of the note's counting):*
* **Complete k=1 enumeration over all z.** A C engine lists every datum (8)/(9) with Dca≤F. There are 20 primes f of (6) tested: J=1 (v=31) at 2351, …, 91631 (12 primes) and J=2 (v=251) at 99391, …, 3071231 (8 primes). Every one has **zero** digit hits, so none of them is in the exceptional set.
* **Direct test that uses neither (8) nor the χ argument.** For m≤H take p mod m by CRT from (7), and test every pair ab|U for pb+a≡0 (mod m). Result: no payment for m≤3·10⁵ at f=2351 (z up to 127) or at f=99391.
* **Positive control.** Swapping in two digits that the engine flags (data with z=29 and z=13) makes the direct test find exactly the predicted payments, at m=68179 and m=30563.
* **k=3 sanity check** at small primes not in (6) (191, 239, 271; F=f³): 0, 9 and 4 bad residues among 36481, 57121 and 73441 lifts.

## 2. Attempts to break the strongest claim (§3), and why they fail
* *Does a payment escape (8)?* The R=1 reset is exactly Type II, and the sets match numerically. Every divisor of U² has the form a²D. Even powers of f are excluded by χ.
* *Does the other diagonal escape?* No: there is a↔b symmetry over all Type II tuples.
* *Does unbounded z break the k=1 count?* No: the count never uses z, and the enumeration is complete in z.
* *Does the digit lie in the wrong class?* No: it was recomputed, nonsquare at all 20 f.
* *Do the lift fractions add up?* Yes: k≥5 is uniform, and k=3 has its own argument.
* *Are the descent hypotheses satisfied at these p?* Yes: 2Mw<q needs v>4M, 1<r<4w needs f>5v, and p≫q² gives UNWIND (14)–(15).
I found no break.

## 3. Required fixes (by location)
* **F1 (§3 intro, prior art).** The citation "single-prime-line idea of R17_PUSH §8" is imprecise. The single-prime key construction (p≡−1 mod a prime ℓ≡3 (4)) is R17_PUSH **§2**; §8 is the round-2 tail ledger. More importantly, the nearest repo prior art is not cited: `notes/z86/WILD.md` §4, whose sterile point is 1 off q, nonsquare at q, with least nonresidue exactly q and a fresh p≡−1 (mod r) to force (★), plus `notes/z99/RECORDS.md` and `notes/z102/RECORD.md` (unpaid primes of least nonresidue 73). Cite them and say what is new: a **prescribed** first digit tied to the descent data, Type II only, all higher digits handled without the sterile-measure input. Also state that the m coprime to f are excluded by the classical Mordell-type character obstruction, so the new content is the f-part.
* **F2 (§0 Triage).** Same root cause as the existing FRONTIER §6 least-nonresidue/WILD line (`FRONTIER.md` z86 WILD §4 / z99 RECORDS bullets): congruence avoidance at a prescribed least nonresidue. Per AGENTS §3 propose **merging** into that line rather than opening a new one. §2 alone is NULL/DATA: a construction inside the solved class (3).
* **F3 (§0 Result, §2 heading).** "literal remainder descent for ≫ log p consecutive steps" should add the qualifier from the body: all steps are at fixed (q,z), inside class (3), and the chain stops at r>1 (h<J₀). Without this the Result line reads like progress towards a chain to 1. The Scope line partly does this already.
* **F4 (§2 Supply theorem).** State the effectivity. J≍(10⁻⁵/log 4)·log p, so J≥1 needs p≥4^{10⁵}. The asymptotic p^{−0.00015}log p=o(p^{−10⁻⁴}) needs log p<p^{5·10⁻⁵}. The theorem is ineffective and numerically vacuous at any testable p. The chain algebra (4) itself works at any p once a bottom site exists, as the replay shows.
* **F5 (notation).** z is both the divisor in (1) and the cofactor m=Fz in §3.1. Z is both p^{.49} (§2) and the Pell variable in §3.2. B is both the P-tape exponent and the constant in (A,B). Rename, e.g. δ for the divisor in (1) and Y for the Pell variable.
* **F6 (§3.2 second bullet).** Add the one-line justification of |j|≪a/E in the case E=1, where b=fa+c needs c≪X^η from the first branch. Optionally note that in the K=0 case E|A follows from Ac=BaE with (E,c)=1.
* §0 Review line → this file.

## 4. Not independently checked
UNWIND §§9,12: Cantor/gap activation, compulsory-prefix criterion (15), the minimum and its attainment in §12.1, and the Burgess-type short quadratic-twist bound. I checked these only for whether their hypotheses apply here, not for whether they are true. EISEN §§5–6,8 were treated the same way. The analytic supply of §2 was checked by re-deriving exponents, not numerically: it is asymptotic. In §3.2 the "almost all f" statement is a proof I checked by hand; numerically I only confirmed 20 f with zero exceptions. The k=3 and k≥5 lift choice was checked by hand, with a small-prime sanity check only.

## Appendix A. Replay (run in /tmp, not committed as files; `uv run --offline --no-project --with sympy python`, `ulimit -v ≤ 2·10⁶`, one process, total < 2 min)
* `rem1.py` (sha256 a44a2509…): (2) on 3000 sites; R=1 reset vs Type II diagonal sets at six primes; (3) brute force at 400 sites.
* `rem2.py` (ecff74f9…): 60 chains (4) at p~10⁴⁰, widened window; 11 brute-force split checks.
* `data8.c` (cc7b78ea…): `gcc -O2`; `./data8 f v k [n]` enumerates all D,c,a with Dca≤F=f^k, E=4Dca−F>0, E|Fa+c, b≥a, c|a+b, f∤abcDz. It counts the oriented residues −4Da², −4Db² mod F lying in the digit −5/(4v) mod f, and asserts 4abD=Fz+1.
* `rem3.py` (664db0f4…): `rem3.py f v H [digit]` is the direct Type II diagonal test for m≤H<f², with p mod m from CRT (7), every ab|U.

Key outputs: `sign formula (2): sites 3000 failures 0`; `TypeII diag count = reset count, equal True` ×6; `solved class (3): mismatches 0`; `chain sites checked 60 brute-force split checks 11 all asserts passed`; `digit_hits=0` for all 20 f; `f 2351 H 300000 payments with diagonal<=H: 0`; `f 99391 H 300000 … 0`; control digits 2153 → `[68179]`, 1473 → `[30563]`.
