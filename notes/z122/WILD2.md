# WILD2 — mixed cycles of the divisibility graph

## §0

Result R2: Counting large drops alone does not certify a small endpoint. At each sufficiently large prime $p\equiv1\pmod{24}$ the §11 construction makes both **reduced** costs fall by a factor $>\exp((\log p)^{1/10})$ at each of $\gg\log_2 p/\log_3 p$ paired steps **by prescribing exact prime gcds**. Across the whole chain the raw charges $A,B$ vary relatively by only $O(1/T)$ and $O(p^{-1/3+o(1)})$ respectively (template product $T$ of §8). Neither cost reaches 1 at the checked states.

Label R2: PROVED relative to quadratic reciprocity, Linnik, fixed-AP PNT, Burgess and Bourgain–Garaev Theorem 8. The subpower variant and independent choice of all $2(J+1)$ marker signs in §11 (one chain per requested pattern) use Dirichlet GRH (external Lean status as reported in [z84 LIT_SCOUT §2](../z84/LIT_SCOUT.md), unrefereed). Both variants end far above the single-owner comparator $R_A<3Q$ of §§6,8: $\ll p^{.152}$ unconditionally by Burgess, $O(\log^2p)$ under Dirichlet GRH by Lamzouri–Li–Soundararajan. Natural logarithms, subscript counts iterates.

Scope R2: §§7–11, a designed chain at the actual prime, **not** from an arbitrary start or a minimum. This tests the drop count alone, not reachability of a payment or all descents. No improved terminal bound, ES or eventual ES claim.

Review R2: cross-model Opus 5.5, both reviews on `413afc695` (§§7–10) and `95a0f4913` (§11 and §0).

* [REVIEW_WILD2_OPUSC](../../data/z122/xreview/REVIEW_WILD2_OPUSC.md) `3ec50bf3d`, ACCEPT-WITH-FIXES; supplement `4e805a45a` **ACCEPT** on `19e283c43` after F1–F5 including the §7 gcd correction. Scope: §§7–9, §11, §10 interfaces and §0; arithmetic and one-step toy replays in the initial review, reading recheck only.
* [REVIEW_WILD2_OPUSB](../../data/z122/xreview/REVIEW_WILD2_OPUSB.md) `3e2db32e9`, ACCEPT-WITH-FIXES. Analytic §§8–11: Bourgain–Garaev uniformity, exponent margins, sieve and union bound, marker congruences and signs. Symbolic check of (6),(9), not the §7 swing and cross-exit proofs or a completed numerical chain. B's F1–F6 presentation and hypothesis fixes incorporated here.

Triage R2: METHOD-CX (counting large paired drops alone).

STATUS delta R2: none.

R2 screens: **F1** neither negative owner exists for the unit Jacobi symbol at an odd square. **F2** the paired formulas use 4, not a forced even extra factor; cost reduction does not give a numerator-eight payment. **F3** the arithmetic supply uses a prime field and nontrivial quadratic character, not composite inputs such as 4545. **F4** neither face is required to hit, let alone a restricted line such as (★) or the single-field family. No small-prime inference.

Result R1: At one and the same prime, simple cycles of every length from 3 to $\lfloor h^{1/120}\rfloor$ with **every** relative quadratic sign pattern and independently prescribed odd vertex classes modulo 4 (last vertex 3) can share a prime product level $h$ while all three faces of $h$ and of **every eligible vertex of every selected cycle** miss. Length-two cycles in §1 always pay.

Label R1: PROVED relative to quadratic reciprocity, the elementary Jacobi-sum and finite-field polynomial zero bounds, the divisor bound, Dirichlet, the fixed-progression PNT and Mertens, Bombieri–Vinogradov, Brun–Titchmarsh, the fixed-dimensional fundamental lemma and upper-bound sieve, and standard quadratic ideal factorization and unit theory. §6 elementary (including Jacobi reciprocity and the elementary least-nonresidue bound).

Scope R1: Arbitrarily large $h$, then infinitely many soluble primes $p\equiv1$ modulo any preassigned integer. As $p$ grows, $h$, $L=\lfloor h^{1/120}\rfloor$ and the list of $\sum_{n=3}^L 4^{n-1}$ prescribed rooted patterns (exponential in $L$, nonvacuous only for $h\ge3^{120}$) are **fixed**. The first $n-2$ labels are bounded, $m_{n-1}$ is a fixed letter times a prime $P^{.001}<r\le P^{.002}$ with $P<p\le2P$, and $m_n\asymp p/r$ is a fixed factor times a rough tail. The vertices have sizes $x_1\asymp r$, $x_2,\ldots,x_{n-1}\asymp p$, $x_n\asymp p/r$. This does not address $h\ge p^c$ for fixed $c>0$, cycles with much smaller labels (e.g. all $\le p^{.99}$), a prescribed vertex, extremal cycles, or all cycles at $p$. §6 separately gives an elementary cost reduction at a prescribed $p$, not a proof of ES.

Review R1: cross-model Opus 5.5 [REVIEW_WILD2_OPUS](../../data/z122/xreview/REVIEW_WILD2_OPUS.md) `c00ead704`, ACCEPT-WITH-FIXES on `96ca4c1c9` plus supplement on R1 pin `f8413fbea` (marked edges and §6). Scope, input and wording fixes incorporated; see §6 on the direction of comparison and the $H=k$ case. Construction asymptotic; finite algebra checks only. The reviewer reports the §6 restricted minimum paid at all 383 primes $p\equiv1\pmod{24}$ in $(100,30000)$ (EVIDENCE, not a test of the unpaid-minimum branches).

Triage R1: BARRIER-SCOPED (§§1–4); §6 elementary method + Assessment, no forcing.

STATUS delta R1: none

|Screen|Check|
|---|---|
|F1 odd squares|No negative Jacobi sign on units, hence no mixed cycle of units. No restriction on scaled solutions.|
|F2 C-even / numerator 8|The local reversal spends $m/4$, not $m/8$. The two-step decoder requires $4\mid m$ and does not force the extra factor of two. No assertion at $8/131,8/241$ or about C-even positivity.|
|F3 composites|The prime graph uses $p\nmid x$ to infer $p\mid M-1$ and the prime shell decoder. No composite positivity, including at 4545.|
|F4 restricted zeros|Both types, all gcds and all slots are allowed in the exclusions. No positivity via (★), a López line or a fixed gcd, including at 3361 or the 14 (★) zeros.|

**Screen.** This tests a global cycle argument on the integer factorization graph, not the formal residue profile. The graph is related to the arrow in [z83 ES_JUGULAR §1](../z83/ES_JUGULAR.md) and the two-step test in `Z52D_HYPERBOLA.md` §2, but we retain both colors, distinguish edge quotients divisible by four and keep the exact product around a cycle. The estimates over $p$ below are for a method counterexample only. No fixed-menu, local-global, signed-denominator or size-to-existence inference. No ES proof.

