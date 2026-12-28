# WILD — all cheapest changes of sign can come from one arbitrarily long cycle

## §0

```
Result: A marked return of cost 1 or 3 pays ES; signed open resonances pay at reduced numerator ≤3. Conditional on quantitative prime tuples (§§3–6), all minimum-product mixed cycles can come from one chordless alternating cycle of arbitrary even length ≥4. Every eligible vertex of every minimizer and every eligible level up to the minimum product level misses all three slots, even while a non-minimizing marked return pays at cost 3.
Label: PROVED (elementary) for the return supply and exits in §§1–2,7; EVIDENCE for the finite controls (§8, single engine); CONDITIONAL on the quantitative Hardy–Littlewood prime-tuples conjecture for the infinite minimum-product traps (§§3–6; also using quadratic reciprocity, Dirichlet and quadratic ideal factorization).
Result (R2): Joint opposite Farey neighbors force coincident layouts. The negative case occurs only at primes solved by the classical p≡−1 (mod 4C−1) identity: requiring the second opposite test as well is too strong. Label: PROVED (elementary, §9); METHOD-CX for ORDER §6 × WILD2 §6, not a new exit.
Result (R2b): CONDITIONAL on Q≤(log p)^(3−δ) for fixed 0<δ<1, §§10.2–10.3 force mixed open walks at log x ≍ (log p)^κ, 0<κ<1/2, with simultaneous dyadic reduced denominators. The walks re-encode available congruence data; they force neither a small charge nor payment. κ>1/4 matters only for the STEER comparison. PROVED (elementary + divisor bound): §10 identities, §10.1 including (14), and the §11 one-step charge drop on its stated branch. EVIDENCE for finite controls.
Scope: Ordinary ES at the indicated exits only. The traps are soluble hard primes. No forced small normalized cost at a prescribed prime; no ES proof or disproof.
Review: cross-model Opus, ACCEPT-WITH-FIXES on 669e02642 (§§0–9) and e31ff2635 (§0 R2b, §§10–11 and scripts/z122_wild_engel.py); exact scopes below.
Triage: METHOD-CX
STATUS delta: none
```

[Opus audit](../../data/z122/xreview/REVIEW_WILD_OPUS.md), `0782da776`, reviewed R1 `6b2b199bf` plus `669e02642` line by line, including the conditional construction; independent replays R0–6 (finite controls, small-prime §2 and §7 tests, §3.1 core at m=4,6,8 and §9 through labels 640). No numerical instantiation of §§3–6, upstream re-audit or Lean. F1–6,8–9 addressed in `d4f4e35d5`; for F7 use the reviewer's expanded controls in that report.

[Opus audit C](../../data/z122/xreview/REVIEW_WILD_OPUSC.md), `fd50da5ac`, reviewed only `d4f4e35d5..e31ff2635` (§0 R2b, §§10–11 and `scripts/z122_wild_engel.py`), with §7/§9 interfaces. Independent R0–1 checked 13,946 reflected pairs and 273 walks; R2 aborted (no result); R3 reran the author engine. No re-audit of §§0–9, GRH/Ankeny, ORDER or WILD2 comparisons, priority, effectivity or Lean. F1–8 addressed below and in §0.

**Notation is local.** In particular §7 reuses $B,A,D$ for path data, $u,v$ for the reduced ratio, $t$ for the scale (not the patterns of §§3–6); §9 uses $H$ for an inverse, not §2's cost. The factors in (2),(4) and the coefficients in (6) are local variables as well.

The experiment was to use the **minimum over the whole graph**, not a chosen start, a bounded search or an arbitrary long walk. The smallest product automatically comes with an additive relation among its actual factors. Could this supply the missing divisor pair? Even taking **all** its realizations, every split, and both types fails, subject to prime tuples. The different normalization in §2 escapes that construction.

## 1. The global minimum

Fix a prime $p\equiv1\pmod {24}$, $p>256$, and $\chi=(\cdot/p)$. On **all** integers in $(0,p)$ draw
$$x\xrightarrow{a}y\quad\Longleftrightarrow\quad p+x=ay.$$
Every label is ≥2. A cycle is simple, counted up to rotation; it is **mixed** if both characters occur among its vertices, equivalently some label is negative in character. Minimize
$$N=\prod a_i=\prod_i(1+p/x_i)$$
over mixed cycles of any length. This uses the one-way arrows of [z80 ES_JUGULAR §1](../z80/ES_JUGULAR.md) with both signs allowed, not the balanced-block restriction of [Z53_HYP2CYCLE](../../Z53_HYP2CYCLE.md). The two-edge exit is old (the word criterion); the new test concerns the minimum even when the cycle is longer.

Write $A_1=1$, $A_{i+1}=a_i A_i$, $S_i=\sum_{j<i} A_j$. On a cycle of length $d\ge2$,
$$A_i x_i=S_i p+x_1,\qquad N=kp+1,\qquad kx_1=S_{d+1}.\tag{1}$$
Indeed take $i=d+1$ and use $p\nmid x_1$. Thus $k>0$; when $4\mid N$, $k\equiv3\pmod4$. Conversely, given $N=kp+1$ and an ordered factorization into $d$ labels ≥2 with $k\mid S_{d+1}$, the cyclic sums of prefixes are all multiples of $k$: multiplying the next sum by the current label gives the current sum plus $kp$, and the label is a unit modulo $k$. Dividing them by $k$ gives positive integer vertices with the indicated equations (possibly repetitions). In using this converse below we verify distinctness and the upper bound directly.

At any $l\equiv3\pmod4$, $0<l<p$, test **all** completions containing at least one of
$$X_l=(p+l)/4,\qquad p C_l=p(l+1)/4,\qquad p Y_l=p(pl+1)/4.$$
Subtracting that reciprocal from $4/p$ leaves $l/Z$ with $Z=pX_l,p C_l,Y_l$, respectively. For $(Z,l)=1$ this pays iff some $u,v>0$ satisfy
$$uv\mid Z,\qquad l\mid u+v.\tag{2}$$
Use the two denominators $Z(u+v)/(lu),Z(u+v)/(lv)$; conversely reduce their ratio and clear denominators. This is the ordinary two-term test, cf. [z120 MIXGCD §10.2](../z120/MIXGCD.md), [z84 GEOM_LATTICE §2](../z84/GEOM_LATTICE.md). In particular when $k<p$ and $4\mid N$, all factors at $Y_k=N/4$ are available, not only contiguous pieces of the cycle. Equation (1) gives a zero sum modulo $k$, but of $d$ terms, not two.

## 2. A different price: one edge and its return

Mark an edge $x\xrightarrow{a}y$ with $4\mid a$, $y\equiv1\pmod4$ and $\chi(a)=-1$. Such an edge in a simple cycle always exists. The least positive nonresidue $q$ is odd and $q<\sqrt p$: otherwise $p=mq+r$ has $0<m,r<q$ and $r\equiv-mq\pmod p$, impossible. Take $p/(4q)<y<p/(2q)$, $y\equiv1\pmod4$ (interval length $>4$), $x=4qy-p$.

