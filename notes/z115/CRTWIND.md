Result: A finite Pell windmill has a unique known fixed point and exactly one odd component for the opposite matching, but that component is barren at 28921 and 51913; two integral 5-rotations bound the source and give 4e*(p)+3 ≤ 3√(p/41) for the capped relaxation at p ≥ 41.            Label: PROVED (§§5,9 rel. Dirichlet; §§7–8 rel. Gauss reduction and the ideal/form correspondence; component examples by finite enumeration)
Scope: Source and cap at primes p ≡ 1 (8), repository comparison only. Windmills at primes p ≡ 1 (24); all ES solutions represented. No uniform exit involution or ES claim.
Review: RCRTWIND (Claude Opus), live R2 on §§1–3 at 5dd1882c3, R6 on §§1–6 including §5 at 3151b1aed ACCEPT-WITH-FIXES (incorporated); R9 on §§7–8 at 58cedc992 ACCEPT-WITH-FIXES (incorporated); R12 on §9 and §7 fixes at d10660927 ACCEPT (including the cap corollary); R15 on §10 at 693a2507f and R17 on §11 at 64c39317e and R19 on §12 at 71b68b0d7 ACCEPT; R20 agrees with §13 bridge sketch, final text not yet reviewed.
Triage: RECORD (explicit capped bound, secondary; priority not established); METHOD-CX (§§6,8,12); BARRIER-SCOPED (§13); NULL (§§1–3,10–11; constructive localization in §11, not a further cap improvement)
STATUS delta: §1B replace only the explicit estimate by “4e*(p)+3 ≤ 3√(p/41) at primes p ≡ 1 (8), p ≥ 41 (notes/z115/CRTWIND.md §§5,9, rel. Dirichlet; internal cross-review, priority unverified).”

# CRTWIND — changing the type at the K turn

## 1. The certificate first

Take a prime $p\equiv1\pmod{24}$ and positive integral states
$$
e=(P,x,k,G,W),\quad P\in\{p,1\},\quad R=p/P,\quad xk=P+4G W^2,
\quad x,k\equiv3\pmod4,\quad p\nmid k,\quad (x,P)=1,
$$
$$
G\text{ squarefree},\qquad G\mid M=(p+k)/4\quad\Longleftrightarrow\quad G\mid C=(Rx+1)/4.
$$
Indeed $k C=M+R G W^2$, and $xk$ is coprime to $GW$: for $P=p$ use $(xk,p)=1$. Also $M,C$ are prime to $p$. Thus **exit** means
$$G W\mid M\quad\Longleftrightarrow\quad G W\mid C.$$
This extends `notes/z114/WINDMILL.md` §9.3 (the $P=p$ sheet). We do *not* require $p\nmid x$ on the $P=1$ sheet.

**Lemma 1 (PROVED; re-encoding `Z62_PARITYF.md` Prop. 1.2 and Remark 1.6).** The exits encode every unordered ES solution exactly twice. For $P=p$ these are the two choices at **K**, the same $k$, in Type II. For $P=1$ these are the two choices at **X**, the same $x$, in Type I. There is no prime-power or height-of-companions test in the stopping criterion.

*Proof.* Write $D=GW^2$; $GW\mid M$ iff $D\mid M^2$. The denominators are
$$
 M,\quad y=p C,\quad z=(pM+P M^2/D)/k.
$$
Indeed $ky-pM=(p^2/P)D$ and $(ky-pM)(kz-pM)=p^2M^2$, equivalent to $4/p=1/M+1/y+1/z$. The first factor is a unit modulo $k$, so the second is $-pM\bmod k$, proving integrality. Conversely a solution has a $p$-free denominator $M$ and a $p$-divisible one $y$ (not all can be multiples of $p$); take $k=4M-p>0$. Then $p\mid ky-pM$, with valuation one if $p\mid z$ and two otherwise. Removing that power gives $D\mid M^2$ and uniquely $G,W$. From $ky-pM=(p^2/P)D$ we obtain $x=(P+4D)/k$, integral with the required congruence, and $C=y/p$. In particular $p\nmid x$ if $P=p$. There are exactly two choices because equal denominators are impossible (`Z62_PARITYF.md` Lemma 1.1). ∎

All exits have $\max e\le B=2p^2$: first choose $M$ least, so $M\le3p/4$. Then $x\le (p+4M^2)/3$, $k\le2p$, $G,W\le M$. For the other choice in Type II use the same bounds; in Type I retain $x$ and replace $k$ by $4z-p=(p^2+4M^2/D)/k\le 13p^2/12$, so for the new state $G,W'\le M'=z\le(13p^2/12+p)/4<2p^2$.

|Screen|Where the tests bite|
|---|---|
|F1 odd squares|The whole unit space vanishes on replacing $p$ by an odd square $n$ (with $k$ required a unit). For $P=n$, $x\equiv-1\bmod 4G$ gives $(G/x)=1$ by reciprocity and the supplement at 2; but $4GW^2\equiv-n\bmod x$ requires $(G/x)=-1$. For $P=1$, $nx\equiv-1\bmod4G$ gives $(G/x)=(G/n)=1$ since the character $(G/\cdot)$ modulo $4G$ is even and $x\equiv-n^{-1}$; but $4GW^2\equiv-1\bmod x$, impossible. This does not exclude scaled solutions at squares.|
|F2 $8/131,8/241$|The type switch below uses the **square** 4. With 8 in its place it would require $8(WZ)^2\equiv j^2\bmod k$ with $j$ a unit. Genuine $P=p$ states $(p,x,k,G,W)=(131,135,5,17,2),(241,7,39,1,2)$ at 8 (labels $x\equiv-1,k\equiv-p\bmod8$) fail it modulo 5 and 3 respectively. No even-coefficient restriction.|
|F3 composite zeros|The valuation and two-choice proof uses primality. The unit-row moves alone do not force exits at any input, in particular not Type II at 4545. No conclusion for the 285 composites in `data/z58/screens/`.|
|F4 restricted zeros|Lemma 1 targets **both entire types**, not (★), López, $G=1$ or $\mathfrak G^*$. See `STATUS.md` §1F, `data/z58/screens/README.md`. The panel below includes 193, 2521, 3361 and four (★)-zeros.|

## 2. A ranked CRT turn

**Proposition 2 (PROVED).** There is a free K involution $T$ on these states, retaining $k$ and interchanging $P$ with $R$ and $G$ with
$$H=\operatorname{sf}(M/G),\qquad M=G H j^2.$$
Here $\operatorname{sf}$ takes the squarefree part, and $j$ is positive. In particular $H$ on leaving the $P=p$ sheet is a quadratic nonresidue at $p$ by the F1 computation on the $P=1$ sheet. The class $G$ can genuinely change.

*Construction.* Take the two-root block of $[W]=\{\pm W\}\bmod k$ obtained by optionally changing the sign at the full power of the largest prime divisor of $k$ (as in z114 §9.4). This is one root pair for prime powers and two otherwise. Transfer to the block of
$$[Z]=[j/(2W)]\pmod k.$$
Indeed $4G W^2\equiv-P$, $4G H j^2\equiv p$, hence $4H Z^2\equiv-R\pmod k$. This is an involutive bijection on blocks: $\operatorname{sf}(M/H)=G$ with the same $j$, and the sign flip commutes with inversion. **Match by rank** within the blocks, ordered by least positive representative of the pair. Thus one may have to take *mixed* signs of $2WZ\equiv\pm j$. Of the two resulting residues take the one in the same half of $(0,k)$ as $W\bmod k$.

