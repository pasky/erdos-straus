# CROSS — transporting a determinant-two trial to nearby divisor boxes

## §0

Result: On the odd-$Z$ branch of MIRROR’s determinant-two trial, the inverse label gives an exact Type I exit under one divisibility, but growing intervals around **all six** labels can simultaneously miss, with every factor and both types available.  Label: PROVED (elementary, Dirichlet, Siegel–Walfisz and the divisor bound)
Scope: A supplied trial, **not** known minimal; the adverse primes have ES solutions. No obstruction to distant windows or other trials, no ES proof.
Review: cross-model, Opus 5.5 [audit of `4753c238e`](../../data/z121/xreview/REVIEW_CROSS_OPUS.md) at `122a12969`, ACCEPT-WITH-FIXES (minor, applied). Hand-checked every deduction in §§1–4; independently sampled the family, gcd and static tests and the three long-label faces (750 primes, displacements through 24; full ranges in the report). No numerical replay of the asymptotic short-label regime, reproof of Siegel–Walfisz or global ES search. No finite-computation claim or lane script.
Triage: METHOD-CX
STATUS delta: none

## 1. The transfer attempted

At a prime $p\equiv1\pmod8$ and any $1<q<p$ with $(q/p)=-1$, take the least positive residues $r=-p\bmod q$, $s=-1/p\bmod q$. Put

$$
p+r=qv,\qquad ps+1=qu,\qquad rs=Dq+1,\qquad u=sv-D.
$$

[z111 MIRROR §18](../z111/MIRROR.md) minimizes $D$ over these trials. Values zero and one pay, and it gives an exit on the $D=2$, $r\equiv3\pmod4$ branch at the minimum. The other branch, with $v$ odd, is

$$
D=2,\quad r,s\equiv1\pmod4,\quad q=2Z,\quad Z\equiv3\pmod4.
$$

Neither $r$ nor $s$ is itself an additive window. Try moving to the inverse $u$ of $q$ modulo $p$, or landing in an interval about any of $r,s,q,Z,v,u$. Test the whole exponent box every time, including on changing type. This is different from the two fixed shifts at a given $t$ in [z112 DRIFT §§7–8](../z112/DRIFT.md).

**Positive transfer.** If $u\equiv3\pmod4$ and $s\mid p-2$, put $L=(p+u)/(4s)$, integral since $u=sv-2$. Then

$$
4Lsq=p(q+s)+1,
\qquad (Ls,Lq,pLsq)
$$

gives a Type I solution at the new denominator $(p+u)/4$. This is an actual arithmetic test, not a requirement to factor the new budget. In the scale separation of §2, where $p$ exceeds every fixed power of $T$, the divisibility is **necessary and sufficient** for a solution containing this denominator, by §4. In particular the other divisors in that box cannot compensate for a miss. The exit itself is a specialization of the usual Type I identity.

## 2. Simultaneous failures

For $k>0$, $k\equiv3\pmod4$, check for a solution containing **any** of

$$
 X_k=(p+k)/4,\qquad pY_k=p(pk+1)/4,\qquad pS_k=p(k+1)/4.                 \tag{1}
$$

Throughout (1) take $k<p$. These are the three faces at reduced residual numerator $k$ ([z86 PAYMENT §2](../z86/PAYMENT.md)). By the two-unit-fraction criterion ([z84 SUMPROD_EXPAND §1](../z84/SUMPROD_EXPAND.md), [z80 ES_JUGULAR §11](../z80/ES_JUGULAR.md)), the respective tests are for opposite divisors modulo $k$ of $pX_k,Y_k,pS_k$. The budgets are coprime to $k$. We can cancel the gcd of an opposite pair, so that its product divides the budget. In particular no restriction on the number, sizes or exponents of factors is made. Below $D$ is reused for a factor in a splitting, not the trial determinant.

**Theorem.** Fix any positive multiple $M$ of 840, and a prime $f\equiv3\pmod4$ not dividing $M$. For $r\equiv5\pmod8$ divisible by the odd part of $Mf$, set

$$
 T=r,\quad s=r+4,\quad Z=(rs-1)/4,\quad q=2Z,\quad H=T^{1/100},\quad N=\exp(T^{1/100}).