Here are details of return supply, adapting the small-gap proof of [z80 A](../z80/ES_JUGULAR.md). Every vertex goes to 1. From 1 all vertices are reachable: modular halving first returns on odd representatives by $z\mapsto\operatorname{oddpart}(p+z)$, a permutation cycle on the odd part of each doubling orbit. Let $C$ be the union of orbits whose odd representatives are reached and $H$ its multiplicative stabilizer. For $z\in C$ the odd predecessor $2^j z-p$ with $j$ least making it positive reaches $z$ and the odd parts of its divisors. Thus divisors of $z$ as well as divisors $<p$ of $p+z$ lie in $C$ (use the odd parts again). Here even intermediates matter. For $1<m<p$, if $1,\ldots,m-1\in H$ and $2\in H$, every coset $bH$ has a representative $t<2p/m$. Among $0,b,\dots,(m-1)b$ on the circle two consecutive entries have gap $D\le p/m$, so $D$ or $-D$ belongs to the coset. In the latter case double $D$ into $(p/m,2p/m)$, obtaining $E$; then $p-\lfloor p/E\rfloor E$ works. Apply this to $b=z/m$: $[mt]\in C$ and $t$ divides $[mt]$ or $p+[mt]$, where brackets denote least positive representatives. Thus $z/m\in C$ and finiteness gives $m\in H$.

Induction gives $C=\mathbb F_p^\times$. A shortest return path from $y$ to $x$ closes the marked edge to a simple mixed cycle. This does not claim saturation if all intermediate vertices must be odd.

The **return cost** of the marked edge in a cycle with labels $a,b,c,\ldots$ is
$$H=(kx-1)/a=1+b+bc+\cdots$$
where the last prefix omits the very last label. It is the coefficient of $p$ in $(N/a)x=y+Hp$. The minimum over marked edges and their simple returns thus exists.

**Lemma.** $H\le3$ pays ordinary ES. For $H=1$ the cycle has length two and $k\mid1+N/a$; $N/a\mid Y_k$ works with 1. Otherwise the labels are $a,2,c$, and $c$ is even since $(p+y)/2$ is odd. Here $k<p$ in both cases by $a\le p+x$, $kx=1+Ha$, $x\equiv3\pmod4$ and $x\ne3$ at $H=3$.

For $H=3$ we have $k\equiv7\pmod8$, $kx=1+3a$ and $ky=3+2c$. With $a_o$ the odd part, quadratic reciprocity gives
$$-1=\chi(a)=(-x/a_o)=(-k/a_o)=(a_o/k)=(a/k)=-(3/k).$$
Indeed $xk\equiv1\pmod{a_o}$ and $3a\equiv-1\pmod k$. Thus $(3/k)=1$, so $k\equiv-1\pmod3$. It follows that $3\mid kp+1=2ac$. If $3\mid c$, then $3a\mid Y_k=ac/2$ and $k\mid 1+3a$. Otherwise $12\mid a$, so $3\cdot 2c\mid Y_k$ and $k\mid3+2c$. This last exit uses the actual separation of the two factors, not the longer label $3a$. ∎

## 3. What minimum product does not give

**Theorem (conditional).** Assume quantitative prime tuples: for each fixed admissible list of $r$ pairwise nonproportional integer affine linear forms with positive slopes, $\gg T/(\log T)^r$ arguments in $[T,2T]$ make them all prime, for large $T$ (constant depending on the list). For **any** even $m\ge4$ and some arbitrarily large primes $k=4^m h-1$ with $h$ prime, infinitely many $p\equiv1\pmod{840}$ satisfy all of the following:

* The minimum-product mixed cycles have $N=kp+1$. The unique shortest among them has length $m$, alternating characters, every vertex $3\pmod4$ and every label divisible by 4. It has no additional directed edges between its vertices. The only other minimizers are its three explicit refinements (§3.1), none with all labels divisible by 4.
* At every eligible vertex level of **every** minimizer, and **every** $l\equiv3\pmod4$ up to and including $k$, all three slots in §1 fail, including arbitrary resplitting of all prime factors.
* A different marked edge has minimum return cost 3 **among its own returns** and pays via the $3\mid a$, $3\nmid c$ branch. The minimum over all marked edges is not determined.

No growing-list uniformity is assumed. The product conclusion includes competitors with odd labels and even vertices. It is not a statement about global minimum **length**, nor does it exclude cycles at higher products. We give details, since proving uniqueness after arbitrary regrouping of the factors is essential to this test.

### 3.1. Ruling out all alternative orders and regroupings

Fix $m$, put $B=4^m$, and take arbitrarily large primes $h,k$ with $k=Bh-1$ (prime tuples for $h,Bh-1$, admissible by the root count, including at 2). We will arrange
$$kp+1=Bh R_1\cdots R_{m-1} T$$
with all odd factors shown distinct primes. Work first modulo $k$, with variables $r_i$ standing for the $R_i$. Select nonsquares $r_i$ such that
$$F(r):=1+4r_1+4^2r_1r_2+\cdots+(B/4) r_1\cdots r_{m-1}=0.\tag{3}$$
There are $\gg_m k^{m-2}$ choices: give the first $m-3$ variables arbitrary nonsquare values, excluding the $O_m(k^{m-4})$ zeros of the prefix sum through those variables. For $s=r_{m-2}$ the last variable then has form $u+v/s$ with $uv\ne0$. Both are nonsquares for $k/4+O(1)$ choices by expanding the two quadratic indicators (the cross term sums the character of $us+v$). A fixed number depending on $m$ of extra bounded-degree equations, not identities on (3), can thus be excluded by polynomial root counting after substitution. In detail a polynomial vanishing identically upon formal rational substitution is divisible by $F$: its constant and linear coefficients in $r_{m-1}$ are coprime since the latter is a monomial and the former has constant 1. Use polynomial division over the rational function field, then Gauss's lemma.

First forbid every relation
$$\prod r_i^{e_i}=-v/u,\qquad |e_i|\le2,\quad uv\mid C_k=Bh/4,\quad u,v>0.\tag{4}$$
There are boundedly many. The zero vector cannot work by $u+v\le C_k+1<k$. For nonzero vectors none is an identity: if the last exponent is nonzero, its substituted expression carries a nonconstant nonmonomial prefix raised to a nonzero power; otherwise this is immediate.

