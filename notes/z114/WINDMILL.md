Result: All short negative paths are one exchange or less from the least-nonresidue path; in a different Type II windmill even simultaneous reflection symmetry of two marked orbits need not give a marked centre.            Label: PROVED (rel. `DEDEKIND_ES.md` §4 for the ES interpretation; §7 rel. Lean-checked Dirichlet GRH, unrefereed)
Scope: Localisation and transport, not forcing. No proof of a short negative path for arbitrary p, or of ES. The finite searches are EVIDENCE.
Review: live cross-model RWINDMILL (Claude Opus) R3 on §§1–4 at `52a8a8089` ACCEPT-WITH-FIXES, replay and independent checks of Lemmas 1–2 below; fixes incorporated. Later sections in progress.
Triage: NULL
STATUS delta: none

# WINDMILL — crossed cuts at one prime

## 1. Target and screens

Fix a prime $p=1\bmod8$, $\chi=(\cdot/p)$, $q$ the least positive nonresidue. Call a unit negative if $\chi=-1$, positive if $\chi=+1$ (a sign, not an inequality). Write $\ell(A)$ for the number of ceiling divisions in $p/A$ with $0<A<p$. The target is a negative $A$ with $\ell(A)\le3$. At length three we have
$$p=tuv-u-v,\qquad A=tu-1,\qquad A^*=tv-1,\qquad AA^*=tp+1,$$
with $t,u,v\ge2$ (HJ word $[v,t,u]$). At length two $AA^*=p+1$. Here $A^*$ is least positive inverse. **PROVED** (decoder: `DEDEKIND_ES.md` §§4.2,4.5–6, `FRIEZE_ES.md` §§1–2): a short negative gives ES. The test at length three is that at least one of $t,u,v,A,A^*$ is $0\bmod4$, not just $t$. At length two use the boundary word from a prime divisor $3\bmod4$ of $p+1$.

|Screen|Where it enters|
|---|---|
|F1 odd squares|No Jacobi-negative unit; no q or flags below. This is a restriction on the proposed certificates, not on scaled ES solutions.|
|F2 $8/131,8/241$|131 is outside the prime class. At 241 the q path $241/7=[35,2,4]$ has slots $35,2,4,7,69$, none divisible by 8. The 4 decoder cannot be replaced by an 8 decoder. Neither a C-even hit nor any $8/p$ conclusion is asserted.|
|F3 composites|At 105 the Jacobi least negative is 11, above $\sqrt{105}$, and the least negative HJ length is 4. There is no q anchor, and the 11-path passes through $(9,10,5,6)$ with $yu$ a nonunit. The prime arguments below use a field and no Jacobi zeros. No transfer to the composite zeros in `data/z58/screens/`, in particular no full Type II conclusion at 4545.|
|F4 restricted zeros|All five slots allowed; see `Z68_SIGN.md` §0 KT2 for the (★)/C-even screens and `Z63_EUCLID.md` §0 for the 𝔊* screen. The panel includes 409, 577, 5569, 9601 with (★) empty, 193 and 2521 without the b=1 line, and 3361. At 2521 and 3361 the q path itself is **long**.|

**Prior work / scope.** `INVOLUTION_ES{,2}.md` (J)2 and `Z52D_PARITY.md` concern fixed finite affine menus on the cubic word set; the maps below use a different quadratic set and unbounded Euclidean iteration. The forced count is not supposed to come from linear symmetry of the cubic or parity of the full ES count (`Z62_PARITY.md` P0, `Z62_PARITYF.md` §3, `Z70_LOOSE.md` §3). As in M5 of `B2_ACROSS_FIELDS.md`, oddness must be proved, not inferred from a positive mean. No averaging or least-nonresidue *endpoint* conjecture is used (`Z58_WITNESS.md`; `LOWER_TAIL_ASTRA.md` (J)106). Proposition 3 locates every target in a **neighbourhood**; it does not select q or any other fixed vertex as an endpoint of a successful word.

