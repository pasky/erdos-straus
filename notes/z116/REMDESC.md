# REMDESC — remainder descent in the compact chamber

## §0

Result: Short signed modular slopes at marks reduce to the seven small period searches outside a thin Pell exception set; short **negative** slopes require height $\gg p^{1/3}$ in II and are sparse in I.            Label: PROVED (rel. §§3,5 inputs); CERTIFIED (separate finite examples §2)
Scope: Nonlocal moves from a unique minimizing source in §4, or from the direct lift on a different sequence in §6 (even changing signs, at lower cost scales). No existence theorem for a mark at an arbitrary prime.
Review: RREMDESC (Claude Opus), live R1–2 on 191c5aa2e and ccc98f936: independent checks §2 as detailed there (including suggestion of unrestricted-slack obstruction at 193), ACCEPT §3, sketch-level check §4; §§5–6 review pending.
Triage: METHOD-CX (§§2,4,6); scoped slope bounds (§§3,5). A single short sign flip escapes on the §4 primes.
STATUS delta: none

Use [z115 CRTWIND §§1–6,8–10](../z115/CRTWIND.md). Positive integers unless specified, prime $p\equiv1\pmod8$, mainly in $\mathfrak M$ (the six hard classes modulo 840). The levels in the following graph are **unprojected**. In particular it is not the graph of §6 there. Nor does [z112 RAW §§1–7](../z112/RAW.md) on unrestricted Type II labels imply connectivity here: compactness and partial payment restrict the lifts.

|Screen|Application|
|---|---|
|F1 odd squares|The canonical prime is a quadratic nonresidue; the unit space itself is empty at squares by CRTWIND §1. No mixed/scaled exclusion.|
|F2 numerator eight|The CRTWIND §2 K-switch uses $4=2^2$. Direct check at eight in `panel.txt`: $(p,x,k,G,w)=(131,135,5,17,2),(241,7,39,1,2)$ satisfy $xk=p+8Gw^2$, $8G\mid p+k,x+1$. The complementary $H=(p+k)/(8G)$ is respectively 1,35; $1+8Hz^2=0\pmod k$ has **no** roots (modulo 5,3 respectively). Allowing arbitrary incidences does not force any particular switch.|
|F3 composite zeros|The source and full-solution correspondence use primality. No claim for the 285 composites in `data/z58/screens/` or Type II at 4545.|
|F4 restricted zeros|All squarefree $G$, both types, neither $R$ nor even levels required. Includes 193,2521 and 3361, and multiple star zeros.|

## 1. An exact gate (PROVED)

Write $(P,c)=(p,1)$ for II, $(1,p)$ for I. A state consists of the type and $(t,G,u,v,e)$ with $G$ squarefree,
$$
t\equiv3\pmod4,\qquad u<v,\quad j=(u+v)/t\in\mathbb N,\quad 4G(uv+te)=P+ct,\qquad e\ge0.
$$
Sorting the two residues of $u,v$ gives the chamber $r,s$; indeed $uv\ge t-1$ so $t\le(p+4)/3$ in II, hence $P$ is a unit modulo $t$ in either case. The positive residues are complementary and unequal. Thus $e=d-ms-nr-mnt$ exactly (order the lifts by residue, not size). A chamber's $\Delta$ is the minimum over its states. Its marks are exactly its $e=0$ states, globally in bijection with unordered ES solutions by CRTWIND Proposition 3 (the proof only needs $1\bmod8$).

