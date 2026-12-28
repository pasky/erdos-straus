# z121 FREE — what can simultaneous short charges force?

## §0

```
Result: An odd multiplicative relation wins at a prescribed prime; conversely at primes soluble by construction through a fixed (★) level, for any fixed charge ≥4, order log p / log log p distinct prime factors on each side can simultaneously attain that charge with no exit even after every resplit at one growing level and its companions.
Label: PROVED rel. fixed-AP PNT, Bombieri–Vinogradov, the classical divisor bound, quadratic ideal counting and the internal clean-scale supply of notes/z111/STEER.md §4 (cross-reviewed; itself rel. notes/z79/WILD_ES.md §8, log-free density, Landau–Page, zero-free region and smoothed explicit formula); §1 elementary.
Scope: Sharpness for the §2 lists on a reduced progression of prime k with S=gcd(210,C_k) fixed, (c_i/k)=1 and c_i∤S². One growing level, its two families of companions and all three slots per level. Not an exclusion of other levels, and no supply of a winning list at a prescribed prime. No proof or disproof of ordinary ES.
Review: cross-model (Opus 5.5, ACCEPT-WITH-FIXES on ce0f1c125, scope and link below; fixes applied).
Triage: BARRIER-SCOPED
STATUS delta: none
```

[Opus audit](../../data/z121/xreview/REVIEW_FREE_OPUS.md) §§4–5: checked §1, §2 statement, recipe and converse, §3 parameters, §§4–5 counting and algebra including the norm equation, §6 F2 arithmetic, ROTATE/BINOMIAL comparisons; finite checks and toy replays as listed there. No re-audit of STEER or z79 §8, BV/PNT beyond their statements, numerical verification of the asymptotics at $k,h_i$, or Lean formalization.

Proposed FRONTIER §6 line (merge with z106 BINOMIAL / z120 MIXGCD): **PROVED rel. §0 inputs** (`notes/z121/FREE.md` §§2–5): single-level charge forcing, even with all companions through any fixed charge $c\ge4$, can be barren at soluble primes despite $\asymp\log p/\log\log p$ distinct prime markers of charge $c$ on each side.

I tried to exploit **both** failures in the same column of the two integer factorials of [z106 BINOMIAL §§1–4](../z106/BINOMIAL.md). At charge ≤3 either sign-correct edge pays. Instead of making one edge cheaper, keep many different prime edges at charge 4 and use all the *other* slots they point to. This too can fail. The counterexamples do not depend on primality conjectures for any simultaneous linear or quadratic forms. In particular the reciprocal slots at the moving companions in §5 are tested, not discarded for being above a square-root cutoff.

## 1. Pointwise step

For prime $p\equiv1\pmod{840}$, write
$$X_l=(p+l)/4,\qquad C_l=(1+l)/4,\qquad Y_l=(pl+1)/4$$
at levels $l\equiv3\pmod4$, $0<l<p$. A level pays if any of $X_l,p C_l,pY_l$ is a denominator in **any** ordinary solution. Equivalently one of
$$pX_l,\qquad p C_l,\qquad Y_l\tag{1}$$
has a ratio $a/b=-1\pmod l$, with $a,b>0$, $(a,b)=1$, $ab$ dividing the indicated number. Indeed subtracting the slot leaves $l/N$ for the respective $N$ in (1). From $a+b=jl$ take $jN/a,jN/b$; conversely reduce the ratio of the two completing denominators and use $(N,l)=1$. This is the old signed-product test ([z120 MIXGCD §10.2](../z120/MIXGCD.md)).

At level $k$ use **distinct primes** $R_i>7$, $R_i\mid X_k$ and charges $1\le c_i<k$ on either side:
$$4R_i c_i\equiv-p^{\tau_i}\pmod k,\quad (c_i/k)=1,\qquad
 \tau_i=0\ (\mathrm{I}),\quad \tau_i=1\ (\mathrm{II}).\tag{2}$$