The z113 `gemini-3` proposal does not supply a marking rule: transposition already fixes $(a,a,a^{-2})$ for each ideal class $a$, and inversion on an odd class group already fixes the identity. Ordinary class data lose the norm congruence (`WINDMILL_REDUCTION.md` §10; on particular divisor sets distinguish injection from a rule on all ideals). I retain **marked forms**, not balanced triples up to class. An odd class-number argument at primes would be compatible with solutions at composites having even class number: sufficiency would not imply necessity. I do not assume evenness at every composite. Below the count uses a prime-only mark instead of $h^+$, and the Gaussian fixed point of the usual windmill (`WINDMILL_REDUCTION.md` §1) is outside the marked part.

## 2. A quadratic set with an involution across paths

**Lemma 1 (PROVED).** Take positive integers $xu+yv=p$. The following moves concatenate all cuts into disjoint directed paths:
$$F(x,y,u,v)=\begin{cases}(x,x+y,u-v,v)&u>v,\\(x+y,y,u,v-u)&v>u.\end{cases}$$
Each starts at $(1,1,A,p-A)$ and ends at $u=v=1$. The residue $A=u/y=-v/x\bmod p$ is invariant. The numbers of the two respective moves are $\ell(A)-1$ and $\ell(p-A)-1$.

*Proof.* Every entry is below p, and both pairs $(x,y),(u,v)$ are coprime by primality. Forward subtractive Euclid decreases $u+v$; backwards subtractive Euclid on $(x,y)$ is unique and decreases $x+y$. The invariant follows by substitution. For the counts, if $v>u$, replacing $(u+v)/u$ by $v/u$ merely reduces the first ceiling by one; if $u>v$ the next complete quotient of $(u+v)/u$ is $u/(u-v)$. Thus the HJ length of $(u+v)/u$ decreases by exactly one on the first branch and stays unchanged on the second. Its initial value is $\ell(A)$ and the terminal quotient 2 has length one. Exchange $u,v$ for the other count. ∎

Work on **negative** paths. Simultaneous column exchange $(x,y,u,v)\mapsto(y,x,v,u)$ negates $A$; transpose $(x,y,u,v)\mapsto(u,v,x,y)$ reverses flow and sends it to $-A^*$. Their action on paths is free: the roots of $A^2=1$ and $A^2=-1$ are all positive for $p=1\bmod8$. Use the minimum representative of $[A]=\{\pm A,\pm A^*\}$. A vertex (= path orbit) is **short** if the smaller move count is $\le2$. Thus the quotient does not double-count reversed words, and short vertices are exactly the target orbits.

**Flags.** Keep cuts at which $\chi(x)\ne\chi(y)$. Since $\chi(yu)=\chi(xv)=-1$, the two negative entries form one summand. In the quotient, each cut now has a unique form
$$p=nr+st,\qquad \chi(n)=\chi(r)=-1,\quad \chi(s)=\chi(t)=1,\quad 0<s<t.$$
Indeed $s=t$ would make $nr=p-s^2$, every prime factor positive by reciprocity and $(2/p)=1$. This flag $e=(n,r,s,t)$ belongs to vertex $[r/s]$. Conversely those data give the cut $(n,s,r,t)$. We also allow a **cap** of extra flags $(n,r,1,-d)$ with $0<d=nr-p<\min(n,r)$ and $n,r$ negative, incident at $[r]$ (the small overshoot; $d$ is positive in character). These are not cuts in the positive set, but are added to catch the last case of Proposition 3. The **crossing** $I(e)=(r,n,s,t)$ on both parts is an involution. Join vertices incident to a flag and its crossing. The graph need not be connected; e.g. at 409 the component $\{95,97,99\}$ has no short vertex (finite check §4).

**Lemma 2 (PROVED).** The positive-chamber $I$-fixed flags are exactly the simple forms $[s,2n,-t]$ of discriminant $4p$ with $0<s<t$, $n>0$, $\chi(n)=-1$. They map **injectively** to the path orbits. Here simple means indefinite with opposite signs at the two basis vectors; the statement is about marked forms, not distinct ideal classes and not necessarily primitive forms.

