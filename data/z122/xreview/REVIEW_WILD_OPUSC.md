# Hostile cross-model review C — WILD R2b (§§10–11, `scripts/z122_wild_engel.py`)

Reviewer: Claude Opus (z122 side-agent `z122-rwildc`). Author: Astra.
Pin: `e31ff2635` (`notes/z122/WILD.md`, `scripts/z122_wild_engel.py`). Scope: the diff `d4f4e35d5..e31ff2635` only, i.e. §0 R2b lines, §10 (incl. 10.1–10.3), §11 and the new script. §§0–9 are taken as stated in the earlier reports; I checked only their interface (the §7 sign transfer and the §9 setup).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§10–11. Every identity I rederived holds. The required fixes are to the label, to the STEER comparison and to how significant §0 says the "forcing" is. **No CLAIMED proof, no major flaw.** Triage METHOD-CX is right; STATUS delta none is right.

## 1. What I checked line by line

**§10 setup.** I derived $EK=aF+1$ and $WH=bG+1$ by hand: both differences reduce to $2dR-pj-1=0$. Both labels are negative because $\chi(2)=1$ and $\chi(p\pm d)=\chi(\pm d)=\chi(d)$. The residues satisfy $E,K,W,H\equiv3\pmod 4$. For (12): $j\in\{h,h+d\}$ is the odd one, and $K=((p+d)j+1)/d$, so $K=k$ or $K=k+(p+d)$. ✓ The bound $k<p$ needs $d^2-d+1<p$.

**§10.1 normalization lemma.** All of the following check out:
- $(u,n)=1$ follows from $kx=1+au$.
- Since $n\mid uP$, we get $t\in\mathbb Z$.
- $A=tu$ is the sum of proper prefixes of the reversed labels.
- $B=Ax+D/x$ and $Dk=Ap+B$ hold by substitution.
- The walk is legal by induction: $m_L\mid D$ and $A\equiv1\pmod{m_L}$ give $m_L\mid p+B$. Each vertex satisfies $(p+z)/m<p$.

The sign identity $\chi(a)=\chi(xv)=\chi(ADu)$ also needs $p\nmid t$ (see F4).

**Generic bound $n^{1/3+\epsilon}$.** The greedy digits are nondecreasing, and while a digit repeats the drop is multiplied by $m\ge2$. Below $n^{2/3}$ there are $\le n^{1/3}$ large drops, and each small drop $\Delta$ forces $h\mid n-\Delta$. Since $h$ is strictly decreasing, $\sum_{\Delta\le n^{1/3}}\tau(n-\Delta)$ counts each step at most once. ✓

**(14).** The removal step is legal: $0\le mh-b<gh\le b$, so the new numerator stays below the new denominator ($mh<2b$). In the sub-$q_{\min}$ greedy stage, a digit value repeated $r$ times has $m^r\le n$, so each value contributes $\le\log n$, giving $O(z\log n)$ per stage as claimed. There are $O(\log n)$ removal stages, and each removal digit costs $O(\log n)$. ✓

**§10.2 sign structure.** All four digit types are residues, except a terminal digit that contains $Q$ exactly once:
- greedy digits $\le q_{\min}<Q$;
- removal digits with $g<s$ have a ceiling $\le$ the least prime of $s/g$, by maximality of $g$;
- $g=s$ gives $\lceil Q/h\rceil<Q$ unless $h=1$, which is terminal;
- the final greedy stage at $Q$ behaves the same way.

The numerator stays prime to $Q$ because $Q\mid b$. At termination $mh=b$, so $v_Q(m)=v_Q(b)=1$. ✓ Two further claims also check out: $v=1$ forces the first label to divide $x$, and $\chi(AD)=-\chi(h)$ for $x=d$.

**§10.3.** The facts used are:
- $\operatorname{ord}_{4V}3=V$;
- $\langle3\rangle\cup5\langle3\rangle$ covers all odd classes mod $4V$;
- in the Mordell classes $Q>7$, since $3,5,7$ are residues by reciprocity.

$a=(p+x)/v$ is a negative multiple of $4$. $k$ is integral iff $u\equiv-v/p\pmod x$. For $k<p$ I rederived the needed condition, $p+x>v x^2+v$, and $x^2v=o(p)$ suffices. Exactly $V/2$ of the $V$ lifts are odd. ✓

**§11.** I checked these by hand:
- $M=k-h=(ph+1)/d$, $e=(pJ+m)/d$, $p+e=mM$, $eh-1=JM$;
- $4\mid M$ and $\chi(M)=-1$, because $dM=ph+1\equiv1\pmod p$;
- $e\equiv3\pmod4$, $(J,m)=(d,m)$.

The §7 transfer goes through with $(x,k,a,v,u)=(e,h,gM,m/g,J/g)$. It needs only the two identities, $4\mid a$, $(u,v)=1$, $x,k\equiv3\pmod4$, $x<p$ and $\chi(a)=-1$. All of these hold when $\chi(g)=1$. ✓ For the test $4J\mid Mm^2$: $MJ/4\mid X_e^2$ iff $4J\mid Mm^2$, and $pJ/m\equiv-1\pmod e$. ✓ In the Gap paragraph I checked $M=kv-u$, $xM=pu+v$ and $u(mM-p)-v=M(mu-x)$. ✓

**Interfaces.** The size screen's I2 identification is correct. In z78 WILD_ES §6, row I2 has period $4acf$ with $p\equiv-f\pmod{4ac}$ and $ap\equiv-c\pmod f$, which matches $(a,c,f)=(u,v,x)$.

