# REMDESC — remainder descent in the compact chamber

## §0

Result: Effective $K_{\rm gen}(p)\ll p^{0.1855}$ and $K_{\rm sub}(p)\ll p^{0.1862}$ at primes $1\bmod4$, and a shorter simultaneous capped window at hard primes.            Label: PROVED rel. effective Burgess and fixed-AP PNT (§19); §20 also Pólya–Vinogradov, Weil for Kloosterman sums and effective Linnik; §21 inputs below.
Scope: Pointwise relaxations, **not** a bound for $g$ or a proof or disproof of ES. Exact minimum-cap programming (§22) is restricted to the forced levels.
Review: Cross-model RREMDESC (Claude Opus); scope and pins below.
Triage: RECORD (§§19–21, repository comparison only, priority not checked externally); METHOD-CX (§§2,4,6,10–16,18; infinite families §§11–16,18), BARRIER-SCOPED (§§7–9,22); §17 partial descent only, not a cap record, no iteration to zero.
STATUS delta: §1D pointwise breaks, replace $K_{\rm gen}(p)\ll p^{0.187}$ and $K_{\rm sub}(p)\ll p^{0.198}$ by $K_{\rm gen}(p)\ll p^{0.1855}$ and $K_{\rm sub}(p)\ll p^{0.1862}$ (`notes/z116/REMDESC.md` §§19–20, effective, cross-model reviewed, sketch level for §20). §21 improves the z83 T simultaneous trade (not currently in STATUS); no cap-only change.

### Outcomes and dependencies

At hard primes there is also a **single** capped packet with $4x-p\ll_\epsilon\ell^{1+3\theta+\epsilon}$ and $\operatorname{cap}\ll_\epsilon\ell^{1+2\theta+\epsilon}$ (§21, PROVED rel. effective Burgess, Pólya–Vinogradov, Weil, Mertens, fixed-AP PNT and z83 CAP_POINTWISE B,T; $\ell$ least nonresidue, $\theta=1/(4\sqrt{\mathrm e})$), not an improvement to cap alone.

Conversely §22 unconditionally **programs the exact minimum cap independently** in $[0,E+1]$ at every forced level up to $\ell^{1+1/(20(E+6))}$ for infinitely many inputs per large $\ell$ and $0\le E\le(\log\ell)^{1/100}$ (PROVED rel. BV, Brun–Titchmarsh, Mertens, divisor bound and Dirichlet). This includes a polynomial-length list with both cap-one packets and compact Type II launches but no integral payment on any face in that list. Simultaneously one may have $g(p)=7$ (§22.5, PROVED rel. also the half-dimensional sieve as in z108 SEEDS §4): the first unforced additive window fails but the next solves ES.

Infinitely many soluble hard primes trap even arbitrarily long level-sharing walks allowed to raise the cost to $(\log p)^{1/100}$ (§§11–13); an independent Type I basis change gives a strict partial drop above its threshold (§17; strict on H traps of §18); on a different sequence no mark's slope solves any linear or quadratic equation of height $\le\exp((\log p)^\kappa)$, fixed $0<\kappa<1/4$ (§9).

**Labels:** §§11–13 PROVED rel. z79 WILD_ES §8 clean transfer, fixed-AP PNT, Brun–Titchmarsh, Mertens, Bonferroni, Stirling and §3 quadratic norm count (no abc/BSD/GRH); §§7–9 PROVED (algebraic slopes via a Bombieri–Pila/Heath-Brown style determinant argument in §7, rel. §§5–8 inputs incl. z78 WILD_ES §6.2 pre-transfer minorant, z79 §8 clean transfer and internal unrefereed O13, OMEGA10, H4 Lemma 7b; Lean-checked openai/math abc, weak BSD and elliptic RH, unrefereed); CERTIFIED (finite examples §§2,14.4); CONDITIONAL on Schinzel H (§§14–16: even choosing *any divisor of the pooled product* of the levels, budgets and lifts leaves infinitely many singleton sinks for every fixed cost allowance; no unconditional infinitude or numerical instance of the H templates); §17 PROVED (elementary basis construction, asymptotic consequence rel. genus theory, Siegel and Burgess); §18 CONDITIONAL on H for the isolated inputs.

**Scope:** Actual level graph of §1 (§§11–13); no restriction on arbitrary nonlocal jumps or a bound on chamber minima alone. Separately, low-height algebraic slope transfers (§9) do not cover §1's level changes or CRTWIND roots at chamber moduli. No ES proof or disproof. Different sequence in §4: a unique minimizing source blocks bounded orientation-preserving transfers, but one short sign flip escapes.

### Review coverage

RREMDESC (Claude Opus), live R1–3 on 191c5aa2e, ccc98f936, 9cfc502a3: §2 as detailed there (including suggestion of unrestricted-slack obstruction at 193), ACCEPT §§3,5, sketch-level check §4, ACCEPT-WITH-FIXES §6 (incorporated); R4 on 4220e40de and c6d26d507: ACCEPT-WITH-FIXES §7 at proof-sketch level (not full AG verification; fixes incorporated), ACCEPT §9. R5 checked R4 fixes and accepted §10, coverage there.

R6 on 86b37f6f4: ACCEPT §12 and secondary II at $q$, ACCEPT at proof-sketch level for the sieve (clarifications incorporated); R7 on 2d19611bb and 2e7380246: R6 fixes verified, §13 ACCEPT at proof-sketch level. R8 on 167b079dd: §14.1–3 ACCEPT at sketch level, independent fixed parts, cut lists, coefficient and $q$ tests, replay of the polynomial script. R9 on 86df7df3e ACCEPT §14.4 with independent enumeration. R10 on d94dd7868: §15 CONDITIONAL on H, logic reviewed at sketch level, computations single-implementation (replayed; Lucas-certified factorizations). R11 on 2fab8fc7e: §16 CONDITIONAL on H, ACCEPT at proof-sketch level (not full verification of the fourth affine and growing-$G$ I cases). R12 on dae00d485 ACCEPT §17 mechanics (independent basis checks), §18 CONDITIONAL on H, ACCEPT at sketch level.

R13 on 309a1c9f6 ACCEPT §19 line by line; R14 on 8a1f98892 ACCEPT §20 at careful-sketch level (effective constants beyond the exponents not independently checked). R15 on 43b7f3226 and 210aed7a3 ACCEPT §§21.1–4 at careful-sketch level (not a fresh review of z83–84). R16 on 36f68cc92 ACCEPT §22.1–3 at careful-sketch level. R17 on c7609bebf ACCEPT §22.4 at careful-sketch level. R18 on 31d0a71bb through c1cef3d62 ACCEPT §21.5 at sketch level and the chamber corollary of §22.4. R19 on baa0f4a8e ACCEPT the three-slot dictionary. R20 on 59cdd2012 ACCEPT §22.5 at sketch level (semilinear sieve constants not independently re-derived).

### Conventions and screens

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

