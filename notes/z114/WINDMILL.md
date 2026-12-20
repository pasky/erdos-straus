Result: The two modular root involutions have odd sources and a free opposite side, but alternating lifts from nonexits at x≤√p escape without any Type II exit; even the enlarged root-preserving graph confines exits to one K vertex per component (§9).            Label: PROVED (elementary)
Scope: For this precise pair of involutions at x>√p, Corollary 9 confines S-fixed starts to a subfamily of (★) and López’s a=1/b=1 line (first exit immediate or on the first turn), empty at several test primes. For the larger graph of all root-preserving transfers, exits in a component are confined to its unique root K vertex (§9.3). Not a no-go for parity proofs. §§1–8: localisation and transport only (short-path decoder rel. `DEDEKIND_ES.md` §4; §8 rel. Lean-checked Dirichlet GRH, unrefereed). No proof of ES.
Review: live cross-model RWINDMILL (Claude Opus) R3 on §§1–4 at `52a8a8089`, R7 on §§4–6 at `f509e5ac2`, R11 on §§7–8 at `420b986c4` ACCEPT-WITH-FIXES (outline-checked GRH input for Theorem 6); replays and independent checks noted below. R14 on §9 through Theorem 8 at `d7b1ec83e`, R15 on Corollary 9 at `befbaf200`, R17 on §9.3 at `f957c306b`, R18 on §9.4 at `d7dbaaae9` (report `d939ef145`) ACCEPT-WITH-FIXES. Fixes incorporated.
Triage: BARRIER-SCOPED (§§9.1–9.2); NULL (§§1–8, §9.3 classification, §9.4 finite examples)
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
At our primes, on unordered $\{a,b\}$ the reflection $w\mapsto-w$ fixes just the unordered Type II solutions in the normalisation of `Z62_PARITYF.md`. In particular the cardinality of this entire set is **not** of known odd parity: at 193 there are two fixed points (finite check §6, consistent with the older parity tests of `WINDMILL.md` §3). Any parity argument must use a subfamily or different weights.

*Proof.* The set is finite since $k\le a+b$ and $4Gab-a-b\ge2Gab$. At $w=0$ multiply by $c$ to get the squarefree-normalised equation $4Gabc=a+b+pc$ of `Z62_PARITYF.md` Prop 1.2/Cor. 1.4. The denominators are $Gab,pGac,pGbc$. For uniqueness in this normalisation, the three p-stripped pair products divided by the remaining p-stripped denominator are $Ga^2,Gb^2,Gc^2$ in some order; $G$ and the three square roots are recovered uniquely, with $c$ singled out by the denominator not divisible by p. A common square in an unnormalised G moves to all three variables. There is no $a=b$ at $w=0$ for these primes (the equal-denominator test in that note, Lemma 1.1). ∎

Use **ordered** $a,b$ for incidence. Set
$$D=Ga^2,\quad L=Ga=\min\{l>0:D\mid l^2\},\quad M_k=(p+k)/4,\quad f=4Lc-1.$$
A flag $(k,D,w)$ exists exactly when
$$k=3\bmod 4,\quad w^2\equiv M_k+D\pmod{kL},\quad 4w^2<p.\tag{2}$$
Indeed $M_k+D-w^2=kLc$ and this determines $c\ge1$; $b=ck-a>0$ since $Gab=M_k-w^2>0$. Equivalently $kf+4w^2=p+4D$ with $f=-1\bmod4L$. Thus the same flag is marked on **both** simple forms
$$Q_K=[a,2w,-Gb],\qquad Q_D=[k,4w,-f]$$
of discriminants $4M_k$ and $4(p+4D)$. Reflection reverses both middle coefficients. A third pencil at $H=Gc^2$ comes from
$$f(4Gcb-1)+16Hw^2=1+4Hp.$$
At a central flag ($w=0$), $\chi(f)=-1$ by `notes/z84/GEOM_LATTICE.md` Thm 3(a), or directly since $p\equiv-4Ga^2\bmod f$ and $(G/f)=1$ by reciprocity. Therefore $\chi(k D)=-1$ by $kf\equiv4D\bmod p$ (none of $G,a,b,c$ is divisible by p). In §7 we distinguish the sign-restricted variant from the full state space.

The full signed set is nonempty for a trivial reason: if $w$ is odd and $p-4w^2\ge5$, start with $a=1,b=2,k=3,c=1,G=(p-4w^2+3)/8$, then normalise. The question is whether such points can lead to a centre. Reflection on the *bipartite graph* of (2) fixes every vertex and interchanges parallel edges at $\pm w$. Hence the degree of each vertex modulo two is precisely its central incidence modulo two. **Connectivity by itself says nothing about this parity** (compare the reachability distinction at (J)82). In §7 we change both the set and the first involution.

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
|F1|At odd squares no $w=0$ by Type II T1 (`Z62_PARITYF.md` Prop. 2.4); at $73^2$ there are nevertheless 350 absolute-$w$ states. The sign restriction discussed in §7 does not transfer.|
|F2|At 8/131 and 8/241 there are 2 and 6 absolute-$w$ states respectively but no centre. Also $kf+8w^2=p+8D$ has no integral middle slot $2\sqrt8 w$ for the unscaled $Q_D$ at $w\ne0$. Graph reachability is not a 4-specific positivity mechanism.|
|F3|4545 has 476 absolute-$w$ states and no centre. The prime bijection does not apply to composites: at 105 there are two centres in (1), not the raw count of decompositions with two denominators divisible by 105.|
|F4|The target is full Type II, not (★); the panel has centres including 6 at 409 and 2 at 3361. No threshold or large-zero inference from this panel.|

