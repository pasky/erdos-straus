# SYZYGY — two opposite owners already at the bottom

## §0

Result: For each fixed $\epsilon>0$, at least $P^{1-\epsilon}$ ★-soluble primes $p\equiv1\pmod{840}$ per sufficiently large dyad $(P,2P]$ have a pair of cost-2 rows (5) from opposite negative owners. They form a whole component through cost $p^{c(\epsilon)}$, $c(\epsilon)>0$, in the §1 row graph (at most one non-unit fraction; adjacency by any common denominator or common level). The least ceiling for escape to payment is in $(p^{c(\epsilon)},2E-4]$, where $2E-4\asymp p^{\theta\lambda}$ (§§4,10). Separately §2 gives joint price rigidity at a prescribed prime.

Label: PROVED (algebra elementary; §§4–9 relative to fixed-AP PNT, Bombieri–Vinogradov, Mertens, the fundamental lemma of sieve theory, Montgomery's Dirichlet zero-density estimate, the smooth explicit formula and elementary quadratic norm counting, as specified below). The optional §2 asymptotic comparisons use Burgess or Dirichlet GRH as indicated. CERTIFIED: §1 neighborhoods and exact escape ceiling at 180289 (`scripts/z126_syzygy.py`, independent Opus A enumeration, and Opus C's alternative algorithm with the §1 replay correction).

Scope: A trap for **selected** starts. It is at the global price floor among pairs with **neither** side paid (both costs 2), not asserted at a global minimum including payments. Not an obstruction to a jump changing all denominators and levels. No ES proof or disproof.

Review: cross-model, three internal Opus reviews of `134c727ee`, all ACCEPT-WITH-FIXES. [A](../../data/z126/xreview/REVIEW_SYZYGY_OPUS.md) `abfb115e2`: §§1–11, including §2 and its comparisons, §4 parameter and argument audit, and independent coprime-split enumeration. [B](../../data/z126/xreview/REVIEW_SYZYGY_OPUSB.md) `0bce2c0f5`: §§6–8 line by line plus the §3–5 inputs used there, including the progression estimate and (6). [C](../../data/z126/xreview/REVIEW_SYZYGY_OPUSC.md) `8a71677c4`: §9, assembly, §10, §11 refit algebra, independent enumeration via $(mX-N)(mY-hN)=hN^2$, and the §1 and §10 escape at 180289. All ran the lane script. A independently checked both neighborhoods (7681 through 2, 180289 through 10); C independently checked 7681 and most of 180289, with both replayed exactly by the author after correcting C's candidate generation (§1). The reviews cover the proof relative to the stated inputs, not fresh audits of the cited analytic theorems, numerical verification at the asymptotic scales, external priority or the post-review edits. A F1–6, B F1–6 and C's required fixes addressed here.

Triage: BARRIER-SCOPED (owner resets); §2 elementary reduction

STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|The two negative unit signs used in the theorem are unavailable at a square. No assertion about scaled triples.|
|F2 C-even / numerator 8|The pivot equation and the two inverse prices use 4, not 8. In fact the two paid ordinary slots and the paid $p$-slot are odd in the construction. No supply at 8/131 or 8/241.|
|F3 composites|Three faces use a prime input; the constructed primes are soluble. No claim about strict types at 4545.|
|F4 restricted zeros|Neither the ★ line, $II_1$ nor any gcd is being asserted universal. At 3361 general II holds, $II_1$ fails. No comparison of global odd, symmetric or specified-center winding minima is used.|

**Screen.** For the positive attempt at fixed $p$ the class condition is the divisibility in (1), at the actual integer, not its quadratic layer. §2 does not force the divisor. No fixed-menu, local-global, signed-denominator, average-to-pointwise, bounded-defect-to-payment or word-reachability inference. The sieves vary $p$ only to exhibit a counterexample to a method. Compare [WILD2 §§6–11](../z122/WILD2.md) (designed drops, diverging costs), [REM §7](../z121/REM.md), [PIVOT §§5,7](../z121/PIVOT.md), [FREEDOM §2](../z122/FREEDOM.md) (a rebound can buy a supplied terminal), [MINIMUM §§1–5](../z122/MINIMUM.md) (a different height sublevel of deep donors, with ordinary pivot tests), and [WILD3 §§1–3](../z122/WILD3.md) (dyadic transport). Here the low-cost states include **all** positive rows with two paid slots, not just owners, and we must exclude chains of *other unpaid* rows before the terminal. The powers in the proof are very small; no practical onset is intended.

## 1. The test

Let $p\equiv1\pmod4$ be prime. A row of cost $h$ is
$$
 \frac4p=\frac1X+\frac1Y+\frac hC,\qquad (h,C)=1
$$
with all entries positive integers, ignoring permutations. $X,Y$ are paid slots; at $h=1$ all three are paid. We keep **reduced** denominators, including $C$. The **level** of a term $j/Z$ is the reduced numerator of $4/p-j/Z$. A paid level comes from a paid term ($j=1$). Two rows are adjacent if they have **any denominator in common**, **or any level in common**, even from an unpaid term or changing roles. No other restrictions on a step. Work in the subgraph $h\le H$.

For $m<p$, $m\equiv3\pmod4$, the three ways to have paid level $m$ and the remaining budget $N$, with remainder $m/N$, are

|paid slot|$N$|
|---|---|
|$X_m=(p+m)/4$|$p X_m$|
|$p C_m=p(m+1)/4$|$p C_m$|
|$p Y_m=p(pm+1)/4$|$Y_m$|

Indeed distinguish a $p$-unit, a $p$-multiple, and further cancellation by $p$ in the second case, as in [LIULIFT §5](../z120/LIULIFT.md). For **any** reduced remainder $m/N$, write the two other denominators as $d x,d y$ in order, $(x,y)=1$. Necessarily
$$
 xy\mid N,\qquad m\mid h x+y,\qquad d=\frac{N}{xy}\frac{h x+y}{m}.\tag{1}
$$
This uses $(h,dy)=1$, so $(h x+y,xy)=1$. Conversely check the reduction of $h/(dy)$ after (1). In particular $y/x=-h\bmod m$ is a signed product of prime powers of $N$, with each exponent between minus and plus the available valuation. The signed exponents determine the coprime $x,y$ uniquely; the reciprocals themselves are all positive.