**Census (exact C++ search, one full engine; RREMDESC independent Python reproduces all 4519 inputs through $2\cdot10^6$ by class and closed-list hash, plus 16 higher spot checks and full replay of the C++ engine through $10^8$).** Of 179468 primes in $\mathfrak M$ up to $10^8$, 118827 pay at launch. The least depths to a strict drop are 1,2,3,4,5 at respectively 50821,1195,207,4,1 inputs. The first requiring depth three is 85369. The remaining **8413** are closed; the first is **9769**. This concerns all source minimizers, **not** every possible start in every chamber. `gate.txt` breaks down depths by $E$ (−1 means closed), reports the number of distinct levels in closed components, and hashes the increasing list of closed primes by $h\leftarrow(1000003h+p)\bmod1000000007$ from zero.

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
for every sufficiently small fixed $\delta>0$. Thus $Q'D\le U$, $Q'/\mu=X^{o(1)}$. The pointwise minorant on the whole unit product has principal coefficient $\mu/\varphi(Q')$ and all Fourier coefficients $\ll\mu/\varphi(Q')$, supported on primitive conductors $\le Q'D$, exactly the interface of z79 §8 (4). Since all primes of the product are below $X$, every prime in the interval is a unit. Applying (4) with the smooth bump gives a lower bound $\gg X\mu/(\varphi(Q')\log X)$ for the **number** of primes avoiding all seven small periods, not just existence. This is $X^{1-o(1)}$: even the $O(U^3\mu/\varphi(Q'))$ induced-character correction allowed in z79 is negligible in the weighted sum since $U=X^{o(1)}$. This is that note's no-Gallagher seven-period gap with its population retained, pushed through §5, not a new period bound. For $H=\lceil\exp((\log(2X))^{\kappa_1})\rceil$ one has $4H^2<T$, and §5 costs at most $X^{1/2+o(1)}$ exceptions.

One may further require $q\le Z=\exp((\log X)^{\kappa/2})$, where $q$ is the source prime. Indeed among integers $n\in(X,2X]$ the number with $(n/\ell)=1$ at every prime $\ell\equiv3\pmod4$ up to $Z$ is $\le X^{3/4+o(1)}$. With $J$ such primes take the $2b$-th moment of their mean symbol, $b=\lfloor\log X/(4\log Z)\rfloor$. Tuples of square product pair up and contribute $\ll X(2b/J)^b$; others average to zero over a complete period of length $\le Z^{2b}$, so cost at most $Z^{2b}$ in the normalized sum. Fixed-AP PNT gives the estimate. Reciprocity gives the required condition on $q$ outside this set.

At the direct lift $e=d\bmod r<r$, so (2) gives signed height $O(q^2)$ even if $e=0$. Acting on a rational representative multiplies the maximum coordinate by at most the maximum absolute row sum. Thus all endpoints under the stated budget have signed height $<H$. ∎

**Gap (Assessment).** This nonlocal obstruction is about the *net change of modular slope*, not the number of moves. A single move could change the slope by much more. In particular it would be circular to supply the entries of such a matrix by first finding a successful period. The small-period cases of §5 involve actual divisors as in §1; the Pell count does not furnish a solution on the complementary primes.

## 7. A modular square root can jump in height. Does it suffice?

A rational change of slope of small height leaves a short fraction short. A modular square root need not: for instance a square root of $-1$ at our primes cannot have signed height below $\sqrt{p/2}$. The 4-specific CRT switch in CRTWIND also suggests solving a quadratic before choosing the lift. Here is a test allowing an arbitrary **new quadratic at each prime**. It concerns a quadratic for the slope itself, not a local root modulo a chamber level. A quadratic over $\mathbb Q$ which splits already gives two rational targets; irreducible ones are the new case.

**Theorem (PROVED rel. §8 inputs, in particular integer abc, weak BSD over $\mathbb Q$ and elliptic RH as detailed there).** There exists an absolute $\eta>0$ such that at most $O(X^{1-\eta})$ primes $p\equiv1\pmod8$ in $(X,2X]$ have any mark of either type whose slope $x$ satisfies
$$
 F(x,1)=0\pmod p,\qquad F(Y,Z)=aY^2+bYZ+cZ^2\in\mathbb Z[Y,Z]
$$
for any irreducible binary quadratic over $\mathbb Q$ of coefficient height $\le X^\eta$. This is an upper bound on the **primes**, even allowing every choice of coefficient, modular root and corresponding mark. There is no assumption of random splitting.

*Proof.* First fix $F$, and take a sufficiently small absolute $\epsilon>0$, then $0<\eta\ll\epsilon$. The per-form saving will be at least $\epsilon/2$. Dyadic ranges cost $X^{o(1)}$. **Divisor test used for counting:** a specified rational reading $R/S$ in §5 of polynomial height allows $O(1)$ primes since $p\mid F(R,S)\ne0$. All the coordinates used here have polynomial size by §2. Reciprocal orientation can just interchange $a,c$.

In II at least one of $G,j,t$ exceeds $X^\epsilon$ since $p<4G(jt)^2$. Fix the coordinates giving respectively the reading $u/v,4Gu^2/t,4Gju-1$. The product of the fixed coordinates ($uv,Gut,Guj$ respectively) is $O(X^{1-\epsilon})$ by $4Guv=p+t$ and $jt\le2v$. Thus the divisor test suffices. In I discard $j>X^\epsilon$ similarly by $Gu\ll X/j$ and the reading $4G u^2$.

Write as before
$$
 Q=4Gj,\quad D=Qj,\quad k=Qu-p,\quad l=Qv-p,\qquad kl=p^2+D,\qquad k\le p,
$$
$$
 m=F(k,l)/p,\qquad n=F(u,v)/p.
$$
Both are integers since $x=k/l=u/v\bmod p$. Use dyadic scales
$$
 G\asymp X^{1-y},\qquad k\asymp X^{1-\beta},\qquad 0\le y,\beta\le1.
$$
Here $u\ll X^y/j$, $v\ll X^{y+\beta}/j$, $l\ll X^{1+\beta}$. Apply the divisor test to $k^2/D$ (fix $k,G,j$), $ku/j$ (fix $k,u,j$), and $u/v$. Their counts are bounded respectively by
$$
 X^{2-\beta-y+\epsilon+o(1)},\qquad X^{1-\beta+y+o(1)},\qquad X^{2y+\beta+o(1)}.
$$
We may therefore suppose
$$
 \beta\le \min(y,1-y)+3\epsilon,\qquad 2y+\beta\ge1-2\epsilon,\qquad y\ge1/3-2\epsilon.\tag{5}
$$

### 7.1. The lattice gain

Fix $G,j$. The integer vectors $(k,p,l,m)$ lie on the smooth projective quadric
$$
 S:\quad p m=F(k,l)
$$
(in this equation $p$ is a coordinate). An integral change from $(u,p,v,n)$ is
$$
 k=Q u-p,\quad l=Q v-p,\quad
 m=Q^2 n-Q((2a+b)u+(b+2c)v)+(a+b+c)p.
$$
Its determinant has absolute value $Q^4$. On the nine degree-two monomials excluding $p m$ (respectively $p n$ in the source), the determinant has absolute value **$Q^{18}$**. Indeed on all ten it is $(Q^4)^5$; the discarded relation $p m-F(k,l)$ pulls back to $Q^2(p n-F(u,v))$. Passing to monomial bases modulo these monic relations has no other cost. Thus a nonzero nine-row determinant on these monomials is at least $Q^{18}$ in absolute value. The extra power from $n$ being integral is important here.

### 7.2. An auxiliary quadric, or plane

Put $z=X^\beta k/p$ in a fixed compact subinterval of $(0,\infty)$ and $w=D/p^2\ll X^{-1-y+2\epsilon}$. Dividing the coordinates by $p$ and then removing powers $X^{-\beta},1,X^\beta,X^{2\beta}$ gives
$$
 z,\qquad 1,\qquad (1+w)/z,\qquad
 a X^{-4\beta}z^2+b X^{-2\beta}(1+w)+c(1+w)^2/z^2.
$$
Split $z$ into $O(X^{y-\delta})$ intervals of length $X^{-y+\delta}$, for a small absolute $\delta>0$ and $\epsilon\ll\delta$. On any interval the original determinant of nine quadratic rows, **divided by** $Q^{18}$, is at most
$$
 \ll X^{18y+8\beta+18\eta-\sigma},
$$
where $\sigma$ is the sum of the nine smallest weights $i(y-\delta)+h(1+y-2\epsilon)$ for distinct pairs $i,h\in\mathbb Z_{\ge0}$. Indeed removing the displayed scales and $p^2$ from each row costs $X^{18+8\beta}$ (omit $p m$). Expand the nine normalized functions in $z-z_0,w$ around the left end and zero; a repeated monomial gives a zero determinant. Derivatives through any fixed order cost $O(X^{2\eta})$; truncation after degree 100 is sufficient since the minimum positive weight exceeds $.3$ and the sum of the first nine is $\le23$ at the limiting weights. This proves the estimate by multilinearity.

At $\delta=\epsilon=0$ the difference $\sigma-18y-8\min(y,1-y)$ is concave on each half of $[1/3,1]$ cut at $1/2$ (minimum of finitely many affine sums before subtracting). At $1/3,1/2,1$ its values are $4/3,1/2,5$. Thus the exponent is strictly negative for sufficiently small constants in the indicated order, uniformly in (5), by continuity. There is a second homogeneous quadric through all the interval points, independent of $S$. Its coefficients may be taken integral of polynomial size, by minors. For $y>.99$ use just the four linear coordinates instead: the cost exponent is $4y+2\beta+4\eta$ after division by $Q^4$ and the limiting lowest four sum to $3y+\min(3y,1+y)$, again strictly larger. Thus in this range even a plane suffices.

### 7.3. Counting the intersections

All points counted have projective height polynomial in $X$. Their integral representatives are primitive and unique with $p>0$, since $p\nmid k$. Besides $S$ and the auxiliary section they satisfy
$$
 B_0:=kl-p^2=D=4Gj^2.\tag{6}
$$
The quadric $S$ has **no rational line**: a rational line would meet $p=0$ at the vertex $[0:0:0:1]$ since $F$ is irreducible, and through this vertex every line lies in its tangent plane $p=0$, where there are just two conjugate lines. Consequently the components carrying rational points, except for $O(1)$ intersections with conjugate components, are conics or geometrically integral quartics. Indeed the section has degree two or four; a rational cubic component would leave a rational line. We do not count a component contained in $B_0=0$.

Smooth integral quartics (genus one by adjunction) cost $X^{o(1)}$ per interval by §8. The other curves to consider are rational. Each conic with counted points can be parametrized over $\mathbb Q$ by projecting from such a point. A singular geometrically integral quartic has arithmetic genus one, so one double point, rational by uniqueness. Projection from it is birational onto a plane conic: send the point to $[0:0:0:1]$, take a combination of the two quadrics independent of the last coordinate (dependent gradients), and solve the other linearly in that coordinate. The image cannot be a line, as the quartic is not planar. The singular point has polynomial height by elimination of fixed degree; a counted nonsingular point supplies a rational conic point of polynomial height. The plane of a conic component may likewise be chosen by three counted points if needed. These parametrizations and inverses off a bounded set have polynomial-sized coefficients (clear denominators, cancel common binary factors), and the primitive parameter pair has polynomial size. A conic or quartic of this kind thus costs $X^{o(1)}$ if the pullback of $B_0$ has at least two distinct geometric roots, by §8.

It remains to justify the exception when the pullback is supported at a single point. **Only $O(1)$ squarefree $G$ can occur per $F$ in this exception**, independently of the intervals or auxiliary forms; details below. For $y\le.99$ this suffices: for each such $G$ use $Gu\ll X$ and the reading $4G u^2$ for a total of $O(X^{.99})$ primes. For $y>.99$ only plane sections are needed and we give a direct bound there as well.

*Plane sections.* A plane independent of $m$ cuts out a line in $[k:p:l]$. Its intersection with $B_0=0$ has two distinct points unless tangent; a real tangent has $kl-p^2\le0$ throughout, impossible. In the two-point case one can apply the binary bound directly in this plane of triples, using $(k,p,l)=1$. For other planes eliminate $m$ to give the ternary conic
$$
 F(k,l)+p(\alpha k+\gamma p+\nu l)=0.
$$
Here $p$ denotes the coordinate, not a fixed prime. Its projective projection is birational on $p\ne0$ and one can work with this conic of triples directly. A single intersection with $kl=p^2$ means that the restriction at $(k,p,l)=(s^2,sr,r^2)$ is $a(s+\rho r)^4$ with $\rho\in\mathbb Q^\times$, $a\rho^4=c$. Hence the conic equation is
$$
 a(k+2\rho p+\rho^2 l)^2+(b-2a\rho^2)B_0=0.
$$
The second coefficient is nonzero. This fixes the squareclass of $D$ and hence $G$ for each of the at most two $\rho$. For a direct count, $Z=k+2\rho p+\rho^2l$ is positive by (6) and fixed for given $G,j$. Moreover $Z\ll X^{O(\eta+\epsilon)}$ because $\rho$ has height $X^{O(\eta)}$, $G$ is the squarefree representative of a rational of height $X^{O(\eta)}$, and $j\le X^\epsilon$. Since $k Z=(k+\rho p)^2+\rho^2 D$, the rational $k+\rho p$ has $O(X^{1/2+O(\eta+\epsilon)})$ possibilities and determines $k,p$. This count is **global** per $G,j,\rho$, not per interval.

*Singular integral quartic sections.* If the additional quadric contains no $m^2,km,lm$, remove $pm$ using $S$ and apply the ternary conic argument just given: any line factor with rational points gives the linear case, and the projected triples suffice. Otherwise restrict this quadric to the boundary curve $S\cap\{B_0=0\}$ parametrized by
$$
 [k:p:l:m]=[s^3r:s^2r^2:sr^3:F(s^2,r^2)].
$$
This is the whole curve: off $p=0$ this follows by substitution, while both endpoints give the vertex. It is an integral complete intersection (irreducible degree four by the birational parametrization without base points). The restriction is a nonzero binary octic. If the quartic's entire intersection with the boundary is one point, there are only $O(1)$ possibilities for the octic up to scalar: a monomial if supported over the vertex, otherwise a pure eighth power with ratio of extreme coefficients fixed by $a^2/c^2$ (only $m^2$ contributes at the two ends).

For each such restriction the lifts on $S$ form a pencil $Q_0+\lambda B_0$, since the boundary is cut out by $B_0$ there. Only boundedly many members are singular. Indeed Bertini gives smoothness generically away from base points, and at a smooth point of the boundary the nonzero differential of $B_0$ permits at most one singular member. At the vertex, if it is a base point, a $km$ or $lm$ term is present, so the differential is nonzero on $S$ there. Thus the generic member is smooth everywhere. Explicitly take the discriminant of the binary quartic $\det(v S+w(Q_0+\lambda B_0))$ in $v,w$ (symmetric matrices for the quadrics). It is a bounded-degree polynomial in $\lambda$, not identically zero by this generic smoothness. Indeed a singular intersection is equivalent to a repeated determinantal root: a corank-one matrix at a root has derivative in the $S$ direction proportional to the $S$-value on its kernel generator, and a larger kernel always contains an $S$-isotropic vector over the algebraic closure. Here $S$ is nonsingular. This proves the uniform bound on the singular members. Thus only $O(1)$ rational singular integral quartics arise in this case per $F$. For any one of them whose boundary pullback on its normalization $\mathbb P^1$ is supported at just one point, that point is rational and the pulled back binary octic is a rational constant times an eighth power. The squareclass in (6) is then fixed, since changing representatives scales $B_0$ by a square. This proves the asserted exception bound.

Summing the ordinary $X^{o(1)}$ costs over $G,j$ and intervals gives $X^{1-\delta+\epsilon+o(1)}$ per dyadic cell; the separate losses above are admissible. Take $\delta$ small, then $\epsilon$ sufficiently small, then $\eta$ sufficiently small. Summing also over $O(X^{3\eta})$ forms proves the theorem. ∎

## 8. Uniformity in the curve bounds for §7

**Binary bound (PROVED; fixed-degree ideal theory).** Suppose rational points are given by a base-point-free integral binary parametrization of bounded degree with polynomial-sized coefficients and primitive integral parameters of polynomial size. The gcd of its coordinate values divides a nonzero integer of polynomial size independent of the parameters: eliminate on the two affine charts to get bounded integral multiples of powers of each parameter in the ideal, then use coprimality. These Bézout identities have polynomial size by fixed-degree linear algebra. If $B_0=D$ on primitive representatives, its binary pullback therefore takes only $X^{o(1)}$ possible nonzero values, each of polynomial size. For one value, a binary form with two distinct geometric roots has only $X^{o(1)}$ such arguments. To see uniformity, move infinity off the roots by a bounded unimodular change. For each root $\alpha$ of the dehomogenized form with leading coefficient $a_0$, the algebraic integer $a_0(s-\alpha r)$ divides the value times a bounded power of $a_0$ in the splitting field. Its conjugates have polynomial size, hence also polynomial reciprocal size. The degree is bounded, so the rational integer has $X^{o(1)}$ ideal divisors. For one ideal the possible generators differ by units whose logarithms lie in a box of side $O(\log X)$ and are uniformly separated modulo torsion: units of bounded degree with all conjugates bounded form a finite set, and only roots of unity have all moduli one. Two independent linear factors recover $s,r$.

**Genus one bound (PROVED rel. classical height and rank results below, and integer abc, weak BSD and elliptic RH rel. Lean-checked openai/math, unrefereed; scope [z99 LIT_UPDATE §1](../z99/LIT_UPDATE.md), [z113 LIT §§1,3](../z113/LIT.md)).** A smooth integral intersection of two quadrics in $\mathbb P^3$ of polynomial coefficient size has $X^{o(1)}$ rational points of height polynomial in $X$, uniformly for fixed polynomial bounds. Here the following standard consequences suffice:

1. For an elliptic curve over $\mathbb Q$ of conductor $N_E$, $r\ll\log(2N_E)/\log\log(3N_E)$ for the Mordell–Weil rank, by the classical Mestre explicit-formula bound for analytic rank under elliptic RH and rank equality. Only $r=\operatorname{ord}_{s=1}L(E,s)$ from weak BSD is used. Equivalently use the nonnegative squared-sinc test centered at the central point, with Fourier transform a triangle of support $[-L,L]$ in the log-prime variable, $L=\log\log(3N_E)$: the conductor and gamma terms cost $O((1+\log N_E)/L)$ and the prime sum $O(L e^{L/2})$ by Hasse. Modularity gives the completed functional equation.
2. The canonical height of each nontorsion rational point is $\gg\log(2N_E)$ by the Hindry–Silverman bounded-Szpiro-ratio theorem (*The canonical height and integral points on elliptic curves*, Invent. Math. **93** (1988)): over $\mathbb Q$, for $\log|\Delta_{\min}|/\log N_E\le\sigma$, nontorsion points satisfy $\widehat h(P)\ge c(\sigma)\log|\Delta_{\min}|$ with $c(\sigma)>0$. Here integer abc gives that bounded ratio. In fact for minimal invariants $c_4,c_6,\Delta$ we have $c_4^3-c_6^2=1728\Delta$ and $\max(|c_4|^3,c_6^2,1728|\Delta|)\le(2N_E)^{O(1)}$. The common gcd in this relation divides a bounded power of $6N_E$, by minimality (if both valuations at a prime are large, the short equation with coefficients $-c_4/48,-c_6/864$ can be scaled down integrally). Divide out this gcd and apply abc with exponent $1+\epsilon'<6/5$; the radical before division is at most $6N_E$ times the maximum to power $5/6$. A zero invariant is immediate by the gcd bound alone. Conversely $\log|\Delta|\gg\log N_E$ by the conductor-discriminant inequality, with bounded curves harmless.

For clarity about uniformity in passage to an elliptic curve, use a counted point as origin if there is one. Projection from it gives a smooth plane cubic with polynomial-sized coefficients: eliminate the last coordinate between the two quadrics linear in that coordinate, after moving the point to the last axis. The two linear coefficients are independent by smoothness, the projection is birational (no line component), and the genus forces a smooth cubic. The origin's image is the tangent direction in the projection, also of polynomial height. The conversion to Weierstrass form uses only bounded-degree operations. Explicitly at a rational point $O$ on this cubic with tangent divisor $2O+P$, divide a line through $P$ by the tangent to get a function of pole order 2; divide a conic vanishing on $O+2P$ by the tangent squared to get pole order 3. Choose exact orders by Riemann–Roch, including the flex case, using linear equations for these vanishing conditions (the complete spaces of line and conic sections on a cubic). The relation among $1,x,y,x^2,xy,x^3,y^2$ is again bounded linear algebra; complete squares and cubes and scale to an integral short model. All heights remain polynomial, including those of the images of counted points, apart from boundedly many excluded denominator zeros. In particular $N_E\le X^{O(1)}$ and the canonical heights are $O(\log X)$, e.g. by iterating the degree-four duplication formula for $x$ with the polynomial upper bound on coefficients.

Pack the Mordell–Weil lattice modulo torsion using 1–2: the count is
$$
 \ll (1+C\sqrt{\log X/\log(2N_E)})^r=X^{o(1)}
$$
by uniform boundedness of rational torsion (Mazur) and the canonical height pairing. For the last estimate split at $\log N_E=\sqrt{\log X}$, using boundedness of $s\log(1+C/\sqrt{s})$ on bounded positive $s$ in the larger range. This proves the required uniform bound. No uniform assertion of finitely many rational points on genus-one curves is used.

## 9. Combined obstruction and remaining route

**Corollary (PROVED rel. §§5–8).** For fixed $0<\kappa<1/4$, infinitely many ES-soluble primes in $\mathfrak M$ admit no mark with $x=u/v\bmod p$ a root of **any nonzero integral polynomial of degree at most two and coefficient height at most $\exp((\log p)^\kappa)$**. Indeed take the §6 population with the slack $\kappa_1>\kappa$ there and remove also the power-saving exception set of §7. A rational factor gives a fraction of at most the indicated height by the rational root theorem (zero and infinity are not slopes of marks). The small coefficients rule out degeneration to the zero polynomial modulo $p$.

For example, begin at the §6 direct lift $u=r$, make signed integral fractional-linear changes, take **one arbitrary modular square root** if possible, and continue with fractional-linear changes. Even allowing any adaptive choices, a product of maximum absolute row sums $\le\exp((\log p)^\kappa)$ cannot suffice universally. Indeed the lift has height $O(q^2)$ as in §6. The root solves a quadratic at the preceding height, and an invertible subsequent matrix acts on the binary equation by its adjugate, multiplying height by at most a constant times the square of its norm. A singular matrix modulo $p$ gives just a rational slope of small height if defined. Use the corollary at a slightly larger exponent. This permits the root to jump to large rational height in one step. The obstruction is not an assumption that the rational height stays small.

**Norm test (same inputs).** For a concrete large input take the Pell token $p=2z^2-D^2$ of CRTWIND §7. Even allowing any such representation, one cannot always supply the slope by a ratio of integral homogeneous forms in $z,D$ of the same degree $d\le(\log p)^\kappa$ and coefficients at most $\exp((\log p)^\kappa)$ in absolute value. Indeed $p\nmid z$, and $D/z$ squares to 2 modulo $p$. Each form after dividing by $z^d$ reduces to a linear expression in $D/z$ of coefficient height $\le(d+1)2^d\exp((\log p)^\kappa)$. Apply the preceding quadratic obstruction, allowing singular matrices as before. Likewise a single representation $p=z^2+D^2$ gives $-1$ in place of 2. Even if one first cancels common factors of $p$ in the evaluated forms, expand each dehomogenized polynomial in the basis $(T^2-c)^i,T(T^2-c)^i$, $c=2$ or $-1$. Coefficients grow by at most $(d+1)3^d$ by the binomial theorem. At $T=D/z$ the factor $T^2-c$ has $p$-valuation one, and any nonzero linear remainder is a unit for large $p$ (its nonzero norm has size $<p$). A unit quotient therefore uses the same lowest index in both expansions and reduces to a quotient of two such linear remainders. This tests *direct homogeneous output*, not a walk started at the token or at a CM class.

**Screens / assessment.** The quadratic exception estimate is an upper bound on the exact marked tuples after projection, not a local test on squares, composites or numerator eight. The §6 populations use the prime character, both sheets and all levels, and have an actual endpoint outside the avoided range. The result does not constrain the expense of an arbitrary computation with high-height output: even one factorization of a large label or a root taken modulo that label rather than $p$ may evade the hypothesis. In particular nothing here gives a lower bound for the cost of *every* CRTWIND step. A positive argument needs a mechanism for such a genuinely large transfer and a proof of its terminal divisibility, not merely the existence of short polynomial descriptions for some of the data.

## 10. Large jumps by budget factors (METHOD-CX)

Return to §1's partial-state plateau. This time explicitly permit factors of either denominator budget to become new levels. At **any** visible $z=t,L_u,L_v$ the next state may contain, in **any** role, any $3\bmod4$ divisor of
$$
 z,\qquad (p+z)/4,\qquad(z+1)/4,\qquad(pz+1)/4.
$$
This is directed. A second cut requires an actual intermediate state. Factor extraction here can change all three levels and is not subject to the slope bound. The hope was to force escape by a chain of new prime factors even when the first two-budget tests do not pay. For instance 193 is now easy: $3\mid(p+11)/4$ and I $(3,5,1,29,0)$ pays. This is different from the factor walks of [z81 B2_DUALITY](../z81/B2_DUALITY.md) on window labels; it allows all three roles but requires a nonincreasing cost.

**Exact finite check (Python/SymPy, independent coverage below).** Among the 57739 primes of $\mathfrak M$ up to $3\cdot10^7$, the counts by first drop depth $0,1,2,\infty$ are $37587,20143,7,2$. The two infinite-depth sources are **singletons**, even after the extra cuts. Both have unique minimizing lifts, in II, $G=1$.

|$p$|$(t,u,v,e)$|$L_u,L_v$|distinct cut labels|one actual mark outside (II)|
|---|---|---|---|---|
|14634481|$(43,57,64185,2)$|340639,383569567|17|$(3,17,1,215213,0)$|
|16690129|$(59,164,25442,1)$|284707,44167315|15|$(7,73,2,28579,0)$|

At the first, all three budgets at $43$ are prime. At the second, even the available small cuts $3,15$ have no contact at $e\le1$. `cuts-panel.txt` lists all the factors, cuts and resulting states at these two inputs. The scan starts with the divisor test on $(p+q)/4-qe$ for increasing $0\le e<r$ and then uses the exhaustive contacts of §1 at all the indicated divisors, discarding only labels above $2p^2$ by §2. The two displayed payments can be checked by substitution. RREMDESC R5 replayed the full scan, independently reproduced the two closures and all depth counts through $2\cdot10^6$, and checked the two payments. They illustrate the scope sharply: 3 divides the first $u$, and 7 divides the second $j=434$. Cutting *these* coordinates too already escapes. A lookup at an available cut is still B2, not a way of forcing payment.

```sh
ulimit -v 900000; set -o pipefail
timeout 30 uv run --offline --no-project python -B scripts/z116_remdesc_cuts.py panel | diff -u data/z116/remdesc/cuts-panel.txt -
timeout 240 uv run --offline --no-project python -B scripts/z116_remdesc_cuts.py 30000000 | diff -u data/z116/remdesc/cuts.txt -
```

## 11. Infinitely many two-state sinks in the actual level graph

**Theorem (PROVED rel. z79 WILD_ES §8 clean transfer, fixed-AP PNT, Mertens, Stirling and the elementary quadratic norm count in §3).** For infinitely many ES-soluble $p\in\mathfrak M$ the **entire** nonincreasing component of §1 from the canonical launch is exactly two states. On an unbounded sequence of dyadic intervals $(X,2X]$ this holds for $X^{1-o(1)}$ primes. Both states have cost one and are unmarked even after reoptimizing their chambers. This concerns actual level retention in **any** role, including changing both type and coefficient, not just the slope transfers. It does **not** cover taking divisors as new levels (§10), increasing the remainder or going to unbounded auxiliary lifts. It uses neither the density-one bounds in §§5–9 nor a simultaneous primality conjecture.

Use the §4 setup, now with $q\equiv1\pmod7$ as well, and put
$$
 z=(p+16)/q,\quad J_0=(q-3)/8,\quad J_1=(z-3)/8.
$$
Indeed $z\equiv3\pmod8$. Both states are II, $G=1$, and the triples $(t,u,v)$ and all their levels are
$$
 (q,2,qJ_1-2):\quad q,z,W;\qquad
 (z,2,zJ_0-2):\quad z,q,Z,
$$
$$
 W=\frac{(p-3q)^2+16p}{16q},\qquad
 Z=\frac{a_0 p+9}{q},\qquad a_0=\frac{(q-3)^2}{16}=4J_0^2.\tag{7}
$$
The first has $v=(p-3q)/8$. These are substitutions, including $4uv=p-3t$. We force these to be the **only** contacts at cost $e=0,1$ at any of $q,z,W,Z$. The small level needs a sieve on both budgets, including their *shifted divisors*. At the three large levels integrality and a Pell bound do most of the work. The imposed digit at $Q$ still gives the genuine solution of §4.

### 11.1. Presieving the budgets

Use the same clean scales as §4 but increase the constant $C$ in $X=\exp(C\log U\log\log U)$ so the absolute error sum in z79 §8 (4) is $O(X(\log X)^{-100})$. This follows from the displayed proof there: take $Cc$ sufficiently large in the zero-density integral, with the same clean-scale zero-free constant $c$. Write $L=\log X,J=\log L$ and
$$
 R=\exp(L/J^4),\qquad R_0=\exp(L/J^6).
$$
At odd primes $\ell<q$ allow **all** the unit squares excluding $-q,3q,-1/q$. This also makes $C_1=(p q+1)/4$ prime to $F$ of §4. At 3 and 7 use $q\equiv1$ there; at 5 the two excluded values $-q,-1/q$ coincide when they are squares, and $3q$ has the opposite sign. At larger odd primes there are $\gg\ell$ allowed digits. The fixed digits at $2,q,Q$ are unchanged and $Q>4q$. All three budgets
$$
 M=(p+q)/4,\qquad C_1=(p q+1)/4,\qquad V=(p-3q)/8
$$
are odd and coprime to $F$. Our population $\mathcal P$ also requires all three to be **$R$-rough**, i.e. have all primes $>R$.

For **each** allowed class modulo $F$ the population in $(X,2X]$ is $\gg X L^{-3+o(1)}/(\varphi(F)L)$. Indeed from the primes of this class delete the at most three forbidden unit classes modulo each $q<\ell\le R$, $\ell\ne Q$. The product density among units is $L^{-3+o(1)}$ by Mertens: any coincidences occur only at prime divisors of nonzero integers of size $q^{O(1)}$. Lower Bonferroni to an odd order between $100J$ and $100J+3$ costs $O(L^{-20})$ in this product by the exponential tail at $3J+O(1)$. The moduli are $\le F R^{100J+3}\le U$. Use the clean transfer with the same nonnegative smooth prime weight on this minorant, expanded in characters. The sum over terms of absolute bounds for the coefficient of **any one** primitive character is $\le\varphi(F)^{-1}\prod(1+3/(\ell-1))=L^{3+o(1)}/\varphi(F)$, since each induces at most one character per modulus. Thus the absolute error is negligible. All primes in the interval are units. In particular $|\mathcal P|=X^{1-o(1)}$.

**Upper sieve conventions.** Below the band consists of $q<\ell\le R_0$ excluding $Q$ and $\omega_0$ counts distinct band primes. All band estimates may omit primes dividing any nonzero integer of polynomial size in $X$: they have reciprocal mass $o(J)$ by splitting at $L^2$. The remaining mass is $J+o(J)$. On a progression of length at least $R^{1/4}$, when the band primes used are coprime to the step, deleting $h$ distinct classes per prime and weighting one more distinct class by $\lambda\in(0,1]$ costs a factor at most
$$
 L^{-h-1+\lambda+o(1)}.\tag{8}
$$
Here $h\le4$, the extra class is unnecessary at $\lambda=1$, and this is an **upper** bound on the weighted count relative to length. Use even Bonferroni through $2\lceil100J\rceil$, with independent thinning of the weighted classes as in §4. The error in the product is $O(L^{-20})$; the total rounding is $R_0^{O(J)}=R^{o(1)}$. In particular the harmonic sum over $R$-rough integers $1\le n\le X^2$ is $L^{o(1)}$ (Euler product or (8) on dyadic blocks above $R$). Restricted to $n>1$ and one class modulo $q$, it is $\le L^{o(1)}/q$ by (8) with $h=1$.

For $N=M,C_1,V$, an $R$-rough $d\le X^{.8}$ divides $N$ on at most a proportion $L^{o(1)}/d$ of $\mathcal P$. Fix the progression modulo $F d$ and apply (8) with $h=4$ to the four zero classes from $p,M,C_1,V$, omitting conflicts, then compare to the population lower bound. This already excludes the following events outside $o(|\mathcal P|)$:

* A divisor $1<r\le2\sqrt X$ of $V$ is $\pm1,\pm2\bmod q$, by the restricted harmonic sum.
* $N=M,C_1$ has a factorization $N=A B C'$ with $A/B\equiv-1$ or (for $M$) $-1/p\bmod q$. Indeed fix the two factors other than a largest, of product $\le N^{2/3}$. They are not both 1: the target is none of $1,N,1/N$ modulo $q$ by $M\equiv-4,C_1\equiv1/4$, $q$ large. With one fixed, the other is restricted to at most two classes by the ratio equation and the fixed $N\bmod q$. Sum with the class restriction on a factor $>1$. The upper bound is $L^{o(1)}/q$.

### 11.2. The shifted-divisor loss at $q$

At level $q$, primary contacts in either type use $Guv=N$ at cost zero, and $G(uv+q)=N$ at cost one, with $N=M,C_1$ respectively and $u+v\equiv0\pmod q$. Secondary I contacts have $G(uj+e)=M$, $4Gu^2\equiv-1\pmod q$ (here $u$ denotes the arm bearing $q$, not necessarily smaller). At cost zero these give $u/j\equiv-1/p$. Thus §11.1 excluded all three zero-cost tests. At cost one $G=1$ is impossible for both I tests by $q\equiv3\pmod4$. For primary II at $G=1$, $uv=2V$, so the exclusion on $V$ leaves only the first state of (7).

For the remaining cost-one tests write $T=N/G=uv+d$ with $G,T>1$, both $R$-rough. Here $d=q$ in the primary cases, $d=1$ in secondary I where $v$ now denotes $j$. For primary contacts $v\equiv-u\pmod q$ and $T\equiv-u^2$. For secondary I,
$$
 uv+1\equiv-pu^2\pmod q.
$$
Thus fixing either factor of $uv$ permits $O(1)$ classes for the other; fixing the smaller factor permits $O(1)$ classes for $G$ since $T\equiv N/G$. We show **none** of these contacts occurs on a proportion $1-o(1)$ of $\mathcal P$.

Put $\lambda=.7$. First discard all cases with $\omega_0(T-d)\ge1.4J$. Use the binomial moment of order $b=\lfloor .4J\rfloor$ as in §4, with products $m$ of $b$ distinct band primes, so $m=R^{o(1)}$.

* For $T\le X^{2/3}$ sum the proportion bound $L^{o(1)}/T$ over $R$-rough $T>R$ with $m\mid T-d$. Its sum is $\le L^{o(1)}/m$ by (8) on each dyadic block of $T$, $h=1$, and $O(L)$ blocks.
* For larger $T$, fix $1<G\le X^{1/3+o(1)}$. The conditions $G\mid N$, $m\mid N/G-d$ cost at most $L^{o(1)}/(Gm)$ by the same four deletions modulo $F G m$ as in §11.1. Sum over rough $G$.

Thus the moment summed over choices of the factorization $N=GT$ costs $L^{o(1)}(J+O(1))^b/b!$. Division by $\binom{\lceil1.4J\rceil}{b}$ gives $o(1)$ by Stirling. It remains to count with weight $\lambda^{\omega_0(uv)}$, then multiply by $\lambda^{-1.4J}$.

**Small $T$.** Use the same proportion bound for $T\mid N$. Order the factors as $r\le s$ and bound $1/T\le 1/(rs)$. For given $r$, $s\gg\sqrt R$ is restricted to $O(1)$ classes modulo $q$. On each dyadic block of $s$ delete the zero of $rs+d$ and weight the zero of $s$ by $\lambda$ at band primes not dividing $r$; these are distinct. By (8) the harmonic cost after summing blocks is $\le L^{\lambda-1+o(1)}/q$. The factor $\lambda^{\omega_0(r)}$ is charged separately; thus no repeated prime was charged twice. Its harmonic sum is $\le L^{\lambda+o(1)}$ by the Euler product. The total weighted cost is $\le L^{2\lambda-1+o(1)}/q$.

**Large $T$.** Again put $r=\min(u,v)$, $s=\max(u,v)$. For given $r,G$ the condition $G r\mid N-Gd$ fixes a class modulo $G r$ ($q\nmid r$ for primary $C_1$ since $T\not\equiv0\pmod q$). Here $G r\le\sqrt{GN}\le X^{2/3+o(1)}$. In a compatible fixed progression modulo $F$ apply (8) on the combined class with the same four deletions, additionally weighting the zero of $s=(N-Gd)/(Gr)$ by $\lambda$. For **all** these operations skip band primes dividing $Gr$, costing at most $L^{o(1)}$ by §11.1. This zero is distinct except at primes dividing a nonzero polynomial-sized integer. Indeed the additional root in $p$ is respectively
$$
 q(4G-1),\qquad (4Gq-1)/q,\qquad 4G-q
$$
for primary II, primary I and secondary I; none equals $0,-q,-1/q,3q$ for $G>R$. Averaging over the allowed $F$ classes therefore gives weighted proportion at most
$$
 \frac{L^{\lambda-1+o(1)}}{Gr}\,B(r)\lambda^{\omega_0(r)},\qquad
 B(r)=C_0^{\omega((r,F))}q^{[q\mid r]}Q^{[Q\mid r]}
$$
with $C_0$ absolute. Indeed at each odd $\ell<q$ dividing $r$ the length loss $\ell$ from combining the moduli is compensated up to an absolute factor by the $\gg\ell$ allowed digits, of which at most one is compatible. At 2 the loss is bounded, and at $q,Q$ we explicitly pay for it. We have used a uniform lower bound per allowed class, not an independence assumption about the surviving primes.

Sum first over rough $G>1$ in $O(1)$ classes modulo $q$, at harmonic cost $L^{o(1)}/q$. The harmonic sum in $r$ of $B(r)\lambda^{\omega_0(r)}$ is still at most $L^{\lambda+o(1)}$: the primes below $q$ cost $\exp(O(\log\log q))$, the two individual factors $q,Q$ only $O(1)$ each. This gives the same bound as for small $T$. Removing the weight now costs altogether $L^{2\lambda-1-1.4\log\lambda+o(1)}/q=o(1)$ as in §4.

**Secondary II at $q$.** This remaining small-budget case needs no sieve. We have $4G(ju+e)=q+1$, $G u^2=4+h q$ with $h\ge0$, by $p\equiv-16\pmod q$. Thus
$$
 G u(u-4hj)=4+h(4Ge-1).
$$
At $e=0$, use instead $u(q+1)=4j(4+h q)$: $u\equiv16j\pmod q$, $u<q$, so either $u=16j$ (impossible as $q+1\equiv4\pmod8$), or $j\ge q/16$ and $Gu\le 4(q+1)/q$, forcing $h=0$. At $e=1$, if $h>0$ then $u\ge4hj+1$, so $4Gh+G\le4+(4G-1)h$, hence $G+h\le4$ and $u$ bounded, impossible for large $q$. Thus $G u^2=4$, or $G=1,u=2$, and only $e=1$ works, giving the second state of (7). This completes the level $q$.

## 12. The three large levels in (7)

**PROVED, completing §11.** We need only discard $O(X^{3/4+o(1)})$ further primes, negligible even in the presieved progression. Every fixed power of $q$ is $X^{o(1)}$; all comparisons are for sufficiently large $X$. For the two affine levels use
$$
 S=(a p+b)/q,\qquad (a,b)=(1,16)\ \text{or}\ (a_0,9),\qquad a_0=4J_0^2.
$$
In particular $S=X^{1+o(1)}$. Every I contact at cost 0 or 1 has $G\ge q$: CRTWIND §4 gives $(G/p)=-1$ by reciprocity already on the chamber, and all primes below $q$ are residues. We always use both possible arms at a secondary label.

**II primary $t=S$.** Order $u<v$. Then $Gu=X^{o(1)}$ by $v\ge S/2$, and $S\mid 4aG u^2-b$. Thus $4aGu^2=b$, forcing $a=1,b=16,G=1,u=2$. Then $L_u=q$ and §11 applies.

**II secondary $L_u=S$.** Write $h=4Ge-1$, so $S=4Gju+h$, $Sv=pj-hu$. In particular
$$
 S(qj-av)=bj+a h u,\qquad S\mid a h^2-4Gb j^2.\tag{9}
$$
If $Gu\le 2b$ we again have $4aG u^2=b$ by the level equation, already treated. If $Gu>2b$ and $j>2a$, the right side of the first identity has absolute value $<S$ since $|h|\le4G$, $S\ge4Gju-1$. Thus it vanishes. This requires $e=0$ and $b j=a u$, $qj=a v$, giving $a t=q+b$. Only $a=1$ is possible and $u=16j$ contradicts $S=z\equiv3\pmod8$.

Thus take $j\le2a$. For $G<X^{.4}$ the second condition in (9) is equality to zero. At $e=0$ this is impossible ($a=1$ or $a=4J_0^2$ with $3\nmid J_0$). At $e=1$ it forces $G=1$ since $a,b$ are squares, then $a=a_0,j=J_0$, the second row in (7) with the larger arm (the equation for $S$ determines $u$). For $X^{.4}\le G\le X^{.9}$ use $u\le X^{.6+o(1)}$ and
$$
 S[j(qj-av)-a e]=b j^2-a e h-a j u.
$$
The right side is $o(S)$, so zero, impossible for $e=1$ and giving the same excluded $bj=au$ case for $e=0$. Finally if $G>X^{.9}$ then $u\le X^{.1+o(1)}$, $v=X^{o(1)}$ since $Gju\gg S$, and
$$
 4G[q(ju+e)-a(uv+e t)]=b+q-a t.
$$
Both sides vanish by size. Again $a=1$ and $t=q+16$; then $u(u-16j)=16e$, either impossible or the same excluded $u=16j$.

**I secondary $L_u=S$.** Put $B=b+4aG e$. Then
$$
 (q+a)S-B=4aG ju,\quad S\mid B^2+4G a^2 j^2,\quad S[(q+a)u-a jt]=B u-a j.
$$
The second condition uses $L_uL_v=(p-4Ge)^2+4Gj^2$. The equality $Bt=q+a$ is impossible: at $e=1$ we have $G\ge q$, and at zero $16\nmid q+1$, $9\nmid q+a_0=(q+1)(q+9)/16$. If $G<X^{.1}$ let $V_1=(B^2+4G a^2 j^2)/S$. We have $4G u^2\ge S-1$ and $4G a^2 j^2\ge S-B^2$, hence $t,V_1\le X^{o(1)}$ by the first identity. Now
$$
 S[t V_1-(q+a)^2]=t B^2+V_1-2B(q+a),
$$
so both sides vanish, forcing $Bt=q+a$.

For $G\ge X^{.1}$, if $j>X^{.01}$ then $B u+a j=o(S)$ by the first identity and $u\ge1$, so the third forces $Bt=q+a$. Otherwise $j\le X^{.01}$, so $S\le B^2+4Ga^2 j^2$ implies $G\gg X^{1/2-o(1)}$ and $u\le X^{1/2+o(1)}$. Use
$$
 S[(q+a)ju-a j^2 t-e(q+a)]=b j u-e B-a j^2.
$$
If $G\le X^{.9}$ this forces zero on the right. At $e=0$, $b u=a j$ gives $bt=q+a$ by the original third identity. At $e=1$, $4aG=b j u-b-a j^2$ determines $G$ from $j,u$, then $p$ is determined from $(q+a)S-B=4aG ju$ and $S=(ap+b)/q$. This costs at most $X^{.51+o(1)}$ primes. For $G>X^{.9}$, $u\le X^{.1+o(1)}$ and
$$
 S[a(ju+e)t-(q+a)u^2]=a(ju+e)-b u^2,
$$
again forcing $bt=q+a$.

**I primary $t=S$.** Order $u<v$, $k=4G(ju+e)-p$. Then $kG j^2\le X^{1+o(1)}$ by §2. Put $A=Ga j^2-q$, $B=b+4aGe$. Then
$$
 G a(v-u)^2=A S^2+B S-a.
$$
Negative $A$ is impossible by $G\ge q$. Zero $A$ fixes $G,j$ up to divisor-many choices, and gives at most $X^{1/2+o(1)}$ possible primes by counting $v-u$ ($B\ne0$ whenever possible). For $G j^2\le X^{.75}$ and $A>0$ use
$$
 (2A S+B)^2-4A G a(v-u)^2=B^2+4a A.
$$
For each $G,j$ this costs $X^{o(1)}$ pairs by the norm argument of §3, uniformly since the right side is nonzero and all bounds are polynomial. There are $O(X^{.75})$ such $G,j$.

For larger $G j^2$ we have $k\le X^{.25+o(1)},u\le X^{.625+o(1)}$ by $4Gu^2=kS-1$, and $j\le X^{.5+o(1)}$. If $j>X^{.01}$, both sides of
$$
 S(a k j-q u)=(a k-b-4aG e)u+a j
$$
vanish by size ($Gu\ll X/j$), giving $q=k(b+4aGe-a k)$. Thus $k=q$, and $4aG e=1+a q-b$, impossible by $G\ge q$ and $b<q$. For $j\le X^{.01}$, we have $u\le X^{.26+o(1)}$ since $Gju\ll X$. Use
$$
 S[a k(ju+e)-q u^2]=a(ju+e)+(a k-b)u^2.
$$
The right side is $o(S)$; vanishing gives $q=k(b-a k)$, impossible for large $q$.

**Quadratic level $W$.** A primary II contact is impossible by size. At a secondary II contact write $W=L_v$ with $v$ larger, since $L_u\ll p$ on the smaller arm. From $4Guv\le2p$ and $t W=p+4Gv^2$ we get $G u^2 t\ll p^2/W\ll q$. With $h=4Ge-1$ we must have
$$
 4G u^2 t W=(p-h t)^2+4G u^2p.
$$
Compare coefficients in $p$ with (7). Here and below a polynomial identity follows because after clearing denominators the coefficients are integers of size $q^{O(1)}$ and $p$ is larger than their sum of absolute values. We get $4G u^2t=16q$, $4G u^2-2h t=16-6q$, $h^2 t^2=9q^2$. Hence $h t=3q$, $G u^2=4$, giving only the first state in (7).

At a primary I contact with $t=W$, the smaller $k=L_u$ satisfies $kG j^2\ll q$. Now $4G j^2 k W=(p+k-4Ge)^2+4G j^2$, so $4G j^2 k=16q$, impossible since $G\ge q$ and $k\equiv3\pmod4$.

At a secondary I contact the companion $k$ satisfies $k W=(p-4Ge)^2+4G j^2$, $p+k=4G(ju+e)$ and $k\ll q$. If $G<X^{.1}$, substituting $4G j^2=(p+k-4Ge)^2/(4G u^2)$ gives
$$
 k=16q+4q/(G u^2)+O(X^{-.9+o(1)}).
$$
Since $k\equiv3\pmod4$ and $G\ge q$, this requires $4q/(G u^2)$ within $o(1)$ of 3, hence $Gu^2\ll q$ and exact equality by denominator size. This contradicts $3\nmid4q$. If $G\ge X^{.1}$ then $4G j^2\ll X^{1.9}$; hence $e=1$ and $G\ge X^{1-o(1)}$ since $k\ne16q$. More explicitly $|(1-4Ge/p)^2-1|\gg1/q$ forces $G\gg p/q$. Thus $n=ju+1\ll q$, $4G=(p+k)/n$. Comparing the leading and constant terms gives
$$
 k/(16q)=(n-1)^2/n^2,\qquad 9kq/16=k^2/n^2+k j^2/n.
$$
The first implies $n^2\mid16q$, $n=2$ or 4, and odd $k$ forces $n=4,k=9q$. The second then fails. This finishes all four levels, proving §11. ∎

## 13. The trap persists under a growing allowance

**Theorem (PROVED rel. §11 inputs and Brun–Titchmarsh).** In §11 one can arrange that even if one permits **all** costs $0\le e\le E=\lceil(\log(2X))^{1/100}\rceil$, at arbitrary depths, the launch component contains just
$$
 \mathrm{II},\qquad t\in\{q,z\},\qquad G=1,\qquad u=2,\quad v=(p-h t)/8,\qquad h=4e-1,\quad 1\le e\le E\text{ odd}.
$$
These really are states, since $q,z,h\equiv3\pmod8$ and $p=qz-16$. All contain both $q,z$. The high third labels in the two cases are
$$
 W_h=\frac{(p-hq)^2+16p}{16q},\qquad Z_h=\frac{a_h p+h^2}{q},\qquad a_h=(q-h)^2/16=4J_h^2,\quad J_h=(q-h)/8.
$$
Thus the entire component has $2\lceil E/2\rceil$ states and no mark. In particular this is a restriction on the size of a necessary temporary increase, **not** on the length of a loan. Here are the changes in the proof of §§11–12.

**Choice of digits.** Require that neither $q+1$ nor $z+1$ be divisible by the square of any odd prime $\ell\le5E$, and that $h^2\nmid q+a_h$ for the above $h$. To choose $q$, require $q\equiv3\pmod8$ and $q\equiv1$ at every odd prime up to a sufficiently large **fixed** $P_0$, except $2\bmod17$. This ensures the required fixed conditions of §11. Avoid $q\equiv-1\pmod{\ell^2}$ and $q\equiv2h-16\pmod{h^2}$ (the latter is exactly the forbidden divisibility since $q\nmid h$). These are already excluded if $\ell$ or any prime of $h$ is at most $P_0$. For the rest, Brun–Titchmarsh in the fixed progression with each further condition costs at most an absolute constant times $\sum_{n>P_0}1/\varphi(n^2)$ of its fixed-AP PNT count, less than a half for $P_0$ large: the interval has length comparable with $q$, and each new modulus is $\le25E^2=q^{.02+o(1)}$. Choose $Q$ as before but avoiding $Q m\equiv\pm2\pmod q$ for $1\le m<q^{.98}$. This deletes at most $2q^{.98}$ candidates in the interval of length $q$, harmless by fixed-AP PNT. For $z+1$, exclude $p\equiv-q-16\pmod{\ell^2}$ when choosing the small digits. At least $\ell-1$ lifts of each allowed first digit survive. Enlarge $F$ accordingly ($\log F$ increases by $O(E)$). Thus the compatibility cost $B(r)$ of §11.2 still applies even when $\ell^2\mid r$, by increasing $C_0$ by an absolute factor.

**Shifted budgets.** For $1\le e\le E$ take $d=qe$ in the primary cases, $d=e$ in secondary I. The latter congruence now reads $uv+e\equiv-pu^2\pmod q$ with $u$ a unit. The same bounded-class assertions hold since $e<q$. The sieve for $G>1$ is unchanged: $d$ has no band prime factor; the extra roots use $Ge$ in place of $G$ and cannot coincide over $\mathbb Q$ with a forbidden root. The high-tail bound is $L^{-I(1.4)+o(1)}$, $I(x)=1-x+x\log x$, $I(1.4)>.07$, and the weighted bound after removing the weight is $L^{-.10+o(1)}$ or smaller. Summing over $E$ remains harmless.

At $G=1$ only primary II needs checking. For $e>1$ repeat the large-$T$ tilt with $G=1$ (the extra root $q(4e-1)$ is distinct). The smaller factor $r$ must be $\pm2\pmod q$; $r=2$ is precisely the stated family and occurs just at odd $e$. For $r>2$ the harmonic bound replacing the restriction on $G$ is
$$
 \sum_{2<r\le2\sqrt X,\ r\equiv\pm2\ (q)}\frac{B(r)\lambda^{\omega_0(r)}}r
 \le q^{-.99} L^{.99\lambda+.01+o(1)}.
$$
Indeed if $Q\mid r$ first remove **one** $Q$, paying its factor in $B(r)$ by $1/Q$; $q$ never divides $r$. In either case the remaining argument is $\ge q^{.98}$ in a prescribed class. The harmonic sum in that class with weight $\lambda^{\omega_0}$ alone is $\le q^{-1}L^{\lambda+o(1)}$ as in §4: below $q^3$ use $O(q^{-.98}+q^{-1}\log q)$, above use the band with cutoff $\min(R_0,Y^{1/J^2})$ on the dyadic block of scale $Y$, omitting $Q$. The unrestricted harmonic sum of $C_0^{100\omega((r,F))}$ is $\le L^{1+o(1)}$ by Euler products. Hölder gives the display. The extra cost relative to §11.2 is $L^{.013+o(1)}$, still leaving a saving after summing over $E$: the exponent in this low-tail term is $2\lambda-2-1.4\log\lambda+.013+.01+o(1)=-.07765\ldots+o(1)$. Cost one was already treated using $V$.

**Secondary II at $q$.** For $e>0$ write $Gu^2=4+nq$. If $n=0$, $G=1,u=2$ as required. Otherwise the identity of §11.2 gives $w=u-4nj\ge1$ and
$$
 n[4G(e-jw)-1]=G w^2-4.
$$
If $e\le jw$, this forces bounded $G,w,n$ and $jw\le e+O(1)$, impossible by $q+1=4G(ju+e)$. Otherwise $jw<e$, $n\le w^2$, hence $ju+e=O(E^2)$, $G\gg q/E^2$. Reducing modulo $G$ forces $n=4$. Thus $w=4d$, $e=d^2+4jd$, $ju+e=(4j+d)^2$, a forbidden odd square factor of $q+1$ ($4j+d\le5E$, necessarily odd).

**Affine levels.** In §12 replace $(a_0,9)$ by $(a_{h_0},h_0^2)$ for any one of the source labels $Z_{h_0}$, keeping $(1,16)$ for $z$. All the small coefficients, including the candidate $e$, cost only $X^{o(1)}$. Primary II still requires $L_u=q$. For secondary II take $h=4Ge-1$ as there; in (9) replace the large-$j$ cutoff $2a$ by $2a(E+1)$. For small $G$ the equality $a h^2=4Gb j^2$ forces $G=1$ since $a,b$ are squares. At $z$ it has no solution by parity. At $Z_{h_0}$ it gives $|h| J_{h_0}=h_0 j$. Since $(h_0,J_{h_0})=1$, $J_{h_0}\mid j$. But $S$ is both $h_0\bmod4J_{h_0}$ and $h\bmod4j$, forcing $h=h_0$, as desired. In the middle-$G$ equation the right side still cannot vanish at positive $e$. At large $G$ we get $a=1$, $u(u-16j)=16e$ as before. For $e>0$ put $u=4d$ to get $ju+e=d^2$, $5\le d\le e$. This contradicts the square exclusion on $z+1$.

In secondary I the equation $Bt=q+a$ is still impossible, now by the choice of $q$ at $e=0$ on $Z_{h_0}$ and by $G\ge q$ at all positive $e$. In the middle range the only change in counting is that $4aG e^2=b j u-e b-a j^2$ at $e>0$. Primary I is unchanged, with $B=b+4aGe$ and the same exclusion $4aG e=1+a q-b$ in the large-$j$ case. Thus all the exceptional counts of §12 are still $O(X^{3/4+o(1)})$ in total.

**Quadratic levels.** In the II coefficient comparison for $W_{h_0}$ the identities now require $h t=h_0 q$ (negative sign impossible by the linear coefficient), $Gu^2=4$, yielding exactly the asserted state. Primary I and small-$G$ secondary I use the same leading terms. At large $G$ in secondary I, we now have $n=ju+e\ll q E$ since $G e\gg p/q$. Comparison gives
$$
 k/(16q)=(n-e)^2/n^2,\qquad k h_0^2 q/16=k^2 e^2/n^2+k j^2/n.
$$
The reduced denominator of $(n-e)/n$ is 4 by oddness of $k$ and $q$ prime. Its numerator is 1 or 3. Thus $16 k e^2/(qn^2)=9$, whereas $0<16j^2/(qn)\le16n/q=o(1)$ since $n\le4e$ by the same fractions. This contradicts integrality of $h_0^2$, completing the proof. ∎

**Scope.** The forced prime $Q$ gives ES but does not permit a level-sharing walk under this bound. This rules out even a fixed amount of temporary overspending in §1 (and the indicated growing amount), not a rank charging only the row minimum while allowing arbitrary other lifts to define incidence. Neither this nor §10 tests unrestricted changes of all levels.

## 14. Even cuts on the lift coordinates (CONDITIONAL on Schinzel H)

**Theorem.** Assume Schinzel's hypothesis H for finite lists of polynomials of degree at most three. For infinitely many ES-soluble primes $p\in\mathfrak M$ with canonical $q=227$, the directed nonincreasing search of §10 has an exact singleton sink, **even** if any divisor of $u,v,j$ can also be the shared level (on the target side, in any of the three roles). The only state reached has $e=1$. No claim for chaining two cuts without an intermediate state, taking a product from several budgets, charging only the chamber minimum, or unrestricted loans. In particular §§13 and 14 concern **different** primes and graphs. Infinitude is conditional; I have no numerical instance of this private-prime template. §14.4 gives two unconditional examples of the graph obstruction at different $q$.

The reason for including the three extra sources is that just these cuts escape the two §10 examples. For the new construction take
$$
 q=227,\quad A=(q+1)/4=57,\quad r=34=(3q-1)/20,\quad v_0=(p-3q)/(4r).
$$
Prescribe $p$ close to 1 at finitely many primes, *except* close to 4 at 5 and 37, and close to $q-4r^2$ at $q$. Thus $p\equiv143\pmod q$, a nonsquare, and we take square digits at every prime below $q$, with $p\equiv1$ to high precision at 2. In particular $p$ is hard, $v_0$ is integral and $q\mid r+v_0$. Our state is II at $(t,G,u,v,e)=(q,1,r,v_0,1)$, with
$$
 z=L_r=(p+4r^2)/q,\qquad W=L_{v_0}=\frac{(p-3q)^2+4r^2p}{4r^2q},\qquad j_0=(z-3)/(4r).
$$
We show it is the only contact at cost 0 or 1 at **any** permitted cut, including $q$. This also proves the launch condition. The exceptions at 5 and 37 matter: with the digit 1 at both, $4625=5^3\cdot37$ divides $z$ and the label $z/4625$ permits the II state $t=4625q,u=r,G=e=1$.

### 14.1. The finite polynomial list

For a nonconstant rational polynomial $Y$ below we ask that $Y(p)$ equal a fixed part times a single large prime (its **private prime**). Its fixed part $D(Y)$ uses the valuations at 5 and 37 of $Y(4)$, the valuation at $q$ of $Y(q-4r^2)$, and at every other prime those of $Y(1)$. Here all these evaluations used are nonzero and the indicated valuations are nonnegative; all $q$-valuations are zero. Constants use their ordinary factorization. The lists below and the small arithmetic tests in §§14.2–3 are checked by `scripts/z116_remdesc_private.py` (`private.txt`, exact SymPy integer arithmetic and irreducibility over $\mathbb Q$).

1. Include $p$. For $T=q,z,W$, use $T,(T+1)/4,(p+T)/4,(pT+1)/4$; also use $r,v_0,j_0$. Include all the nonconstant polynomials. Their fixed parts in these four groups, with constants in parentheses, are
$$
 (227),(57),57,57;\quad 1,6065,1213,1213;\quad 2525,82,82,82;\quad (34),1,29.
$$
Thus the entire cut list consists of the constants $3,19,q$ and $S=Y/d$ for each nonconstant cut source $Y$ in this step and $d\mid D(Y)$ such that $Y(1)/d\equiv3\pmod4$ in the 2-adic sense. Indeed a divisor using the private prime omits exactly such a fixed factor $d$. There are 14 affine, 12 quadratic and two cubic labels. Discard the cubic ones by §2's $2p^2$ bound for actual levels.
2. For every remaining $S$, including the three constants, include $(p+S)/4$ and $(pS+1)/4$. For each affine $S$ also include $(S+1)/4$.
3. For each $g\mid A$ include $(p+q)/(4g)-qe$, $e=0,1$; the fixed parts for $g=1,3,19,57$ respectively are $(57,34),(19,208),(3,224),(1,5650)$ in this order of costs.

**Realization.** There are 80 distinct polynomials up to scalar, total degree 132; each has positive leading coefficient and is irreducible. At $q$ the digit used above works for every polynomial (the script reports $\lambda=1$ for $p\to q\lambda-4r^2$). At the other primes integrality also follows directly from the source divisions, then $d\mid D(Y)$ and the cut's mod-4 test. Take a finite set of primes containing every prime through 227, every prime of every fixed part, and all primes of denominators and nonzero leading coefficients. Require $p$ close enough to the indicated digits to realize the valuations, the cut residues mod 4 and all finite congruences used below. On this progression each $Y(p)/D(Y)$ is an integral polynomial in the progression variable and is a unit at every selected prime (increase the modulus as needed). For explicit solubility choose a fixed $L>0$ with $-4L^2$ not a root of any listed polynomial. At a fresh sufficiently large prime $R\equiv-1\pmod{4L}$ by Dirichlet, require $p\equiv-4L^2\pmod R$, avoiding every listed zero. Off the chosen primes all polynomials retain degree and the sum of degrees is less than the prime, so there is no fixed prime divisor of their product. Proportional entries after dividing out the fixed parts coincide, since the finite set includes every prime of their leading coefficients. Now apply H once, after removing duplicates. This gives arbitrarily large prime inputs as required. They have a genuine II mark with $t=(p+4L^2)/R,G=1,u=L,j=(R+1)/(4L),v=jt-u$ by substitution. The construction uses H for private primes, **not** to conjecture a lack of ES solutions.

### 14.2. Small levels and Type I

At $S=3,19$ both moving budgets of step 2 have fixed parts dividing $(S+1)/4$. At $S=q$ both have fixed part $A$. At **every** tested label any constant $G$ dividing one of the step 2 fixed parts is a residue at $p$ by reciprocity and the prescribed square digits (the fixed parts avoid $q$). This rules it out in Type I. In a primary I contact with $G$ carrying the private prime, $uv+Se$ is bounded, impossible for growing $S$ since $uv\ge S-1$, and likewise at each of the constants since $(S+1)/4<S-1$. The same size exclusion works for primary II at the constants if $G$ carries the private prime.

At $S=3,19$ a primary or secondary II contact still needs $Gu^2\equiv-1/4\pmod S$ with $G\mid(S+1)/4$, since $p\equiv1\pmod S$. Impossible: both are primes $3\bmod4$ and the possible factors 1 and (at 19) 5 are squares. At secondary I, put $C=(p+S)/(4G)=uj+e$. This divides $(S+1)/4$ since $G$ must carry the private prime; then $1+4Gu^2\equiv0\pmod S$ implies $u^2\equiv-C\pmod S$, equally impossible.

At $q$, primary II requires $G=g\mid A$ and one factor $u$ of $uv$ dividing the fixed part in step 3. It needs $g u^2\equiv r^2\pmod q$. At secondary II test this same condition with $u\mid A/g-e$ positive. For secondary I write $G=g$ times the private prime of $(p+q)/4$, so $u\mid A/g-e$ and $4r^2u^2\equiv A/g\pmod q$. Exact enumeration (`q_contacts`) leaves just primary II with $g=1,u=r,e=1$.

At growing $S$ the remaining I case is secondary, with $G$ carrying the private prime. Thus $C=uj+e=(p+S)/(4G)$ and $u,j$ are bounded, as is $t$ by
$$
 S t C=C+(p+S)u^2.
$$
Here and below when arguing against infinitely many contacts, pass to a subsequence fixing bounded data. The equation is therefore a polynomial identity, impossible at quadratic $S$ by the uncancelled linear term. Write each affine $S=(ap+b)/d$ with $a,d>0$, $(a,b)=1$, $a$ odd. Then $t=(a+d)/b$ and $b u^2=a C$. At $e=0$ this gives $u=a m,j=b m$ and $a\mid dp+b$ by $4G C=p+S$. At $e=1$, $(u,C)=1$ gives $a=u^2,b=ju+1$. The affine list has no such entries with integral positive $t$ (`affine` in the replay).

### 14.3. Type II at the large labels

For quadratic $S=(p^2+b p+c)/d$, only a secondary contact on the larger arm is possible. As in §12, on the smaller arm $u$ one has $G u^2 t\ll p^2/S$, bounded. With $h=4Ge-1$ the necessary identity is
$$
 4Gu^2t S=(p-ht)^2+4Gu^2p.
$$
Hence $(ht)^2=c$, $4Gu^2=b+2ht$ and $d=4Gu^2t$. Checking both signs and the squarefree and parity conditions (`quadratic`) gives only $W$, with $t=q,G=1,u=r,h=3$, i.e. the launch.

At affine $S=(ap+b)/d$, a primary contact requires $Gu$ bounded on the smaller arm and $S\mid4Ga u^2-b$. Thus $a=1,b=4Gu^2$, which occurs only at $S=z$, $u=r,G=1$ by squarefreeness. It would require $L_u=q\equiv-1$ or $3\pmod{4r}$, false.

At a secondary contact use the arm $u$ bearing $S$ (either size). Again let $h=4Ge-1$. We have
$$
 S=4Gju+h,\qquad S t=p+4Gu^2.
$$
If $G$ carries the private prime of $(S+1)/4$, $C=ju+e,u,j,t$ are bounded. This time $S t C=p C+(S+1)u^2$, giving $t=(b+d)/a$, $a u^2=b C$. At $e=1$ this gives $b=u^2,a=ju+1$; at zero we have $a u=b j$.

It remains to consider **fixed** $G$. Set
$$
 m=(4Ga u^2-b)/S,\qquad n=(4Gb j^2-a h^2)/S.
$$
Both are integral, the second by multiplying the numerator of the first by $4G j^2$ modulo $S$. Bounded $u$ gives $m=0$ and again only $S=z,u=r,G=1$, now $t=q$, already checked. Bounded $j$ would give $n=0$, impossible by oddness of $ah$. If both grow, $m,n=o(S)$ and multiplication gives
$$
 S(ab-m n)=2ab h+b n+a h^2 m.
$$
Thus $mn=ab$ and $mh=-b$ exactly. Also $a u=m j$. For $b>0$ this requires $h=-1$ and $a u=b j$. In **either** proportional case ($G$ fixed or not) we therefore have $e=0,u=b l,j=a l$, so $t=(b+d)/a$ and $b\mid a p+d$ by $S+1=4G a b l^2$. The replay checks that for $b>0$ neither this pair of conditions nor the preceding $e=1$ test at integral $t$ can occur. These finite divisibility checks use only the assigned digits; `residue` evaluates $p$ modulo $a$ or $b$ as needed.

The sole negative intercept is $S=v_0$, $a=1,b=-681,d=136$. It cannot occur in the bounded-$C$ case, and the last identity $m h=681$ with $m>0$ requires $h=3$ or 227, hence $G=1$ or 57. But $S-h=4G m j^2$ then has even 2-adic valuation while $v_0\equiv-5\pmod{16}$ and $h\equiv3\pmod{16}$. This finishes the exclusion. ∎

```sh
ulimit -v 900000; set -o pipefail
timeout 30 uv run --offline --no-project python -B scripts/z116_remdesc_private.py | diff -u data/z116/remdesc/private.txt -
```

### 14.4. Unconditional examples, and the pooled escape

**CERTIFIED (two same-lane checks: §1's Python `contact` plus the separate integer verifier below; RREMDESC independent engine reproduces both singleton closures and label counts and checks both marks).** Both primes are $169\bmod840$. At all divisors $3\bmod4$ through $2p^2$ of the 15 integers in §14.1 step 1 (including $u,v,j$), in all roles and at both $e=0,1$, the **only** contact is the source itself. Both sources are II with $G=e=1$. In particular these are singleton sinks of the enlarged graph; no minimality claim.

|$p$|$(q,u,v)$|distinct cuts|mark using a pooled label (I, listing $t,G,u,v$)|
|---|---|---:|---|
|2669916649|$(43,362,1843865)$|40|$(35,349,3,22313057)$|
|3450375769|$(19,7,123227704)$|47|$(15,9806,1,1319489)$|

**Scope.** Both escape at once if an arbitrary divisor of the **product** of the 15 integers is accepted: in the first $5\mid v,7\mid j$, in the second $5\mid(q+1)/4,3\mid(L_u+1)/4$. The new labels are not available individually. Discovering such a mark by trial does not show how the product forces one. To locate candidates I screened out primes with any other contact at the launch level or a cut $\le500$ before verifying all cuts of the displayed sources; no negative conclusion uses this preliminary filter. The replay lists all 15 factorizations per source. It uses SymPy only for candidate factors, with products checked and primality certified recursively: for every prime $l$ dividing $n-1$, a witnessed unit order divides $n-1$ but not $(n-1)/l$, so their lcm is $n-1$ and divides $\varphi(n)$.

```sh
ulimit -v 900000; set -o pipefail
timeout 90 uv run --offline --no-project python -B scripts/z116_remdesc_singletons.py | diff -u data/z116/remdesc/singletons.txt -
```

## 15. Pooling does not suffice either (CONDITIONAL on Schinzel H)

**Theorem.** Under the same hypothesis H as §14, there are infinitely many soluble hard primes with the §14 launch for which the **entire product**
$$
 \mathcal B=u v j\prod_{T\in\{t,L_u,L_v\}} T\,\frac{T+1}4\,\frac{T+p}4\,\frac{pT+1}4
$$
has no divisor that is a level of **any other** state of cost 0 or 1. Thus even when a step from any state may take any divisor of its $\mathcal B$ to a target level in any role, at the same or lower cost, the launch stays a singleton. This attacks precisely the pooled escape in §14.4, not a rank allowing loans, arbitrary powers of the factors or the use of donors from unrelated chambers. The theorem concerns the pooled **source**, not the symmetric graph in which two huge product lists only need a common factor. No finite example for this strengthening is claimed.

### 15.1. Polynomial menus with a last shift

Use the §14 digits but change 181 to the digit 4 as at 5 and 37. This does not change $D(Y)$ for any of the 15 source integers. It kills a neutral pooled step at $t'=227\cdot101$ ($101\mid W$): on the old digits the smaller arm $3439=19\cdot181=(3t'-1)/20$ gives a state, since $p\equiv1\pmod{4\cdot3439}$ and $p+4\cdot3439^2\equiv0\pmod{t'}$. It is not enough just to reuse the single-cut exclusion.

Multiplying the fixed parts of §14.1 step 1 gives
$$
 N=2^4\,3^3\,5^3\,17\,19^3\,29\,41^3\,101\,227\,1213^3.
$$
On imposing the source private primes, every possible cut label is $S=H F(p)$ where $H$ is an odd divisor of $N$ and $F$ is 1, an individual private polynomial $Y/D(Y)$, or a product of two from distinct entries. Retain only $S\equiv3\pmod4$, calculated at the 2-adic digit 1, and degree at most two with quadratic leading coefficient at most 2 by §2. There are 8192 constant, 57344 affine and 19761 quadratic candidates before any further tests. Here $H$ denotes only a multiplier, not the conjecture. The finite computations are in `scripts/z116_remdesc_pool.py`, output `pool.txt`. Review: RREMDESC R10, CONDITIONAL on H, logic reviewed at sketch level, computations single-implementation (replayed; Lucas-certified factorizations in the constant-level tests).

We detail the use of the conjecture, since simply presupposing a polynomial description of new divisors would not be justified. At 5, 37, 181 and $q$ take unit digits arbitrarily close to the given integers but transcendental over $\mathbb Q$. Keep 1 off these four places for now. This preserves all finitely many nonzero valuations and residues used for the launch and the constant tests below. For any rational polynomial $Y$ with $Y(1)\ne0$ this defines a positive rational fixed part by the product of prime powers of its local valuations, with finite support. It is an integer for integer budgets here; rational factors of a budget need not be integral separately.

* For constant and affine $S$ take the three budgets $(p+S)/4,(p S+1)/4,(1+S)/4$. Use the rule on all irreducible factors over $\mathbb Q$, with positive leading coefficients, ignoring constant factors. None has a zero at 1, since $S(1)\ne-1$ (checked). For quadratic $S$ of leading coefficient $\alpha$, instead include $(p+k)/4$ for every $k\equiv3\pmod4$ through $2/\alpha$. This too is a **finite** list. Include also $p$ and the original source entries, as in §14.
* When each factor divided by its fixed part takes a prime value, **all** divisors $G$ of any such budget $B$ come from a fixed finite set of rational polynomials: a divisor of its fixed part times a subproduct of its private factors, with multiplicities. This follows by multiplication of the local parts, with no coprimality assumption between different budgets. For each of these $G$ take the nonzero shifted polynomials $B/G-eS$ for primary contacts, $B/G-e$ for secondary contacts, $e=0,1$. For $(p+k)/4$ use the secondary rule. Discard nonpositive eventual products. Use the private-prime requirement on the irreducible factors of these polynomials too.
* This is the **last** round. A new irreducible with a zero at 1 is just $p-1$ up to scalar. Take a finite set of primes as in §14.1 for the entire inventory, including all primes through the degree sum, all supports for the other irreducibles, and the primes of every rational constant used in the factorizations. At these places freeze sufficiently many digits, using sufficiently high **finite exact** valuations of $p-1$ where the tentative digit had been 1. Now divide $p-1$ by just its frozen prime powers and ask that the remaining factor be prime if this polynomial occurs. No choice or further shift depending on its divisors is required. The same integrality, unit and degree argument as in §14.1 applies to the whole list after substitution on the progression. One can choose the fresh $L,R$ of §14.1 after forming this list, avoiding the root of $p-1$ also. Degree never exceeds three. Apply H once.

Consequently at affine contacts, passing to an infinite subsequence makes $G$ and both factors of the shifted product actual rational polynomials ($u,v$ in primary tests, $u,j$ in secondary tests). Integer quotients of these data which occur infinitely often are polynomial too: divide formally, since the nonzero proper part would tend to zero against a fixed denominator grid. This also applies at a secondary quadratic contact to the small companion $k$'s budget and its arms. At constant $S$, the more precise first and shifted factorizations are used below.

### 15.2. The constant tests

Write $s$ for a constant label, $P=p\bmod s$, $A_s=(s+1)/4$. For each of $B=(p+s)/4,(ps+1)/4$ write $B=D\Pi$, $D$ fixed, $\Pi$ prime. All the fixed-part computations `part(a,b)` here for $ap+b$ use $|a+b|$ with just the four indicated prime powers replaced, as in §14.1; the script checks nonvanishing. The necessary tests are as follows. In each, $g$ ranges over squarefree divisors of $D$ unless specified.

1. Primary, $G=g\Pi$: check all factors $u<v$ of $uv=D/g-se$ with $u+v\equiv0\pmod s$. Primary, $G=g$: the shifted budget $B/g-se$ is affine with one private prime; hence one arm $u$ divides its fixed part. Test $4g u^2\equiv-P$ for II or $-1$ for I modulo $s$.
2. II secondary: $g=G$ squarefree dividing $A_s$, $u\mid A_s/g-e$ positive, $4gu^2\equiv-P$. I secondary with $G=g\Pi$ in the first budget: put $C=D/g$, test $u\mid C-e$ positive and $P u^2\equiv-C$. For I secondary with $G=g$, one of $u,j$ divides the fixed part of $B/g-e$ in the first budget. Test $4g u^2\equiv-1$ or $4g j^2\equiv-(P-4ge)^2$, respectively.
3. Sign shortcuts: $\chi_p(s)$ is negative exactly for $q\mid s$, and similarly on the fixed $g$'s. I always needs negative $G$; primary II needs $\chi_p(G)=-\chi_p(s)$ since $(G/s)=(G/p)$ by $s\equiv-p\pmod{4G}$. Every divisor of $A_s$ has Jacobi symbol $+1$ at $s$ by reciprocity. Hence II secondary needs $q\mid s$; I secondary with private $G$ needs $q\mid s$ if $D\mid A_s$.

All divisibilities in the tests with positive right side use positive divisors only. For efficiency the replay tests a congruence by its roots modulo $s$, checking a complete list via the elementary count: at $l^b\parallel s$ a zero target gives $l^{\lfloor b/2\rfloor}$ roots; at valuation $v<b$ one needs even $v$ and a square unit part, giving $2l^{v/2}$ roots. Factorizations used for enumeration are Lucas-checked as in §14.4. The only surviving case is $s=q,G=1,e=1,u=34$ in primary II. In particular no identically zero at 1 was used in a shifted constant-label test that needed a fixed-part bound.

### 15.3. Growing labels

**Affine.** Write $S=H(ap+b)/d$ as in the log, $a$ odd, $(a,b)=1$, and $c=d/H$ initially rational. A primary II contact still forces $G,u$ bounded and $4Ga u^2=b$, hence $a=1$ and $L_u=c$ integral. For secondary II with constant $G$, $ju$ is affine so either $u$ or $j$ is constant. A constant $j$ is impossible by $S\mid4Gb j^2-a(4Ge-1)^2$ and parity; a constant $u$ again needs $4Ga u^2=b$ and now $t=c$ integral. The only surviving coefficient choice is $S=z$, where §14.3 applies (the $q$ test is unchanged). At secondary II with growing $G$, $G$ is affine and $ju+e$ constant. As in §14.3, $b>0$, $t=(b+c)/a$ (hence $H\mid d$), and one needs $b\mid ap+c$ or $b=u^2,a=ju+1$. The replay excludes both.

At either I contact constant $G$ is impossible: $S\mid 1+4Gu^2$ would give polynomial divisibility despite the real root of $S$. At secondary I with growing $G$ use §14.2 with $d$ replaced by $c$: $b>0$, $t=(a+c)/b$, so again $H\mid d$, and one needs $a\mid cp+b$ or $a=u^2,b=ju+1$. At primary I with growing $G$, $4G(ju+e)=p+k\le2p$ on the smaller arm forces $G$ affine, $u,j$ constant and $k=(1+4Gu^2)/S$ constant. Hence
$$
 S=\frac{(p+k)u^2+ju+e}{k(ju+e)},\qquad a k^2-b k+c=0.
$$
Again $b>0,H\mid d$. The last quadratic has nonsquare or negative discriminant in every remaining case. These tests are `affine` in the replay.

**Quadratic.** Write $S=H(ap^2+bp+c)/d$. Every quadratic in the log has nonnegative discriminant. Primary II is too large; secondary II needs
$$
 (ht)^2=c/a,\quad 4Gu^2=b/a+2ht,\quad 4Gu^2t=d/(aH)
$$
with $h=4Ge-1$, by §14.3. Only the original $W$ and launch survive. At primary I, $G k j^2$ is bounded by $k S=1+4G u^2$ and $4Gju\le2p$ on the smaller arm, so
$$
 4G j^2 k S=(p+k-4Ge)^2+4G j^2
$$
gives negative discriminant. At secondary I the companion $k$ is bounded by $k S\le2p^2$, hence $k\le2d/(aH)$ eventually. Apply the polynomial menus to $p+k=4G(ju+e)$ on this companion arm. Then
$$
 k S=(p-4Ge)^2+4G j^2.
$$
If $G$ is constant, either $j$ is constant or it is a positive constant times $p+k-4Ge$; both yield negative discriminant. Otherwise $4G=(p+k)/n$ with $n=ju+e$ fixed. Evaluation at $p=-k$ and comparison of leading terms give
$$
 H a k^2-(H b+d)k+H c=0,\qquad k a H/d=(1-e/n)^2.
$$
The replay `quadratic` finds no such $k>0$ congruent to 3 modulo 4: the positive reduced square root in the second test must be 1 or have numerator exactly one below its denominator. This completes the proof. ∎

```sh
ulimit -v 900000; set -o pipefail
timeout 135 uv run --offline --no-project python -B scripts/z116_remdesc_pool.py | diff -u data/z116/remdesc/pool.txt -
```

## 16. Simultaneous fixed loans and full pooling (CONDITIONAL on Schinzel H)

**Theorem.** Assume Schinzel H for finite lists of degree at most three. For every fixed integer $E\ge1$, there are infinitely many soluble hard primes such that the only state of **any** cost $0\le e\le E$ having a level dividing the §15 launch product $\mathcal B$ is the unique launch itself, of cost one. In particular even arbitrary-depth walks with nonmonotone costs through this ceiling cannot reach a mark by the pooled rule. Here $q$ can be required arbitrarily large. This is separate from the fixed-$q$ result in §15. It gives **no rate** of growth of the admissible ceiling with $p$. No finite search is used in this proof.

### 16.1. Choice of scales and local conditions

Choose successively large primes $r$, then $q$, then $p$; the latter two selections use H. Put $A=(q+1)/4$, also prime. Use
$$
 v_0=(p-3q)/(4r),\quad z=(p+4r^2)/q,\quad j_0=(z-3)/(4r),\quad W=((p-3q)^2+4r^2p)/(4r^2 q).
$$
As before, our launch will be II, $t=q,G=1,u=r,v=v_0,e=1$ with other labels $z,W$. Write
$$
 N_0=3^6\cdot5^4\cdot17,\qquad s=q^i H,\quad H=h A^l,\quad h=h_0 r^b,\quad h_0\mid N_0,\quad i,l,b\in\{0,1\}.
$$
These $s$, restricted to $3\bmod4$, will be exactly the constant-in-$p$ pooled candidates. All bounds below can depend on $E$.

**Small places.** At all primes through a sufficiently large **fixed** $Z$, take $r$ close to 1, $q$ close to 3 except close to 1 at 3, and $p$ close to 1. In particular $q\equiv3\pmod{16}$ and $A\equiv1\pmod4$. Take $r>Z$ by Dirichlet. At $r$ itself take $q$ close to $(1+4r)/3$, $p$ close to 1. At $A$ take $p$ close to 4. At $q$ take $p$ close to $-4r^2+\lambda q$, choosing $\lambda$ to keep $z,W$ and their three moving or static budgets, as well as $j_0$, units there: $z\equiv\lambda,W\equiv6-\lambda\pmod q$, so just boundedly many exclusions. These choices give the state equations by substitution, including $4r\mid p-3q$ and $q\mid r+v_0$. The digits at all primes below $q$ are to be squares, so $q$ is indeed the least prime $3\bmod4$ nonresidue.

**Fixed parts.** Use the §14 notation $D$ for fixed valuations in the $p$ selection. We require
$$
\begin{array}{c|rrrr}
T&T&(T+1)/4&(p+T)/4&(pT+1)/4\\\hline
 q&q&A&1&1\\
 z&5&6&6&6\\
 W&17&15&15&15
\end{array}
\qquad D(r)=r,\quad D(v_0)=2,\quad D(j_0)=1.\tag{10}
$$
At the small places other than 3 just substitute $(r,q,p)=(1,3,1)$, giving $z=5/3,W=17/3,v_0=-2,j_0=-1/3$. At 3 use $(1,1,1)$, giving $z=5,W=2,v_0=-1/2,j_0=1/2$. At $r$ use $v_0=-1$, $W=5/q$, $j_0=(r-1)/q$ at the indicated centres; at $A$ use $q=-1,p=4$ and $A$ arbitrarily large at fixed $r$. All nonconstant entries in (10) are units at $r,A,q$. The remaining places will introduce no new factors. Thus the odd fixed product is $N_0 r q A$ as stated.

Require also for each indicated $s$ that
$$
 D((p+s)/4),\ D((ps+1)/4)\mid(s+1)/4.
$$
At the small places and $r$ this follows by taking $p$ close enough to 1 **after** $s$ is known. At $A$, $s\equiv0$ or $\pm h$, giving no zero since $h$ is odd and $A$ sufficiently large. At $q$ only $i=0$ needs checking: $s\equiv h/4^l$, and $h/4^l$ is neither $4r^2$ nor $1/(4r^2)$ modulo $q$ for $q$ sufficiently large after $r$. When $i=1$ both fixed parts are bounded by a constant $C$ **independent of $r,q,Z$**: $r\nmid s+1$ since $s\equiv0$ or $h_0/3^{1+l}$ there. At small primes the valuations of $(s+1)/4$ are those of $(3h_0+1)/4$ except at 3 where they are those of $(h_0/2^l+1)/4$. These are finitely many fixed nonzero numbers. For $s=q H$, $g\le C$, $0\le e\le E$ require the fixed prime powers of
$$
 p-(4ge-1)s
$$
to have bounded product at fixed $r$, independently of $q$. This follows at small places and at $r$ by the same substitutions, with nonzero values: at $r$ the positive rational centre for $s$ exceeds 1. At $A$ the residue is 4 or $4+(4ge-1)h$, nonzero, and at $q$ it is a unit. We require this just for the primary-II tests with $g\mid D((p+s)/4)$.

**Other places and quantifiers.** These conditions together require avoiding a bounded number (depending only on $E,N_0,C$) of zeros in the $p$ digit at every other prime $>Z$. Each nonconstant entry has nonzero reduction as a polynomial there (for the listed source expressions use the explicit formulas; the only exceptional leading primes needed are $2,r,q,A$). Thus one can avoid them on the nonzero squares by taking $Z$ sufficiently large. There is no circular dependence on $Z$: the preceding bound for $C$ uses just the displayed finite centres. Only finitely many such changes from 1 are needed, since after fixing $r,q$ all these polynomials have nonzero value at 1. All required finite precision at small places for $r,q$ is possible before their selection, by continuity at the indicated nonzero centres. Take $Z$ also large enough to include the prime supports of the small-place substitutions for (10).

**Two uses of H.** We spell out the extra requirements before invoking the private-prime argument.

* In the $q$ selection (variable $Q$, $r$ fixed), take $Q,(Q+1)/4$ prime. Require each of $4r^2+Q,\ 3Q-4r^2,\ 9Q+4r^2,\ 4r^2(Q+1)-12Q$ to have a private prime, i.e. to be a fixed integer times a single prime tending to infinity. These lines and $Q,(Q+1)/4$ are pairwise nonproportional, so their private primes are eventually distinct. For each $s=Qh((Q+1)/4)^l$ with $s\equiv3\pmod4$, ensure that every factorization $4G(ju+e)=s+1$ with $0\le e\le E$ has $G,u,j$ from finite rational polynomial lists in $Q$. For this, take the irreducible factors of $(s+1)/4$, then those of $(s+1)/(4G)-e$ for each polynomial divisor $G$ obtained in the first round. Discard zero or eventually nonpositive products. Here the local $Q$ digits may be chosen transcendental, making all valuations finite. Away from the prescribed primes take $Q,(Q+1)/4$ units everywhere and avoid roots of the first list outside a finite set. This fixes the first-round parts; after the last list is formed add the needed primes to the finite set (including all primes through the degree sum), keeping earlier choices. The valuations of the last list need only be frozen on this finite set. The progression and root-count proof of §14.1 then applies. In particular $Q,(Q+1)/4$ have fixed part 1, compatible with the prescribed digits including those at 2, 3 and $r$.
* In the $p$ selection require private primes for (10)'s nonconstant entries, which are irreducible. For the quadratic and cubic checks see also §16.3: $W$ and $(W+1)/4$ have negative discriminant for large $q$, and the discriminant of $(p+W)/4$ is $(4r^2(q+1)-6q)^2-36q^2$. Its two factors $4r^2(q+1)$ and $4r^2(q+1)-12q$ carry distinct private primes from the $q$ list, making it nonsquare. The remaining quadratic $(pz+1)/4$ has negative discriminant. For the monic numerator of $pW+1$, namely $p^3+(4r^2-6q)p^2+9q^2 p+4r^2 q$, a rational root must be integer; modulo $q$ it is 0 or $-4r^2$. Alternatively as a quadratic in $q$ at a putative negative root $p=-m$, one needs $m\mid4r^2 q$ and $m(3q+m)^2=4r^2(m^2+q)$, impossible for large $q$ since $1\le m\le4r^2 q$ (divide by $m$). Positive roots are impossible by $(p-3q)^2p+4r^2(p^2+q)>0$.
* Include also the two moving budgets for each constant $s$, and the indicated primary-II shifted tests. For growing labels apply the polynomial menus of §15.1, with $0\le e\le E$. Use the actual fixed parts of irreducibles at the finitely many modified places (perturb to transcendental digits preserving all finite conditions). All first-round entries are nonzero at 1: a growing affine label $S$ can have $S(1)<0$ only from the private part of $v_0$ or $j_0$. The former has absolute value at 1 tending to infinity; the reciprocal absolute value of the latter tends to $4r/3$ at fixed $r$, not integral, so no integer multiplier gives $S(1)=-1$. The last shift can again use $p-1$ with finite valuations frozen last. All degrees are at most three. Take the fresh outside payment of §14.1, with $R$ larger than every previously required prime, and apply H in $p$.

We use these families in nested order. A failure to exclude contacts arbitrarily far out would give arbitrarily large $r$, for each such $r$ arbitrarily large selected $q$, and for each such $q$ arbitrarily large selected $p$ with extra contacts. At fixed $r,q$ the menus turn infinite repetitions into polynomial identities in $p$. The same applies in $q$ to the static budget explicitly treated in the $Q$ selection. In §16.3 we instead use explicit coefficient constraints: a rational-function identity with finitely many patterns independent of $r,q$, holding on such a nested sequence, must hold identically in $q,r$. This is just the univariate root bound applied twice.

### 16.2. Contact at a constant label $s$

A primary with $G$ carrying a private prime is impossible by size: $uv+se\le(s+1)/4<s-1$. Any remaining primary uses fixed $G$, prime to $q$ and a residue at $p$ by the digits. Thus I is excluded and II needs $q\mid s$ as in §15.2. The same signs exclude secondary II when $q\nmid s$. Secondary I needs private $G$ and $C'=(p+s)/(4G)$ dividing $(s+1)/4$; it requires $p u^2\equiv-C'\pmod s$, again impossible unless $q\mid s$. But then $C'\le C$ and $4r^2u^2\equiv C'\pmod q$ is impossible for $u\le C$, first taking $r$ large and then $q$ large.

At primary II, $s=q H$, $G=g\le C$, one arm $u$ divides the fixed part of the shifted budget in §16.1. Thus it is bounded independently of $q$ at fixed $r$. Now $g u^2\equiv r^2\pmod q$ forces equality, hence $g=1,u=r$. Then $H\mid z$, so $H=1$ or 5 since $z/5$ is a private prime. The original equation modulo $r$ gives $3\equiv(4e-1)H\pmod r$. Since $r$ is arbitrarily large, this forces $H=e=1$, the launch.

At secondary II $4G(ju+e)=s+1$ and $s\mid p+4Gu^2$. Take the polynomial lists in $Q$ above. Evaluating at $Q=0$ gives
$$
 G(0)u(0)^2=r^2.
$$
Indeed $G u^2\equiv r^2\pmod q$ at infinitely many $q$, and the polynomial coefficients are fixed rationals at this $r$.

If $l=0$ then $s=hQ$. For constant $G$, either $j$ is constant, giving $(4Ge-1)^2=16G j^2r^2$ (impossible), or $u$ is constant, forcing $G=1,u=r$. In the latter case $H\mid z$ gives $H=1,5$; $H+3\equiv12e\pmod r$ rules both out. If $G$ is linear then $u,j$ are constant and $u^2=4r^2(ju+e)$. Writing $u=2r w$ gives $w(w-2rj)=e$, impossible for $0<e\le E$. At zero $u=4r^2j$ and $4Gu^2=4r^2(s+1)$, so again $H\mid z$, inconsistent with $r\mid s+1$.

If $l=1$, the prime $A$ imposes also $G(-1)u(-1)^2=-1$ by $p\equiv4\pmod A$. Thus $G$ cannot be constant or proportional to $s+1$, and must be a linear factor. The discriminant requires $h(h-16)$ square. For positive odd $h$ this gives only 25 by factoring the difference of squares with product 64. Now $s+1=(5Q+1)(5Q+4)/4$ and $d=-G(-1)/G(0)$ is 4 or $1/4$. Constant $u$ would give $d=1/r^2$. Otherwise $j$ is constant. With $w=\sqrt{G(0)}>0$ the two evaluations of the budget give
$$
 \pm 4 w j r+4w^2e=1,\qquad 4w j/\sqrt d-4w^2e=1/d,
$$
since $u(-1)<0$. Addition forces the plus sign; the second implies $4w j\ge1/\sqrt d$, contradicting the first.

### 16.3. Growing labels

Divide the moving entries of (10) by their fixed parts. A possible label up to $2p^2$ is a single affine or quadratic private polynomial or a product of two affine ones, multiplied by $H'=h_0 r^b q^i A^l$ as in §16.1. In this subsection $H'$ includes the optional $q$.

**Affine.** The seven triples for $S=H'(a p+b')/d$ are
$$
 (1,q,4),\quad(q,1,4),\quad(1,4r^2,5q),\quad(1,4r^2+q,24q),\quad (A,r^2,6q),\quad (1,-3q,8r),\quad(1,4r^2-3q,4r q).
$$
Here $(a,b')=1$, $a$ odd. As in §15.3, a contact requires $b'>0$ and $H'\mid d$. To see this for general costs: I with fixed $G$ is still impossible by the real root, and I primary with growing $G$ needs $a k^2-b' k+c=0$, $c=d/H'$. At either growing-$G$ secondary, putting $C'=ju+e$, one needs
$$
 \mathrm I:\quad t=(a+c)/b',\quad b'u^2=a C';\qquad
 \mathrm{II}:\quad t=(b'+c)/a,\quad a u^2=b'C'.
$$
At II primary or secondary with $G$ fixed and $u$ bounded one needs $b'=4Ga u^2$ and $c$ integral (in primary II $Gu$ bounded is automatic on the smaller arm). At secondary II with $G$ fixed, $u$ growing, $j$ must be constant by polynomiality, impossible by the same parity test as §15.3. Thus only the first five triples matter.

* The first two allow only $H'=1$ but give $S\equiv1\pmod4$. For the third, $H'=1,5$, so $c=5q,q$. Primary I fails by negative discriminant. Secondary I needs $4r^2\mid1+c$, impossible modulo $r$. For secondary II with growing $G$ at positive cost, $u^2=4r^2 C'$ is impossible as in §16.2; at zero we need $4r^2\mid p+c$ as in §15.3, equally impossible. II with fixed arm gives only $G=1,u=r$ and then requires the constant $c$ also as a level, already tested in §16.2.
* The fourth and fifth allow only $H'=3,q$ by modulo 4. In the fifth, $c=2q,6$; the primary-I discriminant is negative, $r^2\nmid A+c$ by reduction modulo $r$, and $A\nmid r^2+c$ by $q=4A-1$ and size. In both triples $4Ga u^2=b'$ is impossible.
* In the fourth, $c=8q,24$. The discriminant $(q+4r^2)^2-4c$ is nonsquare for large $q$ at fixed $r$: compare to $(q+4r^2-16)^2$ or $(q+4r^2)^2$ respectively, with nonzero fixed difference. Also $q+4r^2\nmid 1+c$. At secondary II, $u^2=b'(ju+e)$ forces at zero $b'\mid p+c$, impossible modulo 7 since $q,r,p$ there are $3,1,1$. At positive cost write $u=gU,b'=gB,(U,B)=1$; then $B\mid g$ and $e=(g/B)U(U-Bj)$, so $b'=(g/B)B^2\le E^3$, impossible.

**Quadratic.** Write $S=(p^2+B p+C')/T$, $T>0$. For individual private quadratics the triples $(B,C',T H')$ are
$$
\begin{array}{ccc}
 4r^2&q&24q\\
 4r^2-6q&9q^2&68r^2 q\\
 4r^2-6q&9q^2+4r^2 q&240r^2q\\
 4r^2(q+1)-6q&9q^2&240r^2q.
\end{array}
$$
For affine products take $B=\lambda_1+\lambda_2,C'=\lambda_1\lambda_2$, with $\lambda=b'/a$ from distinct affine entries; $T H'$ is the product of their $d/a$. Thus $T$ is a bounded rational constant times powers of $r,q,A$; the exponents of $r,q$ are at most two and that of $A$ is nonpositive. Whenever $T$ is integral it is a constant times a monomial in $r,q$ with nonnegative exponents, since these and $A$ are large distinct primes.

II primary is impossible and II secondary needs $C'=(h' t)^2,\ B+2h't=4Gu^2,\ T=4Gu^2 t$ with $h'=4Ge-1$. Among affine products, the private primes in §16.1 show that the only positive square $C'$ is $q\cdot(1/q)=1$ (the other pure $q$ entry $-3q$ has negative sign); $t\ge3$ rules it out. Among the four individual rows only the second and fourth give squares. Then $h't=3q$ since $-3q$ would require $t=3q\equiv1\pmod4$. Thus $t=q,h'=3$ or $t=3,h'=q$. In the fourth row $T=4r^2(q+1)t$ is impossible by the extra factor $A$. In the second, $Gu^2=r^2$ forces $G=1,u=r,h'=3,t=q$ and only the launch.

Primary I requires $B=2(k-4Ge)$, $C'-B^2/4=4G j^2$ and $T=4G j^2 k$ as before. The discriminant must be negative, leaving only the first three rows. But $T/(C'-B^2/4)$ cannot be integral: even before division by $H'$ these ratios are respectively
$$
 24q/(q-4r^4),\qquad 17q/(3q-r^2),\qquad 60q/(4q-r^2),
$$
nonintegral for sufficiently large $q$ at fixed $r$.

Finally secondary I gives $k S=(p-4Ge)^2+4G j^2$, with companion $k$ fixed in $p$. At fixed $G$ the discriminant is again negative. Constant $j$ would give $B=-8Ge$, impossible on the first three rows. Constant $u$ gives $B/2=-4Ge+k/(4Gu^2+1)$ by substituting $4Gju=p+k-4Ge$. But $B/2$ is integral and $4Gu^2+1=k t$ with $t>1$.

At growing $G$ put $4G=(p+k)/n$ with $n=ju+e$ fixed in $p$. Comparison and evaluation at $-k$ give
$$
 k/T=(1-e/n)^2,\qquad k(k-B-T)=-C',\qquad B=\frac{j^2 n}{(n-e)^2}-\frac{2ek}{n-e}.
$$
For $e>0$ the square $(n/\gcd(n,e))^2$ divides the numerator of $T$, so $n=n_0 r^a q^b$ with $a,b\in\{0,1\}$ and $n_0$ bounded. These equations for $k$ and $C'$ are therefore rational-function identities in $r,q$ on any surviving pattern, as explained in §16.1. If $a+b>0$, set $n=e$ on the positive real locus $r^a q^b=e/n_0$. Then $k=0$ and $C'$ would vanish identically there. None of the listed $C'$ does: even $4r^2-3q$ does not vanish identically on such a locus. Thus $n$ and $j$ are bounded. Now $T$ is again a constant times a monomial in $r,q$ with nonnegative exponents (multiply by the fixed ratio to obtain the integer $k$). But $B$ would be a positive constant minus a positive multiple of this monomial. In the displayed list and the affine sums, each $B$ either has a pole at $q=0$ or $-1$, increases strictly in $r$ at fixed large positive $q$, or is a nonconstant multiple of $q$ without constant term. None qualifies.

For $e=0$, $k=T$ integral gives $C'=T B$. Among the four rows only the first has $C'/B$ monomial, and $q/(4r^2)$ is not integral. For an affine product $1/T=1/\lambda_1+1/\lambda_2$. The terms with $4r^2+q$ or $4r^2-3q$ have uncancellable poles off the coordinate axes. The term $A/r^2$ already contributes two monomials with positive coefficients and no other term cancels one. Among the remaining single monomials the only common powers are from $q,-3q$, yielding $T=3q/2$, not integral. This completes the exclusion. ∎

## 17. An independent I launch with forced partial payment

The cost drop below is a **nonlocal** move. It need not share a single level or factor with the old state. It does not depend on first locating a successful divisor class. In §18 even the pooled source with arbitrarily high initial cost can be isolated under H, yet this step gives a strict decrease there. The gap is to iterate below the stated threshold.

**Theorem (PROVED; elementary apart from the stated class-count and least-nonresidue inputs).** Let $p\equiv1\pmod8$ be prime, $\ell$ any odd prime nonresidue at $p$ and $d$ any odd positive integer coprime to $\ell p$. Choose a reduced primitive positive form
$$
 F(x,y)=B x^2+2a xy+C y^2,\qquad BC-a^2=\ell,\quad 2|a|\le B\le C,
$$
in **any** compatible proper class, meaning $(-p B/\ell)=1$ in Legendre notation and $F$ represents 3 modulo 4. For every $\epsilon>0$, if
$$
 p>C_\epsilon (d\ell)^{3+\epsilon}/B,
$$
there is a Type I state at $G=\ell$ with
$$
 [k,4\ell u,\ell t]\sim F,\qquad k=L_u\ll_\epsilon (d\ell)^{2+\epsilon}/B,\qquad
 d\mid u,\quad d\mid e,\quad 0\le e<u<d k.\tag{11}
$$
Here the form notation gives the whole middle coefficient, and equivalence is proper (determinant one). In particular $\ell d^2$ divides both $\ell u^2$ and $((p+k)/4)^2$. The full exit would require $\ell u^2\mid((p+k)/4)^2$. One can keep a prescribed part while reducing the absolute cost: in this class **every** I state above the bound for $d k$ admits a strict drop by a change of basis and a new quotient $j$, with the indicated part paid on arrival. Indeed its Gram matrix has the same determinant and represents $k\equiv-p\pmod{4\ell}$, so the two compatibility tests hold in its reduced basis. The form dictionary is that of [z84 GEOM_LATTICE §2](../z84/GEOM_LATTICE.md). For $d=1$ the balanced-form split-support bound $k\ll\ell^{3/2+o(1)}$ is already [z81 GAP_ES Lemma A](../z81/GAP_ES.md). Here we prescribe the proper class and a paid factor $d$, lifting all the way to a compact state; (11) is not a class criterion for a mark.

**Proof.** $B\le2\sqrt{\ell/3}<\ell$ and $(a,B)=1$ by the determinant. Prescribe $(x_0,y_0)$ modulo $4d$ with $F(x_0,y_0)\equiv-p$. This is the compatibility at 4; at every odd prime dividing $d$ the nonsingular binary form represents every unit, by diagonalizing and intersecting two translates of scaled square sets of size $(l+1)/2$ modulo the prime $l$. A nonzero partial derivative lifts the pair through each prime power. Take
$$
 0<X\le4d\ell,\qquad X\equiv Bx_0+a y_0\pmod{4d},\qquad X^2\equiv-pB\pmod\ell.
$$
Solve $Bx+ay=X$ in the prescribed classes: set $x=x_0+4d m,y=y_0+4d n$ and use Bézout on $Bm+an=(X-Bx_0-a y_0)/(4d)$, since $(B,a)=1$. No inversion of $B$ modulo $4d$ is needed. Start with $1\le y\le4d B$ and translate by $(-4da,4d B)$ until $(x,y)=1$. This takes $(d\ell)^{o(1)}$ steps: common primes must divide $X$, none divides $4d$, and each forbids at most one class of the translation parameter. Inclusion–exclusion on $m=\omega(X)$ primes loses at most $2^m$ on an interval and the surviving product is at least $2^{-m}$, so length $2\cdot4^m$ suffices by the divisor bound. Then
$$
 k=F(x,y)=\frac{X^2+\ell y^2}B\equiv-p\pmod{4d\ell},\qquad
 k\ll (d\ell)^{o(1)}(d^2\ell^2/B+d^2\ell B).
$$
This is the asserted bound. Complete the primitive vector to a positive basis of determinant one (orientation, not coordinate signs). Shear its companion by the first vector. Their inner product changes by multiples of $k$, a unit modulo $2\ell d$. Thus it can be chosen $2\ell u$ with $d\mid u$ and $0<u<d k$; zero is impossible because then $k\mid\ell$ and $k\ge3$ is prime to $\ell$. The second norm is $\ell t$ where $kt=1+4\ell u^2$, so $t\equiv3\pmod4$. Finally take
$$
 j=\left\lfloor\frac{p+k}{4\ell u}\right\rfloor,\qquad e=\frac{p+k}{4\ell}-ju,\qquad v=jt-u.
$$
We have $p>k+4\ell u$ by the height hypothesis with a sufficiently large constant, giving $jt>2u$. The state identity follows directly, and $d\mid e$. No least-divisor problem was used in choosing the basis. ∎

**Class supply.** There is always a compatible class. For $\ell\equiv3\pmod4$ take $[1,0,\ell]$. For $\ell\equiv5\pmod8$ take $[2,2,(\ell+1)/2]$. For $\ell\equiv1\pmod8$ take the least prime $b\equiv3\pmod4$ nonresidual at $\ell$, so $b<\sqrt\ell$ by CRTWIND Lemma 4 for $\ell\ge17$ (rel. Dirichlet). Take $B=b$, $a^2\equiv-\ell\pmod b$, $|2a|\le b$ and $C=(\ell+a^2)/b$. These choices use only the supplements and reciprocity. Therefore one independent rule is to take the **least ordinary nonresidue** $\ell$ and a compatible reduced class maximizing $B$, then use (11), with ties arbitrary. This is not a relabeling of the least $3\bmod4$ nonresidue construction.

For this rule $B\ge\ell^{1/2-o(1)}$ as $\ell$ grows, and even $\ell^{1/2-o(1)}$ proper classes are available with this size of minimum (rel. Gauss genus theory, the imaginary quadratic class-number formula including the conductor formula, and Siegel's lower bound, ineffective). Here are details. Every primitive reduced form in question has an odd diagonal entry $m$ prime to $\ell$: if $B$ is even then $C$ is odd, $a\ne0$ and $C<\ell$. Completing a square modulo 4 diagonalizes the form with entries $m,\ell/m$. Also $(m/\ell)=(B/\ell)$ by the determinant, and $(-\ell/m)=1$. For $\ell\equiv3\pmod4$ all classes therefore work. For $\ell\equiv1\pmod4$ both conditions amount to $m\equiv3\pmod4$. This is the negative genus character of discriminant $-4$ on the two genera of fundamental discriminant $-4\ell$, hence half the classes. The class number is $\ge\ell^{1/2-o(1)}$ in either case (conductor 2 for $\ell\equiv3\pmod4$). At each $B$ there are only $\ell^{o(1)}$ reduced forms by counting roots of $a^2\equiv-\ell\pmod B$. Removing all $B\le\ell^{1/2-\eta}$ for fixed $\eta>0$ proves the assertion.

**Pointwise consequence.** Put $\theta=1/(4\sqrt{\mathrm e})$ with Euler's number here. At every sufficiently large hard prime, for every fixed $\delta>0$ and every such $d\le p^{1/3-5\theta/6-\delta}$, the class rule gives
$$
 e<u\ll d^3\ell^{3/2}(d\ell)^{o(1)}.
$$
This uses Burgess's least-nonresidue bound $\ell\le p^{\theta+o(1)}$ (as in `HARDNESS_MAP.md`), besides the class inputs. Indeed $d^3\ell^{5/2}\le p^{1-3\delta+o(1)}$. At $d=1$ the cost exponent is at most $3\theta/2+o(1)$. This is the lift remainder, **not** $e^*(p)$ of the capped relaxation. In particular even paying a power-sized prescribed part does not show that the remaining factor $u/d$ divides $(p+k)/(4\ell d)$.

## 18. An actual strict drop outside every pooled move (CONDITIONAL on H for the trapped inputs)

**Theorem.** Take arbitrarily large prime $h_*\equiv3\pmod4$ and $E_0=(h_*+1)/4$. For each fixed ceiling $E\ge E_0$ the §16 construction can have launch cost **$E_0$** instead of 1, still with no other state of cost through $E$ at any pooled label. Moreover one can have least ordinary nonresidue $\ell=E_0^{o(1)}$ tending to infinity with $E_0$, $\ell\equiv1\pmod8$. Thus the explicit second launch of §17 at $d=1$ gives a strict drop to $e\le E_0^{o(1)}$ on these inputs. Even for all odd $d\le E_0^{1/3-\delta}$ prime to $\ell p$ with fixed $\delta>0$, (11) gives a strict drop for sufficiently large $E_0$. These moves change **all** the labels, since there is no such cheaper contact in the pooled list. The existence of the trapped primes is conditional as in §16. The descent of §17 once the input conditions hold is not conditional on H. This does not iterate to cost zero; the outside mark imposed for solubility is not used by the rule.

**Changes to §16.** Replace 3 as the *launch charge* $4e-1$ by $h_*$, using $v_0=(p-h_*q)/(4r)$, $j_0=(z-h_*)/(4r)$ and $W=((p-h_*q)^2+4r^2p)/(4r^2q)$; $z$ itself is unchanged. At $r$ take $q$ close to $(1+4r)/h_*$. The only other local change will be at $\ell$ below. Keep the two small-place centres $(1,3,1)$ off 3 and $(1,1,1)$ at 3. Thus (10) still holds on the first two rows. Recompute the fixed parts of $W$, its budgets, $v_0,j_0$ by substituting the indicated centres, and let $N_0$ use these new parts (odd part of the product after omitting $r,q,A$). Indeed at the centres $v_0=(1-h_*q)/4$, $j_0=(5-h_*q)/(4q)$ and $W=((1-h_*q)^2+4)/(4q)$, taking $q=3$ off 3 and 1 at 3; none of the relevant values vanishes. $N_0$ and every fixed part are bounded by fixed powers of $h_*$. All are independent of $E,r,q,p$. At $r$ the new residues are $v_0=-1$, $W=5h_*$, $j_0=-h_*$; at $q$ replace $6-\lambda$ by $2h_*-\lambda$. At $A$ as before none vanishes for sufficiently large $r$ and then $q$ (use $4+h_*$ instead of 7 in $v_0$).

**Inserting the second source.** By PNT in the fixed progression choose a prime $\ell\equiv1\pmod8$ not dividing $N_0$ or any numerator or denominator of the above nonzero small-place values, and larger than $1000(1+\tau(N_0))$. It can be taken between $L$ and $2L$ with $L=\exp(\log h_*/\sqrt{\log\log h_*})$ by the classical divisor bound. Choose $Z$ after this, including $\ell$. Keep $q,r$ close to $3,1$ there. Choose the $p$ digit at $\ell$ from the nonsquares avoiding all the moving source entries and the two moving budgets at all $s$; there are at most $8\tau(N_0)$ such $s$, and the degree bounds suffice. This preserves $D((p+s)/4),D((ps+1)/4)\mid(s+1)/4$ with **no** $\ell$ factor. For the further shifted tests $p-(4ge-1)s$ one need not avoid divisibility by $\ell$: take a transcendental lift of the digit against the finitely many centres $s$ at $r=1,q=3$, and then take $r,q$ sufficiently close there. The shifted fixed parts are still bounded independently of $q$. All other choices are as in §16.1 with the new constants. In particular at $r$, $q\bmod r=1/h_*$ and $A\bmod r=(1+1/h_*)/4$ are fixed positive rational residues, so the nonvanishings for $s+1$ persist. The $q$-selection private lines involving $r$ are now $4r^2+Q,\ h_*Q-4r^2,\ h_*^2 Q+4r^2,\ 4r^2(Q+1)-4h_* Q$; their roots and those of $Q,Q+1$ are distinct for large $r$. In the cubic irreducibility check use $h_*q$ instead of $3q$. The affine private polynomial from $j_0$ has reciprocal absolute value at 1 tending to $4rD(j_0)/h_*$, not integral: $h_*$ does not divide the fixed part by the two centre values. Thus the same two-stage H argument applies.

**Contact checks.** At constant $s$, neither $\ell$ nor $q$ divides a fixed moving budget part, and $\ell\nmid s$. The Jacobi tests are unchanged. At primary II the only possibilities again have $G=1,u=r,H=1,5$; now $h_*=(4e-1)H$ by reduction modulo $r$, forcing $H=1,e=E_0$ by primality. At secondary II with constant arm or with $G$ linear and zero cost for $s=Qh$, the exclusions become $H+h_*\ne4h_*e$ and $H+h_*\ne0$ for $H=1,5$. At $s=Qh(Q+1)/4$, evaluation at $Q=0,-1$ is unchanged. No altered secondary-I test is needed.

For affine growing labels the first five triples in §16.3 are unchanged, the last two still have negative intercepts. For the four individual quadratic rows, replace $6q$ by $2h_*q$ in $B$ and $9q^2$ by $h_*^2q^2$ in $C'$, replacing the fixed multipliers in the denominators by those specified above. The products still have just one square constant $q\cdot(1/q)$: now the two negative affine ratios are $-h_*q$ and $4r^2-h_*q$. At the second and fourth quadratic rows, $h't=h_*q$ requires $t=q$ or $h_*$ as both are primes $3\bmod4$. The fourth row still requires the extra factor $A$. In the second $Gu^2=r^2$ and $t=q$ give just the launch. Indeed with $G=1$, the other possibility $4e-1=q$ is too large. For primary I the second and third ratios are now fixed positive constants times $q/(h_*q-r^2)$ and $q/((h_*+1)q-r^2)$, again nonintegral eventually. The signs and parity in secondary I and the positive-locus argument are unchanged. In its last monomial test the pair $q,-h_*q$ gives $T=h_*q/(h_*-1)$, not integral. This proves the claimed isolation. Apply (11) with $p$ sufficiently large and $B\ge1$ to get the drops; no class-number estimate is needed for them. ∎

## 19. A cheaper nonlocal launch: the genus threshold

**Theorem (PROVED rel. effective Burgess and PNT in fixed progressions).** At every prime $p\equiv1\pmod4$ write $\ell$ for the least quadratic nonresidue and $\theta=1/(4\sqrt{\mathrm e})$. Effectively, for every $\epsilon>0$,
$$
 K_{\rm gen}(p)\ll_\epsilon \ell^{1+(53/36)\theta+\epsilon}
 \ll_\epsilon p^{\theta+(53/36)\theta^2+\epsilon}.
$$
The limiting exponent is $0.18548268\ldots$. This improves $\theta+(3/2)\theta^2=0.18612136\ldots$ in [z81 GAP_ES §§1,10](../z81/GAP_ES.md), **repository comparison only**. The quantity is the first $3\le k<p$, $k\equiv3\pmod4$ for which $-1$ belongs modulo squares to the subgroup generated by prime factors of $M=(p+k)/4$ in the units modulo $k$; equivalently no odd real character there is trivial on all the factors. One can include $p$ since $p\equiv4M\pmod k$.

For every sufficiently large hard $p$ we can actually launch in the compact graph with $e\ll_\epsilon \ell^{1+(53/36)\theta+\epsilon}$, in II if $\ell$ is sufficiently large, by the construction below. No numerical claim of optimality. This is a true lower-cost move from any more expensive state, not a solution to the low-cost problem. In particular it is **not** a new bound on $g(p)$, on $K_{\rm sub}$, or on the capped relaxation.

### 19.1. Split representatives uniformly in the target

The new step is to vary the auxiliary discriminant in the lift of z81 Lemma A. For $B$ large, outside $O_\epsilon(B^{1-c_\epsilon})$ primes $b\in(B,2B]$ with some $c_\epsilon>0$, the following holds for **every** $w\in\mathbb F_b^*$ with $(w/b)=-(-1/b)$. There exists a positive
$$
 s\equiv3\pmod4,\qquad s\equiv w\pmod b,\qquad s\ll_\epsilon B^{53/36+\epsilon},\qquad
 -b\text{ a unit square modulo }s.\tag{12}
$$
All constants are effective. The average over $b$ below is **not** an average over the input $p$.

Put $N=\lfloor B^{17/72}\rfloor$ and take $m,n$ prime in the disjoint intervals $(N,2N],(2N,3N]$ with $m\equiv1,n\equiv-b\pmod4$, and both split for $-b$. Outside $O(B^{1-c})$ primes $b$, each set has size $\gg N/\log N$. Indeed for each of the three possible prime lists before imposing splitting, of size $J\asymp N/\log N$, sum the square of $\sum_{l\text{ on list}}(-a/l)$ over integers $B<a\le2B$. The diagonal costs $O(BJ)$, the off-diagonal $O(J^2 N^2)$ by zero mean over a period $\le9N^2$. Chebyshev gives the assertion. This step works equally with either residue of $b\bmod4$.

Take both signs of the roots
$$
 X=\{x:x^2=m\},\qquad Y=\{y:y^2=w n/4\}\quad\text{in }\mathbb F_b
$$
over these primes. They exist: for $b\equiv1\pmod4$ the split primes satisfy $(l/b)=(-1/l)$, and for $b\equiv3\pmod4$ they satisfy $(l/b)=1$. We will force $xy$ to have a small least positive representative.

**Energy, with the exceptional set independent of $w$.** For a set $U$ write $T_4(U)$ for the number of ordered additive equalities four terms against four, repetitions allowed. For every fixed $\delta>0$, outside $O(B^{1-\delta})$ primes $b$ we have
$$
 T_4(U)\le B^\delta N^4
$$
simultaneously for all sets of roots of $x^2=\gamma l$, $l$ any primes in $(N,3N]$, $\gamma\in\mathbb F_b^*$ fixed within the set. Here is the elementary radical-norm argument (compare the average modular-root energies of Kerr–Shkredov–Shparlinski–Zaharescu, arXiv:2103.09405, Thm 1.3, cited in `LITERATURE_AUTOMORPHIC.md`; no estimate from that paper is required). Tuples of eight primes in which all multiplicities are even number $O(N^4)$, with at most $2^8$ lifts per tuple. For every other tuple $(l_i)$ the integer
$$
 \prod_{\sigma\in\{\pm1\}^8}\Big(\sum_{i=1}^8\sigma_i\sqrt{l_i}\Big)
$$
is nonzero by linear independence of square roots of distinct primes (independent sign changes in the multiquadratic field), and of size $O(N^{128})$. It is integral by symmetry in each sign. Every modulus $b$ allowing the additive equality for **any** such $\gamma$ divides it: divide the equality by a square root of $\gamma$ in the algebraic closure, and reduce the sign product polynomial. Thus each tuple costs only $O(1)$ primes. The sum of the maximal energies is $O(B N^4+N^8)=O(B N^4)$, proving the assertion. No union bound over the target class is needed.

**Bilinear step.** For $h\not\equiv0\pmod b$, $S_h=\sum_{X,Y}\exp(2\pi i hxy/b)$ satisfies
$$
 \frac{|S_h|}{|X||Y|}\le
 \left(\frac{b\,T_4(X)T_4(Y)}{(|X||Y|)^8}\right)^{1/32}
 \le B^{-1/36+\delta/16+o(1)}.
$$
Indeed apply Hölder of order four to the outer $x$ sum, expand the fourth power inside with signs $++--$, then apply Hölder of order four to the outer $Y^4$ sum. The result is
$$
 |S_h|^{16}\le (|X||Y|)^{12}\sum_{u,v} R_X(u)R_Y(v)\exp(2\pi i huv/b),
$$
where $R_X$ counts signed $++--$ sums of four elements, and likewise $R_Y$. The last sum is at most $\sqrt{b T_4(X)T_4(Y)}$ by Cauchy and additive orthogonality. Finally $(1-8\cdot17/72)/32=-1/36$. The normalized Fourier $\ell^1$ norm of an interval indicator is $O(\log b)$ by the geometric series. Taking $\delta$ sufficiently small relative to $\epsilon$, some $xy$ has least representative $1\le r_0\le B^{1-1/36+\epsilon/4}$. Set $r=2r_0$, $D=mn$, so $r^2\equiv wD\pmod b$.

**Primitive support.** Choose $v$ odd positive with $r^2+bv^2\equiv0\pmod D$, possible since $-b$ is a unit square there. In this progression of step $2D$ avoid all odd prime factors of $r$ **outside** $D$, giving $v\le D B^{o(1)}$ by the inclusion–exclusion argument of §17. Shared primes of $r,v$ inside $D$ are harmless: they already split! Thus every prime dividing
$$
 s=(r^2+bv^2)/D
$$
has $-b$ a unit square modulo it, since away from $D$ one can divide by $v^2$ and $b\nmid r$. Also $s$ is odd, $s\equiv b/D\equiv3\pmod4$, so the square roots lift to the full modulus. Finally $s\equiv w\pmod b$, and both $r^2/D$ and $b v^2/D$ are $O_\epsilon(B^{53/36+\epsilon})$ since $D\asymp B^{17/36}$. This proves (12).

### 19.2. Return to the prescribed prime

Use the effective auxiliary-prime mass argument of z81 §10. In detail, suppose $\ell\equiv1\pmod8$ is sufficiently large, let $y=\ell^{\theta+\eta}$ with fixed small $\eta>0$, and choose $Z=\ell^{1/4+\xi}$ such that $1<\log Z/\log y<\sqrt{\mathrm e}$. At least $(1-\log(\log Z/\log y)+o(1))Z$ integers through $Z$ are $y$-smooth by deleting the multiples of larger primes, whereas only $(1/2+o(1))Z$ have positive character modulo $\ell$ by Burgess. Every negative smooth integer uses a negative prime $b\le y$. Hence
$$
 \sum_{b\le y\text{ prime},\ (b/\ell)=-1}1/b\gg_\eta1.
$$
The exceptional primes of (12) in dyadic ranges $B\ge B_0$ have total reciprocal mass $O_\epsilon(B_0^{-c_\epsilon})$. Choose $B_0$ large enough and use a nonexceptional $b$, allowing also $b\le2B_0$ handled separately. For any such bounded $b$ there is an effective fixed bound in (12), by taking a prime in the prescribed reduced progression modulo $4b$ (Dirichlet and finite search; $-b$ splits by reciprocity). Here $b$ is odd since $(2/\ell)=1$.

Take $w=-p/\ell\bmod b$, a unit with $(w/b)=-(-1/b)$ since $b<\ell$, so $(p/b)=1$ and $(\ell/b)=-1$. Get $s$ from (12); in particular $s<\ell$ for large $\ell$. Set $k=\ell s$. We have $k\equiv3\pmod4$, $b\mid M$, and $-bp$ is a square at every prime of $k$: at $\ell$ both $b,p$ are nonsquares and $-1$ is a square, while at primes of $s$ use (12) and minimality of $\ell$. Thus $-1$ is in the squareclass span of $b,p$. Moreover $4b u^2\equiv-p\pmod k$ has a root $0<u<k/2$. For the compact II launch take $G=b,t=k$, $j=\lfloor(M/b+u^2)/(ku)\rfloor$, $v=jk-u$ and $e=(M/b-uv)/k$. This gives $0\le e<u<v$ since $p\gg b k^2$ with room to spare by Burgess. This is a direct state construction even when $s$ is composite.

For $\ell\equiv3\pmod4$ use $k=\ell,G=1$; for $\ell\equiv5\pmod8$ use $k=3\ell,G=2$ when $\ell>3$ (then $p\equiv1\pmod3$, $2\mid M$ and $-2p$ is square at both primes). For $\ell=2$ the level 3 already has even $M$. For bounded odd $\ell$ and arbitrarily large $p$ one may instead use §17's elementary compatible class and $d=1$: $k\equiv-p\pmod{4\ell}$ and $-\ell$ is a square modulo $k$ by $kt=1+4\ell u^2$. Any remaining bounded prime inputs are absorbed effectively by the canonical $q$ of CRTWIND Lemma 4 when $p\equiv1\pmod8$. This proves the theorem by taking $\eta$ and the slack of (12) sufficiently small.

**Screens / missing step.** The nonresidues and prime minimality are essential (F1,F3), the construction uses the 4-specific square and parity with no even coefficient imposed in general (F2), and we force only a compact state, not a mark on a restricted line (F4). The rank step still has an unpaid digit: $u\mid M/b$ is not forced. Even full splitting of $-b$ is only used to take one square root; we never infer a funded ratio from a character test. The gap to the subgroup is treated separately next.

## 20. Forcing $-1$ in the actual subgroup

**Theorem (PROVED rel. effective Burgess, PNT in fixed progressions, Pólya–Vinogradov, Weil's Kloosterman bound and effective Linnik).** With §19's conventions let $K_{\rm sub}$ be the first $k$ at which $-1$ belongs to the subgroup **itself**, still allowing unbounded exponents. For every $\epsilon>0$ effectively
$$
 K_{\rm sub}(p)\ll_\epsilon \ell^{1+(3/2)\theta+\epsilon}
 \ll_\epsilon p^{\theta+(3/2)\theta^2+\epsilon}.
$$
The limiting exponent is $0.18612136\ldots$, improving $\theta+2\theta^2=0.19761\ldots$ in z81 GAP_ES §10 (repository comparison). This is not a bound on $g(p)$, the first actual soluble window. No inference to positive ES is made from the subgroup.

**Plan.** As in §19 choose a variable auxiliary prime $b$ nonresidual at the least nonresidue $\ell\equiv1\pmod8$. Instead of requiring a *prime* $s\equiv-p/\ell\pmod{4b}$ we can use $k=\ell h s$ with a small prime $h\equiv3\pmod4$ and a composite $s\equiv1\pmod4$ supported on split primes for $-b$. We fund extra primes $l\mid F$ in $(p+k)/4$ to destroy every obstruction from a character of higher 2-power order. Only the quadratic character **obtained by powering** such an obstruction is used. It has a conductor made of primes $1\bmod4$. Controlling these conductors inside the composite $s$ requires a lower bound with little loss, uniform even in an adversarial residue class. All averages are at a prescribed input $p$.

### 20.1. Many split integers in a prescribed class

Fix $0<\eta<1/8$, $B$ large, $L=\log B$, $X=B^{3/2+\eta}$. For all but $O(B^{.9})$ primes $B<b\le2B$, let $F$ be any odd squarefree number prime to $b$ with $F\le B^{\eta/10}$. For **any** reduced class $w\pmod{4bF}$ with $w\equiv1\pmod4$ and $(w/b)=1$, the number of integers $s\equiv w\pmod{4bF}$ in $[X/2,12X]$ such that $-b$ is a square modulo $s$ is
$$
 \gg_\eta \frac{X}{b F L^{C_0}}\tag{13}
$$
for an absolute effective $C_0$. Here and below a unit square at every odd prime divisor lifts through all its powers.

*Proof.* Put $D_0=B^{1/2+\eta/2}$ and use primes $D\in(D_0,2D_0]$ with $D\equiv1\pmod4$, $(-b/D)=1$. There are $\gg D_0/L$ such primes off the stated exceptional set. Indeed use §19.1's variance argument with Pólya–Vinogradov instead of a whole period, at cost $O(D_0 L)$ per pair of distinct primes. The exceptional count is $O(BL/D_0+D_0 L)$. In particular $(D/b)=1$.

For each such $D$ put $R=\sqrt{XD_0},\ V=\sqrt{XD_0/B}$. Count primitive pairs $R<r\le2R$, $V<v\le2V$, $r$ odd and $v$ even, with
$$
 r^2+bv^2=D s.
$$
Fix one root of $r^2\equiv wD\pmod b$ and one linear rule $v\equiv\lambda r\pmod D$, $1+b\lambda^2\equiv0\pmod D$. Use **all** pairs modulo $F$ solving $r^2+bv^2\equiv wD$. There are at least $\varphi(F)$ of these by CRT: at $l\mid F$ the number is $l-(-b/l)$, by the elementary character sum of a quadratic with distinct roots. None has both coordinates zero at any $l\mid F$.

For each such pair there are $\gg R/(bF)$ choices of $r$ after omitting multiples of $D$, since $R/B=B^{3\eta/4}$. For each $r$ choose $v$ in its progression of step $2DF$ avoiding the remaining prime factors of $r$. There are $\gg V/(D F L)$ choices by inclusion–exclusion with error at most $2^{\omega(r)}=B^{o(1)}$, Mertens, and $V/D_0=B^{\eta/4}$. Primitivity makes $-b$ a square at all prime divisors of $s$; the congruence modulo 4 follows from the parities. The bounds on the pairs put $s$ in the specified interval. Using $\varphi(F)\gg F/L$, the count of triples $D,r,v$ is $\gg RV/(bF L^3)$.

For fixed $s$ the primitive slopes $r/v$ modulo $s$ are among at most $2^{\omega(s)}$ roots. In any one such residue two distinct pairs have distinct rational slopes (primitivity) spaced at least $s/(4V^2)$ apart by their determinant. There are $O(1+RV/s)=O(D_0/\sqrt B)$ pairs, each determining $D$. Thus the sum of $2^{\omega(s)}$ over the desired $s$ is $\gg X/(bF L^3)$.

To remove the weight, the sum of $4^{\omega(s)}$ even over the full progression in this interval is $\ll X L^{C_1}/(bF)$ for an absolute $C_1$. For example, at most eight prime factors exceed $B^{1/4}$, since $12X<B^2$ eventually. Group the remaining distinct primes greedily into products $\le B^{1/2}$; all but the last exceed $B^{1/4}$ so there are at most nine groups. Thus $4^{\omega(s)}\ll\sum_{a\mid s,\ a\le B^{1/2}}4^{9\omega(a)}$ by taking a largest group by cardinality. A possible $a$ is prime to $4bF$ and costs $O(X/(bF a))$ by CRT. Sum by Euler product and Mertens, taking e.g. $C_1=4^9$. Cauchy proves (13) with $C_0=C_1+6$. ∎

### 20.2. Choosing the extra letters

Write $A_0=C_0+10$. There is an odd squarefree $F=B^{o(1)}$, all prime factors $L^{O(1)}$, with
$$
 2^{\omega(F)}\ge L^{A_0+3},\qquad
 \sum_{\substack{1<f\le12X,\ f\ \mathrm{odd\ squarefree}\\ (l/f)=1\ \forall l\mid F\ \mathrm{prime}}}\frac1f\le L^{-A_0}.\tag{14}
$$
Here symbols at composite denominators are Jacobi. To prove this take $Y=L^{4A_0+40}$. For odd squarefree $f>1$ let $m_f$ be the average of $(d/f)$ over odd $d\le Y$. For $f\le Y^{3/2}$, $|m_f|<1/4$ eventually by Pólya–Vinogradov, removing the even terms. For $R_1\ge Y^{3/2}$ the second moment over $R_1<f\le2R_1$ is
$$
 \sum |m_f|^2\ll R_1 Y^{-1}\log Y+Y\log Y.
$$
Indeed enlarge to all odd denominators for the nonnegative square before expanding. There are $O(Y\log Y)$ pairs of odd $d_1,d_2$ with square product by grouping squarefree parts. For the other pairs the symbol of $d_1d_2$ is a nonprincipal character on odd denominators of modulus dividing $4d_1d_2$ (extend by zero at even integers), giving $O(Y\log Y)$ by Pólya–Vinogradov, also valid for imprimitive characters. Consequently the reciprocal mass with $m_f>1/4$ is $O(L Y^{-1/2}\log Y)$ by dyadic summation.

Select $J=O_{A_0}(\log L)$ independent uniform odd integers $d\le Y$, taking the constant sufficiently large. For the other $f$ the probability of symbol $+1$ at every selection is at most $(5/8)^J$ (zeros do not help). If the symbol is $+1$ at every prime in the product, this event occurs. Taking expectations gives the second part of (14) for some choice. Take the radical of this product and adjoin sufficiently many of the first odd primes for the first part of (14). This costs $\log F=O_{A_0}((\log L)^2)$, as required.

For a fixed $\ell>2B$ choose signs $\sigma_l$ at the primes of $F$ so that
$$
 \sum_{1\le d\le12X,\ (d/l)=\sigma_l\ \forall l\mid F\ \mathrm{prime}}\frac1d\le L^{-A_0}.\tag{15}
$$
Independent signs give mean $O(L/2^{\omega(F)})$. Take $\lceil L^4\rceil$ distinct primes $h\equiv3\pmod4$ with $(-\ell h/l)=\sigma_l$ at every $l\mid F$. We may take all $h=B^{o(1)}$ by effective Linnik: use one prescribed unit digit at each $l$, then distinct unit classes at one further prime of size $>L^4+1$ outside $F$ and $L^{O(1)}$. For all but $O(B/L^4)$ primes $b\in(B,2B]$ at least one of these satisfies $(-b/h)=1$, by the same variance over integers as §19.1, with off-diagonal periods $B^{o(1)}$. The choice may depend on $b$; the bound on the exceptional count is uniform in $\ell$.

### 20.3. Simultaneous avoidance at $s$

Take $b$ outside both exceptional sets in §§20.1–2 and $h$ as above. In (13) assume further that $(w/l)=\sigma_l$ at each $l\mid F$. Then some such $s$ has **no** squarefree divisor $f>1$ composed entirely of primes $1\bmod4$ with $(l/f)=1$ at every prime $l\mid F$.

Indeed write $s=d f$ and $U=X/(bF)$. For $f\le U$ the contribution of the bad pairs is $O(U L^{-A_0})$ by (14) and elementary progression counting at fixed $f$, a unit modulo $4bF$. For $d\le U$ use (15), since reciprocity gives $(f/l)=(l/f)=1$, so $(d/l)=\sigma_l$. For the rest $d,f$ both lie in $(U,12bF]$. Split each range into dyadic intervals with lengths comparable to $D_1,D_2$ and $D_1D_2\ll X$. The class of $f$ modulo $F$ is among $\varphi(F)/2^{\omega(F)}$ possible classes, and that of $d$ is then fixed. Count pairs in these progressions with $df\equiv w\pmod b$, dropping all other conditions. For each class pair the count is
$$
 \ll \frac{D_1 D_2}{b F^2}+\sqrt b\log^2 b.
$$
This is the classical modular hyperbola rectangle estimate: after the $F$-progressions of lengths $O(b)$, expand both interval indicators on $\mathbb F_b$ with normalized Fourier norms $O(\log b)$ and use Weil for the Kloosterman sums (single zero-frequency sums cost at most 1; take a bounded number of intervals if necessary). Summing gives $O(L^2 U/2^{\omega(F)}+ B^{1/2+o(1)})$ since $F=B^{o(1)}$. This and the two earlier bounds are $o(U/L^{C_0})$, so (13) proves the assertion. The strict exponent $3/2+\eta$ at $X$ is used in this step as well as in the supply.

### 20.4. The subgroup, not just its squareclasses

For sufficiently large $\ell\equiv1\pmod8$ use the auxiliary-prime mass argument of §19.2, now with dyadic bad counts $O(B/L^4)$ (summable reciprocal tail uniformly in $\ell$). Get $b\le\ell^{\theta+\eta}$ with $(b/\ell)=-1$, and the corresponding $F,h$. As before, bounded $b$ can be handled by a prime $s'\equiv-p/\ell\pmod{4b}$, $s'\equiv3\pmod4$ (meaning the single class $-p\ell^{-1}$ modulo $4b$), taking $k=\ell s'$. Then $p,b$ span the two prime squareclass coordinates since $p$ is negative just at $\ell$, $b$ negative at $s'$ by reciprocity, hence their subgroup has odd index and contains $-1$.

Otherwise take $w=-p/(\ell h)\pmod{4bF}$. All small primes used are below $\ell$ and $12X<\ell$ by the choice of $\eta$. Thus $w\equiv1\pmod4$ and $(w/l)=(-\ell h/l)=\sigma_l$ at $l\mid F$. Also $(w/b)=1$ since $(p/b)=1$, $(\ell/b)=-1$ and $(-b/h)=1$ with $h\equiv3\pmod4$ implies $(h/b)=-(-1/b)$. Choose $s$ by §20.3. Then $k=\ell h s\equiv3\pmod4$ and $bF\mid M$. At every prime of $k$ the element $-bp$ is a square: at $\ell$ both $b,p$ are nonsquares, and at primes of $h s$ both $-b$ and $p$ are squares. This already rules out an odd quadratic obstruction, and as in §19.2 also gives a compact II state $G=b$ for large $\ell$.

Suppose $-1$ is absent from the subgroup. By character separation on the quotient there is a character $\chi$ of 2-power order $2^a$ trivial on the subgroup with $\chi(-1)=-1$ (remove the odd part by raising to an odd power). Thus $a\ge2$. The nonprincipal quadratic $\chi^{2^{a-1}}$ has conductor $f>1$ a squarefree divisor of $k$ supported only at primes $1\bmod4$: a prime-power factor above $3\bmod4$ has 2-part of size 2. Since $\chi(p)=1$ and $p$ is a square at the primes of $h s$ but not at $\ell$, necessarily $\ell\nmid f$. Also $h\nmid f$, so $f\mid s$. This quadratic is exactly the Jacobi symbol at $f$, hence $(l/f)=1$ for every $l\mid F$ prime, contrary to §20.3.

The bound now follows by making $\eta$ sufficiently small in terms of $\epsilon$. For $\ell\equiv3\pmod4$ use the prime level $\ell$, for $\ell\equiv5\pmod8$ use $3\ell$ with $2,p$ spanning both squareclass coordinates, and for $\ell=2$ use 3 as in z81 §10. For bounded odd $\ell$ take a bounded prime $k\equiv-p\pmod{4\ell}$ by Dirichlet and finite search; $\ell$ is a nonsquare at $k$, so its subgroup has even order and contains $-1$. Any remaining small inputs have the same fallback as in §19.2, since the nonresidue at that prime level generates $-1$. ∎

**Gap (Assessment).** $F$ is a product of actual extra prime factors of the budget and we have excluded every character obstruction in this one window. We have **not** shown that a signed divisor using only the actual valuations reaches $-1$. In particular even (13) is not counting paid rows. The screens of §19 apply unchanged.

## 21. Paying in the capped relaxation at a shorter window

**Theorem (PROVED rel. effective Burgess, Pólya–Vinogradov, Weil, Mertens, fixed-AP PNT and z83 CAP_POINTWISE B,T).** At a hard prime $p$ with least nonresidue $\ell$, for each fixed $\epsilon>0$ we can achieve **simultaneously**
$$
 4x-p\ll_\epsilon\ell^{1+3\theta+\epsilon},\qquad
 \operatorname{cap}\ll_\epsilon\ell^{1+2\theta+\epsilon},\qquad \theta=1/(4\sqrt{\mathrm e}).\tag{16}
$$
The implied constants are effective. Here $4/p=1/x+1/y+1/z$ with $x,y$ positive integers, $z$ positive rational of reduced denominator $r^2$, $(r,2p)=1$, $\operatorname{rad}r\mid y$, and cap the largest prime exponent in $r$ (zero for $r=1$). The simultaneous limiting exponents improve $1+4\theta$ for both quantities in [z83 CAP_POINTWISE §7 T](../z83/CAP_POINTWISE.md) to $1+3\theta$ and $1+2\theta$, respectively; no improvement to **cap alone** over [z85 CAP](../z85/CAP.md), nor a bound for integral ES. Repository comparison only.

The point of the two alphabets below is to preserve the **parity of every overflowing digit**. A full subgroup argument using $p$ or 2 as arbitrary letters cannot do this. Unlike §20 we need not split $-b$ at every prime of the cofactor. We will force two disjoint lists of actual budget letters, each spanning the *entire* squareclass quotient on the cofactor. One chooses the parity pattern; the other pays at that pattern.

### 21.1. A twisted version of the correction sieve

Assume $\ell\equiv1\pmod4$ is sufficiently large, and fix $0<\eta<1/50$. Take two distinct odd primes $b_1,b_2\le\ell^{\theta+\eta}$ with $(b_i/\ell)=-1$ and put $B=b_1 b_2$. We can require $B$ larger than any fixed threshold: use z83 T's elementary auxiliary reciprocal mass argument with fixed omissions (its Burgess part, not the subsequent BV step). Write $X=B^{3/2+\eta}$, $L=\log B$; in particular $2X<\ell$ eventually. We construct two coprime odd squarefree $F_1,F_2=B^{o(1)}$, also prime to $B$, and odd $a_i=B^{o(1)}$ (1 or a prime) with
$$
 2^{\omega(F_i)}\ge L^{10},\quad
 \sum_{\substack{1<f\le2X,\ f\ \mathrm{odd\ squarefree},\ (f,a_i)=1\\
 (l/f)=(l/\ell)^j\ \forall\ l\mid F_i\ \mathrm{prime}}}\frac1f\le L^{-5}\qquad(i=1,2;\ j=0,1).\tag{17}
$$
For each $i$ we build $F_i$ in turn. Put $Y=\exp(L^{i/10})$ and $H=2B\prod_{m<i} F_m$. The construction will use $\log F_i=O(\log Y\log L)$, so $2^{\omega(H)}=Y^{o(1)}$ even in the second round (only two prime factors from $B$). In a draw of length $Z=Y$ or $Y^{1/4}$, take a uniform integer $d\le Z$ with $(d,H)=1$. There are $Z Y^{-o(1)}$ choices by inclusion–exclusion. For each of the two tests $j$ consider the mean of $(d/f)(d/\ell)^j$ over this draw.

For $f\le Y^{1/2}$ use $Z=Y$. At $j=0$ the mean is $o(1)$ by Pólya–Vinogradov, with $2^{\omega(H)}$ terms from inclusion–exclusion. At $j=1$ at most one $f$ in the indicated squarefree range $1<f\le Y^{1/2}$ has mean exceeding $3/4$. Otherwise two such $f,g$ would give product of the two symbols of mean $>1/2$ by $uv\ge u+v-1$ on $[-1,1]$. But $Y<\ell$, so this is the nonprincipal character $(d/(fg))$ with $fg\le Y$, again of mean $o(1)$ by Pólya–Vinogradov. For the one possible exception take $a_i$ any prime factor, taking 1 in its absence.

For $R\ge Y^{1/2}$ and $R<f\le 2R$ use $Z=Y^{1/4}$. The second moment summed over odd squarefree $f$ is at most
$$
 Y^{o(1)}(R/Z+Z)
$$
by the §20.2 calculation: enlarge to all odd denominators, the optional weights $(d/\ell)$ have absolute value at most one, the square-product pairs cost $O(R Z\log Z)$ and each other pair costs $O(Z\log Z)$ before division by the squared population. Thus the reciprocal mass with mean $>3/4$ here, summed through $2X$, is $O(L Y^{-1/4+o(1)})$.

Take $J=\lceil200\log L\rceil$ independent draws of **each** length. Having the required signs at all primes of the product forces the symbol in question to be 1 in every draw. Away from the exceptions this has probability $\le(7/8)^J$ using just the appropriate length. The expected sum of the two reciprocal masses in (17) after excluding $a_i$ is $o(L^{-5})$. Take a successful radical and enlarge by the first available primes outside $H$ if needed for $2^{\omega(F_i)}\ge L^{10}$. This only shrinks the two bad sets and has the claimed cost (the number of unavailable primes is $O(1+\log F_1)$ in round two). This proves (17).

### 21.2. Two full sign bases on a composite cofactor

Write $A_i$ for the primes dividing $b_iF_i$. Choose $s\in[X,2X]$ such that
$$
 s\equiv3\ell\pmod8,\qquad (s,a_1a_2)=1,\qquad
 M=(p+\ell s)/4,\qquad B F_1 F_2\mid M,\qquad l\parallel M\quad(l\in A_1).
$$
More precisely we count choices in order to impose the sign bases too. Before imposing $b_1^2\nmid M$, use one reduced class modulo $BQ$ with $Q=8 F_1^2 F_2$ multiplied by any distinct prime factors of $a_1 a_2$ not already in $BQ$. Indeed $s\equiv-p/\ell$ at each planted odd prime, with one permissible lift at each prime of $F_1$; the extra exclusions cost just a unit class each. Here $Q=B^{o(1)}$ and $(Q,B)=1$. The modulus 8 makes $M$ odd since $p\equiv1\pmod8$. This gives $U+O(1)$ candidates where $U=X/(BQ)$, and the excluded lift at $b_1$ costs at most $U/b_1+1$.

We show that for some remaining $s$, **each** $A_i$ spans the full sign space at primes of $s$. A failure means a squarefree $f>1$ dividing $s$ with $(l/f)=1$ at every $l\in A_i$. Write $s=f d$. Since $s\equiv3\pmod4$, at every planted prime $l$ we have
$$
 (l/s)=(-s/l)=(p/l)(\ell/l)=(l/\ell),
$$
using minimality at $p$ and $l<\ell$. Hence $(l/d)=(l/\ell)$ on $A_i$. In particular $d$ is **not** square, by $b_i$. Its squarefree kernel $e>1$ satisfies the twisted test in (17). For $f\le U$ the contribution is $O(U L^{-5})$ by the untwisted bound and progression counting. For $d\le U$ it is also $O(U L^{-5})$: use the twisted bound and sum $1/d=1/(e n^2)$ over $n$.

For $d,f>U$ both are $\le2BQ$. As in §20.3 use dyadic ranges $D_1,D_2$ with $D_1D_2\ll X$. The class of $f$ modulo $Q$ is among at most $2\varphi(Q)/2^{\omega(F_i)}$ classes (split $f$ modulo 4 and apply reciprocity); $d$ then has one prescribed class modulo $Q$. For each pair of classes the modular hyperbola condition modulo $B$ costs
$$
 \ll D_1D_2/(B Q^2)+\sqrt B\log^2 B.
$$
For clarity the composite-modulus error follows directly by CRT and Weil: write both progressions as intervals of length $O(B)$ in their indices and expand modulo $B$. For nonzero frequency pairs $(m,n)\ne(0,0)$ the complete sum costs $\le4\sqrt{B(m,n,B)}$ by the prime bounds since $B$ has two distinct prime factors. The sums of absolute normalized interval coefficients at **nonzero** multiples of $g\mid B$ are $O((\log B)/g)$ by the geometric series; the zero coefficients are $O(1)$. Sum over $g\mid B$ common to the frequencies, with weight $\sqrt g$, keeping at least one nonzero frequency. The zero pair gives the stated main upper bound since $D_i\gg U\gg Q$. Thus in total these bad pairs cost $O(U L^{-8}+B^{1/2+o(1)})=o(U)$. Both lists consequently span for a common $s$ with the required lift.

### 21.3. Exact parity and actual payment

Put $k=\ell s$, so $k\equiv3\pmod8$. Work in $G=(\mathbb Z/k)^*$. The primes of $M$ are units. The sign coordinates of $G/G^2$ correspond to the primes of $s$ and $\ell$. Every planted letter has Jacobi symbol $+1$ at $k$ by the preceding reciprocity calculation. The map to the $s$ coordinates alone is an isomorphism on this Jacobi-positive hyperplane since the $\ell$ coordinate occurs once. Thus **each** $A_i$ spans precisely that hyperplane. This does not require $s$ squarefree.

Now $(M/k)=(p/k)=-1$ by minimality and $(-1/k)=-1$. Choose a squarefree product $O$ of letters of $A_1$ such that $W=M/O$ has the squareclass of $-1$. These letters are omitted **entirely**, by the exact valuations at $A_1$. Put $H_0=\langle W,A_2\rangle\subseteq G$. It spans the full squareclass space because $W$ has negative Jacobi sign. Therefore $H_0$ has odd index, contains $-1$, and $H_0\cap G^2=H_0^2$ (squaring is bijective on the quotient). So $-1/W\in H_0^2$ and we can write
$$
 -1\equiv W^{1+2j}\prod_{l\in A_2}l^{2j_l}\pmod k
$$
with nonnegative exponents. Reduce each total prime exponent modulo the even Carmichael exponent $\lambda(k)$ to $[0,\lambda(k)-1]$, giving the positive integer $w$. Every prime still used divides $M$ and has exponent congruent to its valuation in $M$ modulo 2. The omitted letters stay absent since $A_1,A_2$ are disjoint.

Take $x=M$, $y=pM(1+w)/k$, $z=y/w$. These give the identity, with $y$ integral; each prime of $w$ has exactly its $M$-valuation in $y$. Thus positive excess in $w$ is even, supported on odd divisors of $M$ prime to $p$, and cap is $\le\lambda(k)/2$. This is precisely a legal packet at **one** window in the sense of z83 B, not an unrestricted modular word. The upper bound $k\le2\ell B^{3/2+\eta}$ gives (16)'s window and the same preliminary bound for cap. For $\ell\equiv3\pmod4$ and for bounded $\ell$ use the respective direct and bounded cases of z83 T for both parts of (16).

### 21.4. A power saving in the actual cap

Return to the $U+O(1)$ candidates of §21.2. Fix $0<\delta<1/10$ and a large fixed integer $n$. We can additionally insist that $s$ have a prime factor $t>U^{1-\delta}$. Indeed the sum over all candidates of the logs of the smaller prime factors with multiplicity is at most
$$
 \sum_{t\le U^{1-\delta}\ \mathrm{prime}} \log t
 \sum_{j\ge1,\ t^j\le2X}(U/t^j+1)
 \le(1-\delta+o(1))U\log U
$$
by CRT and Mertens. Primes of $BQ$ never occur. Since $\log X>2\log U$, this eliminates fewer than half the candidates by discarding those having only small factors. The exact lift at $b_1$ cost at most $U/3+1$ and the two rank exceptions cost $o(U)$.

Take $n$ distinct primes $v_i$ from $F_2$, possible by (17), and put $R=\lfloor U^{(1-2\delta)/(n+1)}\rfloor$. Insist also that **all** products $\prod v_i^{2d_i}$ for $0\le d_i\le R$ are distinct modulo $s$. Indeed a collision forces a nonzero vector $(h_i)$ with $|h_i|\le R$ and
$$
 t\mid \prod_{h_i>0}v_i^{2h_i}-\prod_{h_i<0}v_i^{-2h_i}.
$$
For each vector this nonzero integer has log absolute value $\le2R\log F_2$, so admits $O(R)$ such large prime divisors. Each costs $O(U^\delta)$ progression terms. Thus the loss over the $O_n(R^n)$ vectors is $O_n(U^{1-\delta})=o(U)$. This choice uses the varying cofactor, not any order assumption at the fixed $\ell$.

Use the diameter argument of [z84 CAP_TO_ZERO §6](../z84/CAP_TO_ZERO.md) on the subgroup generated by the **squares of the individual prime factors of $W$**. It contains $H_0^2$, hence $-1/W$. The symmetric cube of exponents $[-R,R]$ on these squared generators contains at least $(R+1)^n$ distinct elements by the preceding paragraph, as $F_2\mid W$. On a shortest path using the cube, balls of radius one every three steps are disjoint. Thus the diameter is $\le 3k/(R+1)^n$ and the symmetric box of radius $J'=R\lceil 3k/(R+1)^n\rceil$ covers this subgroup. Translating all exponents by $J'$ still covers it. Write $-1/W$ with the resulting digits between $0$ and $2J'$. Multiplying by $W$ now gives the $w$ of the packet **without** using a large power of $W$: each prime valuation of $W$ is increased by an even amount at most $4J'$. Omitted primes remain absent. Thus
$$
 \operatorname{cap}\le 2J'\ll_n k/R^{n-1}
 \ll_n \ell B^{3/2+\eta-(1/2+\eta)(1-2\delta)(n-1)/(n+1)+o(1)}.
$$
The ceiling costs no extra order since $(R+1)^n\le k$. Choosing $\eta,\delta$ small and $n$ large in terms of $\epsilon$, using $B\le\ell^{2\theta+2\eta}$, proves (16). ∎

**Screens / gap.** The nonresidue at $\ell$ is indispensable (F1); prime minimality and reciprocity at the input are used (F3). Here $k\equiv3\pmod8$ makes $p+k$ **not** divisible by 8 (F2), and no mark or integral restricted line is forced (F4). The nonlocal move now pays with an explicit positive cap, but neither exponent reduction nor this diameter saving puts the digits within the cap-zero box. This is the remaining unpaid step.

### 21.5. One alphabet gives full squareclass rank at the §20 threshold

**Corollary (PROVED rel. effective Burgess, Pólya–Vinogradov, Weil and fixed-AP PNT).** At every sufficiently large prime $p\equiv1\pmod4$ one can obtain the §20 bound even requiring the subgroup to have **odd index**. In particular effective Linnik is dispensable for the asymptotic estimate. We do not claim odd index at the *first* subgroup break.

For large $\ell\equiv1\pmod4$ run §§21.1–2 with only $b_1,F_1,a_1$, $B=b_1$, $Q$ built from $8F_1^2$ and the possible extra prime $a_1$. One large $b_1$ suffices by the same mass argument. The rectangle estimate holds with $B$ prime, now just the prime Weil bound. Thus $A_1$ spans the Jacobi-positive hyperplane modulo $k=\ell s$ as in §21.3; adjoining $M$ gives full rank, hence odd index. Also $O\mid b_1 F_1$ with $-pO$ square modulo $k$ gives the §19.2 compact II construction at $G=O$, since $p\gg O k^2$ with room to spare. Here $k\le2\ell b_1^{3/2+\eta}$ as wanted. If $\ell\equiv3\pmod4$ use the prime level $\ell$ and $p$ itself; if $\ell=2$ use 3 and 2. At bounded odd $\ell$ the fixed-progression prime level $k\equiv-p\pmod{4\ell}$ of §20.4 has the nonsquare letter $\ell$. This proves the corollary; the one-alphabet argument does not give the second list of non-omitted letters needed in §21.3. ∎

## 22. An unconditional growing obstruction to paying at the forced levels

**Theorem (PROVED rel. Bombieri–Vinogradov, Brun–Titchmarsh, Mertens and the classical divisor bound).** For **every** sufficiently large prime $\ell$ and every integer $0\le E\le(\log\ell)^{1/100}$, there are infinitely many primes $p\equiv1\pmod{840}$ of least nonresidue exactly $\ell$ with this property. Put
$$
 \gamma=1/(20(E+6)),\qquad J=\lfloor\ell^\gamma\rfloor.
$$
At **all forced levels** $m\le\ell J$, meaning $m\equiv3\pmod4$ with $(p/m)=-1$, no first coordinate with reduced residual numerator $m$ admits cap $\le E$ in the sense of §21. These levels are precisely $m=\ell s$ with $1\le s\le J$ and $\ell s\equiv3\pmod4$. All three faces and every actual prime digit of every budget are tested. In particular with $E=0$ no integral solution can use such a coordinate. This does **not** exclude unforced windows, e.g. $m=3$, or later solutions.

**Comparison.** [z84 CAP_TO_ZERO §8](../z84/CAP_TO_ZERO.md) treats fixed multiples $D\ell$ at much higher cap for unbounded selected $\ell$; [z84 BUDGET_MULTI A](../z84/BUDGET_MULTI.md) programs a fixed list with generation; [z86 PAYMENT A](../z86/PAYMENT.md) treats all levels in much longer prefixes at bounded cap, but unconditionally tests only a common digit on the large-prime tail. Here we pay for **nonconstant tail digits** on a polynomial number of forced levels at fixed cap. The large-prime switch is from those earlier arguments. The change is to control the sieve losses polynomially in the dimension, exclude unusually smooth tails by a logarithmic moment, and charge arbitrary-length remaining words by an Euler product, not by the maximum possible number of factors. No Dickson hypothesis.

### 22.1. Small-prime profile

Let $\mathcal M=\{\ell s:1\le s\le J,\ \ell s\equiv3\pmod4\}$ and $H=10(\ell J)^2$. Prescribe $p\equiv1$ to sufficiently high precision at all primes through $H$ except $\ell$, and one nonsquare digit $c$ at $\ell$. At every $m\in\mathcal M$ put $A=(m+1)/4$. For $p>10H$ the three possible reduced residuals $m/B$ have
$$
 (x,B)=((p+m)/4,p(p+m)/4),\qquad(pA,pA),\qquad(p(pm+1)/4,(pm+1)/4)
$$
as in z86 PAYMENT §2. On the first and third faces write the respective moving sides as
$$
 (p+m)/4=A R_m,\qquad (pm+1)/4=A R'_m.
$$
Our congruences make both tails integral units at all primes through $H$: use precision beyond all valuations of $4A$ there, and note $\ell\nmid A$. Modulo $m$ the tails are respectively $p,1$. Use one fixed class $p\equiv a\pmod W$ realizing all the digits with $W$ supported on precisely the primes through $H$. This gives the asserted least nonresidue and list of forced levels by reciprocity and $\ell J<\ell^2$.

By z83 B, applied to $m/B$, a hit requires $-1$ modulo $m$ as a product of the primes of $B$ with exponents in $[-v,v]$ or $v+2,\ldots,v+2E$ (even steps, only at primes not dividing $2p$), $v$ the respective valuation. Each prime of $A$ has Jacobi symbol $+1$ at $m$ (reciprocity since $m=4A-1$, and $m\equiv7\pmod8$ if $2\mid A$). We will take the tails squarefree. With a common tail digit $j\in\{-1,0,1,3,\ldots,1+2E\}$ every hit would require $p^i w\equiv-1\pmod m$ with $w$ a word on $A$ and $|i|\le2E+2$, including the possible input digit $0,\pm1$. This covers the static case too. The sign rules out $i=0$; for each other $i$ at most $|i|$ digits $c$ work. Uniformly the number of $w$ is at most
$$
 \prod_{t^v\parallel A}(2v+1+E)\le\tau(A)^{\log_2(E+3)}\le\ell^{1/10}
$$
for large $\ell$, where $\log_2$ here is base two (use convexity and $\log\tau(A)\le(2+o(1))\log\ell/\log\log\ell$). So $O(J(E+2)^2\ell^{1/10})=o(\ell)$ excluded digits suffice. Fix a surviving nonsquare.

### 22.2. A dimension-uniform switch bound

Write $d=2|\mathcal M|\le J$ for the number of tails. Fix $\ell,E,W$ and let $P$ tend sufficiently far to infinity **after** them. Use
$$
 z=P^{1/J^8},\quad V=\prod_{H<t\le z}\left(1-\frac d{t-1}\right),\quad
 N=\frac{P}{\varphi(W)\log P}V,
$$
with products and sums over $t$ in sieve expressions running over primes. On $P<p\le2P$, impose that every tail has no prime divisor $\le z$. The tails have distinct nonzero roots modulo every $t>H$ since the coefficients, denominators and pairwise determinants have all prime factors through $H$. We need:

1. At least $N/2$ primes in the class meet this sieve.
2. If $u\le P^{1-1/(2J^2)}$ is made of primes $>z$, and one specified tail must be divisible by $u$, at most $C J^8 N/u$ primes meet all conditions, for an **absolute** $C$.

Here are details to avoid any implicit exponential dependence on $d$. For 1 use the prime sequence in the class and local exclusions of mass $d/(t-1)$. For 2 impose the one extra class modulo $u$, and count integers in the resulting progression, sieving also $p$ itself, with local mass $(d+1)/t$. In both cases use blocks $(z^{2^{-i-1}},z^{2^{-i}}]$ intersected with $(H,z]$, $i\ge0$. The total local mass $\mu_i$ in each block is $\le C_0(d+1)$ by Mertens and each local mass is $<1/2$. In each block use the even Bonferroni upper polynomial through order $2h_i$ with $h_i=\lceil C_1(d+1+i)\rceil$. Its difference from the odd lower truncation through $2h_i+1$ is the nonnegative elementary symmetric polynomial of that degree. In the independent model this difference costs $\le\mu_i^{2h_i+1}/(2h_i+1)!$, at most $2^{-i-10}$ times the block survival probability $\ge e^{-2\mu_i}$ for large absolute $C_1$. Multiply the upper polynomials for the upper estimate; for the lower subtract the sum replacing one block at a time by its difference (telescoping and nonnegativity). Thus the model bounds are within 1% relatively. All terms have moduli $r\le z^{C_2(d+1)}$ for absolute $C_2$ by summing $(2h_i+1)2^{-i}$; coefficients per squarefree $r$ have magnitude at most one since a difference uniquely specifies its block by odd degree.

For 1, use Bombieri–Vinogradov with moduli $Wr\le P^{1/3}$ to replace the prime counts by their model terms, with total error $o(N)$. Explicitly the discrepancy is weighted by at most $d^{\omega(r)}$ classes: Cauchy with the unweighted BV bound and the trivial $O_W(P/\varphi(r))$ discrepancy gives the claim, since $\sum_{r\le P}d^{2\omega(r)}/\varphi(r)\ll_d(\log P)^{O_d(1)}$ on squarefree $r$, and $V\asymp_{W,d}(\log z)^{-d}$. The log saving may depend on the now fixed $d,W$. For 2, the interval errors sum to at most $P^{C_2(d+1)/J^8+o(1)}$ by the divisor bound on $(d+1)^{\omega(r)}$, negligible uniformly for the indicated $u$ since $J$ is large. The main upper bound is at most
$$
 \frac{2P}{Wu}V\prod_{H<t\le z}(1-1/t)\ll \frac{P V}{u\varphi(W)\log z}=J^8 N/u,
$$
using $1-(d+1)/t=(1-1/t)(1-d/(t-1))$ and the support of $W$. This proves both estimates.

### 22.3. Tail losses

Discard nonsquarefree tails at cost $o(N)$: for each tail sum the integer progression upper bound $O(P/t^2+1)$ for $z<t\ll_{\ell}\sqrt P$. Next discard any remaining tail $R$ all of whose prime factors are $\le T=P^{1/J^2}$. Its prime-factor logs sum to $\log R=(1+o(1))\log P$. The sum of products of logs over ordered **six distinct** factors is $\gg(\log P)^6$ since each chosen factor costs at most $(\log P)/J^2$ from the remaining sum. Apply bound 2 with $u$ the product of those six primes, $u\le P^{6/J^2}$. The loss per tail is
$$
 \ll J^8 N\left(\frac1{\log P}\sum_{z<t\le T}\frac{\log t}{t}\right)^6\ll J^{-4}N
$$
by Mertens, hence $o_{\ell\to\infty}(N)$ in total.

For a remaining tail write $R=uL_*$ with $L_*$ its largest prime. Since $L_*>T$, $u\le P^{1-1/(2J^2)}$ eventually. Use bound 2 after fixing $u$, **not** an estimate of size $O_d(N/u)$ with uncontrolled loss. In a nonconstant word let $j$ be the digit at $L_*$ and mark a prime $t\mid u$ with different digit. Eliminate $L_*$ modulo $\ell$ by the known residue of $R$. Given the word on $A$, input digit, $j$, the digit at $t$, and the other factors and digits of $u$, the hit imposes one equation on $t$ with nonzero exponent the digit difference of absolute value $\le 2E+2$. Thus $t$ belongs to at most $2E+2$ unit classes modulo $\ell$. By Brun–Titchmarsh and partial summation their harmonic mass on $z<t\le P$ is $\ll (E+2)\log J/\ell$ (since $\log P/\log z=J^8$ and $P$ tends to infinity last). All other factors cost at most
$$
 \prod_{z<t\le P}(1+(E+3)/t)\le \exp((E+3)(8\log J+O(1)))
$$
by Mertens. This sum is over unordered squarefree products with digits; overcounting the choice of the marked prime is harmless. Summing over the tails, words and digits, the total relative loss is
$$
 \ll J^9\ell^{1/10}\frac{(E+3)^3\log J}{\ell}\exp((E+3)(8\log J+O(1)))=o_{\ell\to\infty}(1),
$$
by the choice of $\gamma$. The remaining primes have none of the asserted payments. Since $P$ can tend to infinity, this proves the theorem. ∎

**Scope and screens.** The nonresidue is enforced at a prime input (F1,F3), the faces and Jacobi signs use 4 (F2), and we exclude only a list of reduced numerators, not all solutions even at one input (F4). The estimates use the actual individual tail primes on the same input; they do not upgrade this restricted obstruction to an unforced-window statement. In particular this theorem does **not** bound $g(p)$ from below beyond 3. It obstructs the idea that a donor at level $\ell s$ must be convertible to cap zero by moving among all small $s$.

### 22.4. Programming the exact minimum cap

**Stronger theorem (PROVED rel. §§22.1–3 and Dirichlet's theorem).** With the same $\ell,E,J$, prescribe **any** integer $0\le C_m\le E+1$ independently for each $m\in\mathcal M$. There are infinitely many such $p$ with exactly the same list of forced levels through $\ell J$, for which the **minimum** cap over all three faces at each $m$ equals $C_m$. The prescribed cap is attained on the direct moving face $K=(p+m)/4$, with integral Type II payment when $C_m=0$. Moreover at **every** such $m=\ell s$, the primes of $K$ generate $(\mathbb Z/m)^*$ and separate reserved prime factors of $K$ pay the entire subgroup
$$
 \{1\}\times\{u\in(\mathbb Z/s)^*:(u/s)=1\}
$$
in the CRT coordinates $(\ell,s)$ by actual signed divisor ratios. For $s=1$ the second group is trivial. Thus even with these signs and generators the first successful forced window can have an arbitrarily prescribed index through a list of polynomial length at fixed $E$. This strengthens the length and changes the alphabet of z84 BUDGET_MULTI A; it does not assert that theorem's sparse/dense contrast, prime-only list, or arbitrary prescribed paid indices.

*Planted classes.* Beyond the primes through $H$, use distinct auxiliary primes $>H$ in any of the following unit classes modulo $m$, by Dirichlet. Each is planted to exact valuation one at its assigned direct $K$ and in no other moving side, by fixing $p$ modulo its square. Indeed $p\equiv-m$ at that prime is a unit, we exclude one lift, and determinants for all other rows have no prime factor $>H$. These extra primes are outside the prefix and impose no new signs at levels in it.

At each $m$ plant each nonidentity member of the displayed subgroup as an individual prime letter. Also plant $(g^2,1)$ for a fixed primitive root $g$ modulo $\ell$, and if $s$ is nonsquare plant $(g,v)$ with $(v/s)=-1$ (a negative sign exists by CRT at a prime of odd valuation). These letters, denoted collectively by $\mathcal D_m$, generate precisely the kernel of Jacobi at $m$: the second sign determines whether the first coordinate is a square or a nonsquare. Every letter is Jacobi-positive. Since $(K/m)=(p/m)=-1$, the primes of $K$ generate the full group. Only two extra letters of $\mathcal D_m$ at most have nonidentity $\ell$ coordinate.

Plant two further distinct primes $X_m,Y_m$ with
$$
 X_m^{2C_m+1}Y_m\equiv-1\pmod m.
$$
Choose the $s$ coordinate of $X_m$ equal to 1; the $\ell$ coordinate is left free for now and the class of $Y_m$ is determined. Taking $w=X_m^{2C_m+1}Y_m$, $x=K$, $y=pK(1+w)/m$, $z=y/w$ gives cap exactly $C_m$ because both primes occur once in $K$. At cap zero $w\mid K$, giving two integral multiples of $p$.

*No cheaper constant-digit hit.* Keep the small prime profile of §22.1. On the direct side let $D$ be the product of **all** the planted primes of this row, including the pair; replace the tail by $R=K/(AD)$, so $R\equiv p/D\pmod m$. At a row with $C=C_m\ge1$, test cap $C-1$. Given a common tail digit $j$, the direct word reduces modulo $m$ to
$$
 p^{j+e_p} w_A\left(\prod_{l\in\mathcal D_m} l^{d_l-j}\right)
 (-1)^{d_Y-j} X_m^{\,d_X-j-(2C+1)(d_Y-j)},
$$
where $e_p\in\{0,\pm1\}$, $w_A$ is the word on $A$ and $d_X,d_Y$ are the pair digits. If the exponent of $X_m$ vanishes then $d_X=d_Y=j$: all three digits lie in $[-1,2C-1]$, of diameter strictly less than $2C+1$. Thus **the pair disappears entirely**. The test against $-1$ now fails by Jacobi when $j+e_p=0$; otherwise avoid the corresponding digits $c=p\bmod\ell$ as in §22.1. The extra words on $\mathcal D_m$ cost only $(E+3)^2$ possible projections at $\ell$ for fixed $j$. Together with the unchanged static and inverse tests this still excludes only $J\ell^{1/10}(E+3)^{O(1)}=o(\ell)$ digits.

Once $c$ is fixed, each nonvanishing exponent costs $O((E+3)^2)$ possible $\ell$ coordinates of $X_m$, by its absolute size and cyclicity. The number of projected tests per row is $\le\ell^{1/10}(E+3)^{O(1)}$; some unit coordinate survives. At $C_m=0$ take any coordinate. Realize all the resulting classes by primes and the prescribed lifts as above.

*Actual tails.* Enlarge $W$ by the squares of all planted primes and use the new tails, divided by $D$ on each direct side. All are integral units at primes of $W$. In §22.2 omit every prime of $W$ from the sieve and $V$; this still gives the stated upper ratio since $\prod_{t\le z,\ t\nmid W}(1-1/t)\ll W/(\varphi(W)\log z)$. The modulus and all the planted primes are fixed **before** $P\to\infty$. The square and smooth losses in §22.3 are unchanged. In the nonconstant switch the known tail class is now $p/D$ at $\ell$ on the direct side; only the additional projections on the pair and the at most two nontrivial $\ell$ coordinates of $\mathcal D_m$ need to be counted. This costs at most $(E+3)^4$ in the last bound there, still $o(1)$ relative loss. The marked prime has the same nonzero digit difference, independent of how many identity projections were planted. This excludes every cheaper completion and proves the theorem. ∎

**Screen.** As in §§22.1–3, the input signs are prime-specific and the residual faces use 4. No prescribed restricted-line hit or unforced miss follows. In particular putting $C_m=1$ everywhere creates a whole polynomial-length list of actual cap-one packets with no integral payment **anywhere in that forced list**, even after changing face, not a prime with no ES solution.

**Return to the chamber (elementary consequence).** In that example each $m$ is also the primary level of an independent compact II launch. In fact $(-p/m)=1$, so by the kernel generation above express $-p$ modulo $m$ in the letters of $\mathcal D_m$ alone. Reducing the exponents modulo 2 gives a squarefree product $G\mid K$ with $-p/G$ square modulo $m$. The letters were fixed before $P\to\infty$, hence $p\gg G m^2$ with room to spare. Use the root and floor construction of §19.2 with $G$ in place of $b$. In fact no mark of **either** type has a member of $\mathcal M$ in **any** of its three slots. At $e=0$ the denominators in slot order $t,L_u,L_v$ are
$$
 \mathrm{II}:\ (Guv,pGju,pGjv),\qquad
 \mathrm I:\ (pGuv,Gju,Gjv)
$$
by substitution. A slot equal to $m\in\mathcal M$ gives respectively a first coordinate $(p+m)/4$ (II primary or I secondary), $p(m+1)/4$ (II secondary), or $p(pm+1)/4$ (I primary), all with reduced residual numerator $m$ since $m<p$. That would be a forbidden cap-zero payment. Other slots outside this list still allow exits; no global trap is inferred.

### 22.5. Also shutting the first unforced additive window

**Corollary (PROVED rel. §22.4 and the classical half-dimensional sieve as in [z108 SEEDS §4](../z108/SEEDS.md)).** One may impose $g(p)=7$ simultaneously in §22.4. This means specifically the **direct** window 3 misses and 7 hits. This is not a new lower bound on $g$ by itself; the point is to retain the growing forced list, cap programming and full generation even when 3 is unavailable. We adapt the two-inert-prime switch there, keeping absolute rather than dimension-dependent losses.

Exclude the single additional digit $c=-3\bmod\ell$ and plant one prime $>H$ congruent to $-1\bmod7$ dividing $(p+7)/4$, outside the other planted primes, by the same CRT (enlarge $W$). This gives a direct integral payment at 7. Now $x_3=(p+3)/4$ is prime to $W$: it is 1 modulo small odd primes other than $\ell$, odd, and no new planted root collides with $-3$. Require $x_3$ to have no inert prime factor ($t\equiv2\pmod3$). Then even unbounded powers of the factors of $p x_3$ cannot give $-1\bmod3$.

Keep §22.2 notation including the §22.4 omissions; in sieve products here all primes dividing $W$ are omitted. Write $L=\log P$ and
$$
 I(T)=\prod_{t\le T,\ t\ \mathrm{inert}}(1-1/(t-1)),\qquad
 D(T)=\prod_{t\le T}(1-1/t),\qquad N_*=N I(P).
$$
Take a small **absolute** $\delta>0$ and $a=1/2-\delta$. First sieve the inert primes up to $P^a$. Below $z$ use §22.2's blocks, now also with the inert root for $x_3$; their main-coefficient errors can be made $O(2^{-J})$ by using $h_i=\lceil C_1(J+i)\rceil$. Their product of local probabilities is comparable to $V I(z)$ with absolute constants by $\sum_{t>H}O(d/t^2)=o(1)$. Above $z$ use the semilinear sieve at level $P^{1/2-\delta/2}$ as in z108 §4: the parameter $(1/2-\delta/2)/a$ is between 1 and 2, the lower function is $\gg\sqrt\delta$, the upper $O(1)$ by the displayed functions there. Fixed-AP Mertens supplies the dimension condition since $z\to\infty$ after $W$ is fixed. Combine by lower times upper plus upper times lower minus upper times upper. The product level is $\le P^{1/2-\delta/4}$ for sufficiently large $J$ and the BV errors are absorbed exactly as in §22.2 with this fixed power margin. Thus we get $\gg\sqrt\delta\,N_*$ with absolute constant, before removing the large inert factors.

By $x_3\equiv1\pmod3$ any remaining inert factors are exactly two with multiplicity. Write $x_3=b r t$ where $r,t\ge P^a$ are inert primes and $b\le P^{2\delta}$ has only split prime factors outside $W$. At fixed $b,r$ count integers $t$ in the class modulo $W/4$ determined by $p=4brt-3$, sieving $p,t$ for primality through $P^\nu$ for a small absolute $\nu$, and retaining all $d$ roughness conditions through $z$. Outside $Wbr$ all roots are distinct. This gives at most
$$
 \ll \frac{P}{Wbr}\,D(P^\nu)^2 V\prod_{l\mid br,\ l\ \mathrm{prime}}(1+C(d+2)/l)
$$
with absolute constants. Indeed, below $z$ use §22.2's upper blocks, above $z$ through $P^\nu$ use the same upper blocks with just two roots and truncations $O(1+i)$, indexing from the top of each segment separately. Combined level $P^{O(J^{-7})+O(\nu)}\le P^{1/5}$ absorbs integer errors since $P/(br)\gg P^a$ for feasible terms. At $l\le z$ the local factor $1-(d+2)/l$ differs from $(1-1/l)^2(1-d/(l-1))$ by $O((d+1)/l^2)$; omission at $l\mid br$ costs the displayed product. This justifies uniformity even for large $d$.

Summing $1/r$ over $P^a\le r\le P^{1-a}$ costs $O(\delta)$ by Mertens. With the correction product the harmonic sum over $b$ costs
$$
 \ll \prod_{l\le P^{2\delta},\ l\ \mathrm{split}}(1-1/l)^{-1}
 \ll \sqrt\delta\, D(P)^{-1} I(P),
$$
by the split-prime Mertens product, since all primes of $W$ are below $P^{2\delta}$ eventually, and the extra Euler factors cost $\exp(O(d/H))$. Also $D(P^\nu)\ll_\nu D(P)\asymp W/(\varphi(W)L)$, with $\nu$ fixed independently of $\delta$. The loss is therefore $O(\delta^{3/2}N_*)$, absorbed by choosing $\delta$ small. The bounds are for $P$ sufficiently large after the entire profile; no uniform onset in $W$ is asserted.

Finally for §22.2 bound 2 retain the inert exclusions only to $z$. The same extra root in the integer sieve costs a factor comparable to $I(z)$, so the bound is now $O(J^{12} N_*/u)$ since $I(z)/I(P)\ll J^4$. In §22.3 take **nine** distinct log factors in the smooth-tail argument, giving $O(J^{12-18}N_*)$ per tail. Nonsquarefree losses are still $o(N_*)$. The nonconstant-digit loss relative to $N_*$ has only the extra $J^4$ beyond §22.4, and $(8E+37)/(20(E+6))<1/2$. This proves the claimed simultaneous conclusion. Neither inverse payments at 3 nor a global obstruction are asserted. ∎