Allow a move whenever two states share **any** of the three integers
$$
t,\quad L_u,\quad L_v,\qquad L_w=(P+4Gw^2)/t=4G(jw+e)-c.
$$
The shared integer can be in any role on either side. Each new type and squarefree coefficient is allowed; so are all sign choices and lifts satisfying the state equations. The launch consists of **all** minimizers on the Type II $G=1$ source of CRTWIND Lemma 4, with $t=q$ the least prime $3\bmod4$ with $(q/p)=-1$ (existence and size there, rel. Dirichlet). For source remainder $E>0$, search all paths with constant $e=E$ until a strict drop to $e<E$. Depth counts individual moves, not a free reoptimization on arrival. If a visited state lies on a chamber with $\Delta<E$, the next move at its primary $t$ can realize it. A *closed* search has no such path of any length. This need not rule out using nonminimal lifts to define row incidence while charging only $\Delta$.

**Exhaustion.** The source minimum can be found by taking every smaller factor candidate $u<\sqrt{(p+q)/4}$ in either root class, then the largest possible $v\equiv-u\pmod q$. At a label $z$ and proposed cost $e'$ use both types. For a primary coincidence $t'=z$ take every squarefree $G'\mid(P+cz)/4$, and factor
$$
 u'v'=(P+cz)/(4G')-ze',\qquad z\mid u'+v'.
$$
For a secondary coincidence $L'_w=z$ take every squarefree $G'\mid(z+c)/4$, and factor
$$
 wj'=(z+c)/(4G')-e',\qquad t'=(P+4G'w^2)/z,\qquad w'=j't'-w.
$$
Use positive products and retain integral positive results; the state equations follow by substitution, $t'\equiv3\bmod4$ automatically. In the second test $w$ may be the larger lift. Both are **searches**, not mechanisms forcing the required divisor (B2).

The obstruction is not just that one chosen representative may get stuck. For example in II at $G=1,u=2,e=1$ we have
$$
 p+16=t(8j+3).
$$
When $t\equiv3\pmod8$ and $t\ge11$, transposing to $t'=8j+3$ and $j'=(t-3)/8$ gives a neutral state whenever $j't'>4$. It preserves $u$ and just swaps the two factors. At 9769 **only** this exchange survives; at 19441 not even a second neutral state exists. This contrasts also with [z87 SIBLINGS](../z87/SIBLINGS.md) and [z88 OVERLAP §§4–6](../z88/OVERLAP.md), which trap different ranks, and [z114 SELLING §§5–6](../z114/SELLING.md), which measures lattice price and index, not this remainder.

## 2. Finite outcomes

**CERTIFIED (two implementations for the three displayed closures; RREMDESC independent).** The following lists are complete, all II, $G=1$, $e=1$, triples $(t,u,v)$. The first entry in each is the source.

|$p$|plateau|all levels|
|---|---|---|
|193|$(11,2,20),(19,2,17)$|11,19,71,163|
|9769|$(19,2,1214),(515,2,1028)$|19,515,8227,310787|
|19441|$(43,17,284)$|43,479,7955|

At **193**, even removing the cost constraint adds only $(11,2,9)$ at $e=3$ and the label 47. For this stronger test at a primary $z$ enumerate roots of $4G'w^2\equiv-P\pmod z$ and all lifts in the resulting chambers. At a secondary $z$ enumerate the same roots up through $w\le(z+c)/(4G')$, form $t'=(P+4G'w^2)/z$ and keep $w(t'-(w\bmod t'))\le(P+ct')/(4G')$ (the smallest complementary lift suffices). This gives exactly the rows meeting $z$; a row's incident secondary labels arise from either residual progression up to the same complementary-lift bound. The two rows at 193 have $(r,s,d)=(2,9,3),(2,17,1)$, both barren. Thus no potential on this compact graph works from the source uniformly over $p\equiv1\bmod24$: it fails at 193. The smaller primes 73,97 already pay at $q=7$ with $G=1,2$ respectively. 193 is **outside** $\mathfrak M$; the unrestricted-slack test *does* reach marks at 9769 and 19441. The example is not an ES counterexample: $G=5,t=7,u=2,v=5$ pays at 193.