```sh
ulimit -v 900000; set -o pipefail
timeout 60 uv run --offline --no-project python -B scripts/z114_windmill_pencils.py | diff -u data/z114/windmill/pencils.txt -
```

RWINDMILL replayed §6; independent residual-factorisation counts at all ten primes match the $w=0$ column.

## 7. An odd source and two matchings

**Proposition 5 (PROVED).** Let $p\ge73$ be prime, $p=1\bmod24$. Form $\mathcal X$ from (1) with $w\ge0$, **ordered** $a,b$. Keep all states with $a\ne b$ and only the following one with $a=b$. Take $w_0\in\{1,2,4\}$ with $w_0^2\equiv M_3\bmod9$. Use
$$ k=3,\quad a=b=3,\quad c=2,\quad G=(M_3-w_0^2)/9,\quad w=w_0,$$
then normalise. The three squares give exactly the three possibilities $1,4,7$ since $M_3=1\bmod3$. Also $M_3>16$. Thus $S:a\leftrightarrow b$ has exactly one fixed point, the **anchor**, and $|\mathcal X|$ is odd. This is a selection of one diagonal, not an assertion that the full set of diagonals has odd size. By Lemma 4 we keep every centre ($w=0$).

Contract the $S$-pairs, retaining the single anchor. On these vertices permit the following **reversible** steps. A presentation may undo normalisation, i.e. divide $a,b,c$ by any common divisor $j$ and multiply $G$ by $j^2$. Renormalisation of a presentation gives the original vertex. Use either order of the endpoints.

* **Shear.** With $e\mid G$ mark $[x,2w,-(G/e)b]$, $x=ea$. At the same $k,x$ join any two vertices with $w'=w\bmod x$. The forms differ by $T^{(w'-w)/x}$, $T^i(X,Y)=(X+iY,Y)$, because both have determinant $-M_k$. This includes reassigning the allocation at an identical form. It is defined even for square $M_k$.
* **Refactor.** At the same $D,w$ replace $k$ by a divisor $m$ of $f$ with $m=k\bmod4L$. Replace $f$ by $kf/m$, still $-1\bmod4L$ (since $m$ is a unit), and use (2). The reverse step exchanges $m$ for $k$. This is NOT a proper class assertion.
* **Optional reduction.** Allow common reduction cycles at K, H as in §6, or at D via $[k,4w,-f]$, with either sign of $w$, using only nonsquare invariants. Use normalised presentations for these additional moves. These are not needed in Theorem 6.

Let $v_0,\ldots,v_r$ be a simple path from the anchor to a centre. Label the two copies of each $v_i$ for $i>0$ by 0 (increasing order) and 1 (decreasing); the anchor has just copy 0. Pair the anchor with $(v_1,0)$ and each $(v_i,1)$ for $1\le i<r$ with $(v_{i+1},0)$. Fix $(v_r,1)$ and use $S$ everywhere else. This is an involution $J$ with **exactly one** fixed point and it is Type II. Conversely any involution supported on transfers or $S$-pairs, with fixed points only at centres, needs a centre in the anchor component: that component has odd size before contraction. ∎

**Construction from a found exit (tautological, not evidence for a rule).** `scripts/z114_windmill_anchor.py` builds $S,J$ on the requested primes and 5569, 9601, 21841. It uses breadth-first search, limiting optional H moves to $H\le250$, checks both involution laws and the fixed sets on **all** retained ordered points, and checks each exit in rational arithmetic. The paths in `data/z114/windmill/anchor.txt` need two or three transfers. This first finds a centre and **then** constructs $J$. There is no rule here guaranteeing an exit. At 409 the exit is $(117,818,95706)$, at 3361 it is $(841,974690,28266010)$. One engine. The unselected transfer graph itself does **not** give a handshake proof. Counting one edge per common $(k,x,w\bmod x)$ shear key and per refactor key $(D,w,\{k,m\})$ between distinct contracted vertices, the other odd-degree noncentres at 409, 577, 2521, 3361 number 21, 31, 119, 161 respectively. A path chooses only some edges; it has to find a centre, not just traverse this graph.

```sh
ulimit -v 900000; set -o pipefail
timeout 60 uv run --offline --no-project python -B scripts/z114_windmill_anchor.py | diff -u data/z114/windmill/anchor.txt -
```

