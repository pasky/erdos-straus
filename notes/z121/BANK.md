# z121 BANK — exchange the two missing factors

## §0

Result: At each large prescribed prime a single other level can fund fresh semiprimes in **every** target class of a small unthinned bank and yet admit no completion; even exact reciprocal funding with identical complementary quotient can fail, and its Vieta descent stops.  Label: PROVED (rel. Dirichlet GRH in §2 and the inputs indicated below); CERTIFIED (§4, one Python engine).
Scope: Type I at primes 1 modulo 8; off-diagonal supply only. No obstruction to a fresh divisor of the right integer somewhere in the full bank; no proof of ordinary ES.
Review: none
Triage: METHOD-CX
STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | Eligible g needs negative symbol on a unit; no claim on scaling. |
| F2 numerator eight | No even g or even normalized level forced; the exchange algebra has no final four-specific positivity step. No 8/131 or 8/241 inference. |
| F3 composites | The supply and slot bounds use prime p, not e.g. 4545. |
| F4 restricted primes | No positivity on ★, Type II or fixed gcd, including at 3361. |

## 1. What would return

Use [z120 LIULIFT](../z120/LIULIFT.md) §§1–3,5,8–13 and its erratum. Let $p\equiv1\pmod8$ be prime, $(g/p)=-1$, $K=4g$, $F(A)=K A^2+1$. A row has
$$
            x_t=(p+t)/4=g a c_t,\qquad (a,c_t)=1.
$$
We need $R\mid c_t$ with $t\mid F(aR)$, not necessarily prime R. Indeed then $A=aR$, $C=c_t/R$, $B=(pA+C)/t$ give the three denominators $gAC,gBC,pgAB$. Primitivity is immaterial. LIULIFT G's separate payment at another available label of the *same* x is deliberately not required (H–I). The question is whether changing t but retaining the missing factor can work.

## 2. At every p: actual composite factors on one other row

**Proposition (PROVED rel. Dirichlet GRH as in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed; standard GRH prime number theorem in progressions).** Fix the constants $u,b,\epsilon$ of LIULIFT A (§3 there, $u\le1/200$, $b/u\le1/200$). At every sufficiently large p consider all its retained rows at $Z=(\log p)^8$, including every eligible g in A. For **every** offset t there and **every** unit class mod t, choose one semiprime $R$ in that class. This can be done simultaneously so that:

* All the constituent primes are distinct in $(Z,2Z]$ and none divides **any** of the recipient $p+t$. In particular the list includes all mixed root choices at every $a,g$.
* There is a **single prime offset** $s\in(p^{.86},2p^{.86}]$ and squarefree label $a_*$, itself a retained pair $s,a_*$ in the bank at $Z_*=p^{.86/u}$ for **each** of these g. Every displayed R divides $(p+s)/(K a_*)$ exactly to the first power at both primes. Yet **no** ordinary solution has level s, even at another gcd or on another face.

There is also a power version. For $Z=p^{.02}$ take **any one** retained $g,a,t$ and any one target class there. The assertion holds for that request, with $a\mid a_*$, so even the entire seed $ga$ is kept. In both versions the prime factors can each miss the root individually for one specified $g,a$ per requested root. These statements about retained rows do not assert nonemptiness when g is out of range.

**Proof.** A first-denominator count is useful. Every solution has a least $p/4<x\le3p/4$ with $k=4x-p$. A divisor ratio of $px$ must equal $-1\bmod k$, by factoring $(ky-px)(kz-px)=(px)^2$. Write its word as $p^i$ times three groups of copies of primes in x with digits $-1,0,1$ ($|i|\le1$). Substitute for the largest group by product using $x=p/4\bmod k$; the remaining two factors have product $\le p^{2/3}$. They and the three digit choices specify a positive rational of height $p^{O(1)}$, so k has only $p^{o(1)}$ possibilities by taking divisors of numerator plus denominator. There are $O(p^{2/3}\log p)$ ordered factor pairs, and per x only $p^{o(1)}$ completions. Thus at most $p^{2/3+o(1)}$ levels in **all** slots occur. This is just the heaviest-group trick of LIULIFT §9.2 used pointwise, not an upper-bound record.

Put $T=Z^{3u}$; every t is below T. In the first version there are $\le T^2$ requests. In each reduced class mod t there are $\gg Z/(t\log Z)$ primes in the indicated dyad by GRH (error $O(\sqrt Z\log^2 Z)$). Choose two classes with the desired product; to miss the individual roots avoid at most $2\cdot2^{\omega(t)}$ classes for the first prime, possible since $t>Z^u$. Already used primes and primes dividing any $p+j$, $1\le j\le T$, cost $O(T^2+T\log p)$, negligible in both versions.

Let P be the product of the selected primes, G the lcm of the g's used (one g in the power version). Then $G=p^{o(1)}$, by the cutoff on g in the first version. Also $P=p^{o(1)}$ there, since $T^2\le(\log p)^{.24}$, and $P\le4p^{.04}$ in the second. Take $a_*\asymp Z_*^{3b/4}$ prime, or a times a prime in the power version, coprime to $2GP$ (P may meet the dyad but has only $O(T^2)$ factors in the first version and two in the second). This is in the required interval and squarefree. Impose
$$
 s\equiv -p+4G a_*P\pmod{4G a_*^2 P^2}.
