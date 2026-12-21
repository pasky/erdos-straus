Result: The least prime 3 (4) nonresidue supplies a compact source and gives 4e*(p)+7 ≤ √(p+32) for the capped relaxation; the same two finite involutions reach ES from this source at 193 and 3361, but the entire projected source component misses at 2017.            Label: PROVED (§5 rel. Dirichlet; §6 paths by substitution, component obstruction by finite enumeration)
Scope: Source and cap at primes p ≡ 1 (8), repository comparison only. Windmills at primes p ≡ 1 (24); all ES solutions represented. No uniform parity or ES claim.
Review: RCRTWIND (Claude Opus), live R2 on §§1–3 at 5dd1882c3, R3–R5 on source sketches; full §5 cap cross-review owed.
Triage: RECORD (explicit capped bound, secondary; priority not established); METHOD-CX (§6); NULL (§§1–3)
STATUS delta: §1B replace only the explicit estimate by “4e*(p)+7 ≤ √(p+32) at primes p ≡ 1 (8) (notes/z115/CRTWIND.md §5, rel. Dirichlet; cross-review owed).”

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

The easiest payment $r=1$ is equivalent to $q\mid p+4$. It fails at 193, 2521, 3361, 5569, 9601 and 21841. Do not equate this with failure of the full row: at 9601 the row $(r,s,d)=(3,20,102)$ has $r\mid d$, at 21841 $(2,9,495)$ has $s\mid d$. Conversely at 193, 2521, 3361, 5569 the row has **no** mark. Nor could just the $C/G=1$ sheet-II slice suffice: there $GW\mid C$ forces $W=1$ and $x\mid p+1$, impossible e.g. at 73 and 409.

**Corollary 5 (PROVED rel. Dirichlet).** For the capped relaxation in `STATUS.md` §1B, at every prime $p\equiv1\pmod8$,
$$4e^*(p)+7\le\sqrt{p+32}.$$
This improves the *explicit* $4e^*(p)+3\le\sqrt{4p/3}$ in `notes/z75/ANALYTIC_BREAK.md` §1, not the subpower or large-range computational results. External priority is not established.

*Proof.* If $r=1$ then (1) pays and $e^*=0$; $p\ge17$ suffices. Otherwise $v\le q-4$ and $p\ge 2q^2-(q-4)^2=(q+4)^2-32$. Apply the free carrier of `CAP_DOWN.md` Prop. 1.3: for $L=(p+q)/4$ we have $(L/q)=-1$ and there is an odd prime $a\mid L$ with $(a/q)=-1$ and $b=v_a(L)$ odd ($L$ odd for $q\equiv3\bmod8$, while $(2/q)=1$ for $q\equiv7\bmod8$). With $j=\operatorname{ord}_q(a)/2$ odd, $A=L(1+a^j)/q$ is integral and
$$4/p=1/L+1/(pA)+1/(pA/a^j).$$
The reduced denominator of the last *argument* $pA/a^j$ is $a^{\max(0,j-b)}$, an odd square, prime to $p$, supported on $pA$. Thus $e^*\le(j-1)/2\le(q-3)/4$, as required. ∎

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