Next consider **every** ordered factorization of $Bh\prod R_i T$ into integers ≥2. Rotate so $T$ occurs in the last label. The sum of prefixes in (1), including 1 and excluding the full product, reduces modulo $k$ to a multiaffine polynomial $P(r)$, with nested monomials. The number of patterns is bounded in terms of $m$ alone since all prime factors with multiplicity are enumerated. Since $h\equiv B^{-1}\pmod k$, after clearing monomial denominators and multiplying by $B$, all pattern polynomials and the relations (4) admit coefficients bounded solely in terms of $m$ (the prime $h$ enters at most once). Nonidentities thus exclude $O_m(k^{m-3})$ choices. Remove all zeros of these polynomials except identities on (3). For a retained pattern, $P$ must be a scalar multiple of $F$ modulo $k$ since both have degree at most one in each variable and $F$ uses every variable.

Suppose some $R_i$ occurs before the last label. For a fixed monomial the integer coefficient is a sum of distinct nested divisors of $Bh$ (prefixes with that same monomial). Write it $\alpha+h\beta$, with $0\le\alpha,\beta\le2B-1$ sums of distinct powers of 2. Multiplying by $B$ gives the bounded representative $\gamma=B\alpha+\beta$ modulo $k$, positive whenever the monomial occurs. Consequently the scalar multiple is nonzero, and the supports coincide, in particular the $R_i$ appear one at a time in the prescribed order. In that order the coefficients satisfy
$$\gamma_j=4^j\gamma_0\qquad (0\le j\le m-1)$$
as **integer** equalities for large $k$. The empty monomial includes prefix 1, so $\gamma_0\ge B$.

The factor $h$ cannot occur in a proper prefix. If it first enters before the final monomial, then $\gamma_{m-1}\le 2B-1<B^2/4$. If it enters there, $\gamma_0=B\alpha_0$ and $\gamma_{m-1}=B^2\alpha_0/4$ force $\beta_{m-1}=B$, $\alpha_{m-1}=B\alpha_0/4-1$. Thus a pre-$h$ prefix of the final monomial has 2-part 1. All earlier coefficients then have 2-part contributions only from 1, contradicting $\gamma_1=4\gamma_0$. Without $h$, $\alpha_{m-1}=B\alpha_0/4\le2B-1$ forces $t=\alpha_0\in\{1,3,5,7\}$ since prefix 1 occurs. By binary uniqueness the prefixes for monomial $j$ have 2-parts $4^j$ times exactly the powers appearing in the binary expansion of $t$. Thus the labels are
$$4R_1,\ldots,4R_{m-1},4hT\tag{5}$$
or one of three simultaneous refinements. Writing $4r$ for each label, replace it throughout by $(2,2r)$, $(4,r)$, or $(2,2,r)$ respectively for $t=3,5,7$. These are genuine possibilities to check; splitting every block in the same way scales the prefix sum and preserves its divisibility.

## 4. Realizing the minimum

Use (5) for $A_i,S_i$ through $i=m$, so $A_i=4^{i-1}\prod_{j<i}R_j$. Write
$$A=A_m,\qquad S=S_m,\qquad D=(S+A)/k.$$
Choose successively primes $R_j\equiv r_j\pmod k$ by Dirichlet, each larger than $100(k^2+S_{j+1}+A_j)^2$. All these choices precede the choice of $p$. Then $D$ is integral by (3), $D\equiv3\pmod4$, and
$$kD\equiv S_{j+1}\not\equiv0\pmod{R_j},\qquad (A_i,S_i)=1\quad(2\le i\le m).$$
Indeed $S_{j+1}$ uses only earlier primes. We take $R_{m-1}$ sufficiently large compared with **all** earlier constants; in particular $D>S$ and $D>100 R_1^4$. Require $D$ coprime to $210k$ and to the nonzero numbers $uA_i+tS_i$ with $i<m$, $0\le u\le3$, $t\in\{1,3,5,7\}$. This is possible: at each relevant odd prime other than $k$ at most one unit class for $R_{m-1}$ is forbidden, since $(S,4A_{m-1})=1$. At $k$ omit the unique lift modulo $k^2$ making $k^2\mid S+A$.

For clarity the list of **all** vertex candidates from (5) and its refinements is
$$x_i=(S_i p+D)/A_i,\qquad l=(u p+t x_i)/v,\tag{6}$$
where the triples $(t,u,v)$ are
$$ (1,0,1),\ (3,0,1),(3,1,2),\ (5,0,1),(5,1,4),\ (7,0,1),(7,1,2),(7,3,4).$$
Indeed the vertex at the start of each refined block is $t x_i$ by the scaled cyclic prefix sum, and the subsequent vertices follow by the arrows. Write
$$s=uA_i+tS_i,\qquad d=tD,\qquad b=vA_i,\qquad sp=bl-d.$$
For $s>0$ we have $(s,b)=1$: if $i>1$ then $s$ is odd and all primes of $A_i$ are prime to $tS_i$; if $i=1$ the assertion follows from the list. Moreover $(D,s)=1$: for $i=m$ use $s\equiv(u-t)A\pmod D$, $1\le t-u\le7$. In particular none of the $s$ is divisible by any $R_j$. For $j<i$ this follows from coprimality with $A_i$; for $j\ge i$ use the chosen sizes.

### 4.1. The progression and the forms

Prescribe $p\equiv1$ to sufficiently high powers at all primes through $10k$, and at every prime of $D(D+1)(5D+1)$ and of the nonzero $s$ in (6). In particular impose $p\equiv1\pmod{144}$ and modulo each of those integers. At each $R_i$ prescribe $p\equiv-1/k$, choosing lifts modulo $R_i^2$ below. These prescriptions are disjoint: $S_{j+1}+k,5S_{j+1}+k$ are strictly between 0 and $R_j$.

To plant a **different** return, take a fixed $x>5D$ with $x\equiv11\pmod{144}$ and a prime $w\equiv1\pmod4$, $36w\equiv-1\pmod x$, arbitrarily large compared with all previous constants (Dirichlet). Impose $p\equiv-x\pmod w$.

On this progression require the following positive linear forms to be prime, removing duplicates:
$$
\begin{array}{ll}
p,\quad (jp+1)/(j+1)&1\le j< k,\\
(p+j)/(j+1)& 3\le j\le k,\ j\equiv3\pmod4,\\
T=(kp+1)/((k+1)\prod R_i),&\\
(p+D)/((D+1)R_1),\quad (Dp+1)/(D+1),&\\
(p+5D)/(5D+1),\quad (5Dp+1)/(5D+1).&
\end{array}\tag{7}
$$
These are integral in the progression parameter. At the $p\equiv1$ places the undivided-by-$R_i$ forms can all be made 1 modulo each such prime by the high powers (take at least one exponent beyond the denominators); any $R_i$ division is by a unit there. At $R_i$, $p+D$ vanishes precisely for $i=1$ since $S_{i+1}=1$ just there. None of $Dp+1, p+5D,5Dp+1$ vanishes: this tests $S_{i+1}=k^2$, $5S_{i+1}=1,k^2$ modulo $R_i$, impossible by size ($S_2=1$, $S_j>k^2$ for $j>2$). The small-$j$ forms are units there by $R_i>k^2+1$. Choose the lifts so $T$ and the remaining quotient at $R_1$ are units, excluding at most two lifts. At $w$ all forms are units by $x>5D$ and the size of $w$. Outside the progression modulus the primes exceed the number of forms and the denominators are units, so at most one root per form is lost. Distinct forms have distinct rational roots. This proves admissibility.