**Panel (`panel.txt`, exact SymPy integer searches).** Among the fourteen requested inputs, 241,409,577,9601,21841,102001 pay at launch. 2521,3361,5569,28921,51913,712321 admit one-move strict drops, not necessarily to zero. At 3361 one mark is I $(11,13,9,79,0)$; another is I $(11,79,9,13,0)$, lifting $r=2,s=9,d=9$ by $(m,n)=(1,0)$. At 2017 two moves are necessary and sufficient: II $(19,1,2,245,1)$ via 107 to I $(107,5,4,2671,1)$ via 3 to II $(3,5,1,101,0)$. Only 193 stays closed in this panel.

**Census (exact C++ search, one full engine; RREMDESC independent Python reproduces all 4519 inputs through $2\cdot10^6$ by class and closed-list hash, plus 16 higher spot checks).** Of 179468 primes in $\mathfrak M$ up to $10^8$, 118827 pay at launch. The least depths to a strict drop are 1,2,3,4,5 at respectively 50821,1195,207,4,1 inputs. The first requiring depth three is 85369. The remaining **8413** are closed; the first is **9769**. This concerns all source minimizers, **not** every possible start in every chamber. `gate.txt` breaks down depths by $E$ (−1 means closed), reports the number of distinct levels in closed components, and hashes the increasing list of closed primes by $h\leftarrow(1000003h+p)\bmod1000000007$ from zero.

**Integer bounds (PROVED).** In II, $4Guv=p+(1-4Ge)t\le p+t$ bounds the lifts by $p$ and gives $L_v\le(p+(p+t)^2/4)/t<2p^2$. In I put $k=L_u$. Since $4Gu^2<4Guv=(p-4Ge)t+1$, $k\le p$, so $4Gju=k+p-4Ge\le2p$. Hence
$$
 ktj^2=(1+4Gu^2)j^2\le 2p^2,\qquad L_u L_v=(p-4Ge)^2+4Gj^2\le 2p^2.
$$
Also $v<jt\le2p^2$. For large primary $z=t$ in I the engine avoids a large factorization. Loop over $j,k$ using $kzj^2\le2p^2$. Then
$$
 (k+p)u^2=(kz-1)(ju+e),\qquad 0\le u-\frac{(kz-1)j}{k+p}\le e/j.
$$
Recover $G=(kz-1)/(4u^2)$ and check the equations. Every factored argument is at most $p^2$; the program uses trial division with a prime shortcut (strong probable prime tests to the first twelve prime bases suffice here by Sorenson–Webster). Signed 64-bit suffices for $2p^2$ and $4u^2$ in this last loop ($u\le2p+e$); products of larger factors and secondary divisibility use signed 128-bit, e.g. $4G'w^2\le4p^4$ before division. Sieve through the input limit, below 1 GB.

```sh
ulimit -v 900000; set -o pipefail
# R is a scratch directory
timeout 60 uv run --offline --no-project python -B scripts/z116_remdesc_gate.py panel | diff -u data/z116/remdesc/panel.txt -
timeout 60 g++ -std=c++20 -O3 -Wall -Wextra -Wshadow scripts/z116_remdesc_gate.cpp -o "$R/gate"
timeout 1350 "$R/gate" 100000000 | diff -u data/z116/remdesc/gate.txt -
```

## 3. A nonlocal transfer and the height of its exits

Here the step can change **all** levels. Work with the modular slope $x=u/v\bmod p$ whenever both lifts are units. In II put $h=4Ge-1$. Then
$$
  L_u v=pj-hu,\qquad x=-L_u/h=-4Gu^2/(ht)\pmod p.\tag{2}
$$
At a mark $h=-1$ so $x=L_u$. This suggests clearing the charge by dividing by $-h$ **in the field**, then taking *any* lifts of this slope on either sheet. More generally one might follow the slope by inversion, rational rescaling or subtractive Euclid on its two short opposite-sign coordinates, permitting unbounded intermediate chamber heights and slacks. The problem is the orientation in (2). Define
$$
 H_-(x)=\min\{\max(A,B): A,B>0,\ p\nmid AB,\ x=-A/B\bmod p\}.