**F1 lemma (PROVED).** For every odd square $n\ge73$ with $n=1\bmod24$, $\mathcal X(n)$ has odd size and **no** involution with all fixed points at centres. The construction of the single diagonal uses only $M_3>16$ and $M_3=1\bmod3$, hence applies verbatim; by `Z62_PARITYF.md` Prop. 2.4(iii) there are no centres. Thus a forcing rule here, or the proof of its validity, must use a further prime-specific input. ∎

**Sign refinement (PROVED as a construction only).** One can exclude squares already at the source without losing a single Type II centre. Replace $w^2$ by $B w^2$ throughout (1) including the bound. Admit $B=(u+3)/4$ for $0<u\le p-72$, $u=p\bmod72$, $\chi(u)=-1$. Keep only marks with $\chi(kG)=-1$, which all centres satisfy by §5; identify centres across the charts. Use as sole diagonal the least-$u$ chart with $w=1,k=3,a=b=3,c=2,G=(p-u)/36$ before normalisation. Its sign is correct since $\chi(-3)=1$. This chart exists for $p>72^2$: take $u=p-72q$ by §3. The involution $S$ still has just this one fixed point, whereas the sign-restricted space is empty at odd squares by Jacobi. No second involution follows. Theorem 6 below concerns the original **unrestricted** space only.

**Other screens.** At 4545 there is not even this $k=3$ diagonal ($M_3=1137=3\bmod9$ is not a square modulo 9); see §6 for composite scope. The numerator-8 analogue would need $k\equiv-p\bmod8$, so the $k=3$ source does not apply at 131 or 241. The exit rule permits full Type II including the (★)-zero and restricted-zero cases.

## 8. Uniform transport from the anchor

**Theorem 6 (PROVED rel. Dirichlet GRH; Lean-checked, unrefereed per `notes/z84/LIT_SCOUT.md` §2; deduction not formalised).** Fix $0<\epsilon<1/8$. At every sufficiently large prime $p=1\bmod24$ the anchor reaches **every** retained state with
$$ k\le p^{1/8-\epsilon},\qquad \min(a,b) k^2\le p^{1/2-\epsilon} \tag{3}$$
by at most seven shear or refactor steps, without touching $w=0$ at any intermediate vertex. Here a,b may be in any permitted presentation. No numerical onset claimed. In particular any Type II solution in (3) supplies a path-supported $J$ of Proposition 5, not just an isolated centre in an unrelated component.

*Prime input.* For use here and below, take a set of unit classes of relative density $\rho$ modulo $Q$, with at most three further prescribed quadratic character signs of moduli $p^{O(1)}$, simultaneously feasible **on each** selected class. At scale $X=p^{O(1)}$, also $Q=p^{O(1)}$, the smoothed log-weighted prime count on $(X/2,X)$ is
$$\ge c\rho X-O(\sqrt{\varphi(Q)\rho X}\log^2 p)$$
for a fixed smooth nonnegative nonzero bump. Indeed use the usual Dirichlet explicit formula under GRH (as in `notes/z86/WILD.md` §2.2, with general characters: nonprincipal sums $O(\sqrt X\log^2 p)$ by the rapidly decreasing Mellin transform and the standard zero count, removing prime powers and conductor primes; the principal term is the integral times $X$). On the common unit group the supported density is $\ge\rho/8$ by the coset hypothesis. The sum of absolute Fourier coefficients is at most $\sqrt{\varphi(Q)\rho}$ by Parseval and Cauchy, since multiplying by each quadratic sign indicator costs at most one. This argument also allows imprimitive or redundant signs.

*Proof of Theorem 6.* The shear relation is intentionally permissive: at fixed $k$ all vertices admitting $a=1$ are one shear apart, by $x=1$. Below, such a vertex will always admit $b>1$ and so is retained. The prime input will be used with $\eta=\epsilon/4$ at scales $X$ for which $\rho X/(\varphi(Q)\log^4 p)\to\infty$. In all uses the number of primes supplied dominates $\log p$, so we may avoid prime factors of a bounded number of positive integers $\le p^{O(1)}$.

