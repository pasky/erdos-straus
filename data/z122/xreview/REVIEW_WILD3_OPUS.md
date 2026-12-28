# Hostile cross-lab review: z122 WILD3 (Astra) at 826f00551, by Opus

Object: `git show 826f00551:notes/z122/WILD3.md` (the only file in `b417d43b5..826f00551`; the lane added no scripts or data).
Reviewer: Claude Opus. Author: Astra (GPT). This review is independent and cross-lab. Unrefereed.

**Verdict: ACCEPT-WITH-FIXES.** The fixes are about labels, scope wording and exposition. I found no mathematical error.
**Triage:** BARRIER-SCOPED, as the note proposes, so one line in FRONTIER §6. **STATUS delta:** none.
**CLAIMED proof of ES:** none. The note does not claim one, and its scope says so correctly.

## 1. What I checked and how

Line by line, by hand:
* §1 pair formula, (3)–(6);
* the tag lemma;
* §2 bad-anchor count;
* §4 (8)–(10) and the short-index exception;
* §5 iteration (11)–(12), the potential argument, the terminal height bound, the height and rotation conclusions;
* §6 (13);
* §3 Hooley/Chebotarev bookkeeping.

For §3 I checked the structure and the exponent bookkeeping only. I did not referee the cited analytic inputs.

I replayed computations with independent Python and SymPy scripts (uv, `ulimit -v 2000000`, one process, under 1 GB). The scripts were written for this review and are not committed (only this file may be committed); they are summarised below.

| check | coverage | result |
|---|---|---|
| (3)–(6): exact rational identity (1), $C\in\mathbb Z[1/2]$, uniqueness of $j \bmod q-1$, parity law (5), product law (6) | first 60 primes $p\equiv1$ (8) above 17; all primes $q<400$, $q\equiv3$ (8) with 2 primitive; every split $(d,U,V,\epsilon)$; random negative and positive representatives of $j$ | 19 804 splits, **0 failures** |
| tag lemma (§1: every ordinary solution has $XYZ/p$ with odd valuation at an odd prime) | all solutions of $4/p$ for every prime $p\equiv1$ (8), $p<700$ | 481 solutions, **0 untagged** |
| identity (8) $M_XM_Y=1+L$ | 24 states at 3361 | 0 failures |
| (9): $-L\equiv1$ mod the odd residual numerator at the launch | 3361, $q=11$, split $U=843$, $j=8,18,\dots,88$, pivots Y and Z | holds for the **full** odd residual numerator $m$, not only for a divisor |
| order of 2 modulo $m$ (pure moves) against the (10) bound $a^2/(128(1+h_o))$ | same 18 states | the order has 13–103 bits; the (10) bound is ≤ 4.4. The bound is very weak at this size but is never violated |
| (13): any changed resplit at Y or Z has $\lvert k\rvert\ge j/2-O(\log p)$ | 3361, $q=11$; 7 splits × 9–14 values of $j$ up to 138, × 2 pivots = 136 states; brute force over all coprime odd $ab\mid D$ and all $\lvert k\rvert\le j$ | **no** changed pair with $\lvert k\rvert<j/2$. The only changed pairs found have $\lvert k\rvert=j-2$ (split 843·1, ε=0, pivot Z) |
| F4 at 3361 | full enumeration of $4/3361$ | details below |

The F4 enumeration of $4/3361$ gives:
* $C=19619=23\cdot853$; the allowed class is $j\equiv8 \pmod{10}$; 2 is primitive mod 11.
* At the start, the odd gcd away from $p$ is 1, and $v_p(XYZ/p)=1$.
* There are 15 solutions in total. Exactly two have odd $v_p(xyz/p)$: $(841,974690,28266010)$ with odd gcd 29 and $(850,84025,571370)$ with odd gcd 5. This matches FRONTIER l.1066.
* Every solution is tagged.
* Stronger: no solution's odd squarefree kernel of $xyz/p$ equals the start's kernel 3361. The pure-squareclass invariant alone already excludes pure paths from this start.