For large prime values of (7), every prime factor of $jp+1$, $j<k$, is positive in character: the factors of $j+1$ are positive by reciprocity and the last prime has the remaining positive sign. Thus no mixed cycle has smaller product. At $kp+1$, $2$ and $h$ are positive, while
$$\chi(R_i)=(-k/R_i)=(R_i/k)=-1.$$
The last prime $T$ is negative since $m-1$ is odd and $kp+1$ has positive sign. Any mixed cycle at this product, rotated with $T$ last, must therefore use at least one $R_i$ before the last label. Section 3.1 applies.

The cycle (5) and the three refinements actually exist by (1),(3). In each case the largest vertex $M$ satisfies $2M\le p+M$, with equality at $M=p$ requiring every label 2, impossible. A repetition would give a nonempty subcycle avoiding the label containing $T$, with product $1\bmod p$ by (1), impossible for large $p$ since its product is bounded independently of $p$ and exceeds 1. Each refined block still has negative product in character. In (5) the vertices are $3\pmod4$ by the outgoing equations. There are no chords in (5): for $j\ge2$ an integral ratio $(p+x_i)/x_j$ for unbounded $p$ would make the affine forms proportional, by convergence to a fixed value. This forces $S_{i+1}=S_j$. For $j=1$ one needs $D\mid S_{i+1}$, possible only at $i=m$.

### 4.2. The planted exit

For the separate marked edge set $a=12w$, $y=(p+x)/a$, $z=(p+y)/2$. Here $y\equiv1\pmod4$ and $3\nmid y$ by $p+x\equiv12\pmod{144}$. Also $\chi(a)=(-x/w)=(w/x)=-1$ by reciprocity. Since $3a\equiv-1\pmod x$, $x\mid3p+y$ but $x\nmid p+y$; hence $x\to y\to z\to x$ is a simple marked cycle at large $p$ with cost 3 and no cost-1 return for that edge. The final label $c=(p+z)/x$ is prime to 3. Its level $(1+3a)/x>k$ is outside the minimum. The plant is not used to obtain the minimum obstruction. A cost-1 marked return at another edge and higher product is not excluded.

## 5. All fixed slots

At $l\le k$ with $l\equiv3\pmod4$, and at $l=5D$, we have $p\equiv1\pmod l$. Each of $X_l,Y_l$ except $Y_k$ is $C_l$ times a prime $1\pmod l$ by (7). Thus the first two slots, and the third except at $k$, cannot pay: any opposite pair would reduce to one on $C_l$ and $C_l+1<l$. At $Y_k=C_k T\prod R_i$ we have $T\equiv(\prod R_i)^{-1}\pmod k$. Every possible ratio in (2) is tested by (4), proving failure even after arbitrary resplitting.

The only other fixed eligible level from (6) is $D$. The same argument applies to $p C_D,Y_D$. For $pX_D$, the extra prime after removing $C_D R_1$ is $R_1^{-1}\pmod D$. Invert a proposed ratio if necessary: $D\mid R_1^e u+v$ with $0\le e\le2$, $uvz=C_D$. Write $R=R_1^e$ and $Ru+v=nD$. Then $Ru>D/2$, so $vz<R$ and
$$(4nvz-R)D=R+4v^2z\le R+4R^2<D,$$
a contradiction. This checks every fixed eligible vertex of every pattern, not just the first vertex of (5).

## 6. All moving slots

The following argument adapts the affine small-divisor and Pell bounds of [z121 FREE §5](../z121/FREE.md). The new issue for this family is excluding the exceptional identities for **all** the refinements and in particular at their last blocks. Fix a row of (6) with $s>0$ and $l\equiv3\pmod4$. All constants except $p,l$ are now fixed; $l\asymp p$. When $u>0$ we have $(s,l)=1$ since $(s,d)=1$ by the list and $(D,s)=1$, while for $u=0$ we must allow a shared factor $t$. In that case $l=t x_i$ and we may use the congruence $p\equiv -D/S_i\pmod{x_i}$ instead of modulo $l$; the argument for the first two slots needs only this weaker congruence. For the third slot we do not need to invert $s$ at all.

**First two slots.** Use modulus $l_0=l$ for $u>0$, $l_0=x_i$ otherwise, and write $p\equiv-r\pmod{l_0}$ with $r=d/s$ in lowest terms, numerator divisible by $D$ and denominator prime to $D$. For $u=0$, $(S_i,x_i)=1$ follows from $(S_i,D)=1$. For $Z=X_l$ or $C_l$ a payment would give $0<j\le Z$, $j\mid Z^2$ with residue $-Zp^e$, $e=0,\pm1$; use the ratio in (2) after removing $p$ and invert if needed. The possibilities modulo $l_0$ are
$$
\begin{array}{ll}
X_l:&r/4,\ -1/4,\ -r^2/4,\\
C_l:&r/4,\ 1/(4r),\ -1/4.
\end{array}
$$
With bounded $Z/l_0$ each $j$ lies on one of finitely many rational affine lines in $p$. No displayed residue is a positive integer (both $s,d$ are odd). A nonconstant such line dividing $Z^2$ at unbounded $p$ must be proportional to $Z$: clear denominators and use the nonzero determinant otherwise. Hence $j/Z=r$ or $1/r$ by comparing constant residues as rationals. Since $j$ and $Z^2/j$ are integers the numerator and denominator of $r$ must both divide $Z$.

In particular $D\mid Z$. As $p\equiv1\pmod D$, this requires $D\mid b+s$. It fails by size if $i<m$. For $i=m$, reduce $b+s$ modulo $D$ to obtain $D\mid v+u-t$ since $(D,A)=1$. Thus $t=v+u$, so $u>0$ on this list at $i=m$ except for $(1,0,1)$. In both cases $r$ has denominator $s$, and $s\mid Z$ would give $s\mid b+d$ by $p\equiv1\pmod s$. But
$$k(b+d)=(kv+t)A+tS\equiv v(k+1)A\pmod s,$$
impossible since $(A,s)=1$ and $s>4(k+1)$.

**Third slot.** We first check
$$d\ne sf+b/f\qquad\text{for every } f\mid b.\tag{8}$$
For $i<m$ the right side is bounded independently of $R_{m-1}$, the left side not. At $i=m$, $u>0$ gives $s\ge A>d$. For $i=m,u=0$, (8) would fail only if $t(S+A)=k(t S f+A/f)$ for $f\mid A$. If $R_{m-1}\nmid f$ then $f\le4 A_{m-1}$; reducing modulo $R_{m-1}$ forces $kf\equiv1$, impossible by size. Otherwise $A/f\le4 A_{m-1}$ and reduction gives the **integer equality** $t S=k A/f$ by size, impossible since $k\nmid S$ by $S+A=kD$ and $k\nmid A$.