$$

As $r\to\infty$ through these values, among primes $N<p\le2N$ subject to

$$
 p\equiv1\pmod M,\qquad p\equiv-4\pmod f,\qquad p\equiv-r\pmod q,        \tag{2}
$$

the proportion with **any** hit in (1) at any $k$ within $H$ of $r,s,Z,q,v$ or $u$ tends to zero (ineffective by Siegel–Walfisz). This includes the nonresidue offset $Z$ itself. Every prime in (2) has the displayed trial and a Type II solution at offset $f$, since $f\mid X_f+1$.

Indeed $Z\equiv3\pmod4$ and is prime to $Mf$, so (2) is one reduced progression modulo $MfZ$. Its population is $\gg_{M,f}N/(Z\log N)$ by Siegel–Walfisz (ineffective; modulus $O_{M,f}((\log N)^{200})$). Reciprocity gives $(q/p)=(p/Z)=-(Z/r)=-1$, using $4Z\equiv-1\pmod r$. The residues are least since $r,s<q$ and $rs=2q+1$. Here $v\equiv1$, $u\equiv3\pmod4$ by $p+r\equiv6\pmod8$ and $q\equiv6\pmod8$. For comparison, imposing $p\equiv2\pmod s$ as well is possible by CRT since $s$ is coprime to $MfZ$; it gives infinitely many primes with the §1 transfer by Dirichlet (for each fixed $r$). For $M=840$ one may additionally impose $p\equiv9\pmod{16}$: then $q\equiv r+1\pmod{16}$, $v\equiv5\pmod8$, $u\equiv3\pmod8$, and $L$ is odd.

## 3. Short labels: the entire boxes

Take $k$ in the intervals at $r,s,Z,q$, so $T\ll k\ll T^2$. We count **integers** in the progression, overcounting the primes. Put

$$
 g=(k,Z),\quad g_X=(X_k,Z)=(k-r,Z),\quad g_Y=(Y_k,Z)=(k-s,Z).
$$

All three gcds are $O(H^2)$, except $g$ at $k=Z$. Indeed differences from $r,s$ in the first two intervals are nonzero and $O(H)$; reducing $4Z=r(r+4)-1$ modulo the candidate gcd, with $r\equiv\pm h$ or $s\equiv\pm h$, gives nonzero integers $h(h\pm4)-1$ for any integral displacement $h$. This handles the remaining gcds, using $k\ne q$ by parity.

Use the following harmonic estimate throughout. If two variables $a,b\le N^2$ satisfy a unit congruence fixing either variable given the other up to $T^{o(1)}$ classes modulo $k$, and $\max(a,b)\gg T^{1/3}$, then their total weight $1/(ab)$ is

$$
 \ll T^{-1/3+o(1)}\log^2 N.                                       \tag{3}
$$

Sum first over the larger, at cost $\ll T^{o(1)}(T^{-1/3}+k^{-1}\log N)$, and then over the smaller. We use only linear equations and unit square roots at odd moduli (at most $2^{\omega(k)}$ choices).

**Additive face.** Write $X_k=ABD$. Opposite divisors require either $A+B\equiv0$ or $A+pB\equiv0\pmod k$, the latter equivalent to $4B^2D\equiv-1$. Order the three factors by size. With the smaller two $a,b$ fixed, the largest lies in a fixed class modulo at least $Z/g_X$ by (2). Its range has upper bound $O(N/(ab))$, with $N/(ab)\gg N^{1/3}$ for a feasible pair, so CRT counts below absorb integer rounding.

* For $k\ne Z$, if the largest occurs in the required congruence, this costs at most $O(T^{o(1)}N g_X g/(ab Zk))$. Otherwise the smaller two satisfy (3): a positive sum or $4B^2 D+1$ is at least $k$. Thus after summation the cost per $k$ is $\ll (N/Z) H^4 T^{-1/3+o(1)}\log^2 N$.
* At $k=Z$, $4ABD\equiv-r\pmod Z$. In the first case each pair of factors satisfies one of $A+B\equiv0$, $4A^2D\equiv r$, $4B^2D\equiv r$. In the second case the relations are $A\equiv r B$, $4B^2D\equiv-1$, $4A^2D\equiv-r^2$. In particular $-r^2\equiv4r-1$ and all quadratic right sides have least positive residues $\gg T$. The ratio $A\equiv rB$ also needs $\max(A,B)\gg T$ (either equality or $r B>Z$). Thus the smaller two always satisfy (3). Use just the $Z$ progression on the largest, since $g_X=1$.