*Proof.* These flags are $p=n^2+st$; both $s,t$ have positive character as above. Conversely each such form gives that flag. In any fixed path $x-u,y-v$ are strictly increasing. Two distinct diagonal flags would therefore have to occur at a $y=v$ and an $x'=u'$ in that order (exchange columns if necessary). Between them
$$\binom{x'}{y'}=M\binom{x}{y},\quad\binom u v=M^T\binom{u'}{v'},\quad M=\begin{pmatrix}a&b\\c&d\end{pmatrix}$$
by the moves of Lemma 1, with nonnegative integral entries, $a,d\ge1$, determinant 1. If $b\ge1$, then $y=v=b u'+d v'> b x'\ge b^2 y$, impossible. If $b=0$, then $ad=1$ gives $a=d=1$, so $x'=x$ has positive character at the first cut and negative at the second, impossible. Each flag has exactly one cut on the chosen representative path by freeness. ∎

In particular the sum-of-two-squares point $p=n^2+s^2$ cannot absorb this parity: $\chi(n)=1$ there. This does **not** make the diagonal count odd; it is 20 at 193 including the cap, for example.

## 3. Where the anchor can reach

**Proposition 3 (PROVED).** Put $T=\lfloor p/q\rfloor$. The q-path sees precisely the positive-chamber flags
$$ (j,q,1,p-jq),\qquad 1\le j\le T,\quad\chi(j)=-1.$$
It also has the cap flag $(T+1,q,1,p-(T+1)q)$. Every short vertex is q or is joined to q by one crossing.

*Proof.* First $q<\sqrt p$: otherwise $T<q$ and $0<p-qT<q$, contradicting $\chi(p-qT)=\chi(-qT)=-1$. In particular q represents its orbit: $q^*,p-q^*<q$ individually would give a smaller negative. For $A=q$ the initial states have $x=j,y=1,u=q,v=p-jq$ up to $j=T$; after that both $u,v<q$ so no further mixed state occurs. At a mixed state $v\ne1$ since $p-jq=1$ would force $q\mid p-1$ and hence $\chi(q)=1$ by reciprocity (q is prime, by minimality). Thus $s=1<t$. The cap exists since $0<(T+1)q-p<q\le T$ has positive character and so $T+1$ has negative character.

For length two, $\min(A,A^*)\le\sqrt{p+1}$, so $q\min(A,A^*)<p$ by $q^2\le p-1$. At length three take $u<v$ after reversal ($u=v$ would divide p, impossible). Then $uA^*\equiv v\pmod p$, so $\chi(uv)=-1$, $v\ge q$. We have $u^2<p$ from $t\ge2,v\ge u+1$. For $v\ge q+1$, $qu<p$ gives $A=(p+u)/v<p/q$, supplying a q-edge. For $v=q$, $A=T+1$ and the cap supplies the edge. ∎

**Parity problem (open).** Select an $I$-stable set $M$ of flags. Take $J$ to pair consecutive selected flags at each vertex (order: path order in Lemma 1 on the minimum representative, then cap flags by increasing $r$), leaving the last one fixed if necessary. This gives a windmill if

1. the selected diagonal count is odd (e.g. select just $(q,q,1,p-q^2)$ among diagonals), and
2. every **long** vertex has even selected incidence.

Indeed $|M|\equiv|\mathrm{Fix}(I)|\equiv|\mathrm{Fix}(J)|\bmod2$ on the selected set, and (2) removes all noncertificate $J$-fixed points. One cannot delete diagonals without rechecking (2). Conversely **with arbitrary selection** this is precisely equivalent to existence of a short vertex: use the q diagonal alone if q is short, else add the two flags of one crossing from q to a short vertex (Proposition 3). This converse already uses the target; it is not a construction proving (2). In particular $j\le T$ in the q star still has to meet a moving congruence, e.g. $(-p\bmod j)\mid j+1$ for $\ell(j)\le3$. Allowing an entire path as well as a swap is not itself a way around B2.