Suppose $Y_l$ pays, so $a\le a'$, $a+a'=nl$, $4gaa'=pl+1$, all parameters positive integers. Put $f=(4ga^2+1)/l$, integral directly from this equation. Then
$$4gan=p+f,\qquad (ns f-ba)l=ns+a(sf-d).$$
Here $ng\ll l/a$ since $a'\ge nl/2$, and $nf\ll a$ by the definition of $f$. The coefficient on the left cannot vanish: otherwise $ns=a(d-sf)$ and $b=f(d-sf)$, against (8). As $f\ge1$, $n\le nf\ll a$, so $ns\ll a$ too. Thus $l\ll a^2$, $ng\ll\sqrt l$.

Over $P<p\le2P$ there are $P^{1/2+o(1)}$ candidate $(n,g)$. For each,
$$sg(nl-2a)^2=\Delta l^2+d l-s,\qquad\Delta=sg n^2-b.$$
Negative $\Delta$ is impossible for large $P$; $\Delta=0$ gives finitely many $(n,g)$ and $O(\sqrt P)$ values of $l$ overall. Otherwise
$$(2\Delta l+d)^2-4\Delta sg(nl-2a)^2=d^2+4\Delta s$$
gives $P^{o(1)}$ values per pair. Factor directly for square $4\Delta sg$; otherwise the positive norm is of polynomial size, with at most its divisor count many integral ideals of that norm in the real quadratic field. Generators of one ideal differ by units, both embeddings have polynomial upper and inverse bounds, and absolute values of units $>1$ are at least the golden ratio by integral trace and norm. This costs $O(\log P)$ per ideal. Thus all the moving third slots together discard $P^{1/2+o(1)}$ arguments, negligible against the quantitative prime-tuples supply on the fixed progression. This completes the theorem.

## 7. A combined open-path exit and the surviving question

[Concurrent WILD2 §§1,5](WILD2.md) treats selected $4$-divisible cycles without minimizing $N$ and proposes looking for the **equality** excluded by (8), together with a square-budget test. Here is a positive link in the larger graph. The small charges themselves have antecedents in [z106 BINOMIAL §§1–2](../z106/BINOMIAL.md); compare the direct minimizations in [z111 MIRROR §18](../z111/MIRROR.md), [z112 DRIFT §7](../z112/DRIFT.md). The character transfer for charges through 3 in §§2,7 is the same mechanism as [ORDER §6](ORDER.md) (`665ea4f18`) and [WILD2 §6](WILD2.md) (`f8413fbea`, including the no-return generalization), not independent exits. Do not count the following deduction from a supplied path as independent supply of the charge.

Take any open path from $B$ to $k\equiv3\pmod4$ with label product $D$ and sum of proper prefixes $A$ (including 1), so $Dk=Ap+B$. Suppose
$$B=A x+D/x,\qquad x\mid D,\qquad x\equiv3\pmod4,\qquad u/v=A/(D/x)\text{ reduced},\qquad \chi(AD)=-1.\tag{9}$$

**Sign in place of square budget (PROVED).** If $u\le3$, ordinary ES follows. The same holds for $u=6$ unless $x\equiv19\pmod{24}$. Indeed $kx-1=au$, $p+x=av$ for an integer $a$, and $4\mid a$ since $x,k\equiv3\pmod4$ and $(u,v)=1$. Also $x<p$ by (9), $\chi(a)=\chi(xv)=\chi(AD)=-1$ since $\chi(u)=1$. With $a_o$ its odd part,
$$-1=\chi(a)=(-x/a_o)=(a_o/x)=(a/x)=-(u/x).$$
Here if $x\equiv3\pmod8$, then $p+x$ and hence $a$ have exact valuation 2; otherwise $(2/x)=1$. For $u=2$ this forces $x\equiv7\pmod8$, hence $8\mid a$ since $v$ is odd. For $u=3$ it forces $x\equiv-1\pmod3$, hence $3\mid a$. For $u=6$ the two symbols agree, so both primes pay unless both symbols are negative, which gives the stated exception. Thus $4u\mid a$, i.e. $4u^2\mid kx-1$. Directly, $a u/4\mid X_x^2$ and $p(a u/4)/X_x\equiv -1\pmod x$, giving (2) after reduction.

**Turning an actual cost-3 return into (9).** In the $3\nmid c$ branch of §2 take any $r\equiv2\pmod3$ dividing $xy$ with $r\le\min(x,y)$. This is automatic if $x\le y$ since $x\equiv-1\pmod3$, and also if $x>y$ and $y$ has such a prime factor. Set
$$t=(r+1)/3,\quad A=3t,\quad D=txy,\quad B=t(3x+y).$$
The two labels $r,D/r$ give an open walk to $k$ satisfying (9) with $u/v=3/y$: $D k=A p+B$ and reduction modulo $r$ gives $r\mid p+B$. Here $k\equiv23\pmod{24}$ by §2, so $a=(kx-1)/3\ge7x$, $p\ge6xy$ and $B\le 8xy/3<p$. Both labels are ≥2, so the intermediate vertex is in range. This lift uses the larger graph: $r$ is odd. It applies to the plant in §4.2 for all sufficiently large $p$ with the other constants fixed, and it does not require the minimum product. At 409 the marked cycle $11\to5\to207\to11$ gives the open path $76\to97\to23$, with labels $5,22$.

**Limits and a round-two test (Assessment).** The low-cost marked test alone already fails at 1201; it is not the unrestricted inverse-charge test. Also a bare small-prime-support condition on $u$ fails: at $p=104161$, $2279\to21288\to331$ has labels $5,379$, root $x=379$, $u/v=6/5$ and the negative sign. The square budget fails and **all three slots** miss at each of $379,331,2279$. A concrete test beyond both minimum obstructions is to seek an affine-root walk (9) **over all starts**, allowing either root and restricting the reduced numerator to $1,2,3,6$ with the §7 exception removed. To generate candidates without a return, draw two incoming edges of $k$ with labels $r,s$ in path order and solve $(1+r)X^2-BX+rs=0$ at their start. For a prescribed $u=3$ one may instead take $r\equiv2\pmod3$ and require $r s=t x v$, $t=(r+1)/3$, $B=t(3x+v)$; the character and the two terminal classes decide the budget. The lift above gives an explicit source outside the cheapest cycles. What is missing is any mechanism producing the integral root with the sign and short reduced numerator at every hard $p$; the angular or character data of a closed circuit alone do not provide it. This is a falsifiable search proposal, not an asserted universal or eventual statement.

## 8. Screens