Take the same ordinal in that positive progression as $W$ had in its own, **after** deleting inadmissible lifts from both. Here simply omit multiples of $p$ on the $P=p$ sheet. Each list is infinite since $p\nmid k$. Recover the other label $x'$ by the state equation. This proves involutivity, and the change of sheet makes $T$ free. ∎

The raw X involution $S$ retains $P,x,G$. Change the largest-prime-power sign modulo $x$; use the **same** half at $P=p$, the **opposite** half at $P=1$. Again preserve ordinal after deletion. For $P=p$ exclude $p\mid W$; for $P=1$ exclude $p\mid k$. In the latter case the replacement $W\mapsto W+h x$ changes $k$ to $k+8GWh+4Gxh^2$, excluding at most two classes of $h\bmod p$ (if $p\mid x$, then $p\nmid W$). Thus the lists are infinite, $S$ squares to the identity and its fixed points are exactly the $P=p$ states with prime-power $x$. These are in odd X rows of z114 Proposition 7 by $(p/x)=-1$; **not** necessarily fixed by that proposition's divisor complement.

**A finite closure (PROVED, not forcing).** Keep the states $\max e\le B$ for which either $e$ is an exit or $\max T e\le B$. Use $S$ when the partner belongs and fix $e$ otherwise. On K use $T$ but split any pair containing an exit into fixed points; a fixed state carries its own exit if present and otherwise the exit $Te$. This gives two involutions and no noncertificate K fixed point. Each exit occurs directly; the number of direct exits is **even** by Lemma 1. The box adds **boundary X fixed points**, not known to be even. In fact the total parity is just that of the number of exits with $\max T e>B$, since every other raw K pair is kept entire or discarded entire. Keeping *every* raw K pair meeting the box instead gives automatic **evenness**. An odd orbit inside is a different question from the parity of the full space.

## 3. Complete small windmills

**PROVED by substitution.** Here are orbits in order K,X,K,…; entries $(P,x,k,G,W)$ with the indicated prime denoted by $p$. On the two odd paths, found by search, the first point is X-fixed and the last K-fixed. There is no box clipping on any of the three examples.

* $p=193$: $(p,47,119,6,15)\to(1,7,119,13,4)\to(1,7,67,13,3)\to(p,39,67,5,11)\to(p,39,7,5,2)$. The final X turn uses mixed signs at 39. The exit gives $(50,1930,4825)$. The starting squareclass 6 supports **neither** type of exit here (finite enumeration below); $x=47$ exceeds $\sqrt p$.
* $p=3361$: $(p,43,115,11,6)\to(1,11,115,79,2)\to(1,11,2327,79,9)$. The K turn has $j=1$ and $2WZ=24$, $-1$ modulo 5 and $+1$ modulo 23. The exit gives $(1422,2054,31065723)$. The start has $G=C=11$ and $x<\sqrt p$; the old squareclass-preserving walk cannot reach either Type II solution.
* **Even barren orbit**, $p=409$: $(p,11,47,3,3)\to(1,207,47,38,8)\to(1,207,8407,38,107)\to(p,2087,8407,58,275)$. Both ends are X-fixed, no K fixed point. Again $G=C$ at the start. Thus even a start that was also fixed by the z114 Proposition 7 complement need not work.

**EVIDENCE (one implementation).** `scripts/z115_crtwind_switch.py` enumerates solutions via the least $M$ in Lemma 1, checks the two distinct exits and the K fixed points, and checks triples in rational arithmetic. It tests sources at prime-power $x$ with $(x/p)=-1$, $G$ any squarefree divisor of $(x+1)/4$, $W$ the smaller positive root; such roots exist by reciprocity at the underlying prime and lifting. `BK,BX` record attempts to leave the box by the named *raw stopped* turn (not claims about infinite paths); `X` a natural second X endpoint; `E,D` a stop on the state or its K partner respectively. For the ranked rule the script checks the finite involutions at every point of the reported odd paths. On all ten panel primes some source with $G>1,x\le p$ succeeds, often in one state; the choices were found by **search**, not predicted. Initial output also screens 16 variants up to height $10^8$ and $x_{\rm start}\le\sqrt p$: use mixed or coherent signs always on K, either half there, at $P=1$ on X optionally complement $G$ to $\operatorname{sf}(C/G)$ with $2WZ\equiv\pm\sqrt{C/(GH)}$ with mixed signs, and either half. None of those tests finds a stop at 193 in those bounds. The table also shows frequent early box overflows in the ranked rule, e.g. 34 of 40 at 21841. This does not prove infinite escape. It gives no reason to expect the uncut ordinal dynamics to be finite.

```sh
ulimit -v 900000; set -o pipefail
timeout 60 uv run --offline --no-project python -B scripts/z115_crtwind_switch.py | diff -u data/z115/crtwind/switch.txt -
```

## 4. A compact chamber, with no arbitrary height cut

First one can break the two-choice symmetry of Lemma 1 arithmetically. In Type II write the two $W$'s as $u<v$ with $uv=M/G$ and $k\mid u+v$. Then $4G u(v-u)>u+v\ge k$, so $4G u^2<p<4G v^2$. In Type I take $uv=C/G$ at common $x$. Then $4G u^2<4C=px+1$ iff $k<p$ since $xk=1+4G u^2$ and $x\ge3$ (the converse also uses $p-k\ge2$). Thus precisely one of the two flags has $k<p$.

**Proposition 3 (PROVED).** Use rows $(\mathrm{type},t,G,r,s,d)$ with $G$ squarefree, $0<r<s$, $t=r+s\equiv3\pmod4$, and $d\ge0$, all integers. Put
$$
 N=rs+td,\qquad 4G N=\begin{cases}p+t&\mathrm{II},\\ pt+1&\mathrm{I}.\end{cases}
$$
They form a finite set. Attach to each row the list of marks
$$
 d=ms+nr+mn t,\qquad m,n\in\mathbf Z_{\ge0}.\tag{1}
$$
The marks are in bijection with **unordered** ES solutions. In particular a marked row need not distinguish all its solutions without the list. A direct hit $r\mid d$ or $s\mid d$ corresponds to $m=0$ or $n=0$, respectively; no such restriction is made.

*Proof.* In II we have $N\ge t-1$ so $t\le(p+4)/3$. In I we have $4G r^2+1=k t$ with $k=4G(r+d)-p>0$. Since $s\ge r+1$, $k<2Gr$, so $2Gr<p$ and $t\mid4G r^2+1$. This proves finiteness. For **either** $w=r,s$ the ordinary (unlifted) flags give states of §1:
$$
 \mathrm{II}: (p,4G(w+d)-1,t,G,w),\qquad
 \mathrm I: (1,t,4G(w+d)-p,G,w).
$$
For II the unit tests follow from $w<t<p$. For I the same factorization $1+4Gw^2=t(4G(w+d)-p)$ proves positivity. From $(-G/t)=1$ and $pt\equiv-1\bmod4G$, reciprocity gives $(G/p)=-1$ as in F1, so $p$ cannot divide $1+4Gw^2$.

From an exit take $t=k,N=M/G$ in II and $t=x,N=C/G$ in I. The two choices of Lemma 1 have $W$'s $u,v$ with $uv=N$ and $t\mid u+v$: indeed $W^2\equiv-N\bmod t$ in each case and $W$ is a unit. The other root $N/W$ gives an exit at the same $t$, interchanging the appropriate two denominators by Lemma 1's formulas. Thus their positive residues are distinct, complementary $r,s$; order the choices so $u=r+mt$, $v=s+nt$. Multiplication gives exactly (1). Conversely for each mark these $u,v$ multiply to $N$, yielding exits via the factorizations of §1 at the same $t$. The unit checks still apply ($u,v\mid N$, so $p\nmid uv$ in II). This also proves uniqueness. ∎

