# MIXGCD — square multiples and honest resplits

## §0

Result: At $p=2521,3361$, for all large prime $s$ in a phase-one progression, **no clean I solution at $p s^2$ reaches any scaled solution** by retaining one denominator per move, even though a single smallest denominator can support both types at every eligible I gcd through $c\log(p s^2)$.
Label: PROVED (elementary + finite contact check §§2–4; §1 rel. Dirichlet; §5 rel. Linnik, prime number theorem, multiplicative large sieve and, for the log rather than log/log-log range, Dirichlet GRH as specified there).
Scope: This obstructs one descent, not arbitrary prime roots, ratio moves or ES. Positive contrast: for every prime $p\equiv1\pmod4$, a single square multiple with semiprime root suffices to reach *all candidate least slots* in three moves, without a solution given (§1); the last move is still missing. No proof or disproof of ordinary ES.
Review: none (author checks only, no priority claim)
Triage: BARRIER-SCOPED / METHOD-CX; supply only at multiples
STATUS delta: none

## 1. All candidate least slots at one multiple (PROVED rel. Dirichlet)

Write $S=s^2$, $n=p S$. Vertices are unordered positive integral triples for $4/n$, adjacent if they have an entry in common. No rational intermediate, signed entry, change of input, or known solution at $p$ is needed in the construction. The end test is divisibility throughout by $S$. Clean I (resp. II) means exactly one (resp. two) multiples of $n$, remaining slots coprime to $n$, as in Liu II [Zenodo 25677214](https://doi.org/10.5281/zenodo.25677214) §§2,6 (external, unrefereed). The example at $p=17,g=6$ in §6.6 of that paper concerns **fixed** Type I gcd, not this graph.

Take any finite list of integers $X>p/4$ prime to $p$, for instance every integer in $(p/4,3p/4]$. Write $k=4X-p$ and $K$ for the lcm of all the $k$; $(K,2p)=1$. Choose a large prime $r\equiv-p\pmod{4K}$. Choose an odd prime $d$ beyond these data with
$$4d\equiv-1\pmod r,\qquad (d/p)=-1,$$
where the symbol is Legendre; require $r^2\nmid 4d+1$. Put $t=(4d+1)/r$, so $t\equiv3\pmod4$ and $p,r\nmid t$ (at $p$ use $(-1/p)=1$). Choose a still larger prime $g$ with $4g\equiv-1\pmod t$, $(g/p)=-1$, $r\nmid 4g+1$. Put $f=(4g+1)/t\equiv3\pmod4$, prime to $pr$. All choices use CRT and Dirichlet in reduced classes. We have
$$(-r/d)=(d/r)=-1,\qquad (-f/g)=(-t/g)=(g/t)=-1,$$
by reciprocity (Jacobi on composite denominators). Thus $p s^2=-r\bmod d$ and $p s^2=-f\bmod g$ have unit roots. To force a cross-type move too, choose a larger prime $w\equiv-1\pmod f$ with $(w/p)=-1$. Again $(-f/w)=(w/f)=-1$. Take $s=r u$ with $u$ an arbitrarily large prime by Dirichlet, imposing
$$s\equiv1\pmod K,\qquad n\equiv-r\pmod d,\qquad n\equiv-f\pmod{gw}.$$

For $(a,b)=(f,g),(r,d)$ write $U_a=(n+a)/4$, $C_a=U_a/b$ and $B_a=(nt+1)/(4b)=t C_a-1$. There are adjacent triples
$$A_a=(U_a,\ bB_a C_a,\ n b B_a),$$
by $4b B_a C_a=n(1+B_a)+C_a$, retaining the last entry. Each has full gcd $b$ since $(B_a,C_a)=1$. At $f$ the triple is clean I: $(bB_a C_a,n)=1$. The same $U_f$ also has the clean II completion
$$U_f,\qquad n (U_f/w)(w+1)/f,\qquad n U_f (w+1)/f,$$
since $w\mid U_f, f\mid w+1$.

For **each** $X$ put $L=(n+r)/k$ (a positive multiple of four), $H=SX/r$. The path from $A_f$ goes to $A_r$, then
$$ (U_r,\ H k L,\ p H L),\qquad (S X,\ X L,\ p H L).$$
Check the last two triples by $k+p=4X$ and $k L=n+r$; the retained entries are $U_r$, then $pHL$. The final triple is not scaled throughout: $u\nmid XL$. Its full gcd is $Xr$ since $(S,L)=r$. The new gcd can be much larger than the starting one. This construction uses the second prime of $s$ to separate a factor of the offset from the independent choice of $n$ at the auxiliary primes.

At $SX$, a resplit into two further multiples of $S$ asks for two unit fractions summing to $k/(pX)$ after removing $S$. Equivalently a divisor of $(pX)^2$ is $-pX\bmod k$, by factoring $(k y-pX)(k z-pX)=(pX)^2$. This is precisely B2, not given by the path.

## 2. A prime root changes the answer: a closed first neighborhood

**Theorem (PROVED, elementary + finite test below).** At **each** of $p=2521,3361$ there is an $M=M(p)$ such that at every sufficiently large **prime** $s\equiv1\pmod M$, no clean I vertex can reach a scaled vertex at $p s^2$, even changing gcd, type and denominators arbitrarily often with any one denominator retained per move. More precisely the union of components meeting scaled triples consists of exactly those triples containing $S X$ for some ordinary solution denominator $X$ at $p$.

This works from **every** clean I vertex, but not from every clean II vertex; see §4. It does not forbid a different choice of $s$. The roots may additionally meet the simultaneous clean-supply conditions of §5. No group action or upper bound on the number of moves is involved. In contrast [z113 HSUPPLY §§10–13](../z113/HSUPPLY.md) uses positive rational pivot orbits and slot/ratio switches, not this fixed integral graph. [z116 REMDESC §§1–3,10–18](../z116/REMDESC.md) controls incidence at chamber levels and lift remainder, not unrestricted resplitting at a multiple. This is not the two-row midpoint rule of [z100 MULTIPLE](../z100/MULTIPLE.md).

**First neighbors.** It suffices to prove the assertion for all sufficiently late terms on every sequence of unbounded primes $s\to1$ profinitely (eventually $s\equiv1$ at every fixed modulus): otherwise take successively larger exceptions modulo $j!$. Fix $p$. There are finitely many ordinary triples by the least-denominator bound and the factorization in §1. Fix any of their denominators $X$, including a possible multiple of $p$, and reduce
$$4/p-1/X=a/b.$$
Every triple containing $S X$ splits $a/(bS)$ by divisors of $b^2 S^2$ for large $s$. The factors are $aD-bS,aE-bS$; take the smaller **$s$-valuation** on the first. If that valuation is two, both $D,E$ are divisible by $S$. Otherwise all possibilities have the form
$$
 m=s^r,\quad r=1,2,\quad d\mid b^2,\quad Q=bm+d,\qquad
 D_s=s^{2-r} Q/a,\quad E_s=S b Q/(a d).                    \tag{1}
$$
Indeed take $aD_s-bS=s^{2-r}d$. Thus a nonscaled first neighbor has two multiples of $S$, ruling out clean I. On any infinite subsequence with the same $X,r,d$, specializing (1) at $s=1$ gives **positive integers** $D,E$ by the phase, and $(X,D,E)$ is an ordinary solution. More generally, if any fixed rational function regular at 1 is integral along this subsequence, its value at 1 is integral: write it as $P/R$ over the integers and use $s\equiv1\bmod |R(1)|$.

We show that for the indicated $p$, a move retaining $D_s$ or $E_s$ on (1) cannot even change the triple, for all sufficiently late $s$. Retaining $S X$ is already allowed within the stated neighborhood. This will give closure; the converse is immediate as every $S X$ in the statement belongs to some scaled solution.

### 2.1 Rigidity on a growing residual

**Lemma (elementary).** Fix positive integers $b,d,\alpha,\beta,C$ with $\alpha d\ne b\beta$. Write $Q=bm+d, A=\alpha m+\beta$, $m=s^r$, $r\in\{1,2\}$. Suppose positive coprime integers $u,v$ satisfy
$$uv\mid C s^2 Q,\qquad A\mid C(u+v).$$
On any sequence of primes $s\to\infty$ with these properties one can pass to a subsequence and exchange $u,v$ to have
$$u/v=c m^j Q^h,\qquad c>0\text{ fixed rational},\quad 0\le j\le 2/r,\quad h\in\{-1,0,1\}$$
with $j$ integral. Also $1+c m^j Q^h=0$ at the rational root $m=-\beta/\alpha$ of $A$.

*Proof.* Write $u=s^i R,v=T$, $0\le i\le2$, $R T H=C Q$ with positive integral $H$ and $s\nmid R T H$ for large $s$. First exclude $r=2,i=1$. If $T/s$ is unbounded take a subsequence tending to infinity. Then $R=o(s)$, so $sR+T\gg s^2$ forces $T\gg s^2$. Now $R,H$ are bounded, so constant on a subsequence. But $sR+C Q/(R H)$ cannot be a multiple of $A/C$ infinitely often: the multiple is bounded and the linear coefficient in $s$ is nonzero.

Thus $T=O(s)$ and $R\gg s$. If $T=o(s)$ on a subsequence, multiply $s R+T$ by $\alpha H T$ and reduce $\alpha Q$ modulo $A$ to obtain
$$A\mid C\big(s C(\alpha d-b\beta)+\alpha H T^2\big).$$
Here $H T^2=C Q T/R=o(s^2)$, so the expression vanishes. This contradicts $s\nmid\alpha H T$. Hence $T\asymp s$, $R\asymp s$, $H$ bounded. On a subsequence $H$ and $(sR+T)/A$ are fixed. Thus $R$ differs from a fixed rational multiple of $s$ by a bounded rational with fixed denominator; fix this difference too. Then $T$ is also affine, contradicting $R T H=C(bs^2+d)$, irreducible up to scalars over the reals.

In all remaining cases $s^i=m^j$. Reducing modulo $A$ after multiplication by $\alpha^j$ gives $A\mid C((-\beta)^j R+\alpha^j T)$. If the linear combination is zero, $R,T$ are fixed by coprimality. Otherwise one is $\gg m$, the other and $H$ are bounded, hence can be fixed. This proves the claimed ratio shape. In these cases $R,T$ are constant or constant multiples of $Q$. Polynomial division in $m$ now gives $A\mid m^j R+T$ in $\mathbb Q[m]$: a bounded-denominator quotient and a proper remainder tending to zero cannot take the required values infinitely often unless the remainder vanishes. Neither $Q$ nor $T$ vanishes at the root. This proves the lemma. ∎

### 2.2 The finite contact test

In (1) put $z=b/d=E/D$ and $t=4X/p>1$. The remaining sum after retaining $D_s$ or $E_s$ respectively is
$$
 \frac{z m+t}{S X(1+z m)},\qquad \frac{1+t z m}{S X(1+z m)}.       \tag{2}
$$
These are of the form $A/(p X S Q)$, with positive integral linear $A$ coprime to $Q$ over $\mathbb Q[m]$. If the new denominators have reduced ratio $u/v$, then $uv$ divides the reduced denominator of (2) and $u+v$ is divisible by its reduced numerator: write the two denominators as $w u,w v$ and use $(uv,u+v)=1$. Cancellation from $A$ in (2) is bounded by a fixed divisor, since $A,Q$ are nonproportional and $A(0)\ne0$. Thus the lemma applies with enlarged fixed $C$.

For $m_0=-t/z$ (role D) or $-1/(t z)$ (role E), the specialized ratio at $s=1$ is forced to be
$$w=-\frac1{m_0^j}\left(\frac{1+z}{1+z m_0}\right)^h.             \tag{3}$$
If $j=0$ exchange the orientation so $h=1$ (a positive constant ratio violates the root condition). Test all $j=1,2$ and $h=-1,0,1$ as well; this includes both $r$. The new two denominators are rational functions determined by the ratio and (2), regular at 1 if $w>0$. By the phase they specialize to positive integers, so $w$ must occur among **all** ordered ratios of the other denominators in ordinary solutions containing $D$ or $E$ respectively. Two options must be removed: in role D, $(j,h)=(0,1)$ is exactly the original $E_s/(S X)$; in role E, $(1,-1)$ is exactly $S X/D_s$. Indeed the monomial powers agree and the root uniquely fixes the constant. These options give no change, not even away from 1.

**Finite check (one author, no external replay).** At $2521,3361$, the complete ordinary lists have respectively $9,15$ unordered solutions; on **all six orderings** and both roles there are zero extra contacts (3). This proves the theorem by subsequence contradiction. The lists are obtained twice by the script: enumerate $p/4<x\le3p/4$, $x\le y\le z$, either by the divisor test of §1 or by direct enumeration up to $y\le2px/(4x-p)$ with the reciprocal remainder checked by division. The ratio filter is a single exact Fraction implementation. The other zero-contact inputs tested were $193,241,577,5569,9601,66529$; $73,409$ each give four extra contacts (an upper test, not a proof of escape). The direct enumeration cross-check is only through $3361$ on this list.

```sh
(ulimit -v 900000; timeout 60 uv run --offline --no-project python -B scripts/z120_mixgcd.py)
```

## 3. Where the obstruction ends

**Across infinitely many multipliers (PROVED, rel. Dirichlet).** Normalize triples by dividing their coordinates by $S$, so they all represent $4/p$ with rational denominator variables. For the two primes of §2 one may choose an infinite set of distinct prime roots, and allow **unlimited** switches retaining a normalized denominator between any of the chosen multiples, with the same closed-neighborhood conclusion. This is an existence result for a selected set, not for all prime roots.

Here are details. In (1), $D_s/S$ is nonintegral and $E_s/S=bQ/(ad)$ grows without bound for every one of finitely many forms (including both $r$). A normalized denominator common to distinct roots must be integral, since its reduced denominator divides both squares. For later use, if $Y>p/4$ is any fixed integer and $4/p-1/Y=A/B$ in lowest terms, a normalized occurrence of $Y$ at a large prime $s'\equiv1\pmod A$ already gives an ordinary solution at $Y$: the divisor of $(B s'^2)^2$ representing $-B s'^2$ modulo $A$ reduces, after removing $s'$-powers, to an actual divisor of $B^2$ representing $-B$. This is a genuine descent for one retained slot; it does not supply that slot.