**Theorem.** For every fixed $\epsilon>0$ there is $c=c(\epsilon)>0$ such that for all sufficiently large $P$ at least $P^{1-\epsilon}$ primes $P<p\le2P$, $p\equiv1\pmod{840}$, have ★ and a component of exactly two rows in $h\le p^c$. They have cost 2. They come from opposite owners $0<u,v<p$ with $4uv=pk+1$, $\chi_p(u)=\chi_p(v)=-1$, and the two ceilings $s=\lceil p/(4u)\rceil,t=\lceil p/(4v)\rceil$ of WILD2 §7. Their paid pairs are
$$
 (us,p u v),\qquad(vt,p u v).
$$
The three paid levels $E=4us-p,k,W=4vt-p$ are distinct, tend to infinity, and are below $p$. No ordinary payment occurs at **any** of their nine faces. Thus the component cannot pay even with any number of steps and a power-sized uphill allowance. The theorem concerns the values of the costs, not the number of earlier drops, nor do we assume a pair with both costs one is necessary for ES.

**Unpaid levels.** If the subtracted term is instead $j/Z$ in lowest terms with $1\le j<p$, the three possibilities for $(Z,N)$ at level $m$ are
$$
 (D,pD),\quad (p D',p D'),\quad (p D'',D''),\qquad
 D=(m+jp)/4,\quad D'=(m+j)/4,\quad D''=(pm+j)/4.                \tag{1a}
$$
This is the same cancellation, valid also for $m>p$; discard inadmissible cases. Indeed when $p\mid Z$ one first cancels $p$, and $4(Z/p)-j$ is prime to $Z/p$. Thus $j\equiv-m\bmod4$ and $(j,m)=(j,4)$ since $j<p$. At $j>1$ the remaining two terms are paid, so use (1) with coefficient 1. We check all denominators and all **paid-to-paid** level moves in §§6–8, and the extra level moves in §9.

**Small illustrations (not the asymptotic construction).** At $7681$, $(u,v,s,t)=(153,2849,13,1)$, both costs are 2 and all nine ordinary faces miss, but three more rows of cost 2 are adjacent to the pair. This prime has II, e.g. [DELETE §6](../z124/DELETE.md). At $180289\equiv529\bmod840$, $(u,v,s,t)=(7241,10227,7,5)$ give
$$
 \frac1{13351068781323}+\frac1{50687}+\frac2{813777}
 =\frac4{180289}=\frac1{13351068781323}+\frac1{51135}+\frac2{760305}.
$$
These are a whole component through $H=9$. At 10 they have one new neighbor using $1/40754223419+10/450723$ after the common unit slot. Its unpaid level is 2. At this level switch to
$$
 \frac2{90145}+\frac1{8126571750}+\frac1{133193772203250}.
$$
Keep the last term and replace the first two by $1/738779250+1/45075$. Thus **10 is the exact least cost ceiling for escape to payment** here. Replay `ulimit -v 500000; timeout 12 uv run --offline --no-project python -B scripts/z126_syzygy.py`. It tries every retained denominator and every (1a) for all five levels, trial-divides the budgets in (1), and checks reduction and the rational identity.

**Replay correction to review C, Appendix A.** The appendix's `/4` uses floating point. At 180289, on the inverse face of (1a) for $m=2680642,2894530$ it rounds the integer $Z=p(pm+j)/4$ incorrectly for $j=2,6,10$. Three of those six candidates pass $(j,Z)=1$: $(2680642,2),(2680642,10),(2894530,2)$. The lane script uses exact division. I also reran C's independent divisor algorithm on both examples with just these two candidate-generation lines substituted for the `for Z in [...]` loop and its body:

```python
for Z in [m+j*p, p*(m+j), p*(p*m+j)]:
    if Z % 4 == 0: Zs.add(Z//4)
```

The full output agrees: three extra rows of cost 2 at 7681 and just the displayed extra row of cost 10 at 180289.

## 2. A joint bound before building the trap

Fix a prime $p\equiv1\pmod{24}$ (in particular any prime in the Mordell hard classes 𝔐 of [STATUS](../../STATUS.md)) and any such negative opposite owners with their ceilings, allowing levels above $p$ here. Write
$$
 A=ks-v,\quad B=kt-u,\quad L=(4AB-1)/k,\quad J=(p-L)/4,
 \qquad S=st,\quad \alpha=tA,\quad\beta=sB.
$$
Then $0<A,B<k$: for instance $v/k=p/(4u)+1/(4uk)$ and $k\equiv3\bmod4$. Direct expansion gives
$$
 L=p+4kS-4us-4vt>0,\quad J=us-\alpha=vt-\beta=kS-\alpha-\beta,
 \qquad 4\alpha\beta=S(kL+1).
$$
The unpaid fractions are $A/(usv),B/(vtu)$. Their reduced numerators are
$$
 r=\alpha/(\alpha,SJ),\qquad r'=\beta/(\beta,SJ).                 \tag{2}
$$
Indeed $(A,usv)=(A,us^2)=(A,sJ)$ since $v\equiv ks\bmod A$ and $(A,k)=1$, and similarly for $B$. In particular re-splittings keeping $us,vt,S$ cannot improve either price.

**Joint rigidity.** Put $D=rr'S^3$. Then $J\ne0$ and $p\ll D^5$. More precisely $J<0$ implies $S\le3$ and $D>p/2$. For $J>0$ there is a positive integer $z$ with $zL<4D$ for which, writing $F=4D-zL$,
$$
 (F\alpha-DL)(F\beta-DL)=D^2 L^2+D S F,\qquad p=L+4z\alpha\beta/D. \tag{3}
$$
Both factors are positive integers. Thus a bounded two-price and ceiling search has a finite list **independent of the input**, unlike a bound on just one price.

Indeed $(\alpha,\beta,J)\mid S$ by $4\alpha\beta=L(J+\alpha+\beta)+S$, so $(\alpha,\beta,SJ)\mid S^2$. The product $(\alpha,SJ)(\beta,SJ)$ therefore divides $S^3 J$ (take lcm times gcd), giving $z=DJ/(\alpha\beta)$ integral. At negative $J$, $S k L<4\alpha\beta\le4D|J|<D L$ and $S k=us+vt-J>p/2$. At $J\le0$, $kS\le\alpha+\beta<k(t+s)$ forces, say, $t=1$. Then $us\le A<k<4u$, giving $s\le3$. At $J=0$, $A=us,B=v/s$ so $A\mid uv$. For every divisor of $uv$, its Jacobi sign at $k$ equals its Legendre sign at $p$ by $pk\equiv-1\bmod4uv$ and reciprocity (including 2). But $(A/k)=(-v/k)=+1$, while $\chi_p(us)=-1$ since $s\le3$ and $\chi_p(2)=\chi_p(3)=1$ by $p\equiv1\pmod{24}$, impossible. Merely requiring $p\equiv1\pmod4$ fails here: $p=37,u=8,v=22,k=19,s=2,t=1$ has $J=0$ (review A). In contrast a bound on just one price at bounded ceilings allows infinitely many inputs: at primes $p\equiv1\bmod840$, $p\equiv-1\bmod11$ (Dirichlet), $u=(p+11)/4,v=(p+1)/11$ give $s=1,t=3,A=1$ and negative signs for large $p$.