1. **Enter row 3.** Choose $v=1$ or 5 with $v=w_0\bmod3$. Then $6\mid M_3-v^2$ since $M_3=1\bmod6$. The usual $a=1,b=2$ state at $v$ admits $x=3$ via $e=3\mid (M_3-v^2)/2$. One shear from the anchor ($a=3,e=1$ before normalisation) gets there.
2. **Bridge from row 3 to the requested row k.** Choose an odd prime $d\in(X/2,X)$ at $X=k p^\eta$ such that $d\nmid k(p+8)$, $(M_k/d)=1$, and $M_k+d$ is square modulo $k$. Indeed take $Q=k$. At primes $l\ge5$ of $k$ require $M_k+d$ a nonzero square mod $l$, omitting $d=0$; this permits at least $(l-3)/2$ classes and roots lift. At $3^e\parallel k$ prescribe $d=9-M_k\bmod 3^{\min(e,3)}$; it lifts since the quotient after removing 9 is $1\bmod3$ when $e>2$. Thus $\rho\ge p^{-o(1)}$ by the elementary bound $\omega(k)=o(\log p)$. The quadratic sign is feasible in each class since $(4M_k,k)=1$.

   Now choose a prime $m\in(X/2,X)$ at $X=d^2 p^\eta$ with
   $$m=k\bmod4d,\quad m=3\bmod8,\qquad ((p+4d)/m)=((p+8)/m)=1$$
   (the last two are Legendre symbols). This is one unit class mod $8d$; both signs are simultaneously feasible since both numerators are $1\bmod4$ and coprime to $8d$, so one can take $m=1$ at all their odd prime factors for compatibility. In particular $m>d>k$ for large p.

   Rows $k,m$ admit a **common shift** $0<w_1<kmd$ at $D=d$ ($a=1,G=d$). In (2) the two requirements agree modulo $d$ since $m=k\bmod4d$, and have roots there by $(M_k/d)=1$. Modulo k the square condition was imposed, modulo m it follows from $((p+4d)/m)=1$. Apply CRT; the root mod d is nonzero. Likewise rows $3,m$ have a common $0<w_2<6m$ at $D=2$. Here $M_3+2=3\bmod6$, the two parity requirements agree since $m=3\bmod8$, and the remaining square condition follows from $((p+8)/m)=1$. The shifts obey $4w_i^2<p$ since $kmd\le k^4 p^{4\eta}=o(\sqrt p)$. In each pair the rows are coprime and both divide the same $p+4D-4w_i^2$, so the change of row really is a refactor. Thus after step 1 use: shear to $(3,2,w_2)$, refactor to $(m,2,w_2)$, shear to $(m,d,w_1)$, refactor to $(k,d,w_1)$.
3. **Enter the desired allocation.** Take the smaller endpoint $a$ of the target state. Choose a prime $s$ at scale $X=k^2p^\eta$ with $s=-1\bmod k$, $(M_k/s)=1$, $s\nmid a$. As in step 2 this is compatible. CRT gives $0<y<as$ with $y=w\bmod a$ and $y^2=M_k\bmod s$. Here $as=o(\sqrt p)$ by (3). The state $a'=1,b'=s,G'=(M_k-y^2)/s,c'=(1+s)/k$ admits $x=a$ because $a\mid M_k-w^2$ implies $a\mid G'$. Reach this state by one shear with $x=1$; now take $x=a$ and shear to the target.

Delete any repetitions to obtain a simple path. No intermediate state requires a central flag, or another diagonal. This proves the theorem. ∎

**Remaining gap.** Odd size comes cheaply from selecting one diagonal. No uniform exit involution is known, and (3) has not been shown to contain **any** centre. Even simultaneous integral midpoints of both marked orbits do not pay: at $p=409$, $(k,D,w)=(3,47,3)$ has $a=1,b=2,c=1$, $Q_K=[1,0,-103]\circ T^3$, $Q_D=[3,0,-199]\circ T^2$; at zero (2) would require $141\mid150$. This example has $\chi(3\cdot47)=-1$ by reciprocity ($409=33\bmod47$ and $(33/47)=-1$). The issue is the simultaneous **mark**, not the existence of individual symmetry axes.

## 9. Two local involutions with a genuine parity imbalance

Here we start afresh at the **unshifted** factorisation of §5. We will not select an arbitrary single diagonal. At each row take *all* divisors of a square and *all* pairs of modular roots. There are natural inverse maps on opposite sides. The obstruction to making this a Zagier proof is not just that one does not know how far a lift may travel: a convexity inequality forces every alternating lift from the indicated nonexits to leave every finite box if continued.

### 9.1 The odd and even rows

Let $p=1\bmod24$ be prime. Use labels $t\equiv3\bmod4$ prime to $p$, $t>0$. There are two copies:

|side|label|$N$|
|---|---|---|
|X|$x$|$C=(x+1)/4$|
|K|$k$|$M=(p+k)/4$|

**Proposition 7 (PROVED).** On each row take
$$\mathcal R_t=\{(g,[b]):g\mid N^2,\quad 4g b^2=-p\bmod t\},\qquad [b]=\{\pm b\}\bmod t.$$
Apply
$$ (g,[b])\longmapsto (N^2/g,[(g/N)b]). \tag{4}$$
On K this involution $T$ is free. On X the involution $S$ gives an odd total precisely for a prime power $x$ with $\chi(x)=-1$. In particular such an X row always exists (e.g. by Dirichlet in an appropriate unit class mod $4p$); no uniform parity of an initial interval of rows is asserted.

*Proof.* $N$ and the roots are units modulo $t$, and (4) preserves $g b^2\bmod t$ and squares to the identity. Fixed points occur precisely at $g=N$. On K they require $b^2=-1\bmod k$, impossible since some prime factor is $3\bmod4$. On X they require $b^2=-p\bmod x$. The number of root pairs is zero or $2^{\omega(x)-1}$ by lifting and CRT, and at a prime power $x=l^e\equiv3\bmod4$ the test is $(-p/l)=-\chi(l)=-\chi(x)$ by reciprocity. ∎