## 4. First experiment (EVIDENCE)

Search over **arbitrary unions** of marked cells, with one bit per cell shared across primes. Use $n\le r$ to represent an $I$-orbit. For each of ten labels, impose one equation per long vertex (incidence sum 0 in $\mathbf F_2$) plus the diagonal sum 1 per prime. Thus this tests the existence of the two involutions above without presupposing which diagonal provides the parity. All labels include $[s=1],[n=r],[n=q],[t<0]$. The additional data are combinations of order comparisons, residues mod 4, divisibility of one entry plus 1 by another, left/right subtractive counts clipped at 3 and ranks of flags from both ends of each incident path (parities or clipped at 2). Exact tables: `labels` in the script. The run labels and ranks allow unbounded-step rules, not just affine menus.

No survivors: nine dictionaries fail on the seven requested primes. `rank+runs` survives even after 5569 and 9601 but fails with 24 more primes (post-selected from an inconsistent system; `EXTRA` in the script). This is a finite null for those rules, not a general obstruction. In particular it says nothing against combining reductions of different discriminants. One engine, assertions checking path counts against independent ceiling division and the orbit and anchor properties. Replay:

```sh
ulimit -v 900000; set -o pipefail
timeout 90 uv run --offline --no-project python -B scripts/z114_windmill_cuts.py | diff -u data/z114/windmill/cuts.txt -
```

RWINDMILL independently checked the move counts at every $A$ for primes $1\bmod8$ below 4000, and found no collision in 11,477 positive-chamber diagonals there. I also tested selecting by the **proper reduction cycle** in Lemma 2: the mark count in the cycle through $[1,0,-p]$ is 4, 11, 8 at 73, 193, 577. At 577 the two primitive cycles interchanged by swapping outer sizes with least triples $(3,-23,16),(3,-22,31)$ in §6 notation have 4 and 3 marks. Swapping the sizes interchanges $s<t$ and $t<s$, not two selected sets. Thus neither the principal-cycle count nor cancellation of paired cycles supplies the missing signature. Replay in §6.

## 5. A reflection fixing exactly Type II

**Lemma 4 (PROVED).** Take $G,a,b,c,k\ge1$, $G$ squarefree, $w\in\mathbf Z$ and
$$p=4(Gab+w^2)-k,\qquad a+b=ck,\qquad 4w^2<p.\tag{1}$$
On unordered $\{a,b\}$ the reflection $w\mapsto-w$ fixes just the unordered Type II solutions. In particular the cardinality of this entire set is **not** of known odd parity: at 193 there are two fixed points (finite check §6, consistent with the older parity tests of `WINDMILL.md` §3). Any parity argument must use a subfamily or different weights.

*Proof.* The set is finite since $k\le a+b$ and $4Gab-a-b\ge2Gab$. At $w=0$ multiply by $c$ to get the squarefree-normalised equation $4Gabc=a+b+pc$ of `Z62_PARITYF.md` Prop 1.2/Cor. 1.4. The denominators are $Gab,pGac,pGbc$. For uniqueness in this normalisation, the three p-stripped pair products divided by the remaining p-stripped denominator are $Ga^2,Gb^2,Gc^2$ in some order; $G$ and the three square roots are recovered uniquely, with $c$ singled out by the denominator not divisible by p. A common square in an unnormalised G moves to all three variables. There is no $a=b$ at $w=0$ for these primes (the equal-denominator test in that note, Lemma 1.1). ∎