At positive $J$, substitution gives $F\alpha\beta=D[L(\alpha+\beta)+S]$, hence (3). For $1\le L<4D$, the right side of the factorization is $\ll D^2 L^2+D S F$. Bounding the sum of its two factors by one plus their product gives $\alpha\beta\ll D^3 L^3$ since $F\ge1,S\le D$; now $z/D<4/L$ proves the claim.

For example at the **global minimum of the product** $rr'$ over negative owners, $rr'<16q^2$ by taking $u=q$, the least nonresidue ($k<4q$). Thus $J<0$ cannot occur for $p>864q^2$, in particular at large $p$ by Burgess. At every such optimizer one needs $st\gg p^{1/15}q^{-2/3}$, hence $st\gg p^{1/15}/(\log p)^{4/3}$ relative to Dirichlet GRH (least nonresidue inputs and unrefereed Lean status as in [WILD2 §8](../z122/WILD2.md)). The trap below is not asserted minimal for this product. A descent to a global optimizer still needs to handle large ceilings; (3) alone does not do it.

## 3. Arithmetic plan for the isolation theorem

Hereafter letters restart except $u,v,s,t,E,k,W,A,B,L$. We will choose a prime $a\equiv3\pmod8$, set $E=5a+36$, $L=8a-E=3a-36$, and choose a much larger prime $\mu$ giving integers
$$
 u=a\mu,\qquad k=(8a^2\mu+1)/E,\qquad b=(k-u)/2=(aL\mu+1)/(2E).
$$
Thus $kE=8au+1$, $kL=16ab-1$, $u/k\to5/8$, $k/b\to16/3$. We arrange $b$ odd, rough and squarefree, $k\equiv3\bmod8$, and $(k,E)=1$. At our final prime put
$$
 s=(p+E)/(4u),\quad T=(pk+1)/(4ub),\quad v=bT,\quad t=1,\quad
 W=4v-p=(2b p+1)/u.                                                \tag{4}
$$
We make $s,T$ odd and integral. Both ceilings are correct since $E<4u$ and $v/p\to2/5$, so $W/p\to3/5$. We have $A=2a,B=2b$; the exact rows are
$$
 \frac4p=\frac1{us}+\frac1{puv}+\frac2{\mu s v}
       =\frac1v+\frac1{puv}+\frac2{uT}.                             \tag{5}
$$
Both last denominators are odd. Also $\chi_p(a)=(-E/a)=(-36/a)=-1$ and $\chi_p(\mu)=(-E/\mu)=(\mu/E)=(-2/E)=1$ since $8a^2\mu\equiv-1\bmod E$ and $E\equiv3\bmod8$. This proves both signs. The key distinction from a planted common gcd is that $a$ and $b$ pay every factor **but one copy of 2** on opposite sides. We will make these the only rows at all five levels through a growing budget.

## 4. Scales and a progression with protected large factors

Choose a sufficiently small fixed $0<\eta<10^{-3}$ so the lower fundamental lemma for dimension at most four gives at least half the density product in both applications. Both have prime cutoff $M^\eta$: the §5 sieve on $\mu$ has level $M^{1/8}$, and the §6 sieve on $p$ has level $M$ (logarithmic level-to-cutoff ratios $1/(8\eta)$ and $1/\eta$ respectively). Take
$$
 \lambda=\eta/10,\quad \delta=\lambda/10^5,\quad \theta=\min(\delta/1000,\epsilon/10),
 \quad M=P^\theta,\quad M^\lambda<a\le2M^\lambda,\quad M<\mu\le2M,
 \quad H=\lfloor a^{1/10}\rfloor .
$$
It suffices to take $c=\theta\lambda/12$, since then $p^c\le H$ in the dyad for large $P$. We describe the only use of a zero-density theorem. List the primitive nonprincipal characters through conductor $M^8$ having a nontrivial zero with real part at least $1-\delta$ and ordinate of magnitude at most $M^{30}$. Ban every prime factor of their conductors. There are $\ll M^{\lambda/10}$ banned primes: Montgomery's bound $(Q^2 U)^{3\delta}\log^9(2QU)$ with $Q=M^8,U=M^{30}$ gives $M^{138\delta}\log^{10} M$ up to a constant after allowing $O(\log M)$ prime factors per conductor; compare [z79 WILD_ES §§2,9.3](../z79/WILD_ES.md) for precise input and reference. Only **large** factors of an imposed modulus will have to avoid the list.

**Progression estimate.** Suppose $V\le M^6$ is prime to 840 and has no banned prime factor. For squarefree $d\le M$ coprime to $840V$, on any unit class modulo $840Vd$ the smooth count of primes in $(P,2P]$ equals the smooth count in its projected class modulo $840d$ divided by $\varphi(V)$, up to $O(P M^{-20})$. Use a fixed nonnegative smooth bump supported in $(1,2)$, bounded by one, of positive integral, evaluated at $p/P$, with weight $\log p$.

Indeed in character orthogonality the characters trivial on $V$ give precisely that first term (all primes being counted exceed the moduli). Every other character has a primitive inducer with a prime of $V$ in its conductor. For that inducer the smooth explicit formula gives the stated error: up to height $M^{30}$ bound by $O(P^{1-\delta} M^{30}\log M)$ via the ordinary zero count and bounded Mellin transform; above, rapid Mellin decay gives $O(P M^{-25})$. Prime powers and elementary terms cost $O(\sqrt P\log^2 P)$; for the prime sum induction of a character changes nothing. This is the twist-pruning argument of z79 applied to the **extra** modulus only; no uniform PNT in unpruned growing progressions is needed. The projection leaves Bombieri–Vinogradov available on $840d$.