$$
Both $x$ and $1/x$ have the same height. A positive missed II state supplies this orientation with height at most $\max(4Gu^2,ht)$. The following lower bounds concern the slope of **every** actual mark, not only direct payments.

**Theorem (PROVED; for the counting step use quadratic ideal factorization and the divisor bound).**

* A Type II mark with $H_-(x)\le H$ requires $p\ll H^3$.
* Among primes $X<p\le2X$ the number admitting a Type I mark with $H_-(x)\le H$, $5000H^7<X$, is
$$
 \ll H^{7/2} X^{1/2+o(1)}.
$$

All lifts of marks are units by $4Guv=p+t$ with $t<p$ or $4Guv=pt+1$. Order $u<v$ as before; inverting the slope if necessary just interchanges $A,B$. In particular both satisfy $Bu+Av=0\pmod p$.

**Proof, II.** We may assume $p>2H^2$. We have $v\ge p/(2H)$, hence $Gu\ll H$ by $4Guv=p+t\le2p$. By (2), $B L_u+A\ge p$, so $t=(p+4Gu^2)/L_u\ll H$ if $p>2H^2$. But $4G B u^2+A t$ is a positive multiple of $p$, proving the first assertion.

**Proof, I.** Put $k=L_u=4Gju-p$, $l=L_v=4Gjv-p$. From §2, $k\le p$, $kl=p^2+4G j^2\le 2p^2$. At this mark $x=4G u^2=k/l\bmod p$. Indeed the first equality uses $4Guv=pt+1$ and the second uses $k v-l u=p(u-v)$ (both levels are units since $kl=p^2+4Gj^2$ and $Gj\le p/2$). We have positive integers
$$
 m=(Bk+Al)/p,\quad n=(4G B u^2+A)/p,\quad N=(B k^2+4A G j^2)/p=mk-Ap.
$$
In particular $4Gj\mid m+A+B$ since $p(m+A+B)=4Gj(Bu+Av)$. The exact gap and divisibility are
$$
 (pn-A)(pN-Bk^2)=AB(p+k)^2,\qquad
 pR=B k^2 n+A N+2AB k,\quad R=nN-AB>0,
$$
$$
 R+A^2=k(nm-ABt),\tag{3}
$$
where the last equality uses $pn=Bkt+A-B$. If $B k^2\le p/2$, then the first equality gives $nN\le16H^2$ (also $A\le p/2$), so $k\le17H^2$ by (3). The middle equality now implies $p<5000H^7$, impossible. Thus $k>\sqrt{p/(2H)}$, and $m\ll H^{3/2}\sqrt{X}$.

There are $O(H^2)$ choices of $A,B$, then at each $m$ only $X^{o(1)}$ choices of $G,j$ by the divisibility above. Fix them. Since $kl>p^2$, $D=m^2-4AB>0$, and
$$
 (2A p-m k)^2-D k^2=-16 A^2 G j^2.
$$
Uniformly in the fixed data there are $X^{o(1)}$ possible pairs $p,k$. Indeed both sides and variables have polynomial size. For square $D$ factor directly. Otherwise in the full integers of $\mathbb Q(\sqrt D)$ each solution element divides the nonzero integer on the right, with $X^{o(1)}$ ideal possibilities (at most two primes above each rational prime). Within one principal ideal the generators differ by units and both embeddings are bounded above and below by powers of $X$ by the nonzero norm. There are $O(\log X)$ choices, uniformly: absolute values of units $>1$ in one embedding are separated multiplicatively by at least the golden ratio, by the integral trace and norm $\pm1$. The two coefficients recover $p,k$. This proves the theorem. ∎

## 4. Infinitely many isolated modular slopes