The symbol is Jacobi. Reciprocity gives $(z/p)=(z/k)$ for $z\mid X_k$ (at 2 use $8\mid p+k$ if $X_k$ is even). Thus $R_i$ in I and $X_k/R_i$ in II are nonresidues at $p$. These are BINOMIAL's two charges at a rise, using the unscaled divisor. The respective **companion levels** are
$$h_i=(4R_i c_i+1)/k,\qquad q_i=(p+4R_i c_i)/k,\tag{3}$$
using just the applicable formula. Both are $3\bmod4$. In I we have $R_i\mid Y_{h_i}$; in II, $R_i\mid C_{q_i}$.

If $c_i\mid X_k$, then $D=c_i R_i\mid X_k^2$ satisfies $4D\equiv-1$ or $-p\pmod k$. Indeed either $pD/X_k$ or $D/X_k$ equals $-1$ modulo $k$, within the exponent budget of (1). This includes all $c_i\le3$: for 2 the sign forces $k\equiv7\pmod8$, for 3 it forces $k\equiv-1\pmod3$.

Even without factoring $X_k$, we know $S=\gcd(210,C_k)$ divides $X_k$, since $210\mid(p-1)/4$. Thus $c_i\mid S^2$ also suffices, as $R_i$ is prime to $S$ and again $c_iR_i\mid X_k^2$.

**Joint test.** Without any such divisibility, payment follows if there are $e_i\in\{-1,0,1\}$ with
$$d:=\prod_i(4c_i)^{e_i}\in\{a/b:ab\mid S\}\subset\mathbb Q_{>0},\qquad \sum_i e_i\text{ odd},\qquad \left|\sum_i\tau_i e_i\right|\le1.\tag{4}$$
For $j=-\sum_i\tau_i e_i$, the ratio $d p^j\prod R_i^{e_i}$ equals $-1\bmod k$ and is funded by $pX_k$. This is just multiplication. The question is whether genuine divisors or **other** slots can force an exit when (4) is silent.

## 2. Sharpness theorem

Take any **fixed** finite nonempty list of $(c_i,\tau_i)$, $c_i\ge4$, or a growing list with **all** $c_i=c\ge4$ fixed and $t$ copies of **each** type, $t\asymp k^{1/100}\asymp\log p/\log\log p$. Fix a reduced progression of prime levels $k$ on which
$$ k\equiv3\ (4),\qquad S=\gcd(210,C_k)\text{ fixed},\qquad (c_i/k)=1,\quad c_i\nmid S^2\quad\text{for all }i.\tag{5}$$

Then for infinitely many primes $p\equiv1\pmod{840}$ there is a prime $k\to\infty$ as in (5), $(p/k)=-1$, and distinct $R_i>k$ occurring exactly once in $X_k$, realizing (2), such that:

1. The **entire** set of reduced ratios hitting at $pX_k$ is exactly $d p^j\prod_i R_i^{e_i}$ from (4). In particular no factor outside $S\prod R_i$ can contribute. Neither remaining test of (1) at $k$ pays.
2. All companions in (3) are distinct, in $(k,p)$, and **none** pays at **any** of its three slots.
3. In the growing case (3) exhausts **all** companions obtained from **any** divisor $D\mid X_k$ (not necessarily prime) and either charge $1\le c'\le c$, even dropping the sign test. Namely $4Dc'\equiv-p^\tau\pmod k$ implies $Dc'=R_i c$ for some $i$ with $\tau_i=\tau$.
4. ES holds elsewhere, by a separate easy class.

Thus in the growing case even these many close approaches of *both* kinds at a single forced prime level need not suffice: (4) would require $\sum e_i=0$ by the 2-adic valuation. The small charges use different actual prime factors, not powers or copies of a common valuation. **Every fixed $c\ge4$ is possible.** Impose $-k\equiv4$ at every prime $\ge5$ dividing $35c$, so none contributes to $S$ and every such prime has symbol $+1$ at $k$ by reciprocity. Normally take $k\equiv3\ (8), k\equiv1\ (3)$ so 2 and 3 have sign $-1$ and $S=1$. If exactly one of $v_2(c),v_3(c)$ is odd, change the corresponding congruence to $7\ (8)$ or $2\ (3)$, so that sign becomes positive and $S$ is that prime. Its square cannot be divisible by $c\ge4$ with the indicated odd valuation. In this recipe $c$ is the charge attained by the **prime** $R_i$, not necessarily the minimum: when $S>1$, item 3 includes $D=dR_i$ for $1<d\mid S$ at the lower charge $c/d$, with the very same companion.