In both sieve applications we use BV with arbitrary log saving for a maximum reduced-class discrepancy summed through moduli $\le U^{1/4}$, on $(U,2U]$, also with a smooth weight by partial summation. A fixed divisor power as weight is harmless by Cauchy–Schwarz, the trivial bound $O(U\log^2 U/n)$ per modulus $n$ here and logarithmic divisor moments. All local sieve densities below are at most $4/(\ell-1)$ for primes $\ell>7$, so the usual dimension-four product condition holds uniformly by Mertens.

## 5. Choosing the two paid factors

Take $a$ among primes in the indicated dyad with $a\equiv3\bmod8$ and $a\equiv2\bmod105$, excluding banned primes. Thus $E\equiv1,1,4$ modulo $3,5,7$ respectively and $E\equiv3\bmod8$. By the fixed-AP PNT we retain $\gg M^\lambda/\log M$ primes. Prescribe $\mu$ in one reduced class modulo $840 E$ making $k$ integral, $\mu\equiv3\bmod4$, and $b$ a unit and $k\not\equiv-1$ modulo $3,5,7$. At 3 take $\mu\equiv1$, giving $k\equiv0$; at 5 and 7 each test removes at most one unit class. This also makes $k\equiv3\bmod8$ and $b$ odd.

Sieve $b$ free of primes through $M^\eta$ and require $(E,k)=1$. At $\ell>7$ outside $E$ the $b$-exclusion costs at most $1/(\ell-1)$ since $2Eb=a L\mu+1$. At $\ell\mid E$ both $b,k$ are nonconstant affine forms of the progression index modulo $\ell$, so exclude at most two of $\ell$ lifts. Here $(E,aL)=1$. All these primes of $E$ are below cutoff. At sieve divisor $d\le M^{1/8}$ the progression modulus is $840 E d$, with at most $2^{\omega(d)}$ classes. Summed over the varying $a$, the same modulus occurs at most divisor-many times since $E$ determines $a$. Thus BV at $M$ absorbs the total error with an arbitrary log saving. The unsieved progression main terms times the local products sum to $\gg M/(\log M)^6$ by the prime count for $a$, Mertens and $E\asymp M^\lambda$. Consequently for some retained $a$ there are $\ge M^{1-\lambda-o(1)}$ choices of $\mu$ (removing prime log weights if used).

We can insist $b$ squarefree by deleting $O(M^{1-\eta}+\sqrt{a M})$ candidates (sum $O(M/\ell^2+1)$ for the squares above cutoff). We also avoid banned primes in $b,\mu$, losing $O(M^{\lambda/10}(M^{1-\eta}+1))$. Indeed each possible large prime of $b$ fixes at most one class of $\mu$ and primes below cutoff have already been removed there. In particular $a,\mu,b$ are pairwise coprime, $b$ has $O_\eta(1)$ prime factors, and $(k,u b)=1$ by $kE=8au+1, k=u+2b$.

**One moving-modulus exclusion before $p$.** We need the following uniqueness at $k$. Give $a,\mu$, the primes of $b$ and a formal letter $T\equiv(4ub)^{-1}\bmod k$ digits in $\{-1,0,1\}$. The only products $-h\bmod k$ for $1\le h\le H$ are
$$
 h=2,\qquad u/b,\quad bT/a.                                       \tag{6}
$$
These are statements about the **digits**, not just the value.

For one common digit on $b$ use
$$
 \mu\equiv-1/(8a^2),\qquad b\equiv1/(16a),\qquad T\equiv-32 a^2\pmod k.
$$
For digits $e,m_0,n,i$ in order the product is $(-1)^{m_0+i}2^{-3m_0-4n+5i}a^{e-2m_0-n+2i}$. Its comparison with $-h$ is an equality over the rationals if true modulo $k$: after clearing denominators the absolute difference is at most $2^{12}a^6(H+1)<k$ for large $M$ since $k\asymp aM$, $a\asymp M^\lambda$. Since $a$ is prime above $H$, its exponent vanishes. The odd $m_0+i$ cases left have dyadic exponent $\pm1$, and the positive exponent gives exactly (6).

If the digits on $b$ are not constant, remove their heaviest group by product using the displayed residue of $b$. The other two group products have product $\le b^{2/3}$, at least one nontrivial, with nonzero exponent differences of magnitude at most two. The resulting comparison cannot be an identity over the rationals: the groups are coprime, with primes $>M^\eta>H,a$. For each pair of group products, $h$ and the bounded digit data, $k$ must divide a nonzero integer of polynomial size in $M$, hence has $M^{o(1)}$ choices. It determines $\mu$. Thus deleting $O(H (a M)^{2/3} M^{o(1)})$ further candidates suffices, less than the supply. Fix one surviving $\mu$.

## 6. The four moving inventories at the two smaller levels

**Notation for §§6–10.** The $D,F,z$ of §2 are local to that lemma. In §§6–8, $D$ denotes a cofactor after removing $xy$ (not the denominator gcd $d$ of (1)), and $F,G$ are local coefficients. In §9, $D,D',D''$ are the slots in (1a) before any outside $p$ factor, and $D_0$ is a cofactor. Throughout, $m$ denotes a level and $j$ the numerator on a retained denominator or level; $\iota$ below is the net $p$-exponent and $m_0$ the digit on $\mu$. In §10, $z$ is a divisor and $M_0=(p+1)/2$ is unrelated to the sieve scale $M$.

Take an unbanned prime $4k<f<8k$, $f\equiv-1\bmod4$, by the fixed-AP PNT. Require $p\equiv1\bmod840$, $p\equiv-1\bmod f$. This gives ★: $p=4dy-1-y$ with $d=(f+1)/4$, $y=(p+1)/f$. Also $f$ divides none of $p+E,p+k,pE+1,pk+1$.

Prescribe $p\equiv-E\bmod u$ and $p\equiv L\bmod b$. In
$$
 X_E=a\mu s,\qquad Y_k=a\mu b T,\qquad X_k,\qquad Y_E               \tag{7}
$$
the parts supported on $u b$ can be forced to be exactly the displayed $a\mu,a\mu b,1,1$. Indeed $E k\equiv1\bmod u$, $k L\equiv-1\bmod b$. At primes of $u$ the other two sides are units since $(E^2-1,u)=1$ ($E\equiv36\bmod a$ and $\mu>E^2$). At primes of $b$, the other three sides are units since $L+E=8a$, $L^2-1$, $LE+1$ have no such prime by size. At each prime of $u b$ avoid at most two lifts of $p$ modulo its square. All four numbers in (7) are odd and units at $3,5,7$ by §5. This fixes a reduced progression modulo $840V$, $V=u^2 b^2 f<M^6$.