$$
This is a reduced class of modulus $<p^{.09}$; GRH supplies $\gg p^{.77}/\log p$ primes s, more than the excluded levels. The exact valuations and small tests follow, and $(-g/s)=1$ since $s=-p\bmod 4g$. Thus $d=1,r=s$ is allowed. Only $s<p$ in this donor band is used, not the whole range of $Z_*$. This proves the proposition.

**Why this still misses.** Even simultaneous actual divisibility by the full list and all the desired root tests at the recipients do not combine. The two integers differ by $(s-t)/4$; the very primes just chosen are absent at t. This respects the privacy screen of FRONTIER §4.10. In particular supplying a large common denominator bank is possible at fixed p without using a single ES triple as an input.

## 3. Mutual exchange with the same quotient

Try to close the missing direction. Keep $g,a$ fixed and suppose that **two** rows have
$$
 p+t_i=K A_i C_i,\qquad A_i=aR_i,\qquad (a,R_i C_i)=1,
 \qquad h t_i=F(A_{3-i})\quad(i=1,2).                           \tag{1}
$$
So $R_i$ is an actual divisor on its own row paying the other row, and even the complementary levels h coincide. No prime restriction on $R_i$. A diagonal pair would pay. Put $D=(ph+1)/K$. Then
$$
 D+A_2^2=h A_1 C_1,\qquad D+A_1^2=h A_2 C_2.                \tag{2}
$$
In particular D is integral and positive. Here the symmetric Vieta move really acts on both coordinates, unlike the asymmetric norm in [z94 SIMULTANEOUS](../z94/SIMULTANEOUS.md) §§5–7. Set $X_0=A_1,X_1=A_2$ and
$$
 \lambda=(D+A_1^2+A_2^2)/(A_1A_2),\qquad
 X_{j+1}=\lambda X_j-X_{j-1}=(D+X_j^2)/X_{j-1}.
$$
The second formula holds in both directions by invariance of $X^2+Y^2+D=\lambda XY$; all terms are positive.

**Rigidity (PROVED, elementary).** For $a>1$ this orbit has **no other adjacent pair even eligible for (1)**, allowing any number of rational intermediate steps, reversal, and a fresh factorization of the labels on arrival (fixed $g,h$). Indeed $X_{-1}=h C_2$ and $X_2=h C_1$ are integral but cannot be roots mod $h>1$ ($h=3\bmod4$). At any prime $l\mid a$ put $e=v_l(a)>0$. By (2), $v_l(D)=e$, since $h$ is a unit. Thus $v_l(\lambda)=-e$. The two outer integral terms have valuation zero and every further step outwards decreases valuation by exactly e, by the linear recurrence. There is no return to integrality. This tests the whole Vieta group on this particular conic; it does not exclude changing h.

Even without $a>1$, if $0<t_i\le2p$, no other adjacent pair can be used in that same box. Indeed both starting values are $<\sqrt{2D}$. Write $u=X_0,v=X_1,w=X_2$. Then $X_3=(D+w^2)/v>w$ since $v<2\sqrt D$; $X_4=(D+X_3^2)/w>2\sqrt D$ and the sequence continues increasing. Reverse for negative indices. Pairs meeting $X_{-1},X_2$ fail the root condition as before. This size test alone does not exclude larger direct slots.

## 4. A nonvacuous reciprocal pair

**CERTIFIED (one Python engine, exact arithmetic).** Take
$$
 p=8141704444441\equiv1\pmod{840},\quad g=11\text{ least nonresidue},\quad a=3,\quad h=47.
$$

| $t_i$ | $R_i$ | $C_i$ |
|---:|---:|---:|
|384002051|$4589=13\cdot353$|13441379|
|177432611|$6751=43\cdot157$|9136561|

Both offsets are prime, (1) holds, and each missing R is coprime to the opposite $a R_j C_j$. **No solution has any of the three levels $t_1,t_2,h$**, even outside (1). For $m$ one of them, enumerate the signed divisor residues on $p(p+m)/4,p(m+1)/4,(pm+1)/4$ respectively (LIULIFT §5). Their sizes in order are $(6561,243,81),(6561,243,27),(17,15,45)$; none contains $-1$. Replay `scripts/z121_bank.py` (SymPy factor proposals, full Lucas checks recursively):

```sh
(ulimit -v 700000; timeout 30 uv run --offline --no-project --with sympy python -B scripts/z121_bank.py)
```

This tests the exchange algebra at prime offsets, not A's asymptotic size bands. The missing step in §2 is the *diagonal* even if the donor is chosen jointly with the recipient. Section 3 fixes the complementary quotient to make the two factors interact, but does not produce a way to change it as necessary. No inference from averaged solubility, nor from these failures to a failure of ES.