Conversely a payment can need arbitrarily many markers. Take any even $m\ge 4$ and $c_1,\ldots,c_m$ distinct primes $>7$, then $c_{m+1}=4^{m-1}\prod_{i\le m}c_i$. Use type II exactly on $1,2,m+1$. Choose $k\equiv-1$ at the first $m$ primes and $k\equiv1\pmod{105}$, $k\equiv3\pmod8$ (so $S=1$) in (5), by CRT and reciprocity. The only possible winning vectors are $\pm(1,\ldots,1,-1)$ by valuations, and they win with $|j|=1$. At the constructed primes every split at the indicated levels therefore uses all $m+1$ factors, with both types of input essential. This statement concerns the displayed levels only, not solutions elsewhere.

**Comparison.** [z106 BINOMIAL §§5–7](../z106/BINOMIAL.md) leaves the cofactor unrestricted in its sharpness examples. [z120 MIXGCD §§10–11](../z120/MIXGCD.md) already realizes signed codes with a controlled tail, in a different problem using twists, fixed-size lists and bounded-order labels. Here the residues are dictated by (2), including their coupling to $p$, the growing case has many distinct dual levels and one family of levels moves linearly with $p$. We need neither rough tails nor a sieve on all the induced forms. For the affine comparison in §5 compare [z102 ROTATE §9](../z102/ROTATE.md), which does not check the reciprocal test there at the large moving levels.

## 3. Picking the prime data

**Inputs.** Fixed-AP PNT, Bombieri–Vinogradov, the classical divisor bound, quadratic ideal factorization, and the clean-scale prime supply of [z111 STEER §4](../z111/STEER.md) (internal, relative to z79 WILD_ES §8, log-free density (7) there, Landau–Page, zero-free region and smoothed explicit formula). In detail: for arbitrarily large **clean** $V$ ([z79 §8](../z79/WILD_ES.md)), $L=V^A$ with $A$ sufficiently large and fixed, every reduced progression of modulus $W\le V$ contains $\gg L/(W\log L)$ primes in $(L,2L)$. Indeed apply STEER's $<IL/5$ primitive-character error to the progression alone, with coefficient bound $1/\varphi(W)$; primes in the smoothed sum exceed $W$. Take $A>100$. All implied constants may depend on the fixed list or progression. The prime estimates below construct counterexamples to a forcing step; no averaging is used to prove an exit at prescribed $p$.

Set $K=(\log V/\log\log V)^{100}$, take $K<k<2K$ in (5), and in the growing case take $t=\lfloor 10^{-5}K^{1/100}\rfloor$. We may require that **every** unit class mod $k$ contains $\gg K^9/\log K$ primes in $(K^{10},2K^{10})$: by BV all but $o(K/\log K)$ candidate moduli work. We next select $k$ and a nonsquare $P\bmod k$ to be $p\bmod k$. The nonsquare condition keeps the initial level in BINOMIAL's forced setting; the exclusion argument does not need it.

Use a formal indeterminate $Z$ and put
$$r_i=-Z^{\tau_i}/(4c_i),\quad u=Z/(4S\prod_i r_i),\quad
 F=-d^{-1}Z^{-j}\prod_i r_i^{-e_i},\qquad j,e_i\in\{-1,0,1\},\qquad d\in\{a/b:ab\mid S\}.$$
