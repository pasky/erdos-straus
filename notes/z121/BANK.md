# z121 BANK — exchange the two missing factors

## §0

Result: At each large prescribed prime a single other level can fund fresh semiprimes in **every** target class of the retained rows (possibly none) of a small unthinned bank and yet admit no completion; even exact reciprocal funding with identical complementary quotient can fail at growing levels, and its Vieta descent stops.  Label: PROVED (§2 rel. Dirichlet GRH for primes in progressions and the divisor bound; §3 elementary; §5 rel. its own listed inputs); CERTIFIED (§4, Python with independent Opus check of all nine misses).
Scope: Type I at primes 1 modulo 8; off-diagonal supply only. The §2 requests are empty if the least nonresidue exceeds $(8\log\log p)^{2-\epsilon}$ (power version: $(.02\log p)^{2-\epsilon}$); no nonemptiness assertion. No obstruction to a fresh divisor of the right integer somewhere in the full bank; no proof of ordinary ES.
Review: cross-model (Opus 5.5, [REVIEW_BANK_OPUS](../../data/z121/xreview/REVIEW_BANK_OPUS.md) at `2662f2a52`: §§1–4 at `acc04df9e`, including script replay and independent §4 enumeration; §3 relabelling and §5 at `675c42466`, deductions but not every sieve constant. GRH inputs and LIULIFT G–I not audited. R1–R9 addressed here).
Triage: METHOD-CX
STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | Eligible g needs negative symbol on a unit; no claim on scaling. |
| F2 numerator eight | No even g or even normalized level forced; the exchange algebra has no final four-specific positivity step. No 8/131 or 8/241 inference. |
| F3 composites | The supply and slot bounds use prime p, not e.g. 4545. |
| F4 restricted primes | No positivity on ★, Type II or fixed gcd, including at 3361. |

## 1. What would return

The [z120 LIULIFT](../z120/LIULIFT.md) inputs to §§1–4 are §1 (1), the §3 index ranges and constants, and the §5 face table. Section 2 rederives the §9.2 grouping argument; neither Theorem A's conclusions nor its BV/BT/Siegel–Walfisz estimates are used. Section 5 below rederives the ideas of LIULIFT §§5.1,9.1–2 and uses BV and BT independently. Let $p\equiv1\pmod8$ be prime, $(g/p)=-1$, $K=4g$, $F(A)=K A^2+1$. A row has
$$
            x_t=(p+t)/4=g a c_t,\qquad (a,c_t)=1.
$$
We need $R\mid c_t$ with $t\mid F(aR)$, not necessarily prime R. Indeed then $A=aR$, $C=c_t/R$, $B=(pA+C)/t$ give the three denominators $gAC,gBC,pgAB$. Primitivity is immaterial. LIULIFT G's separate payment at another available label of the *same* x is deliberately not required (H–I). The question is whether changing t but retaining the missing factor can work.

## 2. At every p: actual composite factors on one other row

**Proposition (PROVED rel. Dirichlet GRH as in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed; standard GRH prime number theorem in progressions).** Fix the constants $u,b,\epsilon$ of LIULIFT A (§3 there, $u\le1/200$, $b/u\le1/200$). At every sufficiently large p consider all its retained rows at $Z=(\log p)^8$, including every eligible g in A. For **every** offset t there and **every** unit class mod t, choose one semiprime $R$ in that class. This can be done simultaneously so that:

* All the constituent primes are distinct in $(Z,2Z]$ and none divides **any** of the recipient $p+t$. In particular the list includes all mixed root choices at every $a,g$.
* There is a **single prime offset** $s\in(p^{.86},2p^{.86}]$ and squarefree label $a_*$, itself a retained pair $s,a_*$ in the bank at $Z_*=p^{.86/u}$ for **each** of these g. Every displayed R divides $(p+s)/(K a_*)$ exactly to the first power at both primes. Yet **no** ordinary solution has level s, even at another gcd or on another face.

There is also a power version. For $Z=p^{.02}$ take **any one** retained $g,a,t$ and any one target class there. The assertion holds for that request, with $a\mid a_*$, so even the entire seed $ga$ is kept. In both versions the prime factors can each miss the root individually for one specified $g,a$ per requested root. These statements about retained rows do not assert nonemptiness when g is out of range.