**Theorem (PROVED rel. [z79 WILD_ES §8](../z79/WILD_ES.md) clean scales and (4) there, i.e. classical Dirichlet zero-free region, Landau–Page, Montgomery density and the smoothed explicit formula; also fixed-AP PNT, Brun–Titchmarsh, Mertens and §3).** Fix $0<\varepsilon<1/7$. For infinitely many $p\in\mathfrak M$ the canonical source has $\Delta=1$ and **exactly one** minimizing pair. No mark of either type has the same modular slope, even after any composition of fractional linear operations inducing on that slope a matrix
$$
 \begin{pmatrix}a&-b\\-c&d\end{pmatrix},\qquad a,b,c,d\ge0,\qquad
 \max(a+b,c+d)\le p^{1/7-\varepsilon}.\tag{4}
$$
The entries are integers; rows nonzero, denominators units, overall nonzero scalar multiples modulo $p$ harmless. This includes arbitrary paths of such nonnegative-coordinate changes with product of row-sum norms at most the stated bound. There are **no** other path constraints: even the individual edge maps need not preserve orientation if the composite does. This rules out a descent based on these transfers, not an unrestricted modular-slope walk. These primes can all be taken ES-soluble by a **sign-reversing** slope change of height $O(\log p)$. No optimality claim for the orientation-preserving exponent.

*Proof.* Take a clean scale $U$, $X=\exp(C\log U\log\log U)$ as there, and a prime $q\equiv19\pmod{24}$ between $.02\log U$ and $.04\log U$. Write $L=\log X$, so $L/q\asymp\log L$ and $q=L^{1+o(1)}$. Also choose a prime $Q\equiv3\pmod4$ in $(4q,5q)$ by fixed-AP PNT. Prescribe one reduced prime progression modulo $F=16Q\prod_{3\le\ell\le q}\ell$ (product over primes). Take
$$
 p\equiv-16\pmod q,\qquad p\equiv3q+8\pmod{16},\qquad p\equiv-4\pmod Q;
$$
at every odd prime $\ell<q$ choose a nonzero square avoiding $-q,3q$. This works at 3 since $q\equiv1\pmod3$, at 5 since the two exclusions have nonsquare ratio, and by counting thereafter. Thus $p\equiv1\pmod8$, $p\in\mathfrak M$ and $q$ is indeed the least $3\bmod4$ prime nonresidue by reciprocity. Also
$$
 M=(p+q)/4,\qquad V=(p-3q)/8
$$
are integers coprime to $F$. Since $F\le U=X^{o(1)}$, the progression has population $\gg X/(\varphi(F)L)$ on $(X,2X]$ by (4) of the cited note: expand the smooth bump in the residue class by character orthogonality; induced characters have the same prime values as their primitive characters in this interval.

**Two shifted divisor exclusions.** On a proportion $1-o(1)$ of this population **neither** $M$ nor $V$ has any divisor $1<r\le2\sqrt X$ in the classes $\pm1,\pm2\bmod q$. Here are details, adapting the weighted complementary-divisor sieve in [z109 WILD §4](../z109/WILD.md) to a fixed digit. Put $J=\log L$, $Z=X^{1/J^2}$ and let $W$ count distinct primes in $(q,Z]$ other than $Q$ dividing its argument (also omit $Q$ from the band throughout). For $T=M,V$, the proportion with $W(T)\ge1.4J$ tends to zero: the binomial moment of order $b=\lfloor .4J\rfloor$ is $\ll (J+O(1))^b/b!$ by BT modulo $F$ times each squarefree product of $b$ band primes (one reduced class, product $\le Z^b=X^{o(1)}$; use $1/(\ell-1)$ in the reciprocal sum). Divide by $\binom{\lceil1.4J\rceil}{b}$ and use Stirling.

For $z=.7$ and $q<r\le2\sqrt X$ with $(r,F)=1$, the mean of $1_{r\mid T}z^{W(T)}$ over the population is
$$
 \ll r^{-1} z^{W(r)} L^{z-1+o(1)}.