Choose the next $s$ in §2 so large that all possible $E_s/S$ exceed every ordinary denominator and every normalized value on the earlier finite graphs, and impose the new phase-one conditions just described for all earlier integral $E_{s'}/s'^2$ in their first neighborhoods. Thus none of those growing values can transfer forwards or backwards. Only an ordinary $X$ can transfer, which stays in the union. At each step any fixed finite further phase-one requirements can be included; so can the supply in §5 by taking its size parameter sufficiently large.

**A genuine escape at a different root.** Use $p=2521$, $s=13$, $f=3$, $g=11$, $t=15$, $n=426049$. Start with $A_f$ as in §1 (clean I of gcd 11). The prime-root version of its last two moves works with $r$ there replaced by $f$: take $X=636$, $k=23$, $L=(n+3)/23=18524$, $H=S X/3=35828$. Now $k\mid p s^2+3$ and $(ps)^2\equiv4\pmod k$, so $k\mid3p+4$. Since $12\mid X$, use opposite divisors $3p,4$ of $pX$ to finish. Alternatively $2,159$ are opposite divisors of $X$. This gives two paths with gcds at $n$ equal to
$$11\to4631\to212\to8957\ \text{(I)},\qquad 11\to4631\to212\to338\ \text{(II)}.$$
The script checks the triples, including the two different exits. In the first exit the projected gcd is $53$ and in the second it is $2$. This is not a classification of good roots. In particular at a prime root with no phase restriction, forcing $k\mid n+f$ alone need not force the second congruence.

## 4. Can a clean II start bypass the cut?

**PROVED, elementary + §2.** On the progression of §2, refining $M$ and the threshold if necessary, the gcds of **all** clean II vertices that can reach a scaled vertex are exactly the gcds of ordinary Type II solutions: $\{1,2,11\}$ at $2521$, $\{5,29\}$ at $3361$. Indeed the first neighborhood contains clean II only with $r=2$, $p\mid X$ and $p\mid E_s$ in (1). The specialized triple has the same $p$-divisibility and full gcd on a sufficiently fine phase. For the gcd, $D_s$ is prime to $s$ and hence the gcd divides $X$; impose the congruence at every prime power of $X$ by clearing the fixed denominators. Conversely start with an ordinary II triple $(X,D,E)$ with $p\mid X,E$. In the two-term factorization choose $d=aD-b$, take (1) at $r=2$, and impose the phase making both polynomials integral and preserving the indicated data. Now $s\nmid D_s$ for large $s$ and this is clean II. It touches a scaled triple at $SX$.

**Ratios are different.** The conclusion for clean I is genuinely about retaining a slot. If retaining a ratio instead is allowed, an ordinary Type I solution $(c A,c B,p Z)$ with $(A,B)=1$ gives a clean I lift attached directly by its ray for every sufficiently phased prime $s$. In fact $4c A B-p(A+B)=d=c A B/Z>0$, with $p\nmid d$ and $Z\in\mathbb N$. Put $c_s=(n(A+B)+d)/(4AB)$; the triple $(c_s A,c_s B,n c_s A B/d)$ has the claimed property by specialization and $p,s\nmid dAB$ for large $s$. Here $d$ is integral by its first expression. This uses a known target in reverse; it does not prove a successful ray from a prescribed Liu launch.

## 5. A single smallest denominator with simultaneous exact gcds

**Theorem.** Fix an auxiliary modulus $M\ge1$. Let $G$ be sufficiently large in terms of $M$, $h=4$ and $p\equiv1\pmod4$ prime. Some prime $s\ne p$, $s\equiv1\pmod M$, and prime offset $f$ give $n=p s^2$, $U=(n+f)/h$ with the following simultaneous properties. Use $\chi=(\cdot/p)$.

* For **every** $1\le g\le G$ with $\chi(g)=-1$ there is a clean I triple of **full gcd $g$** at $n$ with **unique smallest denominator $U$**.
* At the same $U$, for every $1\le g\le G$ with $\chi(g)=-\chi(f)$ there is a clean II triple with full gcd $g$. If $p\le\exp G$, one may prescribe $\chi(f)=+1$ (or $-1$), in particular getting **both types at every eligible I gcd**. Without such a prescription the sign is an output, not a choice.
* One may take $\log s\ll G\log G$, $\log f\asymp G$ (PROVED rel. Linnik, PNT, multiplicative large sieve); or $\log s\ll G$, $\log f\asymp G/\log G$ (PROVED rel. the same inputs and Dirichlet GRH; Lean checks reported in [z84 LIT_SCOUT §2](../z84/LIT_SCOUT.md), unrefereed; deduction here not formalized). The constants are absolute. For fixed $p$ the latter order $G\gg\log n$ is optimal up to constants: $U<n$ is divisible by every prime $g\le G$ with $\chi(g)=-1$, whose log sum is $\sim G/2$ by fixed-modulus PNT.
* The theorem also holds with $h=8$ at each of $p=11,17,131,241$. The assertion is at the multiple, not at these actual failures of $8/p$.

So at $2521,3361$ one may have these entire sets at once with **no** scaled vertex in the component of $U$: choose $M$ by §2 and positive sign, with $G$ sufficiently large. Even an arbitrary specified finite list of eligible gcds repeated in **both** types on a single slot does not avoid the cut. In contrast the more sparsely populated successful Type II components of §4 do contain scaled vertices. This is a fixed-input obstruction to a method and a supply theorem on square multiples, not a new almost-all assertion at the original primes. Compare Liu II §§6.2–3 for one gcd at a multiple with a polynomial size bound in that gcd, or many gcds at almost every original prime; his single-gcd size bound is not replaced by this simultaneous one.

### 5.1 The exact test and the cost of the multiplier

Let $L$ be the lcm of all $p$-units up to $G$. Choose a large prime $f$ prime to $p$, $f\equiv-p\pmod8$, so that
$$p s^2\equiv-f\pmod{hL},\qquad s\equiv1\pmod M             \tag{4}$$
has a unit solution for $s$. We shall also have $s\ne f$ and $n>f$. This implies $g\mid U$ for the gcds requested. For $g\mid L$, reciprocity gives $(g/f)=\chi(g)$: at odd primes $l\mid L$, $(f/l)=(-p/l)$ by (4), and $p,f$ are opposite modulo four; at 2 use the offset class. Also $(-h/f)=-1$ for every case stated, including $h=8$ at $p\equiv3\pmod8$ where $f\equiv5\pmod8$.

Use a squarefree product $P$ of primes $l>G$, prime to $p f$, satisfying
$$(-p f/l)=1,\qquad \{A\bmod f:A\mid P\}\text{ covers } (\mathbb Z/f)^*/\{\pm1\}.          \tag{5}$$
Require $l\parallel U$ for each such $l$ by solving $p s^2=-f\bmod l$ and avoiding the unique lift modulo $l^2$ where the zero persists. These are simultaneous by CRT, disjoint from (4). Then **every** $A\mid P$ gives $(A,U/(g A))=1$. At I choose $A$ by (5) with
$$h g A^2\equiv-1\pmod f,$$
possible precisely for $\chi(g)=-1$. Put $C=U/(g A)$, $B=(nA+C)/f$. This last quotient is integral by multiplying the numerator by $h g A$ and using $h U=n+f$. The triple is $(U,g B C,n g A B)$. In fact $h g A B C=n(A+B)+C$, $(C,B)=(A,B)=1$ by $f B=nA+C$ and $(A,C)=(n,U)=1$, and $B$ is a unit at $n$. Thus it is clean with exact gcd. At II choose $A$ with
$$A^2\equiv-U/g\pmod f,$$
possible for the stated sign since $(p/f)=\chi(f)$. Put $B=U/(gA)$, $c=(A+B)/f$ integral. The triple $(U,n g A c,n g B c)$ is clean of exact gcd $g$ since $(A,B)=(AB,c)=1$. Both formulas follow by addition; the remaining reciprocal sum $f/(n U)<1/U$ proves unique leastness.

Only $O(\log f)$ primes of size $G^{O(1)}$ will be used in (5). By Linnik applied to the combined unit progression the cost is
$$\log s\ll \log M +\log(h L) + (\log f)\log G + \log f.$$
Indeed one may include $s\equiv1\pmod{f^2}$ to ensure $s>f$, and exclude $s=p$ by requiring $s\equiv1\pmod p$ when $p\le e^G$. For larger $p$ one must still avoid equality: whenever $p$ does not divide the combined modulus, take a fresh small odd prime not dividing it (one exists of size $O(\log(2h M L f P))$ by the Chebyshev bounds, enlarging the absolute constant) and choose a unit class different from $p$ there. When $p$ divides the modulus no exclusion is needed. The bound $\log L\ll G$ is elementary from Chebyshev. If $G$ increases, $s>f$ makes the primes unbounded.

### 5.2 Choosing the offset

Write $H=G$ for the first bound, $H=G/\log G$ for the GRH bound. In either case we get at least $\exp(c H)$ distinct candidates for $f$ with $\log f\asymp H$, for absolute constants, **before** imposing (5).

* Without GRH take $f\equiv-p\pmod{8L}$. This makes $s=1$ legal in (4). If $p\le e^G$ pin $f$ also to one unit class of the required sign at $p$. For multiplicity append all unit classes one at a time at a prime in $(e^{3G},2e^{3G}]$ different from $p$. Linnik gives distinct primes with log $O(G)$; discard all below $e^G$.
* On Dirichlet GRH take $f\equiv-p$ modulo the full $2$-part of $8L$ and the primary parts of $L$ for all odd primes dividing $M$. This auxiliary modulus $D$ has $\log D=O_M(\log G)=o(H)$. For every other odd prime $l\mid L$ impose $(-pf/l)=+1$. The root for $s$ lifts to the full $l$-part since $l$ is odd and the root is a unit; on the $D$-part take $s\equiv1$. Thus (4) is soluble. When $p\le e^G$ impose the one additional Legendre condition at $p$ if requested. Counting primes $f\in(Y,2Y]$, $Y=\exp(C H)$, gives
$$\frac{\operatorname{Li}(2Y)-\operatorname{Li}(Y)}{\varphi(D)2^j}+O(\sqrt{Y}\log^2(YQ_0)),$$
where $j\le\pi(G)+1$ counts these independent signs and $Q_0$ is $D$ times the product of their moduli, of log $O(G)$ (no $p$ in $Q_0$ when $p>e^G$). Indeed expansion into Dirichlet characters has coefficient $\ell^1$ norm one, and only the all-principal product is principal. Apply the standard GRH prime number theorem for Dirichlet characters, including imprimitive ones. Omit $f=p$ if necessary. Since $\pi(G)\sim H$, a sufficiently large absolute $C$ gives the assertion.

### 5.3 Paying for all gcds with one set of prime divisors

This adapts the ordered-product large sieve of [z81 CAP_ZERO §1](../z81/CAP_ZERO.md); here the aim is simultaneous unitary divisors at *one* denominator and the primes must split in a field depending on the selected offset.

Let $\log V=C_1 H$ with $C_1$ fixed large enough to dominate all the candidates. There are $\ge V^\delta$ candidates for an absolute $\delta>0$. Use the primes $l\in(Z,2Z]$ except $p$, $Z=G^B$, $B$ a sufficiently large absolute constant chosen **after** $\delta$. Write $N\asymp Z/\log Z$ for their number. With either weights $a_l=1$ or $a_l=\chi(l)$, at most $V^{2/B+o(1)}$ primitive characters $\xi$ of conductor $\le V$ have
$$\left|\sum_l a_l\xi(l)\right|>N/10.$$
Indeed take $j=\lfloor 2\log V/\log(2Z)\rfloor$. The coefficients in the $j$-th power are supported up to $V^2$ with sum of squares at most $j! N^j$ by unique factorization. The classical primitive multiplicative large sieve and Markov bound the count by $O(V^2(100 j/N)^j)$, giving the stated exponent since $\log j=(1+o(1))\log G$. We use it for the two fixed lists of weights at this $p$, not by averaging over $p$.

Take $2/B<\delta$ and $B>4$. Choose a candidate prime $f$ outside all bad conductors, also larger than $2Z$. The splitting test is exactly $\chi(l)(l/f)=+1$ by reciprocity. Thus there are $\ge.45 N$ split primes in the list. At any nonprincipal **even** character $\xi\bmod f$, the sum over the split list is
$$\tfrac12\sum_l \xi(l)+\tfrac12\sum_l\chi(l)\xi(l)(l/f).$$
Both characters modulo $f$ used here are nonprincipal when $f\equiv3\pmod4$, so the absolute value is $\le.1N$. The only other case is fixed $p=11,131$ in the eight controls with $f\equiv1\pmod4$; when $\xi=(\cdot/f)$ use $\sum_l\chi(l)=o(N)$ by fixed-AP PNT. Thus all these normalized averages have absolute value $<1/4$ for large $G$.

Draw $J=\lceil20\log f\rceil$ primes independently from the split list. For each nontrivial character of the sign quotient the expectation of the absolute value of the Fourier coefficient of the uniform random subset product of this sample is at most $(5/8)^{J/2}$: use $|(1+\xi(l))/2|^2=(1+\Re\xi(l))/2$, Cauchy and independence. Summed over the characters this is $o(1)$. Also the probability of a repetition is $O(J^2/N)=o(1)$. Hence some distinct sample has the sum of absolute nontrivial coefficients $<1$. Fourier inversion gives every sign class, proving (5). Taking actual primes in $U$ to valuation one was crucial: repeated usage in a generated subgroup would not prove the full gcd condition. ∎