|Test|Disposition|
|---|---|
|F1 odd squares|No negative Jacobi unit, so no mixed cycle of units, signed (9) or negative label in §9. Scaling unrestricted composite solutions is not addressed.|
|F2 C-even / numerator 8|The 409 exit uses $Y_{23}=2352$ and $3\cdot112\mid2352$ but $3\cdot112\nmid1176$. Neither the numerator-eight budget nor an even-$C$ solution is forced. §9 needs $4\mid l+1$, not $8\mid l+1$. No assertion at $8/131$ or $8/241$.|
|F3 composites|Primality enters (1), the coset argument and sign transfer. §9 uses primality for the sign of a factor of $p^2-1$. No inference of strict Type II at 4545 or of any restricted line at the composite zeros.|
|F4 restricted zeros|Both types are tested at the trapped levels. The 409 exit is Type I $(105,3920,409\cdot2352)$ at a (★) zero. The §9 negative hypothesis necessarily fails at the (★) zeros. No universal claim for fixed lines, fixed gcds or $R_8$.|

**Finite controls (EVIDENCE, exact single engine).** `ulimit -v 600000; timeout 12 uv run --offline --no-project python -B scripts/z122_wild.py` checks the §7 examples by trial division, exact fractions, and all divisor pairs at the three stated levels of 104161. No numerical input to §§1–6. B1–6: the walk and factor tests are at one prime; prime tuples are used **only for method counterexamples**. The moving class is checked with actual factor budgets; neither a power main term nor a class from a prescribed sign alone is assumed. The all-vertex exclusions do not preclude exits at other levels or transfers combining several products.

## 9. Round two — simultaneous opposite Farey neighbors

The director suggested combining [ORDER §6](ORDER.md) (provisional `665ea4f18`) with [WILD2 §6](WILD2.md) (provisional `f8413fbea`). Here is a joint descent; the same-label geometry and the payment are derived directly. The second opposite test turns out to be **too strong** at gap one.

Keep $p\equiv1\pmod{24}$ prime. Take $a,b$ divisible by four, prime to $p$, and
$$a\mid p+E,\quad b\mid p+W,\quad EK=aF+1,\quad WH=bG+1,$$
where $E,K,W,H,F,G$ are positive, $E,K<a$, $W,H<b$. Thus $E,K$ are the least positive representatives of $-p,-1/p$ modulo $a$ and $F$ is exactly the WILD2 charge on the edge $p+E=aS$ if $E<p$. Similarly for $b$. Each of $E,K,W,H$ is $3\bmod4$. All four centers $F/E,F/K,G/W,G/H$ are reduced and strictly between zero and one.

**Joint descent (PROVED).** Suppose both pairs of opposite centers are Farey neighbors:
$$|FW+GE-EW|=|FH+GK-KH|=1.\tag{10}$$
Then $E=K$ and $W=H$. In particular if at least one of $a,b$ is negative at $p$ there is an ordinary ES payment. No assumption of the interval overlap or approach ratios of ORDER is used.

*Proof.* The two signed determinants in (10) agree modulo four, hence both equal $\epsilon\in\{1,-1\}$. Put $X=E-F$, $X'=K-F$, $Y=W-G$, $Y'=H-G$. Then
$$XY=X'Y'=FG-\epsilon,\qquad X=dr,\ X'=ds,\ Y=es,\ Y'=er,\quad (r,s)=1$$
with positive integers, taking $d=(X,X')$. Since $aF\equiv-1\pmod E$ and $FW\equiv\epsilon\pmod E$, $L=(\epsilon a+W)/E$ is integral and $1\bmod4$. Substitution gives
$$s(\epsilon d+e)=\epsilon X'+Y=(L-\epsilon)F.$$
Exchanging the two layouts gives the same formula with $r$ in place of $s$ and $L'=(\epsilon a+H)/K$. Interchanging the two labels gives both analogues with $F,G$ and $d,e$ exchanged. Write
$$g=(F,G),\qquad P=FG/g^2,\qquad Q=rs.$$

At $\epsilon=1$ it follows that $d+e=4t P g$ with $t>0$. Consequently
$$P g^2+Q d^2-4t P Q g d=1.\tag{11}$$
If $P,Q>1$ invoke Vieta descent: for $g\ge d$ replace $g$ by $4t Qd-g=(Qd^2-1)/(Pg)$, positive, and strictly smaller than $d$ since the quadratic in $g$ is strictly negative at $d$. For $d\ge g$ reverse roles. This is impossible by descent.

The apparent new branch $P=1$ has $F=G=g$ and $g^2-1=deQ$. In fact it is impossible. Expanding $EK-1=a g$ and $WH-1=b g$ gives
$$a=d M,\qquad b=e M,\qquad M=4tQ+r+s.$$
Therefore $M\mid W-E=es-dr=4tgs-d(r+s)\equiv4tsE\pmod M$. But $(M,E)=(M,s)=1$ by $EK\equiv1\pmod a$ and $(r,s)=1$, while $M>4t$.

At $\epsilon=-1$ we have $e\ne d$ since $L+1\equiv2\pmod4$. Interchange the labels if necessary. Now $e-d=2tPg$ with $t>0$, and
$$P g^2-Q d^2-2t P Q g d=-1.$$
If $Q>1$, put $g'=g-2t Qd=(Qd^2-1)/(Pg)>0$. Then $d'=d-2t P g'=(P g'^2+1)/(Q d)>0$. Both are integers, strictly smaller, solving the same equation. Again impossible.

Thus $Q=1$ in either case, proving the equalities. Then $a,b\mid p^2-1$. A negative divisor of $p^2-1$ requires a prime $l\equiv3\pmod4$ dividing $p+1$: primes of $p-1$ are positive, as is 2. For the direct boundary payment write $p+1=l z$, $l=4C-1$. Then $p=4Cz-z-1$, giving denominators $Cz,pCz,pC$. This is precisely the **classical** identity for $p\equiv-1\pmod{4C-1}$. Outside those classically solved primes both labels in (10) are positive in character: the simultaneous criterion supplies no new exit. ∎

## 10. Engel encoding of the open root

The second test uses the two **unequal** gaps of a reflected pair suggested by the director in the ORDER coordinates. I use the following formulas independently of that note. Keep $p\equiv1\pmod{24}$ prime and take positive odd $d<p/2$ with $\chi(d)=-1$. Put
$$j=[-1/p]_{2d},\quad l=2d-j,\quad R=(pj+1)/(2d),\quad R'=p-R$$
(brackets denote least positive representatives). In §9 take $a=2(p+d),b=2(p-d)$ with
$$E=p+2d,\quad W=p-2d,\quad K=2R+j,\quad H=2R'-l,\quad F=R+j,\quad G=R'-l.$$
Indeed $EK=aF+1$, $WH=bG+1$ by multiplication. The two determinants in (10), **with signs**, are $-2,-1-jl$. The first determinant alone rules out (10), so this is not an instance of the §9 descent. Both labels are negative. Here $E>p$ so we use the extended layout, not a graph vertex. In this section the second label will not be needed. Taking $d\equiv3\pmod4$ and writing $h=[-1/p]_d$, the first transposed denominator reduces to
$$k=\frac{(p+d)h+1}{d}=\begin{cases}K&j<d,\\K-(p+d)&j>d.\end{cases}\tag{12}$$
Thus the small digit $h<d$, not the large $F$, is an inverse charge at the ordinary vertex $d$ for the negative label $p+d$. I tried to use this as a short open-path target. There is an **actual** lift, with controlled first vertex, not merely a choice of two factors of the quadratic.