$$
Indeed work modulo $Fr$ and for each band prime $\ell\nmid r$ delete $p=0$ and weight $T=0$ by $z$ (two distinct residue classes). For an upper bound use even Bonferroni to order $2\lceil50J\rceil$, independently deleting the latter class with probability $1-z$. Relative to the progression length the product is $\prod(1-(2-z)/\ell)\le L^{z-2+o(1)}$ by Mertens, since the band reciprocal sum is $J+o(J)$ and primes of $r$ cost $o(J)$ (split at $L^2$). The tail costs $O(L^{-10})$ by the exponential series at $2J+O(1)$; the absolute rounding loss $(2Z)^{O(J)}=X^{o(1)}$ is absorbed by the length $\ge X^{1/2-o(1)}$. The other primes of the band dividing $r$ are weighted once, giving the displayed estimate after normalization.

For each indicated class $a$ the sum of $z^{W(r)}/r$ over $q<r\le2\sqrt X$, $r\equiv a\pmod q$ is at most $q^{-1}L^{z+o(1)}$. Up to $q^3$ use the trivial $O(\log q)/q$; on dyadic blocks $[Y,2Y]$ above that, weight only primes $q<\ell\le Y^{1/J^2}$. The same even Bonferroni estimate, now with just the weighted zero class, gives a weighted count $\ll(Y/q)(\log Y)^{z-1} L^{o(1)}$ since the reciprocal sum is $\log\log Y+O(\log J)$ even when that range is empty, and $Y^{o(1)}$ rounding is harmless. Sum the dyadic bounds. Undoing weights on $W(T)<1.4J$ thus costs altogether
$$
 q^{-1} L^{2z-1-1.4\log z+o(1)}=o(1).
$$

Now $t=q,r=2,s=q-2$ at the source. Payment would factor $M$ with both residues in $\{2,-2\}$, impossible by the exclusions on the smaller side. Cost one means factoring $M-q=2V$, with the same residues. The smaller side is 2: any larger one, on removing a possible factor 2, would give an excluded divisor of $V$; 1 has the wrong residue. Conversely $(2,V)$ works by $V\equiv-2\pmod q$. Its slope is $-16/(3q)$ by (2). A transformation (4) gives a negative fraction of height $\le3q p^{1/7-\varepsilon}\le H=\lfloor X^{1/7-\varepsilon/2}\rfloor$ for large $X$. By §3 there is no such Type II mark and all primes with any such Type I mark cost $O(X^{1-7\varepsilon/4+o(1)})$ in the whole dyadic interval. The population remaining is $X^{1-o(1)}$ along the clean scales. Yet every such prime has a Type II mark $(Q,1,1,(p+Q)/4,0)$ by the imposed digit at $Q$. Its slope is $4/Q$, reached by multiplication by $-3q/(4Q)$. This explicit escape uses **more** than the small height: the new level really divides $p+4$. ∎

**Screens and gap (Assessment).** The prime progression forces the source and defeats the actual divisor test there, not a consequence of a parity heuristic. The obstruction uses the $4$-specific slope of the compact chamber, not a construction at eight, and excludes neither mixed solutions at squares nor any composite family. Full types, not restricted lines. The proof does **not** make a mark from arbitrary short positive fractions, from larger coefficients, or from walking through many negative slopes. The restriction (4) is specific to the proposed slope transfer, **not** inherent to the level moves of §1 or CRTWIND. In particular it supplies no implication from a standard conjecture to ES.

## 5. What can change of sign actually buy?

Drop the orientation constraint altogether. Use the same height as §3 but allow **either** sign, calling it $H_\pm(x)$. The sign-changing escape in §4 worked because $x=4/Q$ is the exact positive fraction at a short chart. Are there other escapes?