**Proof.** A first-denominator count is useful. Every solution has a least $p/4<x\le3p/4$ with $k=4x-p$. A divisor ratio of $px$ must equal $-1\bmod k$, by factoring $(ky-px)(kz-px)=(px)^2$. Write its word as $p^i$ times three groups of copies of primes in x with digits $-1,0,1$ ($|i|\le1$). Substitute for the largest group by product using $x=p/4\bmod k$; the remaining two factors have product $\le p^{2/3}$. They and the three digit choices specify a positive rational of height $p^{O(1)}$, so k has only $p^{o(1)}$ possibilities by taking divisors of numerator plus denominator. There are $O(p^{2/3}\log p)$ ordered factor pairs, and per x only $p^{o(1)}$ completions. Thus at most $p^{2/3+o(1)}$ levels in **all** slots occur. This pointwise version of the heaviest-group trick of LIULIFT §9.2 is weaker than Elsholtz–Tao's $f(p)\ll p^{3/5+o(1)}$ for the number of solutions.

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

**Rigidity (PROVED, elementary).** For $a>1$ this orbit has **no other adjacent pair even eligible for (1)**, allowing any number of rational intermediate steps, reversal, and a fresh factorization of the labels on arrival (fixed $g,h$). Indeed $X_{-1}=h C_2$ and $X_2=h C_1$ are integral but cannot be roots mod $h>1$ ($h=3\bmod4$). At any prime $l\mid a$ put $e=v_l(a)>0$. By (2), $v_l(D)=e$, since $h$ is a unit. Thus $v_l(\lambda)=-e$. The two outer integral terms have valuation zero and every further step outwards decreases valuation by exactly e, by the linear recurrence. There is no return to integrality. This tests only the Vieta orbit of $(A_1,A_2)$. It does not exclude other integral orbits at the same $\lambda,D$, other pairs satisfying (2) with the same $g,h,D$ but a different $\lambda$, or changing h during the walk.

Even without $a>1$, if $0<t_i\le2p$, no other adjacent pair can satisfy (1) at fixed $g,h$ with both new offsets in $(0,2p]$. For any such pair, $KA^2=ht-1<2ph$ requires both labels $A<\sqrt{2D}$; this applies also to the starting pair. Write $u=X_0,v=X_1,w=X_2$. Then $X_3=(D+w^2)/v>w$ since $v<2\sqrt D$; $X_4=(D+X_3^2)/w>2\sqrt D$. The recurrence gives $X_{j+1}>X_j$ whenever $X_j\ge X_{j-1}$, since $D+X_j^2>X_j X_{j-1}$. Reverse for negative indices. Pairs meeting $X_{-1},X_2$ fail the root condition as before. This size test alone does not exclude larger direct slots.

**Even relabelling on arrival.** Suppose $a>1$. After any number of steps try to use a *different* adjacent pair U,V in a new exchange, allowing **two independent complementary quotients**. In particular ask only for a positive $t'$ with $K U\mid p+t'$ and $t'\mid F(V)$, and the reverse direction at another offset. This is impossible if $T^2\le Kp$, $T=\max(t_1,t_2)$. No height restriction on the proposed new slots.

Indeed the only other integral pairs are, up to reversal, $U=h C_i,V=A_{3-i}$. Then $t'\mid h t_i$ and $(t',h)=1$: $p\nmid h$ by the negative symbol of g, and $h\mid p+t'$. Hence $t'\mid t_i$. By $K h C_i\le p+t_i$ we have $h\le A_i$, so $T\ge F(A_i)/h>K A_i$. Consequently $K C_i>Kp/T\ge T$. But $t'\equiv t_i\bmod K C_i$ forces $t'=t_i$, whence $h\mid A_i$, impossible. The same proof works whenever each i has $h>A_i$ or $K C_i>t_i$, in particular if both $K A_i\ge T$. In §4 it is $K C_i>t_i$ that holds for both i, despite $T^2>Kp$ and $h<A_i$.

This also forbids arbitrary changes of gcd preserving the arriving charges $gU^2,gV^2$ if g is squarefree: integrality of $gU^2$ already forces U integral, and $g'B^2=gU^2$ implies $g'=g m^2,B=U/m$, requiring *at least* $gU$ in x. For other g in A one may first absorb its square part $m^2$ by multiplying both $A_i,C_i$ by m (coprime to a), then use the bound with $K=4g/m^2$. No restriction on changing the conic *during* the walk is proved.

## 4. A nonvacuous reciprocal pair

**CERTIFIED (one Python engine, exact arithmetic; independent Opus enumeration of divisors of the squared budgets confirms all nine misses).** Take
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