Use **ordered** $a,b$ for incidence. Set
$$D=Ga^2,\quad L=Ga=\min\{l>0:D\mid l^2\},\quad M_k=(p+k)/4,\quad f=4Lc-1.$$
A flag $(k,D,w)$ exists exactly when
$$k=3\bmod 4,\quad w^2\equiv M_k+D\pmod{kL},\quad 4w^2<p.\tag{2}$$
Indeed $M_k+D-w^2=kLc$ and this determines $c\ge1$; $b=ck-a>0$ since $Gab=M_k-w^2>0$. Equivalently $kf+4w^2=p+4D$ with $f=-1\bmod4L$. Thus the same flag is marked on **both** simple forms
$$Q_K=[a,2w,-Gb],\qquad Q_D=[k,4w,-f]$$
of discriminants $4M_k$ and $4(p+4D)$. Reflection reverses both middle coefficients. A third pencil at $H=Gc^2$ comes from
$$f(4Gcb-1)+16Hw^2=1+4Hp.$$
At a central flag ($w=0$), $\chi(f)=-1$ by `notes/z84/GEOM_LATTICE.md` Thm 3(a), or directly since $p\equiv-4Ga^2\bmod f$ and $(G/f)=1$ by reciprocity. Therefore $\chi(k D)=-1$ by $kf\equiv4D\bmod p$ (none of $G,a,b,c$ is divisible by p). This necessary sign will be imposed in §7.

The full signed set is nonempty for a trivial reason: if $w$ is odd and $p-4w^2\ge5$, start with $a=1,b=2,k=3,c=1,G=(p-4w^2+3)/8$, then normalise. The question is whether such points can lead to a centre. Reflection on the *bipartite graph* of (2) fixes every vertex and interchanges parallel edges at $\pm w$. Hence the degree of each vertex modulo two is precisely its central incidence modulo two. **Connectivity by itself says nothing about this parity.**

## 6. Transport in actual reduction cycles

In triples $(u,z,v)$ for $[u,2z,-v]$ of invariant $m=uv+z^2$ the simple-form step is
$$R(u,z,v)=\begin{cases}(u+2z-v,z-v,v)&u+2z>v,\\(u,z+u,v-u-2z)&u+2z<v.\end{cases}$$
For positive nonsquare $m$ this is a permutation on $u,v>0$, $z\in\mathbf Z$: equality is excluded by $m=(u+z)^2$ there, and negating $z$ conjugates R to its inverse (direct substitution; `WINDMILL_REDUCTION.md` §1). First return to the marked part of a cycle is thus defined even when a single step loses the mark. Distinguish such returns from simply joining flags at a common $k$ or $D$.

**Example (PROVED by substitution).** At the (★)-zero 409 take the following path, in coordinates $(w,k,H,G,c,a,b)$:
$$ (1,3,51,51,1,1,2)\to(3,3,512,2,16,1,47)\to(-1,59,2,2,1,1,58)\to(0,59,4,1,2,1,117).$$
The successive transfers are $R^2$ on $Q_K$, $R^{12}$ on $Q_D$ with $D=2$, and $R$ on $Q_K$, changing the label held fixed. This is a path to a solution, not a rule picking the path.

**EVIDENCE.** The lateral step is useful here: starting at that seed the K,H-only closure reaches 17 absolute-$w$ states and no centre. This check joins states even if **some** allocations $u=e a,v=(G/e)b$ at K, or $u=e f,v=(G/e)(4Gcb-1)$ at H (respectively $z=w,4Gcw$, $e\mid G$) lie on a common cycle. Allow either sign and swapping $u,v$, and overconnect all forms if the invariant is square. This statement concerns precisely this closure. Coverage: `scripts/z114_windmill_pencils.py`, one engine. It takes $a\le b$ and tries all $b\le (p-4w^2+a)/(4a-1)$, $a\le\sqrt{p-4w^2}$; then at most one $G$ is possible by $0<k\le a+b$. For numerator $m=8$ replace 4 by 8 in (1), including the shift, and use the analogous bounds.

|Screen for the shifted construction|Check|
|---|---|
|F1|At odd squares no $w=0$ by Type II T1 (`Z62_PARITYF.md` Prop. 2.4); at $73^2$ there are nevertheless 350 absolute-$w$ states. The sign and field hypotheses of §7 do not transfer.|
|F2|At 8/131 and 8/241 there are 2 and 6 absolute-$w$ states respectively but no centre. Also $kf+8w^2=p+8D$ has no integral middle slot $2\sqrt8 w$ for the unscaled $Q_D$ at $w\ne0$. Graph reachability is not a 4-specific positivity mechanism.|
|F3|4545 has 476 absolute-$w$ states and no centre. A signed shifted point at a composite is not a certificate.|
|F4|The target is full Type II, not (★); the panel has centres including 6 at 409 and 2 at 3361. No threshold or large-zero inference from this panel.|