Use the seven periods of [z78 WILD_ES §6](../z78/WILD_ES.md) with its labels I1–4, II1–3. One may use any factorization $G u v=d a b$ obtained by writing $u=g a, v=g b,j=g c,d=Gg^2$, $g\mid\gcd(u,v)$; indeed $t$ is coprime to both lifts, so $g\mid j$. The shift called $e$ there is $t$, and $f=L_u$. Conversely passing from these ET data to a mark just strips the square from $d$. In each row the middle entry below is a **positive rational reading** congruent to $x$ modulo $p$:

|row|reading|period|
|---|---|---|
|I1|$4d a^2$|$4ad$|
|I2|$f a/c$|$4acf$|
|I3|$f^2/(4d c^2)$|$4cdf$|
|I4|$a/b$|$4ab$|
|II1|$a/b$|$4ab$|
|II2|$f$|$f$|
|II3|$4d a^2/t$|$4adt$|

These follow from §3 and $4Gju=p+k$ in I. Use both orderings. A reading from a period $m<p$ has height at most $m^2$.

**Theorem (PROVED rel. §3 inputs).** For $5000H^7<X$, outside $O(H^{7/2}X^{1/2+o(1)})$ primes $X<p\le2X$, **every** marked slope of signed height $\le H$ comes from one of these seven readings of period $\le4H^2$. The small fraction, in the chosen ordering, then agrees **over the rationals** with the corresponding reading. Thus away from the exceptional set a short modular target does not bypass all the tied factors in the period table. The exception estimate is an absolute count, not a relative estimate inside a rare set.

*Proof.* Negative readings in the height test have already been treated by §3 (in II that argument gives $Gu\le H$, $t\le 10H$, $p\le 4H^3+10H^2$). Now $x=A/B$ modulo $p$, $1\le A,B\le H$, ordered so $u<v$ as before. If $Bu=Av$ take $g=\gcd(u,v)$ in I4 or II1. In II, if $B L_u=A$ use II2. Otherwise $|Bu-Av|\ge p$, $B L_u-A\ge p$, so $Gu\le H$, $t\le10H$ again. Consequently $4G B u^2-A t$, a multiple of $p$ of absolute value $<p$, vanishes. The fraction in II3 is reduced since any common prime divides $p$ and $t<p$. Thus $4G u^2,t\le H$, giving the period bound.

In I change signs in §3 and use
$$
 m=(Bk-Al)/p,\quad n=(4G B u^2-A)/p,\quad N=(B k^2-4A G j^2)/p=mk+Ap.
$$
All are integers, $n\ge0$, and $4Gj\mid m+B-A\ne0$ as $Bu\ne Av$. If $n=0$, use I1. If $N=0$, use I3: $(k,4Gj)=1$ so $k^2,4G j^2\le H$. Otherwise
$$
 (pn+A)(pN-Bk^2)=-AB(p+k)^2,\qquad
 pR=B k^2 n-A N-2AB k,\quad R=nN+AB,
$$
$$
 R+A^2=k(nm+ABt).
$$
If $R=0$, multiply the middle equality by $n$ to get $(kn-A)^2=0$. Hence $n(p+k)=4G B u^2$, i.e. $A/B=k u/j$. Use I2 with $g=\gcd(u,j)=\gcd(u,v)$; the resulting fraction is reduced since $(k,j)=1$.

For $R\ne0$ we again must have $Bk^2>p/2$. Otherwise $n|N|\le16H^2$ by the product identity. If $R+A^2=0$ then $N<0$ and $p A^2\le2AB k$, contradicting $Bk^2\le p/2$ and $p>2H$. Else $k\le17H^2$ by the divisibility ($R+A^2\ge-16H^2$, and if $N>0$ the product identity forces $pN-Bk^2<0$, impossible). Thus $p\le |pR|<5000H^7$, also impossible. It follows that $|m|\ll H^{3/2}\sqrt X$. As in §3 count choices of $G,j$ by divisibility and count solutions to
$$
 (2A p+m k)^2-(m^2+4AB)k^2=-16A^2 G j^2.