### 9.2 Lifts, exits and the convexity obstruction

A lift is an actual edge between X and K with positive integers $g,b$ such that
$$xk=p+4g b^2,\qquad g\mid C^2 \quad(\Leftrightarrow g\mid M^2).\tag{5}$$
Indeed $M=k C-g b^2$, and $k$ is coprime to $g b$ by the row hypotheses. A **turn** uses (4) at one end and takes **any** positive representative $b'$ of its new root pair giving another edge (5) there. Either side can have repetitions of a root pair among many lifts. Local parity alone is not a count of the edges.

**Exit criterion (PROVED).** Write $D=g b^2$. The exit condition is
$$D\mid C^2\quad\Leftrightarrow\quad D\mid M^2.\tag{6}$$
It gives exactly the ordered central flags of §5 after forgetting the split of $D$ (here $x=f$). Indeed $L\mid M$ iff $D\mid M^2$, and $k\mid M+D$ since $M+D=k C$. As $(k,M)=1$, this is precisely (2) at zero. Conversely any such centre provides the lift $g=D,b=1$, and $p\nmid xk$ by §5. Every exit satisfies $k\le (p+4)/3$: in the variables of (1), $k\le a+b\le ab+1\le M+1$. In (5) **every** $b=1$ is an exit; we allow (6) even for $b>1$.

**Theorem 8 (PROVED).** Start with *any nonexit edge* (5) at $x_0\le\sqrt p$. Alternate K and X turns beginning with K. Whatever representatives are taken, no subsequent edge can be an exit. The successive heights
$$ x_0,\quad p+k_0-1,\quad x_1,\quad p+k_1-1,\quad x_2,\ldots$$
are strictly increasing. Thus a finite set of lifts containing such a starting edge cannot support these alternating reflections on every nonexit with interruptions only at exits. This includes a single S-fixed source at such an X row unless it starts at an exit.