**Not checked:**
* the exponent $19/24$ numerically, since it is asymptotic and $J=p^{1/16}$ is tiny at checkable $p$;
* the explicit absolute constants in §5;
* the Lagarias–Odlyzko, GRH prime-ideal and Brun–Titchmarsh constants and their uniformity in $d\le(\log p)^3$, beyond the bookkeeping;
* any non-pure multi-step path numerically;
* the literature for priority. The note claims no novelty for §1 and cites z84.

## 2. Substance: the main deductions

**§1, correct.**
* The pair formula is the standard one and is exhaustive: $a,b$ odd and coprime, $ab\mid D$, $m\mid 2^ja+b$. Coprimality of $b$ with $2^ja+b$ gives integrality.
* Specialisation (4) is right.
* Parity (5) follows by the reciprocity computation $(a/q)=\chi(a)$ for odd $a\mid X$ (from $q\equiv-p \bmod a$ and $q\equiv3 \bmod 4$), together with $(p/q)=\chi(q)$, $(-1/q)=-1$ and $(2/q)^j=(-1)^j$. I re-derived it and it also passed 19 804 numeric checks.
* (6) is right.

**Tag lemma, correct.** The integer pair formula at the least denominator uses Jacobi symbols. Even $X$ forces $q\equiv7 \pmod 8$, hence $(2/q)=1=\chi(2)$. It uses $p\equiv1 \pmod 8$ essentially, through $\chi(2)=1$ for the dyadic part of $d$, and the scope is stated correctly as $p\equiv1 \pmod 8$.

This is the cleanest new observation in the note. **Pure flips preserve the odd squareclass of $XYZ/p$**, and **every ordinary solution at $p\equiv1$ (8) is tagged**. It follows that untagged starts are pure-unreachable, and that tagged starts admit no resonance under $\ell$-unit multipliers.

**§2, correct.** The derived divisibilities $q\mid 4dp^\epsilon U^22^j+p$ and $q\mid p^{1+\epsilon}2^j+4dV^2$ remove the dependence on $q$, and the counts are right. The bound is in fact $p^{2/3+1/16+o(1)}$: an integer of $O(J+\log p)$ bits has only $O(J/\log P)$ prime factors above $P$. The stated $p^{19/24+o(1)}$ is valid but loose.

**§4, correct.**
* (8) is an identity.
* (9): $t\equiv1$ modulo the odd residual numerator follows because both old and new ratios are $\equiv-1$, with all of $a,b,a',b'$ dividing $D$. The "loss $p$" analysis holds: the numerators of $M_Y$ and $M_Y/Y$ differ by at most one factor $p$, and $\gcd(4y-p2^e,y)=\gcd(p,y)$. $m\mid\mathrm{num}(1+L)$ is coprime to $\mathrm{den}(L)$.
* (10): the pigeonhole (9 points, so $u\le8$, defect $\le a/9$), the height accounting, the step from $\lvert r\rvert,s<m/2$ with $r\equiv s$ to equality, and positivity (forcing $v$ even and $v\ne0$) all check out. The precondition $a\ge100(\dots)$ comfortably absorbs the constants.

**Short-index exception, correct** for the §3 starts ($d=1$ in II, or $d$ prime with $v_d(X)=1$, and $U,V>1$). The step from $t^u=L^v$ with $v_\ell(L)=\pm1$ to $t=L^r$ is elided; see R3. The $l\mid U$ valuation-cap argument ($\lvert v_l(\text{new ratio})\rvert\le v_l(D)\le v_l(U)$, while $L^{r}$ adds $2r\,v_l(U)$) is right.