$$
This is the stated exceptional set. ∎

## 6. Transfers of either sign

**Corollary (PROVED rel. §5, z78 WILD_ES §6.2 pre-transfer minorant and z79 WILD_ES §8 clean transfer, with their analytic and internal combinatorial inputs; not a new period bound).** For every fixed $0<\kappa<1/4$, at infinitely many ES-soluble primes in $\mathfrak M$ there is no mark with $H_\pm(x)\le\exp((\log p)^\kappa)$. On a sequence of this kind even **arbitrary signed** integral fractional-linear moves from the direct source lift, whose product of maximum absolute row sums is at most $\exp((\log p)^\kappa)$, cannot reach any mark. No restrictions on intermediate states. The direct lift takes $u=r$, largest admissible $v$; it need not minimize the entire source chamber. These are not asserted to be the §4 primes.

*Proof.* Here is the population check needed before removing exceptions. Take $\kappa<\kappa_1<\kappa_2<1/4$. On the clean scales of §4 take a prime $f\equiv3\pmod4$ with $\log f\sim(\log X)^{\kappa_2}$ and use the z78 construction for avoidance through $T=f-1$, with the appended $p\equiv-1\pmod f$ giving an actual solution at II2. Specifically use §6.2 there (including its ET, Shiu, Pólya–Vinogradov, O13 §3 and §5, NT and H4 minorant inputs), **before** its prime transfer. Writing $L=\log(3T)$, the fixed modulus $Q'$ including $f$, level $D$ and mean $\mu$ on the fixed fibre satisfy
$$
 \log(Q'D)+\log(1/\mu)\ll_\delta L^{4+\delta}
$$
for every sufficiently small fixed $\delta>0$. Thus $Q'D\le U$, $Q'/\mu=X^{o(1)}$. The pointwise minorant on the whole unit product has principal coefficient $\mu/\varphi(Q')$ and all Fourier coefficients $\ll\mu/\varphi(Q')$, supported on primitive conductors $\le Q'D$, exactly the interface of z79 §8 (4). Since all primes of the product are below $X$, every prime in the interval is a unit. Applying (4) with the smooth bump gives a lower bound $\gg X\mu/(\varphi(Q')\log X)$ for the **number** of primes avoiding all seven small periods, not just existence. This is $X^{1-o(1)}$. No Gallagher or GRH transfer needed. For $H=\lceil\exp((\log(2X))^{\kappa_1})\rceil$ one has $4H^2<T$, and §5 costs at most $X^{1/2+o(1)}$ exceptions.

One may further require $q\le Z=\exp((\log X)^{\kappa/2})$, where $q$ is the source prime. Indeed among integers $n\in(X,2X]$ the number with $(n/\ell)=1$ at every prime $\ell\equiv3\pmod4$ up to $Z$ is $\le X^{3/4+o(1)}$. With $J$ such primes take the $2b$-th moment of their mean symbol, $b=\lfloor\log X/(4\log Z)\rfloor$. Tuples of square product pair up and contribute $\ll X(2b/J)^b$; others average to zero over a complete period of length $\le Z^{2b}$, so cost at most $Z^{2b}$ in the normalized sum. Fixed-AP PNT gives the estimate. Reciprocity gives the required condition on $q$ outside this set.

At the direct lift $e=d\bmod r<r$, so (2) gives signed height $O(q^2)$ even if $e=0$. Acting on a rational representative multiplies the maximum coordinate by at most the maximum absolute row sum. Thus all endpoints under the stated budget have signed height $<H$. ∎

**Gap (Assessment).** This nonlocal obstruction is about the *net change of modular slope*, not the number of moves. A single move could change the slope by much more. In particular it would be circular to supply the entries of such a matrix by first finding a successful period. The small-period cases of §5 involve actual divisors as in §1; the Pell count does not furnish a solution on the complementary primes.