*Proof.* At a K turn between $(x,k,g,b)$ and $(x',k,g',b')$, we have $g g'=M^2$, $b b'=\pm1\bmod k$. If the incoming edge is a nonexit then $b>1$, so $b b'\ge k-1$. Hence
$$\sqrt{x x'}\ \ge\ \frac{p+(p+k)b b'}{k}\ \ge\ p+k-1.\tag{7}$$
The first inequality is $(p+u)(p+v)\ge (p+\sqrt{uv})^2$. Likewise at an X turn we have $g g'=C^2$, $b b'=\pm p\bmod x$ by (4). A lift has $p\nmid b$, so $b b'\ne p$. Thus $b b'\ge x-p$ (automatic if $x\le p$), giving
$$\sqrt{k k'}\ \ge\ \frac{p+(x+1)b b'}x\ \ge\ x+1-p.\tag{8}$$
In particular the heights are convex by AM–GM, so a strict increase persists as long as these estimates apply.

At the **first** K turn, the outgoing edge cannot be an exit: $g'b'^2\mid M^2$ would give $b'^2\mid g$, whence
$$ k_0-1\le b b'\le\sqrt g\, b\le k_0/4$$
by $x_0 k_0=p+4g b^2\ge4\sqrt{pg}\,b$. This is impossible. By (7), $x_1\ge (p+k_0-1)^2/x_0>p^{3/2}$. Explicitly put $h=p-1$, $\kappa_i=k_i+h$. Whenever $x_i>\kappa_{i-1}$, the X turn gives $k_i\ge (x_i-h)^2/k_{i-1}>x_i-h$ by (8), hence $\kappa_i>x_i$. At $i=1$ already $k_1>p^{3/2}-h>(p+4)/3$. At the next K turn $k_i$ stays unchanged, and (7) gives $x_{i+1}\ge\kappa_i^2/x_i>\kappa_i$. This inductively excludes all later exits. This proves both assertions even for a path stopping for lack of lifts. ∎

**Corollary 9 (PROVED, all S-fixed sources).** Start at any lift of a fixed point of $S$, now with **no** upper bound on $x$. An exit along the alternating path can first occur only in one of these two ways:

1. On the initial edge, with $b^2\mid C$, giving (★).
2. On the very first K turn, with $b'^2\mid C$, giving the $a=1$ or $b=1$ line of `Z60_LOPEZ.md` (in a possibly unnormalised presentation).

*Proof.* Here $g=C$. Set $t=(p+b^2)/x$; (5) gives $k=t+b^2$, $M=t C$. Also $t\ge2$ since $x=3\bmod4$ cannot equal $p+b^2$. Thus $p+k-1=t(x+1)-1>2x$. Unless the first edge is an exit, (7) gives $x_1>2(p+k-1)>2p$. If the new edge is not an exit either, (8) and the induction of Theorem 8 force $k_1>p$ and exclude all later exits.

The initial exit condition (6) is exactly $b^2\mid C$. With capital $A,B$ denoting the endpoints in (1), take $G=C/b^2$, $A=b^2,B=t,c=1$. At the first turn $g'=M^2/C$, so $g'b'^2\mid M^2$ iff $b'^2\mid C$. Then use $G=C/b'^2$, $A=t b'^2,B=1$ and $c=(A+1)/k$, integral since $t=-b^2\bmod k$ and $b b'=\pm1\bmod k$. Both are central presentations before normalisation. ∎

**What breaks.** Residue classes at X have a genuine arithmetic odd source; those at K really are paired. But the turns cannot be put together into a windmill that finds a new exit after the first turn from any such source. This does not exclude nonfixed starting edges above $\sqrt p$, transfers not related by (4), or breaks unrelated to (6). The two turns also preserve the squarefree part $G$ of $g$. Any attempted repair that still preserves $G$ needs a source whose $G$ occurs at a centre. For instance at 193 the only odd X row up to $\sqrt p$ is $x=11$, with *all* $g\mid9$ giving $G\in\{1,3\}$, but the only exit classes are $G\in\{2,5\}$.

**Screens / finite verification (EVIDENCE).** For square inputs the prime-power X rows cannot supply this oddness by Jacobi. The local identities and convexity can also be used for composite inputs if both labels are required to be units, but have no forcing implication there either; the prime solution bijection does not transfer (§6). The factor 4 sets both residues $x,k=3\bmod4$; the analogous 8 construction requires $x=-1,k=-p\bmod8$. Thus at 131 the K obstruction to roots of $-1$ is no longer automatic, and at 241 the imbalance can still occur without forcing an exit (cf. §6). There is no restriction to (★) or the other restricted-zero slices. `scripts/z114_windmill_roots.py` checks (4) on all rows through $\sqrt p$ in the panel. Taking the least positive representatives first on X, then on K, all 8, 5, 30, 31 nonexits respectively at 409, 577, 2521, 3361 leave that box on the first turn. Directly enumerating $D\mid M^2$, $k\mid M+D$ at $M\le(p+1)/3$ checks the full ordered exit counts by $G$ against twice the unordered §6 counts. One implementation with two enumerations. RWINDMILL replayed the initial panel and independently checked (7) and the first-turn obstruction on a bounded panel of 8,210,400 lifts at primes $1\bmod24$ below 1500.

The script also tests **all** S-fixed starts for Corollary 9: $b^2<k\le(p+4)/3$, $x\mid p+b^2$, then test $b^2\mid C$ or $b'^2\mid C$ and $b b'=\pm1\bmod k$. Neither kind is present at 73, 193, 409, 577, 2521, 3361, 5569, 9601. The second kind is real: at 3001 take $x=431,C=108,b=4,t=7,k=23,b'=6$. Then $16\nmid108$ but $36\mid108$ and $4\cdot6=1\bmod23$.

```sh
ulimit -v 900000; set -o pipefail
timeout 60 uv run --offline --no-project python -B scripts/z114_windmill_roots.py | diff -u data/z114/windmill/roots.txt -
```

### 9.3 What if one transfers square factors individually?

**Theorem 10 (PROVED, elementary).** Allow *all* integral shifts preserving the scaled root up to sign modulo the retained label, not just (4), and no height restriction. For fixed squarefree $G$ prime to $p$, the resulting graph described below is a forest. Each component has exactly one edge reduced at both ends. **Every Type II exit in that component is incident at the K endpoint of this edge.** If the root K label exceeds $\sqrt p$, the component has either zero or precisely two ordered exits; in the latter case the reduced edge is itself an exit.

*Graph.* Take all positive $x,k,W$ satisfying
$$ x k = p+4G W^2,\qquad x,k=3\bmod4,\qquad G\mid C\quad(\Leftrightarrow G\mid M). \tag{9}$$
Join $(\mathrm X,x,[W]_x)$ and $(\mathrm K,k,[W]_k)$, with brackets denoting a residue up to a single overall sign. Use only incident vertices. We even allow $x,k$ divisible by $p$ here: neither can have a common factor with $G$, which proves the equivalence via $M=k C-G W^2$. The exit mark is $G W\mid C$. With $g=G u^2$ in (5), take $W=u b$. Then $G\mid C$ and (6) is the stated mark since $G$ is squarefree. At either turn $u'=N/(G u)$ and $u'b'=\pm u b\bmod t$ by (4). Thus even arbitrary walks of those turns stay in a component of (9). The larger graph forgets $u$ altogether; this allows e.g. toggling an arbitrary square factor in the divisor rather than taking the full complement. It does **not** allow independent sign changes at different prime factors of a label.

*Proof.* Call an incident edge short at label $t$ if $W<t/2$. Exactly one edge is short there: $t\mid W$ would imply $t\mid p$, impossible since $t=3\bmod4$; the least positive representative of the root pair gives a unique new opposite label by (9), still admissible. Every edge is short at some end since $2W<\sqrt{xk/G}\le\max(x,k)$. Follow the short edge: either it is short at both ends (the **root**), or it is long at the other end, whose label is therefore strictly smaller. Descent terminates. Adjacent vertices have the same terminal edge since their shared edge is chosen at one end at least. To rule out cycles, take a maximum label on a putative cycle; $4W^2<xk$ forces both cycle edges short at that maximum. Hence every component is a tree with one root edge.

For an exit $G W\mid C$, put $V=M/(G W)$. This is an integer and $W+V=k C/(G W)$, giving (1) at zero and the bound $k\le(p+4)/3$. This also forces $p\nmid xk$ as in §5; admitting the extra labels has added no exits. The companion $V$ belongs to the same K vertex and is an exit too: $V=-W\bmod k$, $M+G V^2=G V(W+V)$. The two are distinct by Lemma 4. Every exit is short at X since $W\le C/G<x/2$.

Now take a K vertex with an exit. If $k\le\sqrt p$, its short edge has $x>\sqrt p$ and is also short at X. If $k>\sqrt p$, one of the companion pair is short at K: otherwise $p+k=4G W V\ge(k+1)^2$, impossible. That exit is short at X too. Thus in either case the K vertex is the root K vertex. In the second case the unique short edge determines the entire pair by $W V=M/G$. ∎

Both qualifications matter at 409. At $G=1,k=7,[W]=[1]$ there are pairs $(1,104),(8,13)$, while at $G=1,k=11,[W]=[4]$ the pair $(7,15)$ is marked but the root $W=4$ is not ($4\nmid105$). The latter example is why scanning the reduced edges alone would lose solutions. For each ordered exit in the panel the §9.2 replay also checks the doubly short root at the same K vertex, closure under $W\mapsto V$, and the two-exit assertion when $k>\sqrt p$. This is a statement about one integral root orbit at a time, not about the conic exchange for square denominators in `notes/z84/CAP_TO_ZERO.md` §1.

**Distinction from class numbers (PROVED).** The forms are $Q=[x,4G W,Gk]$ of discriminant $-4Gp$ (`WINDMILL_REDUCTION.md` §2). Root reduction here is not Gauss reduction: the two moves on $W$ by multiples of $x$ or $k$ use integral shears (by $2G$ or 2 respectively, up to multiples and sign), not the full modular group. For $G=1$ the root set is finite since at a root $p\ge (2W+1)^2-4W^2$. For **every** $G\ge2$ under consideration, each proper class containing a form (9) gives **infinitely many distinct root components**. In fact, for column vectors $u=(3,-2)^T$, $v=(2,3)^T$, take
$$Q'=Q\circ (I+n u v^T)=[x',4G W',G k'],\qquad n\in4G^2 p\,\mathbf Z_{>0}.$$
This matrix has determinant one since $v^Tu=0$. The coefficient congruences, including the labels mod $p$, persist. The symmetric matrix of $Q'$ has leading term $n^2 Q(u) vv^T$, hence $W'>0$ eventually and
$$\frac{2W'}{x'}\to\frac{3}{2G}<1,\qquad \frac{2W'}{k'}\to\frac23<1.$$
Thus there are unboundedly many root edges, even if starting with unit labels and insisting that the new roots also have unit labels. Such starting forms exist: take a prime $x=-1\bmod4G$ with $\chi(x)=-1$ by CRT and Dirichlet. Then $(G/x)=1$ by reciprocity and the supplement at 2; solve $4G W^2=-p\bmod x$, choosing $p\nmid W$. In contrast, only finitely many components can have exits by Lemma 4. In particular, even a class containing an exit need not give an exit in each of its rooted components. ∎