In the growing case include also the monomials $F$ above multiplied by $1/(4c')$, $1\le c'\le c$. We require that if **any** of $F,u/F,uF$ evaluated at $P$ is congruent mod $k$ to a positive rational of height $\le K^{3/10}$ (max of numerator and denominator), then it is identically that rational. There are $O(K^{.02})$ distinct monomials with signs: in the growing case sum the exponents within each type. Their absolute degrees and the logarithmic heights of their coefficients are $O(K^{.01})$. For constants, after clearing denominators the nonzero differences with all such rationals exclude $O(K^{.02+.60+.01})$ primes by the log-size bound. For nonconstants the same bound counts excluded $P$ by the polynomial root bound. Coefficient numerators and denominators have only fixed prime factors. Also exclude at $P$ the $K^{o(1)}$ residues supplying a hit at $p C_k$: a hit must use $p$ since $ab\mid C_k$ gives $a+b\le C_k+1<k$. The choices exist by (5) and fixed-AP PNT.

Choose distinct primes $K^{10}<R_i<2K^{10}$ in the classes $r_i(P)$, excluding $h_i\equiv0,-P,-1/P\pmod k$ in type I (each excludes one lift modulo $k^2$, hence only $O(K^8)$ integers). Thus $h_i\asymp K^9$ and $k\nmid h_i$. The products $R_i c_i$ are distinct since the charges have only fixed prime factors. Impose
$$p\equiv P\pmod k,\qquad p\equiv-k\pmod{R_i},\qquad p\equiv1\pmod{840}.$$
Lift the last condition by one more digit at each prime of $S$ to make its valuation in $X_k$ exactly one. At each additional prime dividing a charge choose a unit digit other than $-k$. Thus $X_k/S$ is prime to $210\prod_i c_i$, and $c_i\nmid (X_k/R_i)^2$ by (5). Finally take a fixed prime $w\equiv3\pmod4$ larger than $7$ and all charges, and impose $p\equiv-1\pmod w$; the (★) solution uses $1,(p+1)/w,(w+1)/4$. The combined modulus $W$ has $\log W\le (20t+O(1))\log K+O(t)$ in the growing case, and $O(\log K)$ in the fixed case, so $W\le V$. In the prime supply above discard the $O(\sum_i(L/(W R_i)+1))$ cases $R_i^2\mid X_k$. The $q_i$ are of order $L/K$, distinct and below $p$.

## 4. All genuine divisors at $k$ and the $h_i$

Here are details on why a residual integer can be treated as a single factor **in this construction**, not at a general $p$. Write $M=L/W$. For $T=X_k/(S\prod R_i)$, $Y_k$, or $Y_{h_i}/R_i$, varying $p$ on the whole progression gives a positive integral progression in $T$ of length $O(M)$, step $J$, values $\asymp MJ$ and $(T,l)=1$, where $l=k,k,h_i$ respectively. In all three cases $l\mid J$, and the residues of $T$ are $u(P),1/4,-c_i$ respectively (in the last case $T=h_i X_k/R_i-c_i$). The latter $T$ satisfies $c_i\nmid T^2$ since $(h_i,c_i)=1$ and $c_i\nmid(X_k/R_i)^2$. All steps are $\le W K^{O(1)}$ and $MJ\ge M$.

For a specified unit $f\bmod l$ count $T=abz$ with $a/b=f\bmod l$ and at least two of $a,b,z$ exceeding $K^{.1}$. On one dyadic box the count is
$$\ll K^{o(1)} M K^{-.1}.$$
Indeed fix the smallest variable and let $U$ be the middle size, $H$ the largest. Since $abz$ is fixed mod $l$, the middle variable occupies at most $K^{o(1)}$ classes: a linear equation or a unit square root, using the divisor bound for odd $l$. This costs $\ll K^{o(1)} U K^{-.1}$ choices. For the largest variable the progression mod $J$ gives $O(H/J)$ choices **if the two fixed factors are units mod $J$**; here $H\gg M^{1/3}\gg J$. We spell out the unit qualification:

* For $Y_k$, $J=Wk/4$ and $\gcd(Y_k,J)$ divides a fixed integer: at $R_i$ the numerator is $1-k^2\ne0\bmod R_i$.
* For $Y_{h_i}/R_i$, $J=W h_i/(4R_i)$. At $R_j$ with $j\ne i$ the numerator is $1-k h_i=-4R_i c_i$, nonzero. At $k$ use $P h_i\ne-1\bmod k$ from §3.
* For $X_k/(S\prod R_i)$, $J=W/(4S\prod R_i)$ and the only growing prime in it is $k$.

Thus cancellation against $J$ always loses at most a fixed factor. This proves the bound. There are $O((\log L)^3)=K^{.03+o(1)}$ boxes. With $O(K^{.02})$ tests at $k$ and $O(K^{.01})$ tests over all $h_i$ this is $o(M/\log L)$ even on counting integers.

It remains to examine just **one** large factor. Take $(a,b)=1$. If $z$ is large then $a/b=f$ is a small rational modulo $l$; if $a$ or $b$ is large then $b^2 z=T/f$ or $a^2 z=T f$ is small. Here “small” means height $\le K^{.3}$.

* At $pX_k$ factor out the powers $j,e_i$ of $p,R_i$ and a ratio $d$ on $S$ from a primitive ratio. Then $f=F(P)$, so §3 gives a rational identity. Since $T$ is prime to $210\prod c_i$, the small rational has to be 1. Thus the tail contributes only $1,T,T^{-1}$ and the hit is a formal identity. In the last two cases, invert if needed to use $T$; equality of coefficient magnitudes would require $\prod(4c_i)^{1-e_i}=4S/d$. But $S/d$ is an integer dividing $S^2$, so at least one exponent must be positive, forcing some $c_i\mid S^2$. For tail 1 the identities are exactly (4).
* At $Y_k$ the three right hand sides are negative rationals $-1,-1/4,-1/4$, impossible by size. At $Y_{h_i}$ factor out one copy of $R_i$ with exponent $e=0,\pm1$, leaving the ratio on $T$ even if $R_i\mid T$. Here $f=-(-4c_i)^e$ and $T=-c_i$ modulo $h_i$. Equality of small rationals is literal by size. When $e=0$ the only positive candidates among $f,T/f,T f$ are $c_i$; when $e=\pm1$ the only positive candidate is $4c_i$ or $1/(4c_i)$. None can occur since each would imply $c_i\mid T^2$.

**Exhaustion for the growing list.** Write $D=d\prod R_i^{e_i}v$ with $d\mid S$, $e_i\in\{0,1\}$, $v\mid T=X_k/(S\prod R_i)$. To have the indicated charge, $v$ must be congruent mod $k$ to the extra monomial $-Z^\tau/(4c'd\prod r_i^{e_i})$ at $P$. The preceding box count applies with the second variable 1; so either $v$ or $T/v$ is small and the congruence for that one holds identically over the rationals. If $v$ is small, $4c'dv=(4c)^s$ where $s=\sum e_i$ is odd and $\sum \tau_i e_i=\tau$. Hence $v=1$ by coprimality, and $s=1$ since $d\le210<(4c)^2$. This gives exactly item 3. If $T/v$ is small, its formal value is $c'd(4c)^{2t-s}/S$ with $2t-s$ odd by positivity. This cannot be an odd integer as $S$ is squarefree; $T$ is odd.

For the remaining slots at $l=h_i$, $(W,l)$ is bounded. The static $p C_l$ test costs $O(K^{o(1)}(M/l+1))$ by the divisor bound as in §3. At $pX_l$ put $X_l=abz$. A hit requires $a+b=0$ or $4a^2 z+1=0$ mod $l$ (invert the ratio to put any $p$ on top). At least one variable in the equation exceeds $K^{.1}$ by size. The same dyadic estimate applies: $X_l$ runs with step $W/4$ and its gcd with that step is bounded since $l-k$ is nonzero and smaller in magnitude than every $R_j$, and $P+l\not\equiv0\pmod k$. If the largest variable occurs in the equation, impose its $K^{o(1)}$ classes modulo $l$ together with the progression by CRT ($H\gg W l$). Otherwise impose them on a variable of size $>K^{.1}$ before counting the largest. This finishes the fixed companion levels.

## 5. Even the reciprocal slot at a moving companion

Write $q=q_i$, $B=4R_i c_i$, so $p=kq-B$, $B\asymp K^{10}$, $q\asymp L/K$. The small-divisor tests for the first two slots in (1) require $r\mid Z^2$, $r\le Z$, with the following possibilities (take the smaller of a divisor and its complement):

|slot|$Z$|$r$ modulo $q$|
|---|---|---|
|$X_q$|$((k+1)q-B)/4$|$B/4$ or $-1/4,-B^2/4$|
|$p C_q$|$(q+1)/4$|$B/4$ or $1/(4B)$|

Indeed an opposite ratio on $Z$ is $r/Z$ with $r\mid Z^2$ and one may allow a multiplier $p^{\pm1}$, using the no-$p$ case only in the first row. Each $r$ is affine in $q$ with rational coefficients of height $K^{O(1)}$ by the table and size. If nonconstant it must be proportional to $Z$: otherwise on clearing denominators the integer linear polynomial for $r$ divides the square of a nonzero determinant of size $K^{O(1)}$, impossible. Since $BZ>Z$, the only possible positive proportionality in either row is $Z/B$. It fails: $R_i\nmid X_q$ since $q\equiv-1\pmod{R_i}$, and $C_q=R_i(X_k/R_i+c_i)/k$ satisfies $c_i\nmid C_q^2$ by §3 since $(R_i,c_i)=1$. The only possible positive integral constant is $B/4$, excluded by the same divisibilities.

**Reciprocal slot.** At $Y_q$ a hit supplies $a\le b$, $a+b=nq$, $4gab=kq^2-Bq+1$ with $n,g$ positive. Then
$$f=(4g a^2+1)/q\in\mathbb N,\quad 4gan=kq-B+f,\quad (nf-ka)q=n+a(f-B).$$
Here $b\ge q/2$, so $ng\ll kq/a$, $f\ll ka$ and $nf\ll ka$ (multiply out and use the bound for $ng$). The coefficient $nf-ka$ is not zero, or $n=a(B-f)$ and $k=f(B-f)\ge B-1$. Thus $q\ll B a^2$ and $ng\ll k\sqrt{Bq}$. There are at most $L^{1/2+o(1)}$ choices of $n,g$.

For each choice, $\Delta=gn^2-k$ gives
$$g(nq-2a)^2=\Delta q^2+Bq-1.$$
Negative $\Delta$ is impossible. At $\Delta=0$ the square gives at most $L^{1/2+o(1)}$ possibilities for $q$ in total since $k$ is prime and only $g=k,n=1$ work. Otherwise
$$(2\Delta q+B)^2-4\Delta g(nq-2a)^2=B^2+4\Delta.$$
This costs $L^{o(1)}$ choices by factoring for square $4\Delta g$, or by quadratic ideal factorization: the norm is a positive integer of polynomial size, hence has at most its divisor count many integral ideals of that norm. Generators of one ideal differ by units and both embeddings have polynomial upper and inverse bounds; absolute values of units $>1$ are at least the golden ratio by integral trace and norm, giving $O(\log L)$ possibilities. Thus even summing over all moving companions the lost inputs are $o(M/\log L)$. Some primes survive everything, proving §2.

## 6. Screens and missing step

|Screen|Here|
|---|---|
|F1 odd squares|At an odd square with unit levels the Jacobi transfer in §1 forbids the negative marks. No ban on scaling or mixed triples.|
|F2 numerator eight|The $4$ in (2) and the factors in (4) are indispensable: already the charge-2 exit uses $k\equiv7\pmod8\Rightarrow2\mid X_k$, false for $(p+k)/8$ at $p=241,k=7$. No claim for $8/131,8/241$ or the even-$C$ line.|
|F3 composite zeros|The input is prime; neither composite (★) zeros nor strict II at $4545$ are addressed.|
|F4 restricted prime zeros|No assertion of a (★), $\mathfrak G^*$ or single-type witness at any prescribed prime. In particular no such premise at 3361 or 2521. The examples have a separate (★) hit by design.|

**Gap (Assessment).** The pointwise implication uses the actual factors, not a local model. But I cannot force (4) or any cheaper edge at some $k$ from joint failure elsewhere. Even the two companion families can be entirely barren at the first unpaid cost. What is missing is a dependence **between different initial levels** that cannot be prescribed by the single progression in §3. This is not a new covering conjecture or a lower bound for ES.