### 10.1. Normalization lemma (PROVED)

Suppose
$$p+x=a v,\quad k x=1+a u,\quad x,k\equiv3\pmod4,\quad x,k<p,\quad (u,v)=1,\qquad 0<u<n=xv,$$
all parameters positive. Then $(u,n)=1$. For any Engel expansion
$$\frac{u}{n}=\frac1{m_1}+\frac1{m_1m_2}+\cdots+\frac1{m_1\cdots m_L},\qquad m_i\ge2$$
(no monotonicity needed), let $t=(\prod m_i)/n$, an integer. If
$$B=t(ux+v)<p,\tag{13}$$
there is an open walk of §1, **with these labels in reverse order**, from $B$ to $k$. Its prefix sum $A=t u$ and product $D=t n$ satisfy $B=Ax+D/x$ and $D k=Ap+B$. Indeed these equalities follow by substitution. The first arrow is legal by reduction modulo the first label, after which writing $A=1+m_L A'$ and dividing by $m_L$ give the same equations for the tail, with starting vertex $(p+B)/m_L$. Each new vertex $(p+z)/m_i$ is strictly below $p$. This establishes the integral root and ratio of §7, **not** its sign or payment. The sign of the edge label $a$ is $\chi(ADu)$ for $p\nmid ut$ (in particular $t<p$ by (13)); §7 used $\chi(AD)$ when $\chi(u)=1$.

**Generic bound.** There is such an expansion with $L,\log(nt)\ll_\epsilon n^{1/3+\epsilon}$ for each $\epsilon>0$. Use the greedy expansion: at numerator $h$ and denominator $n$ take $m=\lceil n/h\rceil$, replacing $h$ by $m h-n$, stopping at zero. This strictly decreases $h$. For $h>n^{2/3}$ there are $O(n^{1/3})$ possible digits and $O(\log n)$ steps per digit: the digit is nondecreasing and while repeated the positive drop $\Delta=n-(m-1)h$ multiplies by $m$. Below the cut there are $O(n^{1/3})$ drops $>n^{1/3}$ by total variation. All others have $h\mid n-\Delta$, giving $O_\epsilon(n^{1/3+\epsilon})$ possibilities by the divisor bound. Absorb the logarithmic product cost by reducing $\epsilon$. No priority claim about this Engel estimate.

**Removing smooth factors first.** More generally let $n=N S$ with all prime factors of $S$ at most $z\ge2$. Then
$$L,\ \log(nt)\ll_\epsilon z\log^2(2n)+N^{1/3+\epsilon}.\tag{14}$$
Maintain a remaining denominator $b=Ns$, starting with $s=S$, and a numerator $0<h<b$. A digit $m$ changes $h/b$ to $(m h-b)/b$; we may divide both integers by any divisor of $(m,s)$, removing that factor from $s$. If $s>1$ and $b/h$ is below the smallest prime of $s$, use greedy digits until this stops, a factor can be removed or the expansion terminates. These digits are at most $z$ and the total log of their product in this stage is $O(z\log(2n))$ by the repeated-drop argument. Otherwise let $g$ be the largest divisor of $s$ at most $b/h$, so $g\ge2$. Use
$$m=g\lceil b/(gh)\rceil,$$
then divide by $g$. This is legal since $0\le m h-b<gh\le b$. There are at most $O(\log(2n))$ removal stages. Finish with greedy digits at $N$ if needed. This proves (14).

### 10.2. Pointwise mixed walks (CONDITIONAL on the size bound for Q)

Let $Q$ be the least positive nonresidue and $0<\delta<1$ fixed. Assume $Q\le(\log p)^{3-\delta}$. Ankeny's $Q\ll\log^2 p$ under Dirichlet GRH suffices for large $p$. For Dirichlet GRH, [z84 LIT_SCOUT §2](../z84/LIT_SCOUT.md) reports Alpöge's 2026 Lean proof and Sutherland's statement and kernel checks of all five headline theorems, completed 2026-11-27 (unrefereed; the deduction here is not formalized). Take any $S$ with prime factors $<Q$ and $\le z$, $n=QS$, such that $z\log^2(2n)=o(\log p)$. For every input in §10.1 of this shape:

* The walk is available at this $p$, with $nt,B=p^{o(1)}$, $\chi(a)=\chi(n)=\chi(D)=-1$, and **only the first edge changes sign**.
* Since $p\equiv1\pmod{24}$ gives $Q\ge5$, one can take $x=d=Q\cdot3^r$, $v=1$, $u=h$ from (12), for precisely those $0\le r\le(\log p)^\kappa$ with $Q\cdot3^r\equiv3\pmod4$, any fixed $0<\kappa<1/2$. This gives the prescribed transposed endpoint in (12), $3\le k<p$ for large $p$ by $d^2=o(p)$. The sign of $AD$ itself is $-\chi(h)$; in particular this is a signed (9) when $h<Q$. For larger $h$ it is the **edge** sign above that is guaranteed, not $\chi(AD)=-1$.

For the proof use (14) with sufficiently small $\epsilon$. Then (13) holds since $u,x,v\le n$. Every nonterminal digit is a residue. Indeed in a smooth removal with $g<s$ the ceiling is at most the smallest prime of $s/g$ by maximality, and the intervening greedy digits are at most the smallest prime of $s$. With $g=s$ the ceiling is $\lceil Q/h\rceil$, equal to $Q$ only at $h=1$ when the expansion terminates. The final greedy stage at $Q$ has the same property. The numerator stays prime to $Q$ at each nonterminal step since the digit and any divisor removed are prime to $Q$. Consequently a terminal digit must contain $Q$; it has exactly one such factor and otherwise positive factors. This proves the sign statement after reversal. These are walks in the full graph, not in the $4$-divisible subgraph of WILD2. Taking $v=1$ literally forces the first label to divide the odd $x$: it divides $D=t x$ and $A-1=t u-1$.