**The exceptional case $G=1$ (PROVED rel. Gauss reduction and genus theory).** There are exactly $h(-4p)/2$ root components, or $h(-4p)/4$ after identifying the two orientations by interchanging X and K. Here $h$ counts proper classes. To see the precise relation with ordinary reduction, take the Gauss-reduced forms $[A,2d,B]$ of discriminant $-4p$, with $2|d|\le A\le B$ (absolute value, and nonnegative middle coefficient in a tie). Put
$$r=|d|,\quad s=A-r,\quad t=B-r;\qquad 0\le r\le s\le t,\quad rs+rt+st=p.$$
Conversely each such sorted triple gives two classes by the sign of $d$, except for zero or a tie, which give one. Primitivity is automatic since $-4p$ is fundamental. Exactly one entry is even: fewer than two odds would make $p$ even, and three odds give $3\bmod4$. Write the even entry as $2W$; adding it to the two odds gives $x,k$ with $xk=p+4W^2$. Both are $1\bmod4$ or both $3\bmod4$. This is precisely the genus split: one of the two odd sums occurs as $A$ or $B$, and the genus character $\chi_{-4}$ on odd represented values is nontrivial and splits the proper classes in half (the two prime discriminants are $-4,p$; compare `Z53_FORESTCLASS.md` §§1–2). The zero or tied triples $(0,1,p)$ and $(1,1,(p-1)/2)$ are both on the $1\bmod4$ side. These are the only exceptions since equal entries divide $p$.