In this progression sieve the tails $s,T,X_k,Y_E$ free of primes through $M^\eta$. For $\ell\nmid840V$ at most four reduced classes are excluded; coincidences are harmless. At $d\le M$ use §4 on the $\le4^{\omega(d)}$ classes: the errors $O(P M^{-20})$ sum to $O(P M^{-18})$. The projected BV errors, divided by $\varphi(V)$, cost $\ll_\nu P/(\varphi(V)\log^\nu P)$ for any fixed $\nu>0$. The lower fundamental lemma therefore gives at least
$$
 \gg \frac{P}{V\log^5 P}                                             \tag{8}
$$
primes, after removing weights. Discard nonsquarefree tails at negligible cost by summing $O(P/(V\ell^2)+1)$ up to $\ell\ll\sqrt{kP}$ above cutoff (a prime dividing a leading coefficient cannot divide its primitive numerator). All tail primes are outside $840V$. The implied constants may depend on the fixed small exponents, never on $P$.

**Eliminating variable digits.** In (1) at $m=E,k$, use arbitrary digits for the small parts in (7), the tail primes and the extra $p$ where present. We may insist that every successful ratio $y/x=-h$, $1\le h\le H$, uses just one common digit on the tail. Here the modulus can grow, and we have not fixed $p\bmod m$.

Indeed, if not, eliminate the heaviest of the three digit groups using the total tail residue ($X_m\equiv p/4$, $Y_m\equiv1/4$, dividing out its small part). The remaining two groups have product $v_0\ll(kP)^{2/3}$, are coprime, and at least one is nontrivial. Given $v_0$ with its grouping, that divisor of the tail fixes a class of $p\bmod v_0$; $(v_0,840V m)=1$ since the relevant side is a unit modulo $m$. The test has the form
$$
 p^\iota c_0 D_1^{i_1}D_2^{i_2}=-h\pmod m,
 \qquad |\iota|\le2,\quad 1\le |i_1|,|i_2|\le2.
$$
Here $D_1 D_2=v_0$ and $c_0$ is a fixed unit from the small digits and 4. For instance the tail $s$ is $(4a\mu)^{-1}p$ modulo $E$, so replacing a group of exponent $i$ contributes $p^i(4a\mu)^{-i}$ and subtracts $i$ from the other two exponents. There are boundedly many choices of these digits by §5. For $\iota\ne0$ this gives at most $2^{\omega(m)}$ classes modulo the odd $m$ (no solutions for nonunit $h$). As $(m,V)=1$, the combined modulus for a compatible class is $\operatorname{lcm}(840Vv_0,m)\asymp Vv_0m$; the overlap with 840 is bounded, not assumed trivial ($3\mid k$). This modulus is below $P$, so the count is $O(P 2^{\omega(m)}/(V v_0 m))$ including the rounding term. Equivalently, for each $h$ the $+1$ terms sum to $O((kP)^{2/3+o(1)})$ by counting groupings with the divisor bound. Summing with $v_0$ grouped costs at most logarithmic factors, by the harmonic divisor sum. The same argument without $v_0$ removes every **common** digit test with $\iota\ne0$, including on the static sides where there are $m^{o(1)}$ divisor choices besides $p$.

For $\iota=0$ and nonconstant digits, mark one prime of $v_0$. With all other primes fixed this prime has at most $2^{\omega(m)}$ classes modulo $m$. Its harmonic cost above $M^\eta$ is $O(2^{\omega(m)}(M^{-\eta}+\log(P)/m))$, even summing integers in those classes. There are boundedly many primes in the two groups since $M^\eta=P^{\theta\eta}$; summing the others costs at most fixed logarithmic powers. Using $O(P/(V v_0))$ before this harmonic summation, the joint loss in both arguments, including all $h$, is
$$
 \ll (P/V) H M^{o(1)}(M^{-\eta}+1/E+1/k)=o(P/(V\log^5 P)).
$$

**All surviving tests.** On $p C_m$ with zero $p$-digit, $xy\mid C_m$ cannot work. For if $C_m=Dxy$ and $hx+y\ge m$, then one variable is $\gg m/H$. For large $x$, multiplying by $4Dy$ gives $m\mid h+4Dy^2$, impossible since $Dy\ll H$ and $H^2=o(E)$. For large $y$ the same argument gives $m\mid 1+4hDx^2=O(H^3)$. On $X_k$ and $Y_E$ the $p$-independent common-digit products are positive bounded rational powers of 4 and cannot equal $-h$ modulo $m$ by size.

On $Y_k$ we have precisely (6) with $y/x=u/b,v/a$. On $p X_E$ we have $\mu\equiv-1/(8a^2)$ and $s\equiv-2a p\bmod E$. With $p$ canceled the comparison is
$$
 (-1)^{m_0+i}2^{-3m_0+i} a^{e-2m_0+i}=-h\pmod E
$$
for digits $e,m_0,i$ on $a,\mu,s$. Substitute $a\equiv-36/5\bmod E$. Both exponents have magnitude at most four, so $E>2^4\cdot36^4(H+1)$ suffices for the comparison to be a rational equality after clearing denominators; this holds eventually. Any nonzero exponent of $a$ would leave a denominator divisible by 5 or 3. With exponent zero the only negative integral possibility has $m_0=0,i=1,e=-1$, giving $h=2,y/x=s/(pa)$. By (1) these are exactly the rows (5) at the two smaller levels. In particular the inverse level really does permit an owner switch.

The size restriction matters. At $a=107$, $E=571=576-5$ gives $\mu s/p\equiv1/(4a)\equiv-5/144\equiv-4\bmod E$. In review B's small instances this gives an extra cost-4 row at $X_E$: take $x=p,y=\mu s$ in (1), so $d=a(4p+\mu s)/571$ is odd, as is $y$. This is not a test of asymptotic isolation ($\lfloor107^{1/10}\rfloor=1$).

## 7. The large level and the second unpaid denominator

We include the large level $W$ and **all** reuses of $C=uT$ here. Write $Z=M^3$ as a loose size parameter: $a,b,u,k,H,\mu,E$ are smaller. Thus even $Z^{30}<P^{.01}$. We may drop $o(P/(V\log^5 P))$ more primes.

First use a common elementary calculation for the two faces $X_W,C_W$ and for $C$ itself. At $W$ put $m=W$, $l=2b$, $j=1$; then $lp\equiv-1\bmod m$. Take $N_0=X_W=v$ or $C_W$. For $C$ reused with numerator $j$ ($1\le j\le H$, $j=1$ if paid), the remainder has numerator and denominator
$$
 m=4C-jp=((k-j b)p+1)/b,\quad pC,\qquad l=k-j b,