## 1. The proposed invariant

At a prime $p\equiv1\pmod8$, take vertices $1\le x<p$. Draw $x\to y$ with positive label $m$ when
$$p+x=m y,\qquad 2\mid m.$$
On an edge with $4\mid m$, a **paid reversal** is $a\mid m/4$ with $x\mid y+a$ or $x\mid y+pa$. By $p\equiv my\pmod x$ the latter is $x\mid 1+ma$. These are exactly the two shell tests of [z84 GEOM_LATTICE §2](../z84/GEOM_LATTICE.md), $m=4ea$. We need not include levels $x\ge p$: a least denominator is $<p/2$. Indeed, otherwise two denominators each contribute at most $2/(p+1)$, so a third denominator divisible by $p$ is at most $p(p+1)/4$. In Type I that denominator is $p eab$ with $4eab=pk+1$, $k\equiv3\pmod4$, impossible. In Type II the other two denominators divisible by $p$ contribute at most $2/p$ together, also impossible. The least denominator thus gives a direct shell $x<p$ (and $y\le(p+x)/4<p$).

Consider a cycle of length $n\ge2$ with labels $m_i$ on $x_i\to x_{i+1}$ and $4\mid m_n$. Write
$$M=\prod m_i,\qquad h=(M-1)/p,\qquad C_i=1+m_i+m_i m_{i+1}+\cdots+m_i\cdots m_{i+n-2}.$$
Iteration gives $(M-1)x_i=p C_i$, so $h$ is integral, $h\equiv7\pmod8$, and $h x_i=C_i$. Conversely if $M=ph+1$ and $h\mid C_1$, every $C_i/h$ is integral by $m_i C_{i+1}=C_i+M-1$ and defines such a cycle: $C_i/M\le\sum_{j=1}^n2^{-j}=1-2^{-n}<1-1/M$ by the suffix products and $M\ge 2^{n+1}$. For $h$ prime, every prime $w\mid M$ has $(w/p)=(w/h)$ by reciprocity and $ph\equiv-1\pmod w$, including the supplement at 2. Hence a change of vertex color $(x_i/p)$ supplies an actual negative letter on the inverse face of $h$.

Independently `notes/z122/WILD.md` studies a minimum over cycles with a larger label set and a different return-cost test. At **two steps**, the reverse of the last edge itself pays ($a=1$ on the $p$ test). Also $h\mid1+m_1$ with $m_1\mid M/4$, so the inverse face pays. More generally the hope was to cut the vanishing sum $C_i\bmod h$ into two subproducts, or use a vertex where the return supplies the missing divisor. For example, a split $C_i=U+V$ into positive sums of prefixes works if $d=(U,V)\mid x_i$ and $UV/d^2\mid M/4$. The issue for this strategy is **not just** finding lots of sign-changing ordered factorizations with these vanishing sums: even seeing the entire sign language on lengths $3,\ldots,L$ need not force a payment anywhere on the selected cycles.

**Theorem.** Fix any positive integer $w$. For arbitrarily large primes $h\equiv7\pmod8$ there are infinitely many ES-soluble primes $p\equiv1\pmod{840w}$ with $(p/h)=-1$ and the following properties simultaneously. For every $3\le n\le L=\lfloor h^{1/120}\rfloor$, every sequence $s_1=1,s_2,\ldots,s_n\in\{\pm1\}$ and independently every sequence $c_1,\ldots,c_{n-1}\in\{1,3\}$, $c_n=3$, there is a simple cycle as above with
$$M=ph+1,\qquad (x_i/p)=s_i(x_1/p),\qquad x_i\equiv c_i\pmod4.$$
Neither $h$ nor **any** of the selected $x_i$ occurs as the reduced numerator of $4/p-1/X$ at any denominator $X$ of any solution. Classes $1\pmod4$ are automatically ineligible since reduction only cancels powers of $p$. All $x_i>p^{.0009}$. In particular $c_1=3,c_2=1,s_2=-1$ includes a WILD marked edge ($4\mid m_1$, $x_2\equiv1$, $(m_1/p)=-1$), not just an arbitrary change of color. Thus no other factor split or change of type at those vertices helps. In particular any paid reversal at $x$ would give a direct-face hit in (1), with factors $(y,a)$ or $(y,pa)$. This refutes the implication from simultaneous realization of the indicated patterns at one $h$ to a face hit at $h$ or a paid reversal or face hit on a selected cycle. It is not asserted that $h$ is the only product level with many cycles.

Throughout we use the elementary [z120 LIULIFT §5](../z120/LIULIFT.md) face test. At a level $k<p$, $k\equiv3\pmod4$, occurrence means that for one of
$$p(p+k)/4,\qquad p(k+1)/4,\qquad (pk+1)/4\tag{1}$$
(direct, static, inverse) two positive factors with product dividing that integer have ratio $-1\bmod k$. Indeed these are the three possible reduced denominators $B$ of the remainder, and $(ky-B)(kz-B)=B^2$. Equivalently each prime of $B$ can be used to any signed exponent between minus and plus its valuation.

## 2. A small alphabet for all the cycles

Choose $J\ge3$ fixed with $2^J$ divisible by the dyadic part of $840w$. Take $h$ arbitrarily large with $v_2(h+1)=J$, $h\equiv1$ modulo the odd part of $840w$. All residue programming in this section is modulo $h$.

Use blocks of lengths $j=3,4,5$. For each of the $2^{j-1}$ sign assignments choose nonzero $v_1,\ldots,v_{j-1}$ of those signs with
$$1+v_1+\cdots+v_{j-1}=0.$$
The first $j-1$ letters of this block are $v_i/v_{i-1}$, $v_0=1$. The last is free, chosen from two additional symbols, one of each sign. There are $8+24+64+2=98$ symbols $b$ in total, indexed by position and assignment for the nonfree letters. Choose them so that
$$2^e\prod_b b^{e_b}\ne-1,\qquad |e|\le 1000L,\quad |e_b|\le4L.\tag{2}$$
Indeed the prescribed signs retain a fixed positive proportion of choices of all the independent variables: for the last two $v$'s with prescribed nonzero sum use the elementary quadratic Jacobi sum ($h/4+O(1)$ choices), avoiding zero remaining sum at the preceding step. The $v_i$ in each block are distinct nonassociate linear polynomials in the first $j-2$ variables, so any nonzero vector $(e_b)$ gives a nonconstant rational monomial by the triangular change of exponents. After clearing denominators the polynomial zero bound loses $O(L/h)$ of all choices per test. There are $O(L^{99})$ tests. Pure powers of two cannot be $-1$ by $(2/h)=1$.