This tests the exchange algebra at prime offsets, not A's asymptotic size bands.

## 5. Growing exchanges with all three levels shut

**Proposition (PROVED rel. PNT, Linnik, Bombieri–Vinogradov, Brun–Titchmarsh, Mertens and the fixed-dimensional sieve).** For every sufficiently large j, with $h=47^{2j+1}$, there are fixed $a,t_1,t_2$ and a fixed pair $(R_1,R_2)=(R,S)$ giving exchanges (1) at infinitely many soluble primes $p\equiv1\pmod{840}$ with $g=11$ least nonresidue and $T^2<Kp$. As j grows, $a,t_1,t_2$ and the four distinct prime factors of $R,S$ (two each) all tend to infinity. Each R occurs to exponent one at both its primes and is coprime to the opposite $x_t$. Even so **none of the three levels** occurs in any ordinary solution. Here $t_i$ may be composite and 47 may divide them: neither $(h,t_i)=1$ nor the special private-prime shape in A is required. The construction varies p to disprove an exchange rule, not to infer anything about prescribed primes by averaging.

**Build the two rows before p.** Take $h=47^{2j+1}$, j large, and a prime $h^{.01}<a\le 2h^{.01}$ not dividing $h^2-1$. There are h choices R, pairwise coprime, each a product of two different primes $>h^2$, with $R\le h^{O(1)}$ and
$$
                        t(R)=F(aR)/h\quad\text{integral}.
$$
Indeed $-11=6^2\bmod47$ and the root lifts. Pick each first prime in $(h^2,2h^2]$, then the second in a suitable unit class mod h, also in a distinct odd class modulo a power of 2 between $8h^2$ and $16h^2$, with least representative $>2h^2$. Apply Linnik. Restrict to one dyad retaining $\gg h/\log h$ choices. For distinct R,S let $R_1=R,R_2=S$, $t_1=t(S),t_2=t(R)$. Both t's are 3 modulo 4, distinct, much larger than $a\max(R,S)$, and polynomial in h.

Let $D_0=\prod_{l\le 11} l^{12}$ over primes. Choose the pair also satisfying, in both orientations,
$$
 (R,t_1(t_1^2-1)(t_1-h)(h t_1-1))=1,
 \qquad t_1\nmid 4\beta+1\quad(\beta\mid(D_0 a R)^2).                 \tag{3}
$$
For each S the first condition loses $O(1)$ R by the size of their prime factors. For each R the second loses $h^{o(1)}$ S by the divisor bound and injectivity of $t(S)$. The losses are negligible even after reversal.

**Fix the small part of every face.** For $m=h,t_1,t_2$ write $X_m=(p+m)/4$, $Y_m=(pm+1)/4$. Work modulo powers of all primes through $H=4T^2$. Take $p=1\bmod840$, $p=-1/h\bmod11$ (a nonsquare as $47\equiv3\bmod11$). At each prime $l\le11$ extend these digits to avoid valuation $\ge12$ of all six numerators: there are at most six forbidden lifts mod $l^{12}$ since each root, when present, is simple. At a take $p=-1/h\bmod a$ but not modulo $a^2$. Then a occurs just once on both $X_{t_i}$ and on $Y_h$, nowhere else, since $t_i=1/h\bmod a^2$ and $a\nmid h^2-1$.

At each prime of $R_i$ impose $p=-t_i$ to exactly the first power. It divides none of the other five sides: $t_{3-i}=1/h$ there, so all coincidences and nonunits are excluded by (3). All remaining primes through H avoid p and the six sides (at most seven exclusions per prime). Thus the parts $D_{\rm sm}$ of the moving sides supported through H have the following bounds:
$$
 D_{\rm sm}(X_{t_i})\mid D_0 a R_i,\quad D_{\rm sm}(Y_{t_i})\mid D_0,\qquad
 D_{\rm sm}(X_h)\mid D_0,\quad D_{\rm sm}(Y_h)\mid D_0 a.
$$
Since $t_i=1/h\bmod 44$, all requirements in (1) hold. In particular g really divides $X_{t_i}$. We may force solubility separately by a prime $l_*>H$, $l_*=-1\bmod3$, with $p=-3\bmod l_*$, giving the direct divisor test at 3 and not dividing any of the tested sides.