**Size screen.** A payment by $4u\mid a$ here is a row I2 of [z78 WILD_ES §6](../z78/WILD_ES.md) at period $4u v x$ (parameters $a_{\rm ET}=u,c=v,f=x$), since $p\equiv-x\pmod{4uv}$ and $up\equiv-v\pmod x$. For fixed $0<\epsilon<1$ and $0<\eta<1/(4+\epsilon)$, [z111 STEER §1](../z111/STEER.md) gives infinitely many $p\equiv1\pmod{840}$ for which every seven-chart ET period exceeds $\exp((\log p)^\eta)$. STEER allows $Q$ fixed on that subsequence by prescribing negative signs after its absolute initial cutoff, so the size condition on $Q$ can hold there too. If $\log n=O((\log p)^\kappa)$ with $\kappa<1/4$, choose $\epsilon,\eta$ with $\eta>\kappa$. Since $4uvx<4n^2$, the entire supply at that scale can be unpaid on the STEER subsequence. For $\log n\asymp(\log p)^\kappa$ with $\kappa>1/4$, STEER merely does not exclude payment. In particular it would be unjustified to infer that numbers supported on $3,Q$ suffice. Formula (14) is intended also for changing the factor support.

### 10.3. Nontrivial denominators at one root (CONDITIONAL as in §10.2)

The lower threshold $1/4$ above concerns only STEER, not this construction. For $p$ in a Mordell hard class, let $0<\kappa<1/2$ and let $V$ be the largest power of 2 below $(\log p)^\kappa$. One can take a **single** $x$ with $\log x\asymp (\log p)^\kappa$ and obtain the mixed walks above for every $v\mid V$ and every reduced $u/v$ with
$$0<u<xv,\qquad u\equiv-v/p\pmod x.$$
In particular there are $V/2$ such charges at $v=V$ alone, not necessarily small ones.

Indeed take $x=Q\cdot5^i3^r$ with $i=0$ or 1 and $V\le r<2V$, forcing $x\equiv-p\pmod{4V}$. The powers of 3 have order $V$ there: $v_2(3^{2^j}-1)=j+2$ for $j\ge1$ by squaring. They give all units $1,3\pmod8$ and multiplication by 5 supplies the other two classes. Now $Q>7$, $a=(p+x)/v$ is a negative multiple of 4 and $k=(1+au)/x$ is integral, $3\bmod4$. Since $u\le xv-1$, $k<p$ follows from $x^2v=o(p)$. Apply §10.2. Different $u$ at the same $v$ give different $k$; **this alone does not price the last reciprocal**. For example for $v=V$ all $u$ are odd, and $4u\mid a$ still requires their entire odd part to divide $p+x$.

## 11. One strict charge drop using the other denominator

For the $v=1$ walk (12), take $h\equiv3\pmod4$. Its displayed square-budget test is $4h\mid p+d$. There is another test **without** needing that divisibility. Put
$$M=k-h=(p h+1)/d,\quad m=\lceil d/h\rceil,\quad J=mh-d,\quad e=mM-p.$$
Here $0<J<h$, $e=(pJ+m)/d$, $0<e<p$ since $J<d$ and $m<p$, and
$$p+e=mM,\qquad eh-1=J M,\qquad 4\mid M,\qquad \chi(M)=-1.$$
Thus $J$ is the **first greedy Engel remainder** of $h/d$ even if §10 used a different expansion. It is also an actual strictly lower inverse charge, at the negative label $M$, with new levels $e,h$. The relation $eh-1=JM$ and the formulas above give $e\equiv3\pmod4$. The new $e$ can be large. The level changes, but $M$ is the cofactor in $ph+1=dM$, the transposed reading of $kd=1+(p+d)h$. This is one Euclid-like step swapping roles in the same Type I identity, not a new exit.

Let $g=(J,m)=(d,m)$. If $\chi(g)=1$ then $J/g$ is available with $p+e=(gM)(m/g)$ and the same two levels. In particular **$J/g\le3$ suffices** by the small-charge argument of §7, which only needs these two identities and $\chi(g M)=-1$, not a walk at the new label. More generally $4J\mid M m^2$ suffices: $MJ/4$ divides $X_e^2$ and $p(MJ/4)/X_e\equiv-1\pmod e$. This last gcd test agrees with [WILD2 §6](WILD2.md) at the new edge. Neither sign transfer here uses an assumption that all first-step digits in a general Engel expansion are residues.

**Example.** $p=610681$, $Q=13$, $d=351$, $h=119$ has $4h\nmid p+d$. The path starts at 292390 with labels $13,63,3$ ($t=7$) and ends at $k=207159$. The new values are $M=207040, m=3, J=6, g=3, e=10439$. Thus the reduced charge 2 pays. This is an example of the switch, not new prime coverage. Here $\chi(h)=-1$, so $\chi(AD)=+1$: the complementary move uses the negative edge sign. Conversely at $p=65521$, $Q=17,d=51,h=11$ the walk from 26976 has labels $17,6,4,6$, with $\chi(AD)=-1$. Both $4h\mid p+d$ and $4J\mid M m^2$ fail ($M=14132,m=5,J=4$); this is not an exclusion of other splits.

**Gap (Assessment).** The two identities $p+x=av$, $kx=1+au$ are available already: for $1<x<p$ take $v=1$, $a=p+x$, $u=[-1/p]_x$ (the additional level and size restrictions still need checking). Neither §7 nor the §11 payment test needs the walk. Its Engel re-encoding supplies no small or signed charge: it does not force $\chi(AD)=-1$ at every input or a paid ratio at either layout. The direct payment condition $4u\mid a$ is exactly row I2 at period $4uvx$. To iterate §11 as stated one needs target $m/g=1$ and the new charge in the correct class, or a further normalization. Indeed for general $v$ the complementary factor $M=(pk+1)/a=kv-u$ satisfies $xM=pu+v$; multiplying by $m$ and subtracting $p$ gives $u(mM-p)-v=M(mu-x)$, with **$v$ instead of 1**. The second strict drop is not justified by continued Engel expansion. A concrete next test is to exploit the family of different $v$ in §10.3 to make this residual equal to 1 after a legal division or by a new pair of labels. No existence of such a switch is known here.

|R2b screen|Scope|
|---|---|
|F1 odd squares|No negative Jacobi unit or least-nonresidue prime. The unsigned expansion (14) is arithmetic of rational numbers only.|
|F2 numerator eight|The supply is not a payment and the transfer uses $4\mid M$, not $8\mid M$, and the numerator-four square-budget criterion. No claim for $8/131,8/241$ or the C-even line.|
|F3 composites|Prime character and least nonresidue throughout the application. No strict Type II or restricted-line assertion at 4545.|
|F4 restricted zeros|The complementary move is a sufficient Type I test. No claim that it works at the (★) zeros or that a fixed gcd or line suffices.|

**Controls (EVIDENCE).** `ulimit -v 600000; timeout 12 uv run --offline --no-project python -B scripts/z122_wild_engel.py` replays the two §11 examples by direct integer arithmetic, trial division and exact fractions at the switch. Single engine; no numerical inputs to the general lemmas.