Condition (1) is still a divisor test: $N$ has a divisor $u\equiv r\bmod t$. Reduction is used here to get a **finite transfer set** with a controlled extra label, not as a claimed solution of that test.

## 5. A distinguished source inside the chamber

**Lemma 4 (PROVED rel. Dirichlet, repository comparison only).** For every prime $p\equiv1\pmod8$, take the least **prime** $q\equiv3\pmod4$ with $(q/p)=-1$. Then
$$q+2\le\sqrt{p+8}.$$
In particular one need not hope that an odd row of z114 Proposition 7 occurs by $\sqrt p$: the first such row necessarily does. It gives a canonical compact Type II row at $G=1$.

*Proof.* Existence follows from Dirichlet in an appropriate unit class modulo $4p$. Since $(-p/q)=1$, there is a unique **odd** root $0<v<q$ of $-p\bmod q$. Put $h=(p+v^2)/(2q)$. Then $h\equiv3\pmod4$ because $p+v^2\equiv2\pmod8$. A prime $\ell\equiv3\pmod4$ dividing $h$ has $(-p/\ell)=1$ (it cannot be $p$), so $\ell\ge q$. Consequently
$$p=2 q h-v^2\ge 2q^2-(q-2)^2=(q+2)^2-8.$$
The compact source is
$$t=q,\quad G=1,\quad r=(q-v)/2,\quad s=q-r,\quad d=(2h-q+1)/4\ge(q+1)/4.$$
Here $4(rs+qd)=p+q$. It is the only row with those $t,G$ in II by the two roots modulo the prime $q$. ∎

The easiest payment $r=1$ is equivalent to $q\mid p+4$. It fails at 193, 2521, 3361, 5569, 9601 and 21841. Do not equate this with failure of the full row: at 9601 the row $(r,s,d)=(3,20,102)$ has $r\mid d$, at 21841 $(2,9,495)$ has $s\mid d$. Conversely at 193, 2521, 3361, 5569 the row has **no** mark: $(p+q)/4$ has no divisor $r\bmod q$. Nor could just the $C/G=1$ sheet-II slice suffice: there $GW\mid C$ forces $W=1$ and $x\mid p+1$, impossible e.g. at 73 and 409.

**Corollary 5 (PROVED rel. Dirichlet).** For the capped relaxation in `STATUS.md` §1B, at every prime $p\equiv1\pmod8$,
$$4e^*(p)+7\le\sqrt{p+32}.$$
This improves the *explicit* $4e^*(p)+3\le\sqrt{4p/3}$ in `notes/z75/ANALYTIC_BREAK.md` §1, not the subpower or large-range computational results. External priority is not established.

*Proof.* If $r=1$ then (1) pays and $e^*=0$; $p\ge17$ suffices. Otherwise $v\le q-4$ and $p\ge 2q^2-(q-4)^2=(q+4)^2-32$. Apply the free carrier of `CAP_DOWN.md` Prop. 1.3: for $L=(p+q)/4$ we have $(L/q)=-1$ and there is an odd prime $a\mid L$ with $(a/q)=-1$ and $b=v_a(L)$ odd ($L$ odd for $q\equiv3\bmod8$, while $(2/q)=1$ for $q\equiv7\bmod8$). With $j=\operatorname{ord}_q(a)/2$ odd, $A=L(1+a^j)/q$ is integral and
$$4/p=1/L+1/(pA)+1/(pA/a^j).$$
Here $a\ne p,q$ since $L<p$ and $q\nmid L$. As $v_a(1+a^j)=0$ we have $v_a(pA)=b$; $j-b$ is even. The reduced denominator of the last *argument* $pA/a^j$ is $a^{\max(0,j-b)}$, an odd square, prime to $p$, supported on $pA$. Thus $e^*\le(j-1)/2\le(q-3)/4$, as required. ∎

## 6. Projecting the compact chambers

Here the same rule, **including the initial flag**, works at both 193 and 3361. It is not a uniform proof.

Take both flags $w=r,s$ on unmarked rows, and just **one**, $w=r$, carrying the entire list (1), on marked rows. Let $J$ swap the two flags of each unmarked row and fix the other flags. Project each flag to a $P=p$ state: use the displayed state of §4 unchanged for II; for I apply the ranked $T$ of §2 (not the stopped map). Call its coordinates $(p,x,k,G',W)$.

Reserve the $r$ flag of Lemma 4's source as $S$-fixed. At each projected $x$, sort the remaining flags by $(G',W,\mathrm{type},t,G,r,s,d,w)$ with II before I. Let $S$ reverse each such list. This folds a CRT transfer into the second involution by conjugating the list reversal with the projection on **tagged** states. In particular it works across squareclasses, without iterating any unbounded lift rule. The source orbit has odd size iff the other end is $J$-fixed, with a one-point orbit allowed. The flaw as a general argument is exact: the source is selected, and **every odd list leaves a further $S$-fixed flag**. The total parity equals the number of marked rows modulo two, not evaluable from the source alone (and variable: 7 at 73, 6 at 193). Keeping both flags at marks would force even total size.