```sh
ulimit -v 900000; set -o pipefail
timeout 60 uv run --offline --no-project python -B scripts/z114_windmill_pencils.py | diff -u data/z114/windmill/pencils.txt -
```

## 7. Getting both reflections, but not their marked centre

**Proposition 5 (PROVED rel. Dirichlet GRH; Lean-checked, unrefereed per `notes/z84/LIT_SCOUT.md` §2; deduction not formalised).** Fix $0<\epsilon<1/6$ and a sufficiently large prime $p=1\bmod24$. No numerical onset claimed. For **every** $k=3\bmod4$, $1\le k\le p^{1/6-\epsilon}$, there is a prime $d$ and a flag $(k,d,w)$ with $\chi(kd)=-1$, $w\ne0$, for which both forms are carried to their reflections by integral shears through diagonal forms, yet neither diagonal is marked with those labels. More precisely $k\mid w$, and writing $T^j(X,Y)=(X+jY,Y)$,
$$ Q_K=[1,0,-M_k]\circ T^w,\qquad Q_D=[k,0,-(p+4d)/k]\circ T^{2w/k}.$$
The unmarked factor $(p+4d)/k$ is $3\bmod4$ and negative under $\chi$. So even the two simultaneous symmetries with this sign and these integral midpoints do not suffice. The shear formulas apply also at square discriminants without asserting closed cycles there.

*Prime input.* For use here and below, take a set of unit classes of relative density $\rho$ modulo $Q$, with at most three further prescribed quadratic character signs of moduli $p^{O(1)}$, simultaneously feasible **on each** selected class. At scale $X=p^{O(1)}$, also $Q=p^{O(1)}$, the smoothed log-weighted prime count on $(X/2,X)$ is
$$\ge c\rho X-O(\sqrt{\varphi(Q)\rho X}\log^2 p)$$
for a fixed smooth nonnegative nonzero bump. Indeed use the usual Dirichlet explicit formula under GRH (as in `notes/z86/WILD.md` §2.2, with general characters: nonprincipal sums $O(\sqrt X\log^2 p)$ by the rapidly decreasing Mellin transform and the standard zero count, removing prime powers and conductor primes; the principal term is the integral times $X$). On the common unit group the supported density is $\ge\rho/8$ by the coset hypothesis. The sum of absolute Fourier coefficients is at most $\sqrt{\varphi(Q)\rho}$ by Parseval and Cauchy, since multiplying by each quadratic sign indicator costs at most one. This argument also allows imprimitive or redundant signs.

*Proof of Proposition 5.* Use $d=-M_k\bmod k$, $d=-1\bmod8$, $(M_k/d)=1$, $\chi(d)=-\chi(k)$. These are compatible: $M_k$ is coprime to $k p$, and setting $d=-1$ at every odd prime dividing $M_k$ ensures the required sign by reciprocity; the p component is free. The first two congruences give one unit class modulo $8k$. Apply the prime input at $X=k^2 p^\epsilon$. Then $kd<\sqrt p/2$, and $d\nmid M_k$. Take $0<w<kd$ with $w=0\bmod k$, $w^2=M_k\bmod d$. This is (2) with $L=d$, since $M_k+d=0\bmod k$. The formulas now follow by expansion; the two shear paths stay simple since $w^2<M_k$ and $4w^2<p+4d$. At $w=0$ the same labels would require $d\mid M_k$, equivalently the congruence $(p+4d)/k=-1\bmod4d$ given $k\mid p+4d$. It fails. The sign follows from $k((p+4d)/k)\equiv4d\bmod p$. ∎