**Inverse face.** Write $Y_k=ABD$, $A+B\equiv0\pmod k$. Here $Y_k$ lies in one class modulo $kZ$ by (2), and $(Y_k,kZ)=g_Y$. With smaller two $a,b$ fixed, the largest costs $\ll kN g_Y/(ab k Z)$. The two smaller satisfy (3) since $4ABD\equiv1\pmod k$ implies $4A^2D,4B^2D\equiv-1\pmod k$. This includes $k=Z$.

**Static face.** Two divisors of $S_k$ cannot add to $k$ or more, so we need $A+pB\equiv0$ with $AB\mid S_k$. For $k\ne Z$ this costs $\ll T^{o(1)}N g/(k Z)$ by summing over divisors and applying CRT. At $k=Z$ we need $A\equiv rB$. Equality forces $r\mid Z+1$, impossible as $(r,Z+1)\mid3$. Otherwise $rB=A+jZ$ with $0<j<r$, and $4A\le r(Z+1)/(j Z)<r+1$, so $4A<r$. Since $4A-j=r(4B-js)$ we get $4A=j$, $B=As$, impossible as $(s,Z+1)\mid3$.

Summing the bounds over $O(H)$ labels gives $o(N/(Z\log N))$.

## 4. Long labels: an order transfer and its limit

Take $k=v+h$ or $u+h$ with $|h|\le H$; respectively write

$$
 qk=\alpha p+C,\qquad (\alpha,C)=(1,r+qh)\quad\text{or}\quad(s,1+qh).
$$

Thus $k=N^{1+o(1)}<p$, $\alpha,C$ are odd and $(\alpha,q)=1$. By parity $h\equiv2$ or $0\pmod4$, respectively. Call quantities bounded by a fixed power of $T$ small. The additive argument is a moving-slope use of [z120 CUTS §11.1](../z120/CUTS.md); the other two faces have different tests.

**Additive, II.** Let $X_k=DAB$, $A\le B$, $A+B=e k$. Then $D e A\le2X_k/k$ is small and $p=(4D e A-1)k-4DA^2$. Comparing coefficients of $k$ forces $q=\alpha(4D e A-1)$, impossible by parity.

**Additive, I.** Write $X_k=D A c$, $c+p A=k B$, $(c,A)=1$ by cancellation. Then $(A,B)=1$ and

$$
 4D A B=p e+1,\qquad e=(A+B)/c\in\mathbb N
$$

by substitution and $p\nmid c$. Put $t=q A-\alpha B$. We have $CB=p t+q c$, and $B/A\ll p/k$ since $c\le A+B$. Hence $D c|t|$ is small by $D c A=X_k$. If $t\ne0$, then $D,c,t$ are small and so is $e$, since $e\mid 4Dt^2+(q+\alpha)^2$ by $A\equiv-B$ and $4D B^2\equiv-1\pmod e$. This makes $A+B$ and $p$ small, impossible. Therefore $(A,B)=(\alpha,q)$, $C=c\mid\alpha+q$. Only $k=u$ is possible: positive $h$ gives $C>\alpha+q$, negative gives $C<0$. Now $s\mid X_u$ requires $p\equiv2\pmod s$ as claimed. This costs $O(N/(Zs))$ integers.

**Static.** We need $\alpha A\equiv C B\pmod k$, $4DAB=k+1$, $(A,B)=1$. Unless $\alpha A=C B$, one of $A,B$ is at least $k/(\alpha+|C|)$, so the other and $D$ are small. Multiplying the congruence by $4DB$ or $4DA$ now forces $\alpha=4DC B^2$ or $C=4D\alpha A^2$, impossible by parity. Equality requires $C>0$. At $h=0$ it forces $s\mid u+1=sv-1$. At $h>0$, $A=C/g_0$, $g_0=(\alpha,C)\ll H$ since $2C\equiv2-h\pmod s$ in the second case and there $h\ge4$. Hence $A\gg q/H$. The condition $A\mid k+1$ fixes $v$ modulo $A/(A,\alpha)\gg q/H^2$, costing $O((N/Z)H^2/q)$ integers per $h$.

