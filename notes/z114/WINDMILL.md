Result: A crossed Euclidean-cut construction places every short negative path within one exchange of the least-nonresidue path, and embeds marked discriminant-4p forms as distinct cut diagonals.            Label: PROVED (rel. the five-slot decoder `DEDEKIND_ES.md` §4 for the ES interpretation)
Scope: Localisation, not forcing. No proof of a short negative path for arbitrary p, or of ES. The finite marking searches are one-engine EVIDENCE.
Review: none (live checks in progress)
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

**Prior work / scope.** `INVOLUTION_ES{,2}.md` (J)2 and `Z52D_PARITY.md` concern fixed finite affine menus on the cubic word set; the maps below use a different quadratic set and unbounded Euclidean iteration. The forced count is not supposed to come from linear symmetry of the cubic or parity of the full ES count (`Z62_PARITY.md` P0, `Z62_PARITYF.md` §3, `Z70_LOOSE.md` §3). As in M5 of `B2_ACROSS_FIELDS.md`, oddness must be proved, not inferred from a positive mean. No averaging or least-nonresidue *endpoint* conjecture is used (`LOWER_TAIL_ASTRA.md`; §3 is not such a claim).

The z113 `gemini-3` proposal does not supply a marking rule: transposition already fixes $(a,a,a^{-2})$ for each ideal class $a$, and inversion on an odd class group already fixes the identity. Ordinary class data lose the norm congruence (`WINDMILL_REDUCTION.md` §10; on particular divisor sets distinguish injection from a rule on all ideals). I retain **marked forms**, not balanced triples up to class. An odd class-number argument at primes would be compatible with solutions at composites having even class number: sufficiency would not imply necessity. I do not assume evenness at every composite. Below the count uses a prime-only mark instead of $h^+$, and the Gaussian fixed point of the usual windmill (`WINDMILL_REDUCTION.md` §1) is outside the marked part.

## 2. A quadratic set with an involution across paths

**Lemma 1 (PROVED).** Take positive integers $xu+yv=p$. The following moves concatenate all cuts into disjoint directed paths:
$$F(x,y,u,v)=\begin{cases}(x,x+y,u-v,v)&u>v,\\(x+y,y,u,v-u)&v>u.\end{cases}$$
Each starts at $(1,1,A,p-A)$ and ends at $u=v=1$. The residue $A=u/y=-v/x\bmod p$ is invariant. The numbers of the two respective moves are $\ell(A)-1$ and $\ell(p-A)-1$.

*Proof.* Every entry is below p, and both pairs $(x,y),(u,v)$ are coprime by primality. Forward subtractive Euclid decreases $u+v$; backwards subtractive Euclid on $(x,y)$ is unique and decreases $x+y$. The invariant follows by substitution. For the counts, if $v>u$, replacing $(u+v)/u$ by $v/u$ merely reduces the first ceiling by one; if $u>v$ the next complete quotient of $(u+v)/u$ is $u/(u-v)$. The terminal quotient is 2. Exchange $u,v$ for the other count. ∎

Work on **negative** paths. Simultaneous column exchange $(x,y,u,v)\mapsto(y,x,v,u)$ negates $A$; transpose $(x,y,u,v)\mapsto(u,v,x,y)$ reverses flow and sends it to $-A^*$. Their action on paths is free: the roots of $A^2=1$ and $A^2=-1$ are all positive for $p=1\bmod8$. Use the minimum representative of $[A]=\{\pm A,\pm A^*\}$. A vertex (= path orbit) is **short** if the smaller move count is $\le2$. Thus the quotient does not double-count reversed words, and short vertices are exactly the target orbits.

**Flags.** Keep cuts at which $\chi(x)\ne\chi(y)$. Since $\chi(yu)=\chi(xv)=-1$, the two negative entries form one summand. In the quotient, each cut now has a unique form
$$p=nr+st,\qquad \chi(n)=\chi(r)=-1,\quad \chi(s)=\chi(t)=1,\quad 0<s<t.$$
Indeed $s=t$ would make $nr=p-s^2$, every prime factor positive by reciprocity and $(2/p)=1$. This flag $e=(n,r,s,t)$ belongs to vertex $[r/s]$. Conversely those data give the cut $(n,s,r,t)$. We also allow a **cap** of extra flags $(n,r,1,-d)$ with $0<d=nr-p<\min(n,r)$ and $n,r$ negative, incident at $[r]$ (the small overshoot; $d$ is positive in character). The **crossing** $I(e)=(r,n,s,t)$ on both parts is an involution. Join vertices incident to a flag and its crossing. The graph need not be connected; e.g. at 409 the component $\{95,97,99\}$ has no short vertex (finite check §4).

**Lemma 2 (PROVED).** The positive-chamber $I$-fixed flags are exactly the simple forms $[s,2n,-t]$ of discriminant $4p$ with $0<s<t$, $n>0$, $\chi(n)=-1$. They map **injectively** to the path orbits. Here simple means indefinite with opposite signs at the two basis vectors; the statement is about marked forms, not distinct ideal classes and not necessarily primitive forms.

*Proof.* These flags are $p=n^2+st$; both $s,t$ have positive character as above. Conversely each such form gives that flag. In any fixed path $x-u,y-v$ are strictly increasing. Two distinct diagonal flags would therefore have to occur at a $y=v$ and an $x'=u'$ in that order (exchange columns if necessary). Between them
$$\binom{x'}{y'}=M\binom{x}{y},\quad\binom u v=M^T\binom{u'}{v'},\quad M=\begin{pmatrix}a&b\\c&d\end{pmatrix}$$
by the moves of Lemma 1, with nonnegative integral entries, $a,d\ge1$, determinant 1. If $b\ge1$, then $y=v=b u'+d v'> b x'\ge b^2 y$, impossible. If $b=0$, then $x'=x$ has positive character at the first cut and negative at the second, impossible. Each flag has exactly one cut on the chosen representative path by freeness. ∎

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
ulimit -v 900000
timeout 90 uv run --offline --no-project python -B scripts/z114_windmill_cuts.py | diff -u data/z114/windmill/cuts.txt -
```