Thus on the $3\bmod4$ side each sorted triple gives two root edges by the two orders of $x,k$, and every root gives back its triple by sorting $2W,x-2W,k-2W$. This proves the count. The condition $2W<\min(x,k)$ is **not** ordinary Gauss reduction $4W\le x\le k$ of the displayed form itself. The actual component count still cannot supply the exit parity: at 193 the unique unordered root is $(11,19,2)$, yet neither orientation has any exit (the $G=1$ zero in `WINDMILL_REDUCTION.md` §2.3 and §9.2 above). To verify uniqueness directly, write $u=\min(x,k)$. If $u>\sqrt p$ then $u^2\le p+4W^2\le p+(u-1)^2$, hence $u\le97$ here. Equivalently test $1\le W\le48$ using $4W+1\le p$ and the divisor pairs of $193+4W^2$ above $2W$. One cannot cut at $W\le\sqrt p$: the even entry can be the largest, as at $937$ with $(x,k,W)=(67,79,33)$. The §9.2 replay includes the 193 check and the ordinary reduced-form count ($3A^2\le4p$) at the panel primes through 577. RWINDMILL independently compared the root count and $h(-4p)/2$ on all 89 primes $1\bmod24$ below 6000, with agreement.

### 9.4 Breaking the tree: two explicit three-state windmills

**Construction (PROVED by substitution, not uniform forcing).** On the triples of (9) replace the coherent sign rule by the following involutions. At the retained label $t$ write $W=h t+r$, $0<r<t$. Reverse the sign of $r$ at the full power of the **largest prime factor** of $t$, retaining the other signs. From the resulting pair modulo overall sign take the representative $r'\in(0,t)$ in the **same half** as $r$ at X, in the **opposite half** at K. Set $W'=h t+r'$ and recover the other label by (9). The CRT flip squares to the identity on pairs, and the half bit is unchanged or toggled, so these are involutions. At K, if $G W W'=M$ **and** $k\mid W+W'$, replace that transposition by two fixed points. This test is symmetric, and every K fixed point is an exit by $C=G W(W+W')/k$ (before this modification there are none because the half bit toggles).

**Exact scope of the new fixed points (PROVED).** They are the exits of (9) with $k$ a prime power and the two companions $W,V$ in the same interval $(h k,(h+1)k)$. Indeed at a fixed point $W'=V$ and $k\mid W+V$, so $W$ is a unit modulo $k$ by $p+k=4G W V$ and $k<p$. Reversing the sign on just one prime-power factor can agree up to overall sign only if that factor is the whole modulus. Conversely at a prime power the opposite-half rule sends $h k+r$ to $h k+k-r$, precisely the companion when in the same interval. In particular these examples do not give a rule for every Type II exit.

Here are two entire finite orbits, in order $(x,k,W)$, with the arrows K then X:
$$\begin{array}{ll}
p=73,\ G=2:&(7,15,2)\longrightarrow(39,15,8)\longrightarrow(39,7,5),\\
p=2521,\ G=11:&(43,75,4)\longrightarrow(1275,75,46)\longrightarrow(1275,31,29).
\end{array}$$
In each row X fixes the first point by primality of its label. At the last point K would take $W'=2$ in both cases; instead it fixes the point by the product and sum tests. Thus each displayed set is closed, with one X fixed point and one certificate-fixed K point. These are also genuine escapes from sterile components: the initial points are doubly short, $k>\sqrt p$ and $G W\nmid C$. Neither can reach **any** exit by the full coherent graph of Theorem 10. The two steps use mixed CRT signs both times (for 1275 the flipped prime is 17). No breadth-first path selection is in the rule; the successful starting labels were found experimentally.

**Failure of forcing.** X fixes every state with prime-power $x$: the flip changes only the overall sign, and the same-half rule restores $r$. On any finite closed union of orbits $|\mathrm{Fix}(X)|\equiv|\mathrm{Fix}(K)|\pmod2$, but the parity of these X sources, which need not be exits, is still unevaluated as in Proposition 7. The same rule on $p=241,G=2$ sends $(7,39,2)$ by K to $(167,39,28)$. X fixes both points, K fixes neither: an even orbit with no exit. More fundamentally these maps still preserve $G$, so all starts in the odd X rows through $\sqrt p$ at 193 miss all solutions (§9.2). No finiteness or oddness for general orbits is asserted. The §9.2 replay also closes these three small orbits and checks both involution laws and the fixed sets (`crt_orbit`). In fact **no** K fixed point exists, even allowing every starting point and every admissible $G$, at 577, 3361, 5569, 9601, 21841 (EVIDENCE: `exits` checks the interval criterion and the map on every ordered exit from the full enumeration). Thus it is the mixed-sign transfer, not this particular stopping rule, that might be reusable.

**Overall assessment.** No ES claim. The first path construction still needs an independent even-incidence rule on every long path. The second needs an actual simultaneous zero class $kL\mid M_k+D$; a bounded transfer to a hypothetical exit does not supply one. The final root construction recovers arithmetic parity but loses it on passing from both residue systems to a single finite set of lifts. A successful parity argument must address the simultaneous mark rather than just supply local symmetries.