**Inverse.** Write $Y_k=DAB$, $A\ge B$, $A+B=e k$. The complementary label

$$
 j=(4DB^2+1)/k=4D e B-p>0
$$

satisfies

$$
 4D B(qB-\alpha e j)=j(C-\alpha j)-q.                           \tag{4}
$$

The right side cannot vanish. Otherwise $j\mid q$, $j$ odd, $C=\alpha j+q/j$. For $v+h$ this would give $0<C\le q+1$, impossible. For $u+h$ it requires $h\ge4$ and $j>3q/s$, so $1<q/j<s/3<j$ (use even $q$). Yet $q/j\equiv1\pmod j$.

For $j\le N^{2/3}$, (4) gives only $N^{o(1)}$ choices for $D,B$ per $j$, then fixes $e,p$. Otherwise $D e B\le p$ since $A\ge e k/2$, so $D e^2\ll p^2/(k j)\le N^{1/3+o(1)}$. There are at most $N^{1/3+o(1)}$ such $(D,e)$. For each, with $g=\alpha D$, $l=g e^2-q$, we have

$$
 g(A-B)^2=l k^2+C k-\alpha.
$$

Negative $l$ is impossible by size. At zero, $\alpha D e^2=q$ allows at most $\tau(q)=N^{o(1)}$ pairs $(D,e)$, each with $O(\sqrt{|C|k_{\max}}+1)=N^{1/2+o(1)}$ choices for $A-B$, each fixing $k$. For positive $l$ put $U=2lk+C$, $V=A-B$, $J=C^2+4\alpha l$. Then $U^2-4gl V^2=J>0$. Here $U$ is positive in a bounded-ratio interval $[U_0,O(U_0)]$, $U_0\gg N^{1-o(1)}$. Distinct solutions have distinct fractions $V/U$ spaced by $\gg U_0^{-2}$, all within $O(J/U_0^2)$ of $1/\sqrt{4gl}$. Thus there are $O(1+J)=O(N^{1/3+o(1)})$ possibilities. Summing this over at most $N^{1/3+o(1)}$ pairs and including the $l=0$ and small-$j$ cases bounds the inverse cost by $N^{2/3+o(1)}$ per label function. All the §4 costs together are $o(N/(Z\log N))$, proving the theorem.

## 5. Falsifiers and gap

For illustration, MIRROR §18 gives $p=193$, $r=5$, $s=9$, $q=22$: $v=9$, $u=79$, $rs-1=44$. The trial is outside §2’s asymptotic range. The review linked in §0 includes sample replay code; no finite computation is used here.

|Screen|Scope|
|---|---|
|F1 odd squares|The supplied $q$ has negative character, impossible for a unit at a square. No exclusion of scaled solutions.|
|F2 numerator eight / even C|$4Lsq=p(q+s)+1$ pays for four, not eight. The odd $L$ subfamily in §2 cannot simply halve all three denominators; there is no C-even (★) assertion at any zero or claim at 8/131 or 8/241.|
|F3 composites|Prime character and the coprime tests are for primes, not 4545, the $Z_7$ exceptions or the composite (★) zeros.|
|F4 restricted zeros|The exit is I; the adverse inputs have an independent II hit. No assertion of (★), López or any fixed slice at 193,2521,3361 or the fourteen (★) zeros.|

**Gap (Assessment).** The theorem concerns a given determinant-two trial, not a global minimum or all such trials together. It does not show that the extra information of minimality is useless. A descent must exploit that information, select a different trial, or move beyond these intervals. In particular the count over primes constructs adverse inputs only; no estimate is transferred to a prescribed prime. No finite-menu, pooled-factor, signed-reflection, genus-to-class or relaxation argument supplies the missing divisor (FRONTIER §§3–4).