**Avoid common tail digits.** Each moving side is a unit modulo m: $X_m\equiv p/4$ and $Y_m\equiv1/4$, with $(p,m)=1$. Thus its small part $D_{\rm sm}$ and all divisors thereof are units too. Give the entire remaining factor of each side a common digit $k\in\{-1,0,1\}$, retaining all small digits and p where relevant. On the direct side the test is
$$
            p^{i+k} (u/v) (4D_{\rm sm})^{-k}=-1\pmod m,
$$
with $|i|\le1$ and $u,v\mid D_{\rm sm}$. If $i+k=0$, then $k=0$ requires $m\mid u+v\le2D_{\rm sm}$. For $k=1$ divide $u+4D_{\rm sm}v\equiv0$ by u to get $m\mid4\beta+1$ with $\beta=D_{\rm sm}v/u$. For $k=-1$ divide $4D_{\rm sm}u+v\equiv0$ by v to get the same test with $\beta=D_{\rm sm}u/v$. In either case $\beta\mid D_{\rm sm}^2$. All these tests fail by size or (3). On the inverse side omit the p factor, so the same exclusions suffice. On the static side $p(m+1)/4$ a word with no p is impossible since two divisors of $(m+1)/4$ sum to less than m.

For the remaining direct and static tests we can still choose the unit $p\bmod m$. Each condition forbids at most $2^{\omega(m)}$ classes (exponent $\pm1$ or $\pm2$), with $h^{o(1)}$ conditions per m. More precisely choose p independently at each prime in the lcm of the three m's, uniformly among the still-allowed digits with uniform higher lifts. No prime dividing a or either $R_i$ divides any m. At primes above 11 we avoided at most six classes among units; the relative cost is $\prod_{l\mid m,\ l>11}(1-6/(l-1))^{-1}=h^{o(1)}$. At smaller primes the precision-12 prescriptions cost a constant. Thus the loss over all m is $\le h^{-1+o(1)}$. Freeze successful digits, including enough extra precision that each remaining tail (moving side divided by $D_{\rm sm}$) is a unit at the progression primes and fixed mod its m.

**Open the actual factors.** Here are details so the use of [LIULIFT](../z120/LIULIFT.md) §§5.1,9.1–2 does not assume its original digit choice. Write W for the resulting progression modulus. Fix the data first, then take $P<p\le2P$, $z=P^\delta$ with sufficiently small absolute $\delta>0$. Sieve the six tails free of primes through z. Away from W the six roots are distinct and nonzero (all pairwise determinants have size $<H$). The lower fundamental lemma with BV at level $P^{1/4}$ gives $\gg N$ primes, with
$$
 N=\frac P{\varphi(W)\log P}\prod_{l\le z,\ l\nmid W}\left(1-\frac6{l-1}\right).
$$
Here and below the comparisons are absolute for sufficiently large P depending on the data. Mertens gives dimension six, and BV for moduli W times the sieve moduli absorbs $6^{\omega(n)}$ by Cauchy and logarithmic divisor moments, W fixed. The same integer upper sieve including the primality exclusion at level $P^{1/8}$ gives $O(N/v)$ with any one tail required divisible by $v\le P^{3/4}$ supported above z: the extra progression has modulus Wv, and the density product through z picks up exactly $\prod_{l\le z,l\nmid W}(1-1/l)\ll W/(\varphi(W)\log z)$. The $P^{1/8+o(1)}$ rounding errors are absorbed. Nonsquarefree tails cost $o(N)$ by summing $O(P/l^2+1)$ for primes $z<l\ll_h\sqrt P$.

A hit now requires nonconstant tail digits. Remove the heaviest group as in §2, using the fixed residue of the tail. The two remaining groups form a nonempty divisor $v\ll_h P^{2/3}$, with at most $1/\delta$ prime factors eventually. Mark one prime. Its exponent difference is $\pm1$ or $\pm2$, so given the others at most $2^{\omega(m)}$ classes mod m are allowed. Its reciprocal cost is $\ll_\delta 2^{\omega(m)}/\varphi(m)$ by BT and partial summation on $(z,P]$; the other primes cost $O_\delta(1)$ by Mertens. Including small words, the total loss by the $O(N/v)$ estimate is $\le N h^{-1+o(1)}$. This proves the proposition, testing the full factorization, not just the large cofactor as one digit.

**Gap.** The missing step in §2 is the *diagonal* even if the donor is chosen jointly with the recipient. Sections 3–5 keep a common complementary quotient to make the two factors interact. They do not address independently chosen quotients from the start or an unrelated level with a fresh actual $R\mid c_t$.