$$
where $p\nmid C$ and reduction uses $(j,C)=1$. Positivity implies $1\le j\le5$ and $l\asymp k$ since $k/b\to16/3$. Again $lp\equiv-1\bmod m$; set $N_0=C$. In all cases $p/Z\ll m\ll P Z$, $N_0\ll P Z$, and
$$
 4 l N_0\equiv-j\pmod m\quad\text{except at }C_W,\quad 4 C_W\equiv1\pmod W.
$$
Write $w\le H$ for the remaining cost, so $w=1$ if $j>1$. Applying (1) to $pN_0$ and removing a possible $p$ from the coprime pair gives
$$
 N_0=Dxy,\qquad m\mid F x+G y,\qquad
 (F,G)=(w,1),\ (-w,l),\ (lw,-1).                                 \tag{9}
$$
The latter two rows mean $p$ was on $x$ or $y$ respectively. All $N_0$ here are $p$-units by size or the displayed affine formulas.

If $F x+G y\ne0$, one variable, say $x$ after interchanging coefficients too, is $\gg P/Z^3$, hence $Dy\ll Z^4$. On the nonstatic sides one gets $m\mid -j F+4lG D y^2$, a nonzero integer of size $O(Z^{12})$ (opposite signs, or $4l>j w$). At $C_W$ one gets $m\mid F+4G D y^2$. Vanishing is again impossible: for $(w,1)$ the signs agree; for $(-w,2b)$ the first order fails by size and the reverse by $2b\equiv2\bmod4$; for $(2bw,-1)$ the first would require $b\mid D y^2$ and the reverse is impossible by size. Here $(b,C_W)=1$: a common prime divides $u+1$ by (4), hence divides $L-1$ since $k L\equiv-1\bmod b$, contrary to roughness.

For a zero dividend in (9), $wx+y=0$ is impossible. At $C_W$ both remaining orders fail by the same coprimality since $(b,w)=1$. At $X_W=bT$, $x,y$ are odd and have no prime factors $\le H$. The equation $y=2bwx$ fails by parity. In $wx=2by$, $w=1$ would force $x=2b$ by coprimality, again even. For $H\ge2$ (as here eventually), $w\mid 2by$ requires $w\mid2$ by roughness. Thus only $w=2$, $x=b,y=1$ works, reproducing (5). For $C$, equality forces $l\mid w C$. But $(l,u)\mid |2-j|$ if $j\ne2$ by $u=k-2b$, $(u,b)=1$. For each such $j,w$ the integer $l/(l,wu)\gg k/H$ would divide $T$. Since $4ub T=pk+1$, this is impossible at a common prime with $k$; otherwise it fixes one class mod that integer, which must be coprime to $840V$ by the sieve. The total cost is $O(P H^2/(V k)+H)$, negligible. At $j=2$ one has $w=1,l=u$. The two orders amount to $u$ and 1 by coprimality, and the remaining unit pair is exactly (5).

**Inverse side of $W$.** We give details of the moving-level estimate since the nonsquare discriminant sign in [WILD2 §4](../z122/WILD2.md) is not assumed here. Let $m=W=(lp+1)/u$, $l=2b$. If $Y_W$ admits (1), write, after sorting,
$$
 4gxy=pm+1,\quad c_1 x+c_2 y=n m,\quad x\le y,\quad
 \{c_1,c_2\}=\{1,h\},\qquad R=4gnx-c_2 p=(4g c_1 x^2+c_2)/m.
$$
Then
$$
 (l n R-c_1 c_2 u x)(c_2 p+R)=n(lR^2-c_2 R+c_2^2 u).
$$
The right side is positive, so $P\ll n Z^3 R^2$. Since $y\ge n m/(2Z)$, $x\ll P Z/(gn)$, and $R\ll P Z^4/(gn^2)$. Consequently $g^2 n^3\ll P Z^{11}$, giving $O(\sqrt{P Z^{11}})$ pairs. For $Q=l g n^2-hu$ use
$$
 (2 Q m+h)^2-4 l g Q(c_1 x-c_2 y)^2=h^2+4 l h Q.                 \tag{10}
$$
Here $Q\ne0$ by $(b,u)=1$ and $b>H$, and the right side is nonzero since $4l>h$. For each pair there are $P^{o(1)}$ possibilities: all data have polynomial size, so for a square coefficient factor the difference of squares; otherwise take norms in the maximal quadratic order, counting ideals over the nonzero norm by a divisor bound and generators by $O(\log P)$ via the absolute lower bound on real quadratic fundamental units (finite unit group in the imaginary case). This argument applies to either sign of the norm. The first coordinate fixes $m$ and $p$. Summing also over $h$ costs $O(H\sqrt{P Z^{11}} P^{o(1)})$, negligible against (8).

## 8. The first unpaid denominator and changes of role

It remains to check $C=\mu s v$ retained **anywhere**, not only with numerator two. Its special feature is a quadratic numerator
$$
 C=\frac{(p+E)(pk+1)}{16 a u},\qquad
 m=4C-jp=\frac{k p^2+c_j p+E}{4a u},\qquad c_j=2+(8-4j)a u.
$$
Again let $j$ be the new numerator at $C$, $w$ the remaining cost, $1\le j,w\le H$ with one of them 1. Then $m/(pC)$ is reduced: $(j,C)=1$ is required, and $p\nmid C$ by (4). In particular $m\asymp C\asymp P^2/a$. At (1), if the pair omits $p$, write $C=Dxy$, $m\mid w x+y$. One variable is $\gg C/H$. Eliminating it using $4C\equiv jp\bmod m$ forces $m$ to divide either $w j p+4D y^2$ or $j p+4wD x^2$, positive and too small. Otherwise orient by the $p$-factor:
$$
 C=Dxy,\qquad m\mid F p x+G y,\qquad (F,G)=(w,1)\text{ or }(1,w).
$$
If $G y\ge m/2$ then $Dx\ll H$ and $m\mid4 F D x^2+G j$ by multiplying by $4Dx$ and canceling $p$, impossible. Thus $x\gg C/(Hp)$, $Dy\ll H p$, and for a positive integer $n\ll H^3 a$,
$$
 n m= j F p^2+4G D y^2.                                          \tag{11}