Realize each symbol $b$ by either $2Q_{b,1}$ or $4Q_{b,2}$ with 196 distinct primes $Q_{b,e}>h^2$, $2^e Q_{b,e}\equiv b\pmod h$. Arrange that **all** sums of successive prefixes starting with 1 of length at most $L$ in these letters are coprime to every $Q_{b,e}$. To do this choose the primes successively, each 1 modulo all earlier ones and larger than $L(4\max(1,\text{earlier primes}))^L$. Modulo any chosen prime, stop the sum before the first term containing it and replace later-chosen primes by 1. The remaining positive sum is smaller than that prime. Put
$$K=4^L\prod_{b,e} Q_{b,e}^L.$$

We will have $P<p\le2P$, $ph+1=K r T$ where $r\equiv1\pmod h$ is a prime in $(P^\delta,P^{2\delta}]$, $\delta=1/1000$, and $T$ has no prime below $P^\sigma$, for a fixed sufficiently small $0<\sigma<\delta$. All alphabet data are fixed before $P\to\infty$.

Write $n$ as a sum of block lengths. Program the first $n-1$ letters to give the prescribed signs of all prefix products: inside a block use the $v_i$ relative to the entering sign, and use the free letter to enter the next block. For $i<n$ choose the realization with 2-part $2$ for $c_i=1$ and $4$ for $c_i=3$. Multiply the penultimate letter by $r$. Set the last letter to the remaining quotient of $ph+1$; it is divisible by 4 and its residue does not affect $C_1$. Each block contributes zero to $C_1$ modulo $h$. This realizes the signs by §1. All vertices are odd since $h x_i=C_i$ is odd; reducing $p+x_i=m_i x_{i+1}$ modulo 4 gives exactly the chosen classes. The cycle is simple: a repetition would give a nonempty subcycle avoiding the last edge and thus a product $1\bmod p$ strictly between 1 and $p$.

For later use put $D_i=m_1\cdots m_{i-1}$ and $A_i=1+m_1+\cdots+m_1\cdots m_{i-2}$ for $2\le i\le n$ ($A_2=1$). The vertices are
$$ B=x_1=(A_n+d r)/h,\qquad D_i x_i=A_i p+B,\qquad D_n=d r.\tag{3}$$
Here $d,A_i$ and the $D_i$ for $i<n$ are fixed; $A_n>h^2$ is coprime to $K$. Thus $B\asymp r$, $x_i\gg P/r$ for $i\ge2$, with constants allowed to depend on the fixed data.

## 3. Closing all three faces at the product level

This adapts the rough-tail argument of [z121 BANK §5](../z121/BANK.md), with one extra moving prime $r$. Choose a reduced progression modulo $W$ forcing $p\equiv1\pmod{840w}$, $v_2(ph+1)=2L$, and $v_{Q_{b,e}}(ph+1)=L$ for every $b,e$. The dyadic condition gives $v_2(p+h)=J+1$ by $v_2(h^2-1)=J+1$. The $Q_{b,e}$ do not divide $p+h$. At all odd primes through $h^2$ avoid divisibility of either $p+h$ or $ph+1$, compatible with the prescribed progression. At a fresh prime $l>h^2$ with $l\equiv-1\pmod3$ impose $p\equiv-3\pmod l$, giving a hit at 3. Include exactly these prime supports in $W$.

Choose $p\bmod h$ nonsquare so (1) at $h$ misses when $S=(p+h)/2^{J+1}$ and $T=(ph+1)/(K r)$ are each treated as single letters, using every individual digit of the other primes. On the inverse face $r\equiv1$, $T\equiv K^{-1}$ and (2) applies after replacing $Q_{b,e}$ by $b/2^e$ (absolute exponents at most $2L$ per prime before grouping). On the direct face $S\equiv p/2^{J+1}$; if the $p$ exponent cancels only a power of 2 remains. Otherwise the exponents are $\pm1,\pm2$ and only $O_J(1)$ classes are lost. The static face without $p$ misses by size, and with $p$ loses $h^{o(1)}$ classes by the divisor bound. These choices are compatible by CRT.