**§5, correct.** This is the heart of the note and I stress-tested it.
* **Non-bounce step.** $L(T_i)=t_i^{\pm1}E(T_{i-1})$ with $h(E)=O(H_{i-1})$, so $a=K_i+O(H_{i-1})$ and $h_o(L)\le B+O(H_{i-1})$. $M$ at pivot $i$ is unchanged since $T_{i-1}$. Combined with $H_i\ll H_{i-1}+K_i\ll K_i$, (10) gives $r_{i+1}\ge c_1r_i$.
* **Bounce step.** Here $a$ is still $K_i+O(H_{i-1})$, and only $h_o(L)$ improves, to $O(H_{i-2})$. Using $H_{i-1}\gg K_{i-1}$ gives $r_{i+1}\gg r_ir_{i-1}$. I first suspected an uncontrolled $\pm K_{i-1}$ term in $a$; it is absorbed in $O(H_{i-1})$, since $K_i=r_iH_{i-1}$.
* **Launch.** $r_0\ge p^{1/16-1/20}/2$, so $w_0\gg\log p$.
* **Terminal bound.** $x\le3p/4$, $y\le2px$ and $z\le pxy$ give $H=O(H_{-1})$. With $H_N\gg K_N\ge r_NH_{-1}$, no terminal occurs while $w\ge w_0/2$.
* **Height and rotation.** The product over the first $w_0/3$ steps gives $\exp(c\log^2p)$. Before the first fall every $w\ge w_0/2$, so a bounce yields $w\ge w_0-1$. Hence the last $\lfloor w_0/4\rfloor$ transitions before the fall are bounce-free, i.e. a cyclic rotation.

**§6 (13), correct.** I checked:
* $m\ge2^{j-O(\log p)}$ and $D\le2^{j+O(\log p)}$ at both pivots;
* the inequalities $2^{k_+}a<m/2$, then $2^{k_-}b\ge m/2$, then $a,D/b\le p^{O(1)}2^{k_-}$;
* the height of $tL$ (at Y) or $t$ (at Z), at most $2\lvert k\rvert+O(\log p)$, against the modulus $2^{j-O(\log p)}$;
* that the conclusion is independent of the chosen orientation, since $\rho$ and $\rho^{-1}$ are both $\equiv-1$.

The 136-state brute force agrees.

**§3, structurally sound.** It is the Hooley argument in an AP with a quadratic twist:
* one reduced class mod $120d^2$, giving $v_d(X)=1$ and $15\mid X$;
* the disjointness of $\mathbb Q(\sqrt p)$ and $\mathbb Q(\zeta_M)$ by ramification;
* the losses $1/r$ or $1/(r(r-1))$ from the non-normality of $2^{1/r}$;
* the sum $1/3+1/5+1/11+1/6=261/330<1$;
* the three tail bands: (log P)^10 to √P/log^14 P costs O(P/log^11 P); the Brun–Titchmarsh band costs $O(P\log\log P/(\varphi(M)\log^2P))$; above it the $2^i-1$ product costs $O(P/\log^{20}P)$.

All are dominated by $P/(d^2\log P)\ge P/\log^7P$, which in turn exceeds the bad count $p^{19/24+o(1)}$.

Parity (5) under $\chi(q)=-\chi(d)$ gives even $j$ for II always and for I when $d>1$. The hard-class hypothesis is used only to have prime nonresidues $d\ge11$, which keeps the $1/d$ loss small.

## 3. Form, labels and scope: the required fixes

* **R1 (§0 Result and Label).**
  * The Result sentence states the supply ("At every sufficiently large hard prime there are many …") without its conditionality. Add "rel. the §3 inputs".
  * Add the restriction to "all but $O(p^{19/24+o(1)})$ anchors $q\in(P,2P]$".
  * Add the exact path class: reduced paths, net multipliers of odd cost $\le p^{1/20}$, nonresonant (or pure, or $\ell$-unit from a tagged start).
  * In the Label, follow the repository convention: "Lean-checked Dedekind ERH (z99 `notes/z99/LIT_UPDATE.md` §1, unrefereed)" and "Ankeny rel. Lean-checked Dirichlet GRH (z84 `notes/z84/LIT_SCOUT.md` §2)", not bare "Dedekind ERH" and "Ankeny".
  * Move to §0 the remark at the end of §3 that the escape theorem and §2 are unconditional and elementary.
* **R2 (statement of the escape theorem).**
  * (a) "Some intermediate coordinate" is trivially satisfied when the chosen start already has $\lvert j\rvert\ge\exp(c\log^2p)$. Say "some state of the path, possibly $T_0$". Better, also state the meaningful version for starts with $\lvert j\rvert<q$, where the excursion is forced strictly after the start.
  * (b) Replace "$c>0$ can be reduced by an absolute factor" with "$c>0$ is an absolute constant".
  * (c) Say explicitly that "no resonance" is an assumption, automatic only at the first step for the §3 starts ($U,V>1$, $d\in\{1\}\cup$ primes with $v_d(X)=1$; §4), and automatic throughout only for pure paths or for $\ell$-unit paths from tagged starts.