$$
Since $k$ is odd and coprime to $a u$, $n k-4 j F a u\ne0$ ($jF\le H<k$). Clearing (11) gives
$$
 16 a u G D y^2=(nk-4j F a u)p^2+n c_j p+nE.
$$
The leading term dominates by the scales, so its coefficient is positive (the left side is positive). Thus $D y^2\gg P^2/(a u H)$, hence $D\ll a u H^3$. For fixed $n,D,j,F,G$ the quadratic has discriminant
$$
 n\{n(c_j^2-4kE)+16 j F a u E\}.
$$
Unless zero, completing the square and using the norm argument of (10) gives $P^{o(1)}$ choices for $p$. There are $O(Z^{14})$ choices of the parameters by the preceding bounds, negligible after summing. The discriminant can vanish only at $j=2$ since $kE=8au+1$; then $F=G=1,n=E$. Now (11) gives $D y^2=\mu s^2$. Since $C=\mu s b T$ is squarefree ($s,T$ squarefree and $(s,T)=1$ from $ks-v=2a$ and their roughness), we have $D=\mu,y=s,x=v$. This is precisely the first row in (5).

Finally $us,v<p/2$, so those denominators cannot take an unpaid numerator $\ge2$. At $p u v=p Y_k$ with $2\le j\le H$ the remainder $(pk+1-j)/(pY_k)$ is reduced since $Y_k=a\mu b T$ has no prime $\le H$. Put $m=pk+1-j$. A completing unit pair in (1) must use $p$ since $m>Y_k+1$. Thus $Y_k=Dxy$ and $m\mid p x+y$, giving $m\mid(j-1)x+k y$. One of $x,y$ is $\gg P$, and eliminating it via $4Y_k\equiv j\bmod m$ yields a positive integer of size $O(Z^5)$ divisible by $m$, impossible. This exhausts the denominator moves.

## 9. Allowing a different cost at the same level

It remains to consider (1a) with $2\le j\le H$ at $E,k,W$ or the two **unpaid** levels
$$
 m_1=(k p^2+2p+E)/(4au),\qquad m_2=(up+1)/b.
$$
At $m_1,m_2$ a paid term is impossible by parity. We show that even allowing all these level moves does not enlarge the component. We continue to discard sets of size $o(P/(V\log^5 P))$.

### 9.1. The two smaller levels, without a growing-dimensional sieve

Let $m=E,k$, so $j\equiv1\bmod4$ and $(j,m)=1$. On the static side $D'=(m+j)/4$, a pair omitting $p$ has sum $\le D'+1<m$. A pair using $p$ prescribes its class modulo $m$ for each of $m^{o(1)}$ splits; the count as in §6 is negligible.

We do **not** sieve these additional moving sides $D,D''$; the argument below allows arbitrary factorizations. Both sides are **coprime to $V$**. At the primes of $u$ use $p=-E$, $k=1/E$ in the residue field. Besides unit factors and $j-1$ the only tests are $1-jE^2$ and $j-E^2$: at $a$ use $E^2\equiv1296$ and $j\equiv1\bmod4$ (so $j\ne1296$), at $\mu$ use size. At primes of $b$ use $p=L$, $k=-1/L$: $jL+E, LE+j,jL^2-1,j-1$ are nonzero and smaller than each prime. At $f$ use $p=-1$ and $j<m<f$.