**Proposition 6 (PROVED rel. the same input).** Fix $0<\epsilon<1/4$. For each sufficiently large prime $p=1\bmod24$, keep **only** edges of (2) with $w\ne0$ and $\chi(kD)=-1$. For each $s=\pm1$, the vertices
$$ k\le p^{1/4-\epsilon},\ \chi(k)=s,\ k=3\bmod4;\qquad L\le p^{1/4-\epsilon},\ \chi(D)=-s$$
lie within distance three of a common row $r_s$ ($r_+=3$). The paths are in the full incidence graph on the retained edges, **not** necessarily in the same proper reduction cycles. This is a supply of changes of label at the prescribed prime, entirely off the fixed locus.

*Proof.* Choose $r_-$ a prime $3\bmod4$ of negative sign $\ll\log^6 p$ by the prime input. For row $k$ seek a common column prime $d$ with $\chi(d)=-s$. For $j=k,r_s$ we want $(M_j/d)=1$ and $M_j+d$ square modulo $j$. For any fixed $\eta>0$ the following gives $d\le k p^\eta$. Take $Q=8\operatorname{lcm}(k,r_s)$, $d=-1\bmod8$. For each $l^e$ exactly dividing its odd part, use $j$ with the larger valuation. The required residues for the other row agree at their common precision. Require
$$ (d/l)=(-1/l),\qquad d+M_j\text{ square modulo }l^e.$$
This costs at most a constant factor at each prime. Indeed for $l\ge7$ use $d=t^2-M_j\bmod l$ with $t,d$ nonzero and the indicated sign; $\sum_{t\bmod l}(\frac{t^2-M_j}{l})=-1$ (count a difference of squares equal to the nonzero $M_j$), so there are at least $(l-5)/2$ usable t, two per residue, and unit roots lift. At 3 and 5 if a unit root is unavailable, $d=-M_j$ has the required sign (at 3 use $p=1\bmod3$; at 5 a nonsquare $M_j$ allows a unit root). Prescribe $d\equiv l^2-M_j\bmod l^{\min(e,3)}$, which lifts by removing $l^2$ when $e>2$.

The resulting density is $p^{-o(1)}$ or larger by the elementary maximal order bound on $\omega(Q)$. All additional signs are feasible on each such class: for primes $l\mid Q$ reciprocity gives $(l/d)=1$; for other odd primes dividing either $M_j$ we may prescribe $d=-1\bmod l$ to show compatibility (not added to $Q$). Again $p$ is free. Use the prime input at $X=k p^\eta$. CRT now gives a nonzero solution of (2) for each row with $0<w<jd$, using the root modulo d and the root modulo j. With $\eta$ small compared with $\epsilon$, these are inside the height bound, even for rows up to $p^{1/4-\epsilon/2}$.

Finally for a given column $D=Ga^2$ choose a row prime $k\le L p^\eta$ of sign $s$, $k\equiv4-p\bmod32$, with $(\frac{p+4D}{k})=1$, and $M_k$ square modulo $L$. For this last condition impose a nonzero square $p+k\bmod l$ at each odd $l\mid L$, avoiding $k=0\bmod l$. This costs a constant factor for $l\ge5$. At 3 if necessary use $k\equiv36-p\bmod27$, so $M_k\equiv9\bmod27$; at 2 the chosen class gives $M_k=1\bmod8$. The modulus is $O(L)$ with density at least $p^{-o(1)}$. The other two signs are compatible: $p+4D$ is odd and coprime to $pL$, and the positive symbol can be imposed even if it is a square (for compatibility take k a square at all its odd prime factors and use $p+4D=1\bmod4$). Use the prime input at $X=L p^\eta$. Again CRT modulo $Lk$ gives (2) with a nonzero root modulo k, $0<w<Lk$, in range. This row is in the extended range just proved, giving the third step. ∎

**Gap.** These graph and reflection statements are deliberately proved for pairs away from $w=0$. They give no odd degree. At $w=0$ the needed arithmetic changes from two square conditions to the single *zero* class $kL\mid M_k+D$; even the shears of Proposition 5 pass through unmarked centres. No marked fixed point at an arbitrary prime follows.