**Examples (PROVED by substitution and finite incidence enumeration).** The successive projected $(x,k,G',W)$ along the source orbit are

* 193: $(19,11,1,2),(47,11,1,9),(47,119,6,15),(39,67,5,11),(39,7,5,2)$. The last row is II with $G=5,r=2,s=5,d=0$.
* 3361: $(307,11,1,2),(335,11,1,9),(335,79,1,76),(43,79,1,3),(43,115,11,6)$. The last row is I with $G=79,r=2,s=9,d=9$ and mark $(m,n)=(1,0)$. Its projected flag uses the mixed K signs at 115 from §3.

**Method counterexample (2017).** Even if both flags are retained everywhere and *every possible pairing* is allowed at a common projected $x$, no path from the anchor can reach a mark. In the graph where each row joins its two labels, the **entire** anchor component is

|row $(\mathrm{type},t,G,r,s,d)$|two projected labels|
|---|---|
|$(\mathrm{II},19,1,2,17,25)$|107, 167|
|$(\mathrm I,367,19,13,354,14)$|107, 12879|

Neither row satisfies (1). This refutes the projection as a universal forcing rule from this source, not a proof obstruction for other CRT rules. At 2377 the analogous component has three rows, also unmarked.

**Replay (one script, exact integers).** The bounds in §4 enumerate all rows: in II also $r\le2N/t$; in I try $G,r$ with $2Gr<p$, and $k\mid1+4Gr^2$ with $k<2Gr$, giving $t,d$. `scripts/z115_crtwind_chambers.py` checks the resulting marked exits against the least-denominator enumeration in §3, both involutions on every retained flag, and the full two-flag projected component. Last columns are source path lengths for the specified rule and a diagnostic variant keeping both flags even on marked rows, reserving $s$ instead of $r$ and sorting by $W$ before $G'$. The primary rule misses 2521 and 5569, where that variant works (EVIDENCE). In all cases a stop reads the mark itself, not just some lift to a root of a congruence.

```sh
ulimit -v 900000; set -o pipefail
timeout 60 uv run --offline --no-project python -B scripts/z115_crtwind_chambers.py | diff -u data/z115/crtwind/chambers.txt -
```

## 7. A global odd count: one Pell point and one odd component

Unlike the selected source in §6, this one is the sole fixed point of a swap on an arithmetically defined set. Let
$$
 \mathcal U=\{(x,z,D):\ 0<D<\min(x,z),\ D\text{ odd},\quad 2xz=p+D^2\}.
$$
These are integers, unrelated to the use of $D$ in §1. We have $D^2<p$, $xz<p$ and $x\equiv z\equiv 1$ or $3\bmod4$. Call the two kinds **positive** and **negative** respectively. Take $C_p$ the proper class group of discriminant $-4p$, $h=|C_p|$, $[a]=\{a,a^{-1}\}$ for classes, $L$ the class above 2 and $Q$ either class of a prime above $q$ from Lemma 4.

**Theorem 6 (PROVED rel. Gauss reduction and the ideal/form correspondence).**

1. $|\mathcal U|=h/2-1$ is odd. There are $h/4$ negative tokens and $h/4-1$ positive ones. The swap $x\leftrightarrow z$ has exactly one fixed point, i.e. a unique $p=2x^2-D^2$ in $0<D<x$.
2. The tokens correspond to the pairs $[a]$ off the two ambiguous classes, with the indicated genus signs. Make a graph on the negative tokens: each positive token $[a]$ is an edge with ends $[aQ]$ and $[aQ^{-1}]$. It consists of cycles and exactly one path (possibly a single vertex), with ends $[Q]$ and $[LQ]$. Only the path has an odd total of vertices plus edges. It contains the Pell fixed point, as either vertex or edge.

*Proof.* As in `notes/z114/WINDMILL.md` §9.3, modulo inversion the reduced forms $[A,2b,B]$, $2|b|\le A\le B$, correspond to sorted triples of nonnegative integers $(|b|,A-|b|,B-|b|)$ with sum of pair products $p$. All are primitive since $-4p$ is fundamental. A zero or tie gives the two ambiguous classes: $(0,1,p)$ and $(1,1,(p-1)/2)$ (equal entries divide $p$). They are the identity and $L$, both positive: the second form $[2,2,(p+1)/2]$ represents $(p+1)/2\equiv1\bmod4$. The genus sign is the class character $(-1/n)$ on represented units mod $4p$, nontrivial since $Q$ is negative. Thus the halves have equal size, with **no** ambiguous negative class. In particular $L$ is the unique element of order two.

The remaining triples have one even entry $W$ and two odd entries $D<E$, all positive. Take $x=D+W$, $z=(D+E)/2$; conversely use $W=x-D$, $E=2z-D$. This is precisely $\mathcal U$. In particular the form can be taken with Gram matrix
$$
 \begin{pmatrix}x&W\\ W&y\end{pmatrix},\qquad y=E+W=x+2(z-D)>x.
$$
Permuting the three entries of the triple only changes basis up to orientation: they are minus the pairings of $e,-f,f-e$ for the displayed basis $e,f$. This proves the claimed bijection and signs.

The swap is multiplication by $L$. In fact $\langle e-f,e+f\rangle$ is the index-two even-norm sublattice. Explicitly,
$$
 \frac12\begin{pmatrix}1&-1\\1&1\end{pmatrix}
 \begin{pmatrix}x&W\\W&y\end{pmatrix}
 \begin{pmatrix}1&1\\-1&1\end{pmatrix}
 =\begin{pmatrix}z&D-z\\D-z&z+2(x-D)\end{pmatrix},
$$
giving the swapped token up to sign. In the ideal realization $I=(x,W+\sqrt{-p})$ with norm divided by $x$, multiplying $I$ by the prime above 2 gives exactly that sublattice (inclusion by even norm and odd $x$, then index), and doubles the normalizing denominator. Thus a fixed token requires $a^2=L$. The order of $Q$ is even, and its half power is $L$, so the order is a multiple of four by the signs. Hence $Q^{\operatorname{ord}(Q)/4}$ is a solution. There are exactly two solutions, inverse to one another, by the order-two kernel of squaring. This proves part 1.

Before omitting the ambiguous positives, a negative vertex $[n]$ has as its two positive neighbours $[nQ]$ and $[nQ^{-1}]$, distinct since neither $n^2$ nor $Q^2$ is trivial. The two missing incidences are exactly at $[Q]$ and $[LQ]$. Remaining positive edges have two distinct ends by the same calculation at a nonambiguous $a$. Thus there is a single path (an isolated vertex if both deficits are there) and all other components are cycles, allowing parallel edges. The alternating odd and even powers of $Q$ up to its half power describe this path, so the quarter power lies on it. ∎

**Explicit CRT edges (PROVED).** For a positive token take the root $D$ of $-p$ modulo $x$ (using $W$ instead only conjugates). If $q\nmid x$, use the two lifts with signs $\pm v\bmod q$ from Lemma 4 and $D\bmod x$, at modulus $t=qx$. If $q\mid x$, use the lift $D+ix$ modulo $qx$ where
$$2D i\equiv-(p+D^2)/x\pmod q,$$
and also $D$ reduced modulo $t=x/q$. Indeed the corresponding ideals of norm $x$ are primitive at $q$: multiplication at the supported prime extends its power by one, and at its conjugate cancels one norm-$q$ factor up to a rational scalar. These are exactly the two neighbours. In each case $t\equiv3\bmod4$. Choose the even representative $0<W<t$ modulo overall sign. Set $y=(p+W^2)/t$; if $y<W$, exchange $t,y$ and reduce the root again (now modulo $y$). This is a basis exchange and shear up to orientation. The retained label decreases strictly, remains $3\bmod4$ and cannot divide $p$, so the reduction terminates. Sort the two labels so $W<t<y$; equality of labels would give the excluded tied triple. The negative token is $(t,(t+y)/2-W,t-W)$.

**Screens.** The oddness here amounts to the classical Rédei 4-rank fact $4\mid h(-4p)$, not new class-group information. `FRONTIER.md` §4 item 9 distinguishes this from the actual divisor class; `Z52D_PARITY.md` Task 2 reports no association of the tested 2-power data with certificate parities. The odd count by itself does **not** solve F1: $\mathcal U(49)$ even has the fixed token $(5,5,1)$. The essential step is the negative prime $q$ used to attach positive tokens; it does not exist at a square. The group proof uses the fundamental discriminant, the unique involution in the class group and the two-genus split at the prime. No assertion about composite zeros. The CRT projection of the chambers below retains the square-4 test of §1, and all marks of §4, not a single-field restriction.

## 8. The parity equation and the missing support

Attach a negative token $(x,z,D)$ to the Type II, $G=1$ chamber
$$ t=x,\quad r=(x-D)/2,\quad s=(x+D)/2,\quad d=(2z-x+1)/4.$$
If $2z<x-1$, **swap $x,z$ first**. This gives a nonnegative $d$ and $4(rs+td)=p+t$. This is a map, not a bijection: $(19,7,5)$ at 241 needs the swap. The endpoint $[Q]$ corresponds to $(q,h_0,v)$, $h_0=(p+v^2)/(2q)\ge q$, so it attaches to precisely Lemma 4's source. Indeed $W=q-v$, $y=q+2(h_0-v)>q$ give its norm-$q$ representative.

Use the graph of §6 **with both flags on every chamber**, i.e. one edge per chamber between the two projected $x$ labels. Place each negative token at its chamber's $r$ end. Add an edge for each positive token between the locations of its two negative neighbours in Theorem 6. The token can be placed at **either** end. Loops are harmless. Count each positive token just once. Exactly one component has odd token count, the one containing the $q$ chamber: the mapping and extra edges can only merge components of Theorem 6, and there is only one odd component there. This is a global statement at **every** $p$, without looking at any mark.

**Proposition 7 (PROVED, elementary given Theorem 6).** There is an odd finite carrier with an involution having one known fixed point. On this carrier a second involution of the following incidence type with fixed points only at certificates (supporting *all* chamber marks) exists **iff the odd component contains a marked chamber**.

*Carrier and first involution.* Take $\mathcal U$ and four flags per chamber. Swap $x,z$ on $\mathcal U$; pair flags 0 and 1, and 2 and 3, at each chamber. Thus the only fixed point is the Pell token. Neither the carrier nor this involution requires knowing any solution.

*Allowed second involution.* A chamber's flags 0 and 1 either pair together or are available at the corresponding projected labels $r$ end, $s$ end. Flags 2 and 3 stand at the $r$ end and may be paired together. Available flags and tokens, with one location chosen for each positive token, can be paired at common labels. Only flags 2,3 at a marked chamber may be fixed, carrying its list (1). This support is entirely within components, so necessity follows by parity.

*Construction given support.* In each component, start with tokens at arbitrary allowed ends. In the odd component **use a known marked chamber**: fix its flag 3 and put its flag 2 in the local pairing list. At all other marks fix 2 and 3, at nonmarks pair 2 with 3. Thus there is now even total demand in each component. To toggle parity at both ends of any graph edge, either change the location of that positive token or make both flags 0 and 1 of that chamber available. On a spanning tree work from leaves to root, toggling the parent edge if necessary. This clears every parity, including at the root by even total. Pair each remaining local list in order, and pair unused 0,1 flags together. This gives the second involution with $2\#\{\text{marked chambers}\}-1$ fixed points. In particular the odd source is genuine but the construction of the second involution **presupposes** a mark in a prescribed component. It does not deduce one from connectivity. ∎

**Outcome (finite enumeration; METHOD-CX).** `scripts/z115_crtwind_flow.py` verifies both involutions pointwise at all ten panel primes and 2017, 2377, 8761, 9433 and 9697. At 2017 all five tokens lie in one component containing 8 of 199 chambers, 4 marked: the two positive tokens both connect labels 47 and 107, repairing §6. At 3361 the components with tokens have profiles (tokens, chambers, marked) $(3,10,5)$ and $(8,10,0)$ out of 110 chambers. The eight tokens in the barren component can cancel. There are decisive failures:

* At **28921**, the three tokens $(11,1315,3),(1315,11,3),(121,121,19)$ all land at 2635 (both choices of the last token agree after attachment). Their component consists of just

|chamber|labels|
|---|---|
|$(\mathrm{II},11,1,4,7,655)$|2635, 2647|
|$(\mathrm I,71,11,11,60,648)$|2635, 115403|
|$(\mathrm I,291,11,37,254,625)$|2647, 4767695|

  None is marked. There are 44 marked chambers among 749 globally. Even adjoining an undirected edge $x\leftrightarrow k$ for every projected state with $G'=1$ (legitimate transposition in §1 on $P=p$) leaves the odd component barren.
* At **51913**, all 29 tokens already lie in one component; it meets 31 of 4899 chambers and **none** of the 88 marked ones. Even allowing every possible re-linking of the negative-token locations, including changing the prime ideal twist, cannot help if the attachment and chamber projection are kept. Here the transpositions just described do repair the support. Each such additional edge can be given a pair of flags like 0,1, preserving the parity proof.

One exact engine using the §6 enumerator and independent least-denominator check of the marks; per-component profiles, exact incidence lists at 2017 and 28921, and whole-carrier replay:

```sh
ulimit -v 900000; set -o pipefail
timeout 60 uv run --offline --no-project python -B scripts/z115_crtwind_flow.py | diff -u data/z115/crtwind/flow.txt -
```

## 9. Two rotations force a divisor on the Pell carrier

The swap in §7 uses the two diagonals of an index-two sublattice. They let a *fixed* rational rotation force a multiple of 5 on a finite set. This yields a stronger bound on the location of the source; it does not force the moving divisor class (1).

**Theorem 8 (PROVED rel. Dirichlet for existence of $q$).** Let $p\equiv1\pmod8$ be prime, $p\equiv\pm1\pmod5$. With the least prime $q$ of Lemma 4,
$$41q^2\le9p.$$
This bound is sharp as stated: $p=41,q=3$. The Type II source of Lemma 4 has $d>s$, so both $r$ and $s$ are strictly within its shift budget. For **all** primes $p\equiv1\pmod8$, $p\ge41$ (including $p\equiv\pm2\pmod5$),
$$4e^*(p)+3\le 3\sqrt{p/41}.$$
This supersedes only the explicit estimate, not the asymptotic or computational results in `STATUS.md` §1B. No external priority claim.

*Proof.* Consider positive definite integral Gram matrices of determinant $p$. If $n$ is the norm of a primitive vector, then $-p$ is square modulo $n$: extend it to an integral basis and use the determinant. Thus any divisor $m\equiv3\pmod4$ of such an $n$ is at least $q$, by taking a prime factor $3\bmod4$. If $5\mid m$ it is at least $5q$, by applying the same argument to $m/5$.

**Rotation principle.** For $j=1,2$ set
$$
 R_1=\begin{pmatrix}1&-2\\2&1\end{pmatrix},\quad R_2=\begin{pmatrix}1&-4\\1&1\end{pmatrix},\qquad
 A\longmapsto R_j^T A R_j/5.
$$
Each map preserves the determinant. For $R_1$ it preserves the trace; for $R_2$ it preserves $4A_{11}+A_{22}$. Neither can be iterated forever on integral matrices. Indeed on a positive definite slice each of these linear bounds gives a finite set of integral matrices. In the first case $R_1/\sqrt5$ is a rotation; in the second conjugate $R_2/\sqrt5$ by $B=\operatorname{diag}(1,2)$ to obtain exactly $R_1/\sqrt5$, working on $B^{-T}AB^{-1}$. If the rotation angle is $\theta$, $2\cos(2\theta)=-6/5$ is not an algebraic integer, hence $\theta/\pi$ is irrational. A repetition forces the symmetric matrix in the rotating coordinates to commute with a nontrivial rotation other than a half-turn, hence to be scalar. This would make $p$ or $p/4$ a rational square. Crucially, one uses the **same** rotation throughout, never reversing it.

There is even a finite iteration budget. Write $(x,w,y)$ for the two diagonal entries with the off-diagonal in between. In the first case set $Z=x-y+2iw$, in the second $Z=4x-y+4iw$. Their norms are respectively $(x+y)^2-4p$ and $(4x+y)^2-16p$, both nonzero. The rotation multiplies $Z$ by $(-3-4i)/5=(1-2i)/(1+2i)$ by substitution. Since the two Gaussian primes above 5 are distinct, the valuation at $1+2i$ drops by one. Thus at most $v_5(Z\bar Z)$ steps can preserve integrality.

**First slice.** Write $A=\begin{pmatrix}x&w\\w&y\end{pmatrix}$ with $x,y\equiv3\pmod4$ and $w$ even. The labels
$$x,\ y,\ (x+y\pm2w)/2$$
are all $3\bmod4$: $xy=p+w^2$ gives $x+y\equiv6$ or $2\bmod8$ according as $w\equiv0$ or $2\bmod4$. Each is a divisor of a primitive norm. Unless 5 divides some label, neither axis and neither slope $\pm1$ is isotropic modulo 5. There are exactly two isotropic lines since $-p$ is a nonzero square there. These must be slopes $\pm2$. Both columns of $R_1$ are on the slope 2 line, so the rotation is integral. It stays in the same slice: the new diagonals are $(x+4w+4y)/5,(4x-4w+y)/5$ and the new off-diagonal $(2y-2x-3w)/5$. By the principle, we must eventually have a label divisible by 5. Pair it with the other label having sum $x+y$. Therefore **every** such matrix satisfies
$$ x+y\ge6q.\tag{2}$$

**Second slice.** Now take $A=\begin{pmatrix}x&v\\v&y\end{pmatrix}$, $x\equiv3\pmod4$, $v$ odd, $y\equiv6\pmod8$. Use the labels
$$ x,\ y/2,\ (4x+y\pm4v)/2,$$
again all $3\bmod4$ and divisors of primitive norms. If none is divisible by 5, slopes $0,\infty,\pm2$ (use vectors $(2,\pm1)$ for the last two) are excluded. Both slopes $\pm1$ are isotropic, and both columns of $R_2$ lie on the slope 1 line. The new entries are $(x+2v+y)/5,(16x-8v+y)/5,(y-4x-3v)/5$ in diagonal, diagonal, off-diagonal order. Thus the same slice persists until some label is a multiple of 5.

Write $T=4x+y$ at that step. If 5 divides $x$ or $y/2$, then $T\ge14q$. Otherwise change the sign of $v$ if necessary **after stopping** so that $F=4x+y+4v\ge10q$. Replace the second basis vector by its difference with the first. This gives a first-slice matrix with off-diagonal $v-x$ and second diagonal $x+y-2v$, so (2) gives $T_1=2x+y-2v\ge6q$. Hence $3T=F+2T_1+4x\ge26q$. This proves on the entire second slice
$$ 4x+y\ge26q/3.\tag{3}$$

At $x=q$ take the odd root $v$ of Lemma 4 and $y=(p+v^2)/q$. Inequality (3) and (2) for the sheared matrix say
$$ p\ge (14/3)q^2-v^2,\qquad p\ge 5q^2-(q-v)^2 $$
respectively. Use the first if $v\le q/3$, the second otherwise. This gives $41q^2\le9p$. In the source $4q(d-s)=p+q+4r^2-4q^2>0$. Corollary 5's free carrier now yields the cap bound. At the two remaining classes modulo 5 one has $e^*=0$ directly: for $p\equiv2,3\pmod5$ take $k=3,7$ respectively, $G=5,W=1,P=1,x=21/k$ in §1. Indeed $20\mid p+k$ and $xk=1+4G$. This uses the same identities as `notes/z84/GEOM_LATTICE.md` Prop. 7 and works here also without the mod-3 restriction. The factorization in Lemma 1 needs only $p\equiv1\pmod4$. ∎

**Limit of this forcing.** The terminal labels yield a smaller nonresidue after removing 5, not a factor of $N$ in the class $r\bmod t$ of (1). Even $d>s$ is not such a factorization: the 28921 anchor has $d=655>s=7$ and is barren. Thus the rotations do not supply the missing fixed points of Proposition 7.

**Replay (EVIDENCE in addition to the proof).** Check the two actual matrix chains starting at Lemma 4's roots for all 9729 split-at-5 primes in the stated class through $10^6$, including the valuation budget, shape, determinant, terminal inequalities and complex multiplier. The other 9822 primes in the class from 41 use the explicit identities above. RCRTWIND independently checked both chains below $2\cdot10^5$ and the $q$ inequality through $10^8$ (R11).

```sh
ulimit -v 900000; set -o pipefail
timeout 60 uv run --offline --no-project python -B scripts/z115_crtwind_rotate.py | diff -u data/z115/crtwind/rotate.txt -
```

## 10. A repair, and why the test is not a proof

**Construction.** Keep both transpositions and the ranked projection of §8. If $p\equiv\pm1\pmod5$, add the two norm-5 neighbours of each negative class: for a class $F$ above 5 join the locations of $[n]$ and $[nF^{\pm1}]$. These are negative-to-negative edges (use the same CRT recipe as §7, now at 5). Give each new edge a flag pair as for a transposition. This is motivated by the two isotropic directions in §9, not an assertion that the rotation at a given matrix yields both moves. Proposition 7 still applies: adding paired flags and merging components cannot create another odd component.

**Proposition 9 (PROVED rel. §7).** Write $B=\langle Q^2,F\rangle$ in $C_p$, omitting $F$ when unavailable. The odd component contains the attachments of every class in the coset $QB$, modulo inversion. It contains every $G=1$ Type II chamber whose associated class is in this coset. Thus if $B$ is the positive genus, **any** $\mathrm{II}_1$ hit suffices (`notes/z84/GEOM_LATTICE.md` §2, normalised $G=1$). The converse need not hold.

*Proof.* The edges through positive tokens are the steps $[n]\mapsto[nQ^{\pm2}]$, except that a missing ambiguous positive would just return to $[n]$. The 5 steps and these moves give exactly the stated coset before attachment. The class for a $G=1$ Type II row is represented by
$$\begin{pmatrix}t&2r\\2r&Y\end{pmatrix},\qquad Y=4(r+d)-1,\quad tY=p+4r^2.$$
We have $2r<\min(t,Y)$, and $t=Y$ is impossible since it would give a negative ambiguous class. If $t<Y$, its negative token is $(t,(t+4d-1)/2,s-r)$ and attaches to that row. If $Y<t$, exchange $Y,t$: the row $t'=Y, r'=r, s'=Y-r, d'=(t+1)/4-r>d$ now applies. Its $r$ flag projects to $t$, connected by transposition to $Y$, an endpoint of the original row. This proves inclusion even in the case where the original row is not a token image. ∎

**Short support test.** For each token in $QB$ take its attachment and the three available labels $X=t,4(r+d)-1,4(s+d)-1$. All lie below $p$: in the post-swap token notation the largest is $x+2z+2D$, and $p-(x+2z+2D)=(x-1)(2z-1)-(D+1)^2>0$. Look for
$$
 GW\mid (X+1)/4,\qquad X k=p+4G W^2,\qquad W<k,\qquad G\text{ squarefree}.\tag{4}
$$
This is sufficient for a marked Type II chamber at $X$: use $t=k$, sort $W,k-W$, and take $d=(X+1)/(4G)-W$, a multiple of $W$. The search uses the divisors of $((X+1)/4)^2$. It does not interpret failure of this direct test as failure of full support.

**EVIDENCE (one implementation).** `scripts/z115_crtwind_layer.py` runs the coset by the §7 root compositions, stopping on a direct hit or exhaustion. In the latter case the few additional rows in `EXTRA` were found by search. It verifies all their incidences and marks from scratch. This certifies *paths giving support*, not the size of the full graph, nor an independent second check of the underlying chamber formulas.

* At all 4817 primes $p\equiv1\pmod{24}$, $p\equiv\pm1\pmod5$, through $10^6$, the enlarged support suffices. Of these 4812 pass (4); the other five are 3361, 229681, 270001, 610681, 684961. In particular **(4) alone is false**. At 3361 the additional chamber is exactly the mixed Type I one with $G=79$ from §6. The test (4) also passes on all inputs $1\bmod8$ of the three prime screens of `data/z58/screens/` (14, 30 and 11 respectively; the lemmas here only need $1\bmod8$).
* Among the 27 $\mathfrak M$ zeros of $S_1$ through $10^{11}$ listed in `notes/z84/GEOM_LATTICE.md` §7.2, 26 pass (4), the exception 3361 again. The replay lists the first $(X,G,W,k)$, count of direct labels, negative token count by CRT/Hensel enumeration at $x\le\sqrt p$ plus swaps, and the two layer sizes (before and after adding 5). **At 26 the enlarged layer is the whole negative genus**, the exception 58321 with 11 of 33. At 11,119,687,681 it uses 14932 distinct labels and finds 18 direct hits.
* Calibration at these 27 selected inputs: for each distinct tested label take a random replacement with the same dyadic range, $0<X<p$, $X\equiv3\pmod4$, $(X/p)=-1$ (uniform, with replacement, eight runs with the stream seeded by $p$). Direct hit totals, counting repetitions in the controls, are **134** for the layer versus **153,133,141,138,174,113,146,144** for the controls. This does not suggest a special advantage for the extra mixed hits; neither this nor the sizes prove anything at an untested prime.

```sh
# From repository root (needs data/z58/screens)
ulimit -v 900000; set -o pipefail
timeout 60 uv run --offline --no-project python -B scripts/z115_crtwind_layer.py | diff -u data/z115/crtwind/layer.txt -
```

**Remaining gap (Assessment).** It is open here whether the enlarged odd component must meet (1) on the hard primes. The successful cases are checks of that missing condition. Making more labels reachable is cheap compared with proving that a single one has the required divisor. In particular the rotation theorem does not prove (4) or give a rule to produce an `EXTRA` path.

## 11. Descent inside a packet, without finding the least prime

**Theorem 10 (PROVED rel. §7).** Suppose $p\equiv1\pmod8$, $p\equiv\pm1\pmod5$. Group the negative classes into packets under $F^{\pm1},L$ and inversion. From **any** negative token one can reach in its packet a token whose attachment has $t\le u=3\sqrt{p/41}$ and $d>s$. This takes $O(\log p)$ descent stages of $O(\log p)$ rotations each, without enumerating classes. In particular the least primitively represented odd norm of **each** packet is at most $u$. This is local to the support of §10 since $L\in\langle Q^2\rangle$.

*Proof.* Take a negative ideal lattice, with squared length given by field norm divided by ideal norm. Its odd norms are $3\bmod4$ by genus (also immediate for $x,y$ odd, $W$ even in §7). An isotropic line mod 5 cuts out the sublattice given by multiplication by a prime above 5: these two distinct index-five sublattices have norms divisible by 5 and exhaust the two lines. Renormalize by dividing lengths squared by 5. Thus each integral rotation of §9 stays in the packet, since the columns span the full preimage of one line. Similarly the even-norm sublattice, dividing by 2, acts by $L$.

In particular, given a primitive vector $e$ and $j\in\{1,2,5,10\}$ dividing its norm, we can use $\|e\|^2/j$ in the same packet. In a completion $e,f$ take the basis $e,jf$ and divide the Gram matrix by $j$: this applies exactly those prime cuts by the lines of $e$ (intersect them at 10). The vector stays primitive, so its new pairing with the second vector supplies a root of $-p$ at the new norm. Both primitivity and the normalization matter here: arbitrary divisors need not preserve the packet.

Start with $M=x$ of the given token. At each step $M$ is an odd primitive norm of the packet. Complete to a basis and shear and reflect to make the off-diagonal the odd $0<v<M$ in its sign pair modulo $M$ (zero would give $M\mid p$, impossible). Put $y=(p+v^2)/M$. If $M>u$, take the following minimum $M'$:

* For $3v\ge M$, run the first rotation on the shear with entries $(M,v-M,M+y-2v)$. At the terminal step take the smaller of the hit label divided by 5 and its companion of the same pair. These are allowed cuts of primitive vectors by the preceding paragraph. By their weighted average, $6M'\le 2M+y-2v\le13M/9+p/M$.
* Otherwise run the second rotation on $(M,v,y)$. For an axis hit use the two axis labels with the hit divided by 5. For a diagonal hit use the hit label divided by 5, the first axis label, and the candidates from the first rotation after the §9 shear. The identical weighted sums as in (3) give $26M'\le 3(4M+y)\le37M/3+3p/M$.

Consequently
$$M'\le M-\frac{41M^2-9p}{78M}\le u+\frac{37}{78}(M-u).$$
Since $M<p$ initially and $41M^2-9p$ is a positive integer above threshold, this contracts down to $M\le u$ in $O(\log p)$ stages. At each stage the trace bounds are $O(p)$, so §9's Gaussian valuation gives $O(\log p)$ rotations. At the end $h=(p+v^2)/(2M)>M$, and $(M,h,v)$ represents the resulting class pair by the shear of §7. It attaches with no swap, and $d>s$ by the final calculation of §9 at $M$ in place of $q$. ∎

**EVIDENCE and limit.** The descent script independently of its path computes the packets by §7 CRT products, checks membership of *every* candidate after reduction, and checks all final tokens and the contraction inequality. Among 57,273 starts at the 1173 primes here up to $10^5$, at most three stages were needed. The least first coordinate in each packet is its minimum odd norm: any smaller primitive norm would be below threshold and already give a token by the last paragraph. Of 1568 packets, 87 have composite minima (e.g. 39 at 13049). Even the lexicographically first token's row is marked in only 1214 packets. At 58321 both packets have barren initial rows, at $(11,2651,1)$ and $(19,1535,3)$. Descent stops at a size condition, **not** a certificate. No implication from a packet minimum to the moving divisor required by (1) was found.

```sh
ulimit -v 900000; set -o pipefail
timeout 60 uv run --offline --no-project python -B scripts/z115_crtwind_descent.py | diff -u data/z115/crtwind/descent.txt -
```

## 12. Four diagonal lifts per negative token

Can we avoid the choice of extra paths in §10 by going from the whole source coset directly to both types? The following test uses **all** the doubly short lifts of the original z114 fixed residues, and **all** the compatible Type I flags on the other side. The two shortness conditions here are on a determinant-$p$ matrix *before* inserting the factor $g$, not those of z114 Theorem 10.

**Proposition 11 (PROVED).** At a z114 §9.1 X-fixed residue write $g=(x+1)/4$. The lifted equation is
$$xK=p+4g b^2,\qquad t=K-b^2=(p+b^2)/x.$$
With $0<b<\min(x,t)$, $x\equiv3\pmod4$, these lifts are in four-to-one correspondence with the negative tokens. Namely for $(u,z,D)$ write $y=u+2(z-D)$ and $W=u-D$. The four triples $(x,t,b)$ are
$$ (u,y,W),\quad(y,u,W),\quad(u,2z,D),\quad(y,2z,2z-D).$$

*Proof.* All four satisfy the equation and inequalities. Both $x,t<p$ since $p=xt-b^2>\max(x,t)(\min(x,t)-b)\ge\max(x,t)$. Thus $p\nmid K$ by $p+K=t(x+1)$. For even $b$, $t$ is odd; sort $x,t$ as $u<y$ (equality would give $u=(p+1)/2$) and recover $D=u-b$, $z=(u+y)/2-b$. For odd $b$, $t=2z$ with $z\equiv3\pmod4$. If $b<z$, take $u=x,D=b$; if $b>z$, take $u=x+2z-2b,D=2z-b$. Equality would give $z\mid p$. These inverse formulas give $0<D<\min(u,z)$, $2uz=p+D^2$. ∎

**One-step test (exact).** Take just the tokens in $QB$ of §10. At each triple let $t=G a^2$, $G$ squarefree. From the X-fixed residue pass through K to all Type I flags with this $G$, relaxing both the sign and lift rankings of §2. Explicitly, take
$$
 (2bw)^2\equiv a^2\pmod K,\qquad X=(1+4G w^2)/K,\qquad w<X,\qquad 0<w\le g a^2.
$$
Indeed, writing $g=g_0 c^2$ with $g_0$ squarefree, §2 starts at $G_{\rm in}=g_0,W_{\rm in}=bc$, $j=ac$ and ends at $G$. Cancel $c$ (a unit mod $K$) to get precisely this congruence with independent CRT signs. As $b^2\equiv-t\bmod K$, it is also equivalent to integrality of $X$. The two inequalities are exactly those for a Type I chamber at $X$ with flag $w$, the other flag $X-w$, $d=ga^2-w$. In addition, take **every Type II chamber flag** at each X label $x$ of the four triples and of §10's three labels. In both tests allow the full list (1), not just direct marks. This is a new sufficient test, not a subset of the ranked moves; to include these contacts in the carrier one can add a flag pair connecting each token location to the corresponding chamber as in §10.

**Finite outcome (METHOD-CX).** The Type I rule suffices at all five direct misses of §10 through $10^6$, without `EXTRA`. At 3361 the unique marked Type I flag in this test comes from $(43,79,6)$, $K=115,w=2$, precisely §6's mixed sign. At 229681 the unique one needs **both** shifts $(m,n)=(4,2)$ at $K=999,w=7$. At 1952449 it needs $w=516>K=95$. The latter two have no Type II hit in this test either.

But at **13148689**, a prime $169\bmod840$, there are 46 tokens in $QB$, 107 X labels in the test, **1394 Type I contacts and 95 Type II flags, all unmarked**. This only rules out this particular single-step forcing: §10's *full* graph actually works here. The coset token $(4283,1535,11)$ shares label 10123 with $(3391,2155,1211)$ outside the coset. From the latter the three successive 5-neighbours $(5095,1303,359),(1019,6515,359),(4871,1567,1455)$ reach label 1567 and the marked Type II chamber $(8391,2,1,8390,195)$, with $(m,n)=(0,195)$.

**Replay (one exact engine).** Iterate the full integer intervals: in I, $w<X$ iff $4Gw\ge K$; in II take all squarefree $G\mid (x+1)/4$, $w\le (x+1)/(4G)$ and test $k=(p+4Gw^2)/x$ integral $>w$. No cutoff at $w=K$ or $K=p$. For each flag loop $0\le m\le d/s$ and test $(r+mt)\mid d-ms$. At the first Type I hit per input the script also checks the shifts by §4 divisor enumeration.

```sh
ulimit -v 900000; set -o pipefail
timeout 60 uv run --offline --no-project python -B scripts/z115_crtwind_contacts.py | diff -u data/z115/crtwind/contacts.txt -
```

**Assessment.** This joins the z114 arithmetic fixed residues to the odd carrier, but not to a known odd count of *marked* contacts. Even after allowing arbitrary compatible signs and lifts, the positive examples need the divisor in (1). Leaving the original packet can help; the missing step remains to produce a mark somewhere reachable without assuming it.

## 13. One mixed flip connects the whole negative genus, not its marks

**Theorem 12 (PROVED rel. §7, Gauss reduction and the ideal/form correspondence).** Allow a flip of **any subset** of prime-power signs at an odd $p$-unit label $n$ on the $G=1$ sheet, with coherent root reduction and interchange of axes, not just the ranked moves. Every two distinct negative class pairs have such a bridge at $n\le p^{1+o(1)}$. In particular no packet separation survives on the negative tokens. The exponent cannot be reduced uniformly for a *single* common label.

*Proof.* Write the pairs as $[a],[b]$. The positive genus is the group of squares: by §7 both have index two and squares are positive. Take $c^2=ab$ and $d=a/c$, so $a=cd,b=c/d$. Find coprime odd primitive ideal norms $r,s$ in $c,d$, prime to $p$. Their two products, conjugating the second ideal or not, are primitive ideals of norm $n=rs$ in the required pairs. Here primitive means not divisible by a rational integer $>1$. At an odd unramified prime dividing the norm, only one of the two split primes can appear, so the two roots of $-p$ agree on $r$ and differ by sign on $s$. Neither factor can be 1 for distinct pairs. Conversely any such shared primitive norm decomposes in this way by grouping the agreeing and disagreeing prime powers, choosing the two ideal orientations to give $a,b$.

For the size bound, exchange $c,d$ if necessary (inverts $b$) so the smaller of the two lattice minima is $A$ in $c$. If odd take $r=A$. If even, $4\nmid A$ since $-p$ is not a square mod 4; multiply **both** classes by $L$ and take $r=A/2$, using the even cut of §7. This changes neither product and the other minimum stays at least $r$ since the cut divides norms by two. Thus $r\le\sqrt{4p/3}<p$. For the other class take a reduced form $[U,2v,V]$, $r\le U\le V$, $UV\le4p/3$. Take $s=Ut^2+2vt+V$, primitive as a representation, choosing $t=2j+\tau$, $\tau\in\{0,1\}$ for oddness. Each prime dividing $rp$ excludes at most two residues of $j$ since the form is primitive. For $k=\omega(rp)$ inclusion-exclusion on $0\le j\le9^k$ leaves at least $(9^k+1)3^{-k}-3^k>0$ choices (at most $3^k$ residue-class counting errors). Therefore $rs\le (4p/3)(2\cdot9^k+2)^2=p^{1+o(1)}$ by the elementary factorial bound on $k$.

This really is a finite lift bridge. At $n$ choose each even root $0<W<n$ up to sign and use the Gram entries $(n,W,(p+W^2)/n)$, i.e. arm $W/2$. Reducing as in §7 reaches the corresponding token; the largest label never increases past $p+n$. As in `notes/z114/WINDMILL.md` §9.3 allow auxiliary intermediate labels divisible by $p$ in this reduction only, not as §1 certificates. The bridge can be included as a flag pair between token locations in §8.

**Sharpness in exponent.** Let $p>11^4$, $p\equiv1\pmod8$, with 11 split, and $Q_0$ a class above 11. Use $a=Q_0^3,b=Q_0$. These negative pairs are distinct: a primitive principal ideal of norm $11^4<p$ is impossible by $x^2+py^2$. The only choices of $c,d$ are $Q_0^2,Q_0$ and their simultaneous multiples by $L$. In the first case the two classes have primitive vectors of norms $121,11$, respectively. These are minima since the product of norms of independent vectors is at least the determinant $p$. Coprimality forces one of the new vectors to be independent of its short vector, hence $rs\ge p/11$. In the second case the two classes have primitive vectors of even norms $242,22$ by coprime ideal products. Odd primitive vectors are independent of them, so $rs\ge p^2/(4\cdot11^3)>p/11$.

For example at primes $p\equiv1\pmod{840}$, $p\equiv117\pmod{1331}$ (infinitely many by Dirichlet), $s=(p+4)/121$ is prime to 11. The factorization of $(2+\sqrt{-p})$ gives a prime square over 11 times an ideal of norm $s$; multiplying the latter or its conjugate by the prime over 11 gives the two pairs. Hence the least label is exactly $(p+4)/11=\lceil p/11\rceil$. This lower bound concerns a bridge, not difficulty of ES on this progression. ∎

**Barrier scope.** With these unrestricted single-flip edges, the odd component contains every negative token. If only $G=1$ Type II marks are used, with §10 transpositions, Proposition 9 now makes support equivalent to $\mathrm{II}_1$ itself, false at 193 and 3361. With both types, parity no longer distinguishes negative packets; a reachable mark is still required. This is **not** a proof that every mixed chamber is reachable, nor a restriction on finer invariants.

**Replay (EVIDENCE).** For six primes the script checks the two root reductions and independently enumerates common primitive values up to the exhibited label in the forms at $11,11^3$. It uses an even root $v$ mod 121 with $11\nmid(p+v^2)/121$ in place of 2; the two even choices in $(0,242)$ cannot both lift mod 1331 since they sum to 242 and are units at 11.

```sh
ulimit -v 900000; set -o pipefail
timeout 60 uv run --offline --no-project python -B scripts/z115_crtwind_bridge.py | diff -u data/z115/crtwind/bridge.txt -
```