Write the relevant side as $x y d$ after stripping any $p$ from the coprime pair in (1). Thus $p^i y/x=-1\bmod m$, $|i|\le1$, with $i=0$ on $D''$. Eliminate the largest of $x,y,d$, using the side's residue $jp/4$ or $j/4$. The other two variables $U_1,U_2$ have product $v_0\ll (kP)^{2/3}$, prime to $V m$, and the result is
$$
 p^e(j/4)^r U_1^{i'} U_2^{i''}=-1\pmod m,
 \qquad |e|\le2,\quad |r|\le1,\quad 1\le |i'|,|i''|\le2,
$$
where $r\in\{-1,0,1\}$. Divisibility by $v_0$ fixes a class of $p\bmod v_0$ (on $D$ use $(j,v_0)=1$). The count for $e\ne0$ is as in §6, with a factor $H$ now for $j$. Unlike §6, $v_0$ itself may share factors with 840. Since $V,v_0,m$ are pairwise coprime, $Vv_0m\le\operatorname{lcm}(840V,v_0,m)\le840Vv_0m$, so the same bounds hold, with a loss of at most 840 compared to assuming complete coprimality. For $e=0$, clearing denominators gives a **positive** multiple of $m$ of size $O(H\max(U_1,U_2)^4)$. Hence the larger variable is $\gg (m/H)^{1/4}$, and for fixed other variable occupies at most $2^{\omega(m)}$ classes modulo $m$. Summing integers in those classes costs $O(2^{\omega(m)}((H/m)^{1/4}+\log(P)/m))$ harmonically. Using the integer count $O(P/(V v_0))$ as before, the loss for all these extra tests is
$$
 \ll (P/V) H M^{o(1)}(H/E)^{1/4}=o(P/(V\log^5 P)).
$$
In fact $H^5\asymp E^{1/2}$ here, so $H(H/E)^{1/4}\asymp E^{-1/8}$. This power margin in $H^5/E$ covers the $M^{o(1)}$ and logarithmic losses, and more than suffices for $H^2,H^3=o(E)$ in §6.

### 9.2. The two linear levels

Write $m=(l p+1)/d_0$ for $W,m_2$, with $(l,d_0)=(2b,u),(u,b)$ respectively. Here $j$ is odd for $W$, $j\equiv2\bmod4$ for $m_2$. On the first two sides in (1a), use $N_0=D,D'$ respectively in (9), $w=1$. Both are prime to $p$, since $m\equiv1/d_0\bmod p$ and $1+j d_0<p$. On $D$ the nonzero-dividend argument of §7 works unchanged, since $4l D\equiv-j$ and $4l>j$. On $D'$ use $4D'\equiv j$. The nonzero-dividend test with larger variable $x$ now requires $jF+4G D_0 y^2=0$, where $D_0=N_0/(xy)$ (interchanging coefficients if necessary). For equal signs this fails, for $F=\pm1,G=\mp l$ it fails by size, and for $F=\pm l,G=\mp1$ it fails since $lj\equiv2\bmod4$.

A zero dividend would require $l\mid N_0$. For $W$ and $D$ this forces $b\mid j-1$ using $u(m+jp)\equiv1-j\bmod b$, impossible. At $D'$ it forces $b\mid L-j$ by $kL\equiv-1\bmod b$, also impossible. For $m_2$ and $D$ we would have $u\mid j-2$ since $m_2+2p=4uT$, giving the already tested denominator at $j=2$. At $D'$ it forces $u\mid1+bj$, hence $u\mid 2E+j$ as $2Eb=a L\mu+1$, impossible.

On $D''$, the calculation (10) works with $4gxy=pm+j$, $x+y=n m$, $x\le y$. Explicitly
$$
 R=4gnx-p=(4g x^2+j)/m,\qquad
 (l n R-d_0 x)(p+R)=n(lR^2-R+d_0 j),
$$
$$
 (2Qm+1)^2-4lgQ(x-y)^2=1+4ljQ,\qquad Q=lgn^2-d_0\ne0.
$$
Here $l\nmid d_0$, the norm is nonzero and the same bounds on $R,g,n$ hold with $j\le H<Z$. This costs negligibly even summed over $j$.

### 9.3. The quadratic level

At $m=m_1$, $j\equiv2\bmod4$. On $D,D'$ the two-unit pair must use $p$ since both inventories before that factor are $\sim m/4$. They are prime to $p$ by the formula for $m_1$. Thus with $N_0=D$ or $D'$ we have $N_0=D_0 x y$, $m\mid p x+y$, so $D_0 y\ll P$. Exactly as in (11) obtain
$$
 n m= j p^e +4 D_0 y^2,\qquad e=2\text{ for }D,\quad e=1\text{ for }D'.
$$
We have $n\ll H a$. For $e=2$, $n k-4j a u\ne0$ as before; for $e=1$ the leading coefficient is $nk$. Thus $D_0\ll a u$, and unless the quadratic discriminant vanishes we have the negligible norm count of §8. For $e=1$ the discriminant is $(2n-4j a u)^2-4 n^2 k E\ne0$: $kE=8a^2\mu+1$ is not square since $\mu$ would divide one of two positive factors $\sqrt{kE}\pm1<\mu$. For $e=2$, vanishing requires $2n=jE$ and gives $D_0 y^2=(j/2)\mu s^2$. Here $j/2$ is odd, and any prime of $j/2$ must divide $D_0 y\mid D=N_0$. This contradicts $(j,D)=1$ for the subtracted fraction $j/D$ unless $j=2$, already covered by the denominator moves.

Finally at $D''$ use $4gxy=pm+j$, $x+y=n m$, $x\le y$. Again $x\ll P/(gn)$ and $1\le R=4gnx-p=(4g x^2+j)/m\ll H a/(gn^2)$. But $4gn^2(Rm-j)=(p+R)^2$. Substituting $m_1$ and comparing leading coefficients forces $g n^2 R k=a u$: otherwise a nonzero integer times $p^2$ is $O(Z^{12}p)$, impossible. This contradicts $(k,a u)=1$.

The rows of (5) are joined, and no other row of cost $\le H$ touches either. All discarded sets of $p$ together cost little-oh of (8); $V\le M^6$ and $6\theta<\epsilon$ leave at least $P^{1-\epsilon}$ primes. This proves the theorem.

## 10. Breaking the trap, but at a higher price

The price 10 in §1 comes from a **nonlinear switch at fixed $p$**. A suitable divisor cuts the required rebound. If a level $m\equiv3\bmod4$ is exposed, use its inverse slot $pY_m$ (still of level $m$ even for $m>p$) and request an unpaid term with complementary level 2 on the direct face. For any
$$
 1\le z<m/2,\qquad z\mid 2Y_m^2,
 \qquad j=2m-4z,\quad C=2Y_m-pz=(jp+2)/4
$$
we have
$$
 \frac4p=\frac jC+\frac1{pY_m}+\frac{z}{C Y_m}.                  \tag{12}
$$
Indeed $4C-jp=2$ and $2Y_m-C=pz$. The last term is a unit fraction exactly under the displayed divisibility; require $C$ odd to have $(C,j)=1$, equivalently $z$ odd. Then its first term really has level 2. At $180289$, $m=k=1643$ and $z=819$ give exactly the new neighbor, retaining the common slot $pY_k=puv$. At every such $m$ one may at least take $z=1$.

For **every prime in our construction** the least ceiling for a path from (5) to payment therefore lies in
$$
 (\lfloor a^{1/10}\rfloor,\ 2E-4].
$$
Use (12) with $m=E,z=1$ (from the second row in (5) pass first to the first). Write $p+1=f y$ as in §6, $d=(f+1)/4$, $M_0=(p+1)/2$. The new row meets, at level 2,
$$
 \frac4p=\frac2{M_0}+\frac1{p d y}+\frac1{2p M_0 d}.
$$
Keeping $p d y$, use the other two slots $dy,p d$ from the planted ★. This last move really uses the factor $f$; high-cost access to 2 by itself is **not** endpoint production. For example even without $f$, $2/M_0+1/(p M_0)+1/(p M_0)$ gives a row at that level. More generally (12) shows any two **exposed** positive levels $m,n\equiv3\bmod4$ can communicate with intermediate costs $\le2\max(m,n)-4$. It does not expose a paid triple at either end.

## 11. The remaining supply problem (Assessment)

The obstruction includes arbitrary refactorizations in the graph, sign changes of owner indices, moves that do not present as owners at all, and reversals or repeats. It does **not** preclude a cheap jump with disjoint levels and disjoint denominators. In particular it does not show that a global paired minimizer fails. A useful further test is a **two-label refit**: given an unpaid negative pair minimizing $rr'$ and then $st$, look at the other factorizations $E'W'=pL+4S$ with $E',W'\equiv3\pmod4$, keeping neither old factor. Set $X'=(p+E')/4,Y'=(p+W')/4$. Require $k'=(p+L+E'+W')/(4S)$ integral and $X'=u's',Y'=v't'$ with $s't'=S$, both ceilings and both signs. Then $4u'v'=pk'+1$ by multiplication, $J$ is unchanged, and the two new prices are exactly (2) with $\alpha'=(E'+L)/4,\beta'=(W'+L)/4$. A price one or a strict product drop suffices at that optimizer. Unlike reallocating $s,t$ this changes both gcd inputs, and unlike moving to a supplied packet it can be tested using only the optimizer's side number. Where there is no second split, try the same test while lowering $S$ and retaining $J$ (allow equal product then). There is no proof here of a qualifying second split or of a favorable comparison, even under the full minimality assumption. This is a proposed test beyond the isolated component, not a path or supply theorem. Ordinary ES remains open.