Now count pairs $(p,r)$ on this progression with $p\equiv-1/h\pmod r$ and $S,T$ free of primes through $z=P^\sigma$. There are $\gg N$ such pairs, where
$$N=\frac{P}{\varphi(W)\log P}\sum_r\frac1{r-1}\prod_{l\le z,\,l\nmid W}\left(1-\frac2{l-1}\right).$$
Here and below the sum is over the stated primes $r$; it has reciprocal mass asymptotic to $\log2/\varphi(h)$. The two excluded roots are distinct nonzero away from $W$. Apply the lower fundamental lemma with level $P^{1/4}$, $\sigma$ sufficiently small. Bombieri–Vinogradov absorbs the errors summed over moduli $W r d'$, $d'\le P^{1/4}$ supported through $z$ outside $W$: $W$ is fixed, $r$ is recovered as the unique extra large prime, and the factor $2^{\omega(d')}$ is harmless by Cauchy, the trivial progression bound and logarithmic divisor moments. In particular $N\gg_W P/\log^3P$. Discard $r\mid T$ and nonsquarefree tails at cost $o(N)$: sum $O(P/r^2+1)$ and $O(P/(r l^2)+1)$ for primes $z<l\ll_h\sqrt P$, $l\ne r$, respectively. Also $r\nmid S$.

For each $r$, requiring an additional divisor $v\le P^{3/4}$ of one tail supported above $z$, prime to $Wr$, costs at most $O(1/v)$ times the corresponding summand in $N$. Indeed the integer upper sieve in that progression modulo $Wrv$ excludes also divisibility of $p$; the extra product over $l\le z$ outside $W$ is $\ll W/(\varphi(W)\log z)$ by Mertens, and level $P^{1/8}$ gives errors $P^{1/8+o(1)}$, absorbed uniformly. These sieve comparison constants are absolute for sufficiently large $P$ depending on the fixed data.

A hit now requires nonconstant tail digits. Eliminate the group of largest product among the three digits $-1,0,1$ using the fixed total residue. The two remaining groups form a nonempty divisor $v\ll_h P^{2/3}$; mark one prime. Its new exponent is $\pm1$ or $\pm2$, so given the others at most two classes modulo $h$ work. Their reciprocal cost above $z$ is $O_\sigma(1/h)$ by Brun–Titchmarsh and partial summation; the other primes cost $O_\sigma(1)$ by Mertens, including the bounded number of ways to assign at most $2/\sigma$ occurrences. Including the small digits costs $O_J(L^{99})$ **distinct residues**, not words: add the two exponents for each of the 98 symbols and adjust the dyadic exponent by $O(L)$, with bounded other choices. Thus the loss is $O_{J,\sigma}(L^{99}/h)N$, small at sufficiently large $h$. This leaves $\gg N$ pairs with no occurrence of $h$.

## 4. Closing the moving vertices

We need only treat vertices in class 3. We can discard $o(N)$ pairs **per word**: the number of words is fixed before $P$ grows. Constants here may depend on all fixed data. Keep $r$ fixed temporarily and $p\equiv-1/h\pmod r$.

**First vertex.** We have $(B,r)=1$ and $r$ divides neither $p+B$ nor $pB+1$, since $B\equiv A_n/h\pmod r$ and $A_n>h^2$ is fixed. For the direct and inverse tests at $B$, split $(p+B)/4$ or $(pB+1)/4$ into the three digit groups and eliminate the largest. The remaining products $U,V$ satisfy
$$ UV\ll (Pr)^{2/3},\qquad 4^e p^j U^k V^l\equiv-1\pmod B,$$
with $|e|\le1$, $|j|\le2$, $1\le |k|,|l|\le2$. Given $U,V$, their product fixes $p\bmod UV$ and is prime to $rB$. If $j\ne0$ we get at most $B^{o(1)}$ classes modulo $B$ as well. If $j=0$, one of $U,V$ is at least $B^{1/10}$ by size after clearing denominators. Given the other, this large variable is restricted to $B^{o(1)}$ classes modulo $B$; its harmonic cost is at most $B^{-1/10+o(1)}$ up to the displayed bound. Thus the total count for fixed $r$ is at most
$$P^{o(1)}\left(P r^{-1} B^{-1/10}+(Pr)^{2/3}\right),$$
including progression rounding. Here $B$ is odd, so the unit square-root count is at most $2^{\omega(B)}$. The static test uses the $p$ digit by size, allowing only $B^{o(1)}$ classes modulo $B$. These bounds summed over $r$ save a power.

**Later vertices: direct and static.** Write $x=x_i$, $D=D_i$, $A=A_i$, so $Dx=Ap+B$, $A,B$ odd. A hit would give coprime $U,V$ with $UVW=(p+x)/4$ or $(x+1)/4$ respectively (here $W$ denotes a cofactor only), and
$$x\mid U+V\quad\text{or}\quad x\mid p U+V.$$
Consequently $x\mid F U+G V$ with $(F,G)=(1,1)$ or $(-B,A)$, by multiplying the second congruence by $A$.

If $F U+G V\ne0$, one variable is $\gg P/r^2$; rename it $U$ (swapping $F,G$ too). Thus $VW\ll r^2$. Multiplying by $4A V W$ in the direct case and $4 V W$ in the static case gives respectively
$$x\mid -F B+4A G V^2 W,\qquad x\mid F+4 G V^2 W.$$
The right sides are odd and $O(r^5)$, impossible. Otherwise $U=A/g,V=B/g$ for $g=(A,B)$. On the static face $B/g\mid x+1$ forces $B/g\mid Ap+D$, costing $O(P/(rB)+1)$ choices since $A$ is bounded. On the direct face $B/g\mid p+x$ implies $B/g\mid D+A$ since $(p,x)=1$. This is impossible for $i<n$. For $i=n$, $g=1$ since $hB=A+D$ and $(A,D)=1$. But then $A\mid m_n$ by the last edge $p+x=m_n B$ with $AB\mid(p+x)/4$. This is impossible: $A>1$, $(A,K)=1$, $m_n\mid KT$ and $T$ is rough.

**Later vertices: inverse.** Here is a reusable affine-level estimate. Compare [z116 REMDESC §12](../z116/REMDESC.md) for the Pell step. For arbitrary positive $A,B,D\le P^{.002}$ with $B^2>4AD$ and $A Y^2-BY+D$ having **no positive integer root**, the inverse face at $x=(Ap+B)/D$, $1<x<p$, pays at $\ll P^{.52}$ primes in the dyad. Indeed, order $a\le b$ and write
$$4gab=px+1,\quad a+b=t x,\quad y=4gat-p=(4ga^2+1)/x\le p+2/x.$$
Then
$$(A t y-D a)(p+y)=t(A y^2-B y+D).\tag{4}$$
The right side is nonzero. With $H=\max(A,B,D)$ we get $P\ll t H y^2$, and $a\ll P/(gt)$, $y\ll H P/(gt^2)$, hence $g^2t^3\ll H^3 P$. There are $O(H^{3/2}\sqrt P)$ pairs. For $E=Agt^2-D\ne0$ use
$$(2Ex+B)^2-4AgE(2a-tx)^2=B^2+4AE>0.$$
There are $P^{o(1)}$ possibilities per pair. For square coefficient use ordinary factorization; otherwise factor the norm in the maximal quadratic order. There are at most divisor-many ideals of the indicated norm up to a divisor-power bound, and $O(\log P)$ generators per ideal in polynomial height by the absolute lower bound on real quadratic fundamental units (finite unit group in the imaginary case). For $E=0$ there are divisor-many pairs and $Ag(2a-tx)^2=Bx-A$, giving $O(\sqrt{HP})$ choices each. The parameters recover $p$.

In (3), $B\asymp r$, $D\ll r$, $A$ bounded; the same proof allows $H\ll P^{.002}$ with constants depending on the alphabet. A root would require $B=A y+D/y$, $y\mid D$. For $i<n$ this is impossible by size. At $i=n$ either $y$ or $D/y$ is one of finitely many fixed divisors of $d$. Comparing with $B=(A+D)/h$ cannot give an identity in $r$: the two coefficients in $A y+D/y$ as an affine function of $D$ have product $A$, not $A/h^2$. Again summing over $r$ saves a power. This proves the theorem.

## 5. What a different lane could try

The missing step is not a longer mixed circuit. Look instead for an **open path** with resonant affine endpoint, allowing the two levels to change. In (3) take $B$ to be any start and $A,D$ the prefix sum and product to an endpoint $x$. Seek an odd $y\equiv3\pmod4$ with
$$y\mid D,\qquad B=A y+D/y,\qquad 4uv\mid p+y,\qquad u/v=A/(D/y)\ \text{in lowest terms}.$$
This is the excluded zero in (4), with a budget check. Indeed $xy-1=u(p+y)/v=4g u^2$ and $p+y=4g u v$, so the shell at $y$ with mark $u$ pays Type I. In particular for **one edge** ending at $x\equiv3\pmod4$ it suffices that its source be the sum of two factors of its label, one $3\bmod4$: then $u=1$ and $4\mid xy-1$. For longer paths the extra square divisibility $4u^2\mid xy-1$ must not be dropped. This suggests working backwards from a short product path and its admissible starting congruence, not choosing a factorization of $ph+1$ and reordering it. Producing the resonance inside the positive vertex range, including at near-squares, is open here; the moving-class problem has not been solved.

## 6. Combining with WILD: charge the same two faces, without a return requirement

**Elementary reduction.** Take a prime $p\equiv1\pmod{24}$, $p>100$, and **any** edge $p+x=a y$ of §1 with $4\mid a$ and $\chi_p(a)=-1$. Do not constrain the color or residue of $y$. For **any** $H>0$ with $x\mid 1+aH$ put
$$u=a/4,\qquad k=(1+aH)/x,\qquad D=(pH+y)/x=ky-H.$$
Every actual marked return in [WILD §2](WILD.md) (`6b2b199bf`) has this property by $kx=1+aH$ (there, $H$ is its sum of prefixes); but the least such $H$ at an edge is computable without the path, and need not be realized by one. Thus our restricted-modulus minimum is a **lower bound** for that WILD minimum: it drops the path and $y\equiv1\pmod4$ constraints. This reverses the suggested comparison in review item 10. This is a restricted-modulus variant of the direct minimum of [z111 MIRROR §18](../z111/MIRROR.md); cf. the coupled charges in [z112 DRIFT §7](../z112/DRIFT.md) and the missing odd branch of [z121 CROSS §1](../z121/CROSS.md). The restriction $4\mid a$ matters.

There is an exact simultaneous denominator formula
$$\frac4p=\frac1{u y}+\frac1{p u D}+\frac{H}{u y D},\qquad pk+1=aD.$$
It follows by multiplication by $p u yD$. The third term is a unit fraction iff $H\mid u yD$. The unpaid part is thus $R=H/g$ where
$$g=(H,u yD)=(H,u y^2)=(H,u D^2).$$
Indeed $D\equiv k y\pmod H$ with $x k\equiv1\pmod H$. The direct and inverse tests charge the **same** gcd, not two independent opportunities. This exact test concerns the displayed triple only.

Let $Q$ be the least positive nonresidue. Then
$$ (H/x)=(H/k)=1,\qquad (R/x)=(R/k)=\chi_p(g) \tag{5}$$
with Jacobi symbols on the left. For each odd prime $l\mid u y$, $(l/x)=(-x/l)=(p/l)$ by reciprocity; for $l\mid uD$, $(l/k)=(-k/l)=(p/l)$ since $pk\equiv-1\pmod l$. The same transfers hold at 2 when it divides the respective product, by $p\equiv1\pmod8$. Thus $a$ is negative at both levels, since 4 is square, proving the first assertion by $aH\equiv-1$ at both. Apply the same transfers to $g$, using **both** gcd expressions, for the second.

Consequently, if $\chi_p(g)=1$ (in particular $g<Q$) and $(R,g)=1$, the unpaid part **cannot be 2 or 3**. For 2, (5) gives $x\equiv7\pmod8$, so $2\mid u y$; for 3 it gives $x\equiv-1\pmod3$, so $3\mid u y$. Either contradicts the gcd. This includes the WILD small exits $H\le3$, now even without a path. For example any $H=2b$ or $3b$ with $b<Q$, $b\mid u y^2$ and $b$ coprime to the indicated 2 or 3 pays, even if $b$ is only paid **after squaring** $y$.

**At the restricted minimum.** The minimum $H_*$ over these edges is $<3Q$ ($<Q$ for $Q\equiv3\pmod4$): take $x=Q$ if $Q\equiv3\pmod4$ and $x=3Q$ otherwise, with $y=1$. Here $Q<\sqrt p$ by the usual least-nonresidue argument (otherwise quotient and remainder dividing $p$ by $Q$ are both smaller positive residues of opposite character). At the restricted minimum $x<a$: otherwise $x-a\equiv3\pmod4$ is at least 3, and $(x-a)k=1+a(H-k)$ with $k\equiv3\pmod4$ forces $H-k>0$ (so the $H=k$ possibility raised in review item 9 never arises, even at $H=1$). The edge to $y-1$ keeps the negative label at this smaller cost. Likewise $k<a$ by reducing $H$ modulo $x$. Thus $x,k$ really are the two least residues of $-p,-1/p$ modulo $a$. No prime $l<Q$ dividing $H$ divides $y$ or $D$: it would divide both and the edge with label $la$ and target $y/l$ would have charge $H/l$. This last argument is the MIRROR absorption on this edge set.

In particular an unpaid restricted minimum of 4 requires $y,D$ odd, $v_2(a)=2$ or 3, with $x,k$ both $3$ or both $7\pmod8$ respectively. For $p\equiv1\pmod{840}$, an unpaid 5 requires $x\equiv k\equiv1\pmod5$: (5) gives $x\equiv\pm1\pmod5$ and $-1$ would fund 5. Even squarefree 6 need not follow from (5): the simultaneous negative signs of 2 and 3 at $x$ are allowed. The unrestricted MIRROR minimum can be smaller, with its own unpaid branches. I cannot force the restricted minimum below 4 or guarantee another payment at a different product. In particular the many cycles of §§1–4 do not estimate this minimum.

## 7. Round two: changing the opposite owner

Use the two denominators of [ORDER §6](ORDER.md) and the involution of [MINIMUM §7](MINIMUM.md), starting respectively from `665ea4f18` and the provisional R2 text; here are independent checks of everything used. Fix a hard prime $p$ (here $p\equiv1\pmod{24}$ suffices), and write $\chi=(\cdot/p)$. Take $0<u<p$, $\chi(u)=-1$, and its opposite owner $v=[1/(4u)]_p$, so $\chi(v)=-1$. Write
$$4uv=pk+1,\quad s=\lceil p/(4u)\rceil,\quad t=\lceil p/(4v)\rceil,\quad E=4us-p,\quad W=4vt-p,$$
$$A=ks-v,\quad B=kt-u,\quad L=(4AB-1)/k,\quad P_L=(p-L)/4.$$
We have $k<4u,4v$, $k,E,W\equiv3\pmod4$, and $Ek=4uA+1$, $Wk=4vB+1$, so $0<A,B<k$. The charges $A,B$ are $F$ of ORDER at the two owners. Direct expansion gives the coupled identities
$$L=p+4kst-4us-4vt\equiv1\pmod4,\qquad E=4At-L,\quad W=4Bs-L,$$
$$E W=p L+4st,\qquad P_L=us-At=vt-Bs.\tag{6}$$
In particular $L>0$ since $L=(4AB-1)/k$. At $L=1$ the first product is the old even four-letter identity $p=(4tA-1)(4Bs-1)-4ts$; compare [z115 MINWIND §2](../z115/MINWIND.md). We do not assume any supply at $L=1$ or use winding.

**Actual prices.** Apply §6 in both directions. The positive rational remainder after $1/(us)+1/(puv)$ is $A/(usv)$, and after $1/(vt)+1/(puv)$ it is $B/(vtu)$. Their reduced numerators are
$$R_A=\frac A{(A,us^2)}=\frac A{(A,sP_L)},\qquad R_B=\frac B{(B,vt^2)}=\frac B{(B,tP_L)}.\tag{7}$$
Either 1 pays. The underlying gcd identities follow from $v\equiv ks\pmod A$, $(k,A)=1$ and (6), and their reversals. These identities also work when $E$ or $W$ exceeds $p$; below both are $<p$.

**Cross exits (corrected proof).** Either $Lt\mid sB^2$ or $Ls\mid tA^2$ is sufficient, not claimed necessary. For the first take $g=(B,t)$. We have $Lu=4ABt-t-LB=BE-t$, so $g\mid Lu$ and
$$a=Lu/g,\qquad b=t/g,\qquad a+b=(B/g)E.$$
We need not have $g=(Lu,t)$: at $p=1009,u=170$ the latter is 6 while $(B,t)=2$. Dividing by the larger gcd need not preserve the multiple of $E$.

Now $ab\mid us$ iff $Lt\mid sg^2$, equivalent to $Lt\mid sB^2$. Indeed $(L,B)=1$ by $4AB=1+kL$, so primes dividing $L$ do not see either $g$ or $B$; at every other prime, truncating $v_q(B)$ at $v_q(t)$ cannot change whether $v_q(s)+2v_q(B)\ge v_q(t)$. Thus $E\mid a+b$ and $ab\mid us=(p+E)/4$. In particular $E\le a+b\le ab+1\le (p+E)/4+1$ forces $E<p$, so $(E,us)=1$ and this is a direct-face hit in (1), even though the initial owner domain can have $E\ge p$. Explicitly put $c=(a+b)/E$; the denominators are $us,pcus/a,pcus/b$, since the last two reciprocals sum to $E/(pus)=4/p-1/(us)$. Reverse $(u,s,E,A)$ and $(v,t,W,B)$ for the second criterion. At $L=1$ the two tests are $t\mid B P_1$ or $s\mid A P_1$ by (6), since $P_1=us-At\equiv-Bs\pmod t$ and symmetrically.

**Swing.** Suppose $c>1$ divides $(s,L)$, $c\equiv1\pmod{4t}$ and $\chi(c)=1$. Move to
$$u'=cu,\quad v'=v-W(c-1)/(4ct),\quad s'=s/c,\quad t'=t.$$
Then $E'=E$, $W'=W/c$ ($c\mid W$ by (6)), $v'=(p+W')/(4t)$, $4u'v'\equiv1\pmod p$. Indeed the first two displayed expressions for $v'$ agree and $c v'=v+p(c-1)/(4t)$. Also $u'\le us<p$ since $E<3p$, $0<v'\le v$, and the new remainders are still strictly below their moduli $4u',4v'$ (for the second use $(t-1)W'<p$). Thus both ceilings and both negative signs hold. By (6),
$$L'=L/c,\qquad A'=A-(L-L')/(4t)<A,\qquad B'=B.\tag{8}$$
The inverse level changes: $k'=k+u(c-1)/t$. The other swing interchanges $(s,u,A,E)$ and $(t,v,B,W)$. Unpaid parts do **not** follow from (8) alone: the old gcd in (7) might be lost. In particular at an unpaid restricted minimum with both direct levels below $p$, no such A swing is possible. The question is whether one can reach a pair where cancellation or a cross exit finishes.

## 8. Designed reductions at a prescribed prime

**First version; §11 replaces the single-marker scheme on a different chain.** Put $l=\log p$, $b=\log l$, $j=\log b$, $J=\lfloor b/(100j)\rfloor$. For every sufficiently large prime $p\equiv1\pmod{24}$ there is a chain of $J$ **paired steps**, each comprising one A swing and one B swing (in either order), with $E,W<p$ throughout. The chain traverses checked template states $J\to J-1\to\cdots\to0$, opposite to construction order. From one checked state to the next **both** $R_A,R_B$ decrease strictly. On the last paired step $R_A$ decreases by a factor $>m$, for a prime $m\in(\exp(l^{.1}),2\exp(l^{.1}))$. More precisely at the $J+1$ checked states all the gcds in (7) are 1 except the very last A gcd, which is exactly $m$. At the end $R_A\ll p^{2/3}/m$. Relative to Dirichlet GRH one can instead impose
$$R_A\le \exp(O(l^{3/4} b^{1/4}))/m$$
and prescribe either sign $\chi(m)$ in the final cancellation. This is not a bound for the other price on that scale. The terminal owner and its charge are not supplied in advance. No monotonicity of reduced costs is claimed inside a paired step.

**Single-owner comparator, not a chain.** In §6 let $d=Q$ for $Q\equiv3\pmod4$ and $d=3Q$ otherwise, with $Q$ the least positive quadratic nonresidue modulo this prime $p$. Then $u=(p+d)/4<p$ has $\chi(u)=-1$ since $\chi(3)=1$, $s=1$, $E=d$ and $R_A\le A=(Ek-1)/(4u)<E\le3Q$. For odd prime modulus $p$, [Burgess (1957), Thm 2](../../data/z63/precedent/sources/burgess_least_qnr.txt) gives $Q\ll_\alpha p^\alpha$ for every fixed $\alpha>1/(4\sqrt e)$, in particular $.152$. Assuming GRH for Dirichlet L-functions, [Lamzouri–Li–Soundararajan, Cor. 1.1](../../data/z63/precedent/sources/lls_grh_least_qnr_and_least_prime_ap.txt) gives $Q<(\log p)^2$ for primes $p\ge5$. Thus even this one owner beats the terminal costs of both variants in their respective regimes (§11); the subpower clause is not a record.

The construction first builds a family of candidate chains from the small end. We need many choices of **one** coordinate at every checked state, already at the small end. Then a prime-by-prime sieve on the actual owner products forces the gcd assertions; in particular this is not a count of unreduced drops. All searches and all estimates are at the given $p$.

**Templates.** Take $m\equiv3\pmod4$ in that interval by the fixed-AP PNT; for either prescribed sign the GRH prime estimate for the twist by $\chi$ has weighted error $O(\sqrt{m}\log^2 p)$ on this scale. Let $Y=b^2$, $Z=\exp(l^{.2})$. Build two odd coprime squares $S,T$ prime to $m$ and the primes through $Y$, and define $N=ST$. We will have $N\le\exp(l^{.14})$. In a random template, starting at what will be the **end** of the chain:

* Prepare $J+1$ menus alternately on the t and s sides, beginning on t. At each menu take $2+\lceil5b\rceil$ distinct new odd primes. Require each 1 modulo $8$, the squares of **all** previous menu primes, all odd primes through $Y$, and $m^2$, **except** that the first prime of the first s menu is 2 instead of 1 modulo $m^2$. Each menu uses the first prime squared, omits the second, and takes the squares of an arbitrary uniform subset of the rest. The full products (including omissions) over the two sides are $S,T$.
* At checked state $i=0,\ldots,J$ use all previous menus in full, the current menu partially, and nothing later. This gives $s\mid S,t\mid T$. At state zero $s=1$, and at every later checked state $s\equiv4\pmod m$; always $t\equiv1\pmod{m^2}$. The move to the next checked state completes the partial menu and then starts the next. The order matters: a skipped prime is only required to be 1 modulo primes **before** its menu. Thus $T\equiv t\pmod{4s}$ and $S\equiv s\pmod{4t}$ throughout, even between the two changes. In the reverse direction each removal is by a square $c>1$ congruent to 1 modulo four times the current opposite coordinate. At each checked state one coordinate is fixed and the other has all point masses $\le l^{-3}$.

Use Linnik to choose the primes, specifying distinct lifts of the classes just given by adjoining another $\lceil\log_2(4+\lceil5b\rceil)\rceil$ **binary digits** to the modulus (here $\log_2$ means base 2). The lifted classes are reduced, and previous primes already divide the modulus. The log of the initial modulus is $O(l^{.1}+Y\log Y)$; its growth factor per menu including the new prime squares is $O(b)$ by Linnik. Thus $\log N\ll (C b)^{J+1}l^{.1}\le l^{.14}$ for large $p$.

## 9. Attaching the actual owner products

Take $X,Z_0>0$ with
$$ XZ_0\equiv4\pmod p,\qquad X,Z_0<p/(2N),\qquad \chi(X)=-1,\qquad \lambda=(XZ_0-4)/p>0.$$
Set the following congruences, including the displayed requirements modulo $m^2$:

* $X,Z_0\equiv3\pmod8$, $p+T X\equiv0\pmod S$, $p+S Z_0\equiv0\pmod T$;
* $XZ_0\equiv4$ modulo $ST$ and modulo every odd prime through $Y$;
* $X\equiv-p+m,\ Z_0\equiv-p-4/p\pmod{m^2}$.

These describe two individual unit classes modulo $W_0=8N m^2\prod_{2<q\le Y,\ q\ \mathrm{prime}}q$, choosing any compatible classes where there is freedom. Indeed $(S,T)=1$, and $p^2+4$ is a unit at $m$. For each state set
$$ E=tX,\quad W=sZ_0,\quad u=(p+E)/(4s),\quad v=(p+W)/(4t).$$
These are integers by the template congruences. They are the canonical data in §7: $4uv\equiv1\pmod p$, both signs are negative as $s,t$ are squares, and $(s-1)E,(t-1)W<p$ ensure the ceilings. Direct substitution yields
$$L=st\lambda,\qquad A=(X+s\lambda)/4,\qquad B=(Z_0+t\lambda)/4.\tag{9}$$
Removing a factor from $s$ or $t$ gives exactly (8) or its reversal. Since $(X,S)=(Z_0,T)=1$, $(A,s)=(B,t)=1$, so we must control just $(A,u)$ and $(B,v)$.

Neither gcd contains 2: $p\equiv1\pmod8$, $s,t$ are odd squares and $X,Z_0\equiv3\pmod8$, so $p+tX\equiv p+sZ_0\equiv4\pmod8$ and $u,v$ are odd. No odd prime of $ST$ or through $Y$ enters either gcd by (9) and the imposed product congruences. At $m$, $\lambda\equiv p$, $4A\equiv p(s-1)$, $4B\equiv-4/p$; $m\parallel u$ when $s=1,t\equiv1\pmod{m^2}$. This gives exactly the desired mark on A at checked state zero, and no other mark at $m$.

**Large primes $q>Z$.** For any fixed such pair $X,Z_0$, take a random template. At a state with $s$ varying, $q\mid(A,u)$ requires $q\mid p+tX$ and then excludes at most one $s$ by (9), since $s<Z$ and $q\mid(X,\lambda)$ is impossible. A prime $q\mid(B,v)$ must divide the fixed $B$ and again excludes at most one $s$, since $p+sZ_0\equiv0\pmod q$. Both fixed integers have $O(l)$ prime factors. The same proof with sides reversed works at the states with varying $t$. Thus probability $O((J+1)l^{-2})$ suffices for all large-prime deletions combined.

## 10. Simultaneous small-prime sieve, at the same p

Set $n=\lfloor p^{1/(2h-1)}\rfloor$, $h=2$ unconditionally, or $h=\lfloor(l/b)^{1/4}/10\rfloor$ with Dirichlet GRH. Take $X=ab'$ with both factors in $[n/2,n]$, in the classes of $X$ and 1 respectively modulo $W_0$, of characters $-1,+1$ respectively. In the GRH case require both prime. Then $X<p/(2N)$ and $X$ exceeds every fixed power of $Z$. The target for the unique $Z_0=[4/X]_p$ is the interval $[p/(8N),p/(4N)]$ in its designated class. In particular $XZ_0>4$.

Write $D_0=n/W_0$ in the integer version, $D_0=n/(\varphi(W_0)\log n)$ in the prime version. Each factor set has size $\asymp D_0$. For integers, writing a progression as $c+W_0r$ reduces its character sum to $\chi(W_0)$ times one on a translate of length $D\asymp n/W_0$. Burgess with parameter 4 gives error $\ll_\epsilon D^{3/4}p^{5/64+\epsilon}$, saving for $D\ge p^{5/16+\delta}$ and $0<\epsilon<\delta/4$. Here $D=p^{1/3-o(1)}$, so the relative error is $\ll_\epsilon p^{-1/192+\epsilon+o(1)}$; fix $0<\epsilon<1/192$. For primes expand progression characters and the quadratic sign: the weighted GRH errors are $O(\sqrt n\log^2 p)$ as the twist by $\chi$ is nonprincipal and $p\nmid W_0$. These estimates also give upper bounds $O(D_0/q)$ for any one further class modulo a prime $Y<q\le Z$ outside $W_0$ (for integers use just size).

Use [Bourgain–Garaev, *Sumsets of reciprocals in prime fields and multilinear Kloosterman sums*](../../sources/lit2026/arxiv-1211.4184-bour-gar-reciprocals.pdf), Theorem 8, with both intervals $[1,n]$ and both moment parameters $h$. Its explicit bound is uniform for positive integer parameters, with arbitrary individual weights of modulus at most 1; in particular we can use growing $h$ and the two indicator weights. For **any** restrictions on the two individual factors and any nonzero frequency modulo $p$, the sum of $e_p(4f/(ab'))$ is bounded by
$$ n^2 (2h)^{90h}(\log p)^4\left(n^{h-1}/\sqrt p+\sqrt p/n^h\right)^{1/h^2}\le n^2\exp(-l^{.24}).$$
Indeed the parenthesis is $\le 3\exp(-l/(4h-2))$ for large p, and at growing $h$ the saving in the log is $\ge l/(4h^3)$ before the prefactors, dominating $90h\log(2h)+4b+l^{.24}$. Fourier completion of an interval in a single progression costs $O(\log p)$ by the geometric sum, for both the original and the refined classes. Thus the number of ordered pairs reaching the target is $\gg D_0^2/(N W_0)$ by the zero frequency.

At any one checked state, $q\mid(A,u)$ for $Y<q\le Z$ outside $W_0$ requires $tX\equiv-p$ and $s\lambda\equiv-X\pmod q$. These pin both $X$ and $Z_0$ modulo $q$. Likewise for $q\mid(B,v)$. A fixed $X\bmod q$ allows $O(q)$ pairs of factor classes (also at zero). Each such pair costs
$$ O\left((D_0/q)^2/(q N W_0)+n^2\log p\exp(-l^{.24})\right)$$
for the refined $Z_0$ target. Summing over primes and the two events costs a proportion $O(1/Y)+o(l^{-1})$, since $N,W_0=\exp(o(l^{.2}))$. This bound is uniform in the template; summing over the $J+1$ states costs $o(1)$. Together with §9's bound (uniform in the factor pair), the bad proportion is $o(1)$ in the product experiment. Hence all claims in §8 hold, with $R_A=A/m\ll n^2/m$ at the last state. This is a fixed-$p$ argument; no averaging in the prime being served.

## 11. Simultaneous exact gcds on both faces at every checked state

**What changes along the chain.** In both versions the large factors of decrease come from the planted marker gcds, not from comparable changes in the raw charges. In fact (9) gives, over the whole chain including intermediate states,
$$\frac{\max A-\min A}{\min A}\le S\lambda/X<1/(4T),\qquad \frac{\max B-\min B}{\min B}\le T\lambda/Z_0<TX/p\le p^{-1/3+o(1)}.$$
Here $\lambda<X/(4N)$, $N=ST$, $T=p^{o(1)}$ grows with $p$, and $X\le n^2\le p^{2/3}$. Thus the strict raw drops are small even in aggregate. The exact gcds change which parts of these nearly unchanged numerators cancel.

**Strengthening of the marker scheme (same inputs as §8).** Write $H_i=\exp((2(J-i)+1)l^{.1})$, $0\le i\le J$. We may arrange that the two gcds in (7) at state $i$ are exactly primes
$$a_i\in(H_i,2H_i),\qquad b_i\in(2H_i,4H_i)$$
respectively. These replace the single marker in §§8–10. All $2(J+1)$ signs $\chi(a_i),\chi(b_i)$ are independently prescribable in the GRH version: at each sufficiently large prescribed $p$, for **each** requested sign pattern there is such a chain, not one chain for all patterns. Traversing the states from $J$ down to 0, each cost falls by a factor $>\exp(l^{.1})$ in each paired step. Indeed both raw numerators decrease strictly, and $a_{i-1}/a_i,b_{i-1}/b_i>\tfrac12\exp(2l^{.1})$. As before the two individual swings within a step need not be monotone on reduced costs.

**Markers and templates.** Take all marker primes $a_i,b_i\equiv3\pmod4$ to ensure the unit classes below. The intervals are disjoint for large $p$; the fixed-class PNT (or the §8 GRH estimate for signs) works uniformly starting at $H_J$. Set $M_A=\prod a_i$, $M_B=\prod b_i$, $M=M_A M_B$, so
$$\log M=2(J+1)^2 l^{.1}+O(J+1).$$
Use $M^2$ instead of $m^2$ throughout the menus. On the s side the mandatory first prime and the omitted second prime of each menu are both $2\bmod M_A^2$; all other primes, including all t-side primes, are $1\bmod M_A^2$. Make the symmetric requirement modulo $M_B^2$ on the t side, **except** that the mandatory prime of menu 0 is $1\bmod M_B^2$. All these classes are units, and the previous-prime and parity requirements are unchanged. Thus at checked state $j'$,
$$ (s,t)\equiv(4^{j'},1)\pmod{M_A^2},\qquad (s,t)\equiv(1,4^{j'})\pmod{M_B^2}.$$
Indeed at state 0 both products have residue 1. Each forward pair of multiplications (toward larger $i$) completes one menu by adding the omitted square and starts the next with its mandatory square. The optional factors never affect these congruences. The intermediate states still meet the template requirements modulo $4s,4t$; the marker assertions only concern the checked states.

**Pair congruences.** Retain all of §9's other requirements. For each $a_i$ prescribe
$$ X\equiv-p+a_i,\qquad Z_0\equiv-p/4^i-4/p\pmod{a_i^2}.$$
At $b_i$ exchange $X,Z_0$ and use $b_i$ in place of $a_i$. These are unit classes since $-4^{i+1}$ cannot be a square modulo these primes. Modulo $a_i$ we have $\lambda\equiv p/4^i$, hence at state $j'$
$$4A\equiv p(4^{j'-i}-1),\qquad 4B\equiv-4/p\pmod{a_i}.$$
The first residue vanishes exactly for $j'=i$, since $4^J<H_J$. Also $a_i\parallel u$ from $p+tX\equiv a_i\pmod{a_i^2}$ and $(4s,a_i)=1$. Thus this prime contributes precisely once at the intended gcd and nowhere else. The $b_i$ calculation is the same with sides exchanged.

**Uniformity.** The log of the initial progression modulus in the Linnik step is now $O((J+1)^2 l^{.1}+Y\log Y)$. Consequently
$$\log N\ll (C b)^{J+1}\big((J+1)^2 l^{.1}+Y\log Y\big)\le l^{.14},\qquad W_0=8N M^2\prod_{2<q\le Y,\ q\ \mathrm{prime}}q=\exp(o(l^{.2})).$$
Here $b=\log l$, $j=\log b$, so $(J+1)\log(Cb)\le(.01+o(1))b$. The number of factors per menu, the point-mass bound and the single-variable conditioning at every checked state are unchanged. Thus the large-prime loss in §9 is unchanged. For §10 the AP moduli including one more prime are at most $W_0 Z=\exp((1+o(1))l^{.2})$, and we still use just one pair of initial classes. The errors after summing the refined classes and dividing by the original lower bound are $\ll Z^2 N W_0^3(\log p)^3\exp(-l^{.24})=o(l^{-1})$. Hence all prescribed gcds are exact simultaneously.

**Last-cost gap.** At the end $s=1$, $A=(X+\lambda)/4\asymp n^2$, $B=(Z_0+t\lambda)/4\asymp p/N$ by $\lambda<X/(4N)$, $t\le N$ and $tX<p$. Thus $R_A\asymp n^2/H_0$ and $R_B\asymp p/(N H_0)$, both tending to infinity. In the first version of §8 these scales are $n^2/m$ and $p/N$ instead. For either scheme the first cost is $p^{2/3-o(1)}$ unconditionally, and $\exp(\Theta(l^{3/4}b^{1/4}))$ with the GRH choice of $n$, since $\log H_0=o(\log n)$. Both terminal costs thus exceed the corresponding §8 comparator by divergent factors. Across the chain the raw A varies by a factor $<5/4$ and the raw B by $1+o(1)$ as proved above. Thus prescribed exact prime gcds can produce the stated count of large paired drops without giving a small endpoint. This does not exclude other descents or decide which payments are reachable. Continuing at the same $s=1$ via (8) cannot lower the raw A: the missing step would have to create a different cancellation or change the two-owner pair by a different rule.