* **R3 (§4, short-index exception).** Insert the omitted step. $t^u=L^v$ with $v_\ell(L)=\pm1$ gives, after dividing by $g=\gcd(u,v)$, $u/g\mid v/g$, so $u/g=1$ and $t=L^{v/g}$. State that $v_d(L)=1$ needs $d$ prime (or squarefree) with $v_d(X)=1$, which §3 ensures.
* **R4 (§5).**
  * Name the constants: $R_0$ (the threshold for "large" in (11) and (12)), $c_1$ in $r_{i+1}\ge c_1r_i$, and $c_2$ in $r_{i+1}\ge c_2r_ir_{i-1}$. Choose $D\ge\max(1/c_1,1/c_2)$, and note that $w_0/2\ge\log_DR_0$ for large $p$.
  * At the bounce, add a sentence that $a=K_i+O(H_{i-1})$ is unchanged and only $h_o(L)$ improves.
  * Write the product bound $H_{\lfloor w_0/3\rfloor}\ge(cD^{w_0/2})^{\lfloor w_0/3\rfloor}H_{-1}$ explicitly.
* **R5 (§6).**
  * At Y the factor is simply $F=4Y/(pD)$. The parenthetical "use $Y/b_0\le p^{O(1)}$" is confusing; fix it.
  * Add one sentence that the choice of orientation ($a\le b$) is harmless, because both $\rho$ and $\rho^{-1}$ are $\equiv-1 \bmod m$.
* **R6 (F4 and the 3361 paragraph).**
  * Clarify that "ordinary I/II" here means the parity of $v_p(XYZ/p)$ (formula type). The odd-parity solutions are contained in the conventional Type II (p divides exactly two denominators) that FRONTIER l.1066 lists, so citing that list is legitimate.
  * Cite this replay: 15 solutions, two of odd parity, gcds 29 and 5.
  * Optional: the squareclass invariant alone already excludes these two solutions (their odd squarefree kernels are $97469=29\cdot3361$ and $16805=5\cdot3361$, not 3361).
* **R7 (minor, optional).**
  * §2: note the sharper $p^{2/3+1/16+o(1)}$.
  * §3: say that the hard-class hypothesis enters only through $d\ge11$.
  * §0: "superpolynomial bit length" means $\ge\exp(c\log^2p)=p^{c\log p}$ bits; say so.

## 4. Assessment of significance (challenge)

This is a genuine but narrow barrier. Its content is:
* the starts are dyadic, with large debt and the correct sign;
* nonresonant moves with small odd cost cannot reduce the debt gradually, because each move's 2-adic size must at least square relative to the current height (10)–(12);
* the only way down is a long bounce-free rotation after an excursion of $\exp(c\log^2p)$ bits.

It says nothing about:
* resonant steps;
* odd costs above $p^{1/20}$;
* other starts or anchors;
* whether such paths exist at all.

The note scopes all of this correctly ("not an obstruction to ES …"). The supply half (§3) does not feed the barrier. It shows only that the starts to which the barrier applies are plentiful, with both signs. The §7 bridge is speculative and is labelled as such.

Proposed FRONTIER §6 line, once R1–R2 are applied:

> (z122 `notes/z122/WILD3.md`) Signed dyadic one-anchor starts ($\mathbb Z[1/2]$, even debt buys the ordinary sign in I and II; supply PROVED rel. Lean-checked Dedekind ERH and the §3 inputs) → clearing the debt by reduced nonresonant two-term resplits with net odd cost $\le p^{1/20}$ (all pure paths) needs $\exp(c\log^2p)$ bits and a $\gg\log p$ bounce-free rotation, at all but $p^{19/24+o(1)}$ anchors (PROVED, elementary); a single first step cannot reduce debt $j$ below $j/2-O(\log p)$.