## 2. Replays (EVIDENCE; independent code unless stated; uv, `ulimit -v 1000000`)

- **R0.** For 150 primes $p\equiv1\pmod{24}$ in $[10^5,4\cdot10^5)$ and all odd $d<400$ with $\chi(d)=-1$ (13,946 cases), I checked:
  - both §10 identities;
  - the bounds and the classes $3\bmod4$;
  - the negative signs of $a,b$;
  - the determinant pair $(-2,\,-1-jl)$, with 0 mismatches;
  - (12) at every $d\equiv3\pmod4$.
- **R1.** For the first 60 Mordell-class primes in $[10^6,3\cdot10^6)$ I took $x=Q5^i3^r$ ($r\le8$, $8x^2\le p$), $v\in\{1,2,4,8\}$ and all admissible $u$. I reimplemented the (14) procedure from the note's text and checked 273 walks. In each one the expansion is exact, the walk is legal and ends at $k$, $B=Ax+D/x$, $Dk=Ap+B$, and $\chi(AD)=\chi(a)\chi(u)$. There were 0 sign-structure failures (first label negative, rest positive), and the first label divides $x$ when $v=1$. Maximum $L=9$.
- **R2** (random smooth $S$, pure digit structure) was aborted. My code had an $O(S)$ divisor loop, which hung. No result is claimed from R2.
- **R3.** The lane script ran at the pin: exit 0. Both §11 examples are reproduced, including exact Fraction verification of the 610681 slots $(155280, 9083880, 11094705844560)$. This is the lane's own engine, not independent.

## 3. Required fixes

**F1 (§0 R2b Label; §10.2 header) — label.** The forced supply in §§10.2–10.3 depends on $Q\le(\log p)^{3-\delta}$. That bound is a theorem only under GRH (Ankeny); unconditionally Burgess gives only $p^{1/(4\sqrt e)+\epsilon}$. So "PROVED … relative to the … least-nonresidue size input" should read **CONDITIONAL** on $Q\le(\log p)^{3-\delta}$, e.g. GRH via Ankeny. Split the label:
- **PROVED (elementary + divisor bound):** §10.1, (14), §11 and the §10 identities;
- **CONDITIONAL:** the "forced at large shifts" statements of §§10.2–10.3.

The §0 Result line "is forced" needs the same qualifier.

**F2 (§10.2 "Size screen"; §0 range) — STEER comparison.** The screen says STEER §1 "bars any proof just through the small end $n\le(\log p)^C$". That understates STEER. STEER §1 gives infinitely many $p\equiv1\pmod{840}$ where every seven-chart ET period is $>\exp((\log p)^\kappa)$, for every $\kappa<1/(4+\epsilon)$. The next sentence ("κ>1/4 reaches beyond…") silently uses that stronger form.

Restate it precisely. The I2 period here is $4uvx<4n^2$, with $\log n\asymp(\log p)^\kappa$.
- For $\kappa<1/4$, the supply can be entirely unpaid on a STEER subsequence.
- For $\kappa>1/4$, payment is merely *not excluded* by STEER.

Also say that $1/4<\kappa$ in §0 and §10.3 serves only this comparison; the construction itself works for $0<\kappa<1/2$, as in §10.2.

**F3 (§0 R2b; §11 Gap first sentence) — significance.** The data $(x,v,a,u,k)$ with $p+x=av$ and $kx=1+au$ exist trivially for every $x$: take $v=1$, $a=p+x$, $u=[-1/p]_x$. The §7/§11 payment test uses only these two identities, as §11 itself notes. So the walk adds no supply of small or signed charge. It is an Engel re-encoding of pairs that are always available, and the payment question is exactly row I2 at period $4uvx$.

The sentence "removes the need to postulate an integral root with a negative input edge" therefore overstates: §7's exit never needed the walk. Say in §0 that the forced object is a re-encoding and carries no forced charge bound. The current "not necessarily to payment" is too weak a disclaimer.

## 4. Minor fixes (recommended)

- **F4 (§10.1).** In "$\chi(a)=\chi(ADu)$ for $p\nmid u$", also require $p\nmid t$, i.e. $p\nmid AD$. This is automatic in §10.2, where $nt=p^{o(1)}$.
- **F5 (§10.2 bullet).** "If $\chi(a)=-1$ then … In fact $\chi(a)=-1$ automatically": state it once, positively. In the $x=Q3^r$ example, say that only $r$ with $Q3^r\equiv3\pmod4$ qualify, and that $Q\ge5$ because $p\equiv1\pmod{24}$.
- **F6 (§10).** Say explicitly that this pair is **not** a §9 instance: the first determinant is $-2$, so (10) fails. R0 confirms this in every case.
- **F7 (§11).** "Not another factor split at $d$ or $k$" is true. However, $M$ is the cofactor of $ph+1=dM$, i.e. the transposed reading of $kd=1+(p+d)h$. The switch is a role swap within the same Type-I identity, one Euclid-like step. That supports METHOD-CX, not a new exit, and should be said.
- **F8 (§11).** "$0<e<p$ for $d^2<p$": only $m<p$ is needed. This is harmless.

## 5. Not checked

- §§0–9 themselves (separate reports).
- The z84 LIT_SCOUT Lean/Ankeny claim.
- The priority of the $n^{1/3+\epsilon}$ Engel bound; compare Erdős–Shallit; the note makes no priority claim.
- The ORDER coordinates.
- The WILD2 §6 agreement claim in §11.
- Effective constants in "large $p$".
- No Lean.
- R2 gave no result (see §2).
