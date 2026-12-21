Result: Direct small-label attachment of the real quadratic odd carrier to the two-type compact chambers has no contact at 241, even allowing every real form and arbitrary positive arm lifts.            Label: PROVED (§1, elementary plus finite enumeration)
Scope: Label matches specified in §1 only, not a barrier to changed squareclasses, large labels or parity proofs generally. No ES proof.
Review: RHPARITY (Claude Opus) live R0–R1a on proposed §1 and independent checks of the unlifted signs. Committed text not yet reviewed.
Triage: METHOD-CX (§1)
STATUS delta: none

# HPARITY — real quadratic parity versus the two-type chamber

## 1. Direct real labels

**Problem and screens.** Fix a prime $p=1\bmod 8$, write $\chi=(\cdot/p)$. Use the full compact chambers of `notes/z115/CRTWIND.md` §4. In a row $t=r+s=3\bmod 4$, $0<r<s$, $G$ is positive squarefree, $N=rs+td$, $d\ge0$, with $4GN=p+t$ (II) or $pt+1$ (I). A mark is a choice $a=r+mt$, $b=s+nt$, $m,n\ge0$, with $ab=N$. For an arm $w=r,s$ or any positive lift $w+it$ in its place use the labels
$$
 (x,k)=\begin{cases}((p+4Gw^2)/t,t)&\mathrm{II},\\ (t,(1+4Gw^2)/t)&\mathrm{I}.\end{cases}
$$
Only at the actual mark need the two arms multiply to $N$. The marks, **not** the rows, are in bijection with unordered ES solutions (loc. cit., Prop. 3).

|Screen|Step or limitation|
|---|---|
|F1 odd squares|The real field of discriminant $p$ degenerates; more strongly the unit chambers require a negative symbol (below), impossible for a Jacobi-square denominator. No statement about nonprimitive ES solutions there.|
|F2 8/131, 8/241|In a K change at $k$, $M=(p+k)/4=GHj^2$, $4Gw^2\equiv-p$ gives the other sheet $4Hv^2\equiv-1$ with $2wv\equiv j$ (CRTWIND §2). This uses $4=2^2$. At 8 the necessary $8(wv)^2\equiv j^2$ fails already at $k=5,39$ respectively (CRTWIND §1). A real parity count alone has no such input.|
|F3 composite zeros|The case split of denominators, and hence tagging every solution by a mark, uses primality. No claim for 4545, in particular none of Type II there, or for the composite zeros of (★).|
|F4 restricted zeros|Both types, all shifts. The replay includes 3361, 193, 2521, all fourteen (★) zeros, the z115 counterexamples 2017, 2377, 28921, 51913 and 13148689. A single observed contact never implies an odd count.|

**Odd carrier (classical).** For discriminant $p$, narrow classes paired by inversion give one singleton, by genus theory (one prime discriminant). A concrete odd set not requiring class theory is $\{(b,A,C)>0:b^2+4AC=p\}$, i.e. the indicated simple forms $[A,b,-C]$. Exchanging $A,C$ has one fixed point by the sum-of-two-squares theorem with uniqueness at primes. This is the Zagier set (`WINDMILL_REDUCTION.md` §1); the argument below does not depend on any identification of its cycles with narrow classes.

**Proposition 1 (PROVED).** Allow all integral binary quadratic forms of discriminant $p$ or $4p$, in all classes and bases. Every $p$-unit value has $\chi=+1$. Of the chamber labels $x,k$ which are $p$-units, therefore:

1. No II-$x$ can match such a value, even up to sign and multiplication by a square mod $p$. A II-$k$ can match only when $\chi(G)=-1$. On I one always has $\chi(G)=-1$; this does not force the signs of both labels.
2. At **241** no label $\le p$ in either type matches even in this weakened sense. This includes *all* positive lifts, even unmarked, and both flags at every compact row. In particular a carrier with an odd real part, if its only contacts with chambers are through these label matches, cannot pair the real part away. Pairing more real classes among themselves cannot repair it.
3. At **73, 241, 409** not even a raw K state (CRTWIND §1, either type, before compact reduction) can have $k\mid p-b^2$ for any $0<b<\sqrt p$.

*Proof.* For a primitive representing vector, completing to an integral basis shows that any odd prime $q$ of its value divides $B^2-D$ with $D=p,4p$ and $B$ the new middle coefficient. Thus $(q/p)=1$ by reciprocity. Signs, factors of 2 and nonprimitive square scalings are harmless. For the chambers use $x,k\equiv3\bmod4$. In II, $x\equiv-1\bmod 4G$, so $(G/x)=1$ by reciprocity and the supplement at 2; $xk=p+4Gw^2$ then gives $\chi(x)=-1$ when $p\nmid x$. It also gives $\chi(k)=-\chi(G)$, first using the unlifted arm ($0<w<t<p$), which suffices since $k=t$ does not change. In I, $p x\equiv-1\bmod4G$, hence $(G/x)=(G/p)$ by the even character modulo $4G$, while $xk=1+4Gw^2$ implies $(G/x)=-1$. This argument works with Jacobi symbols at unit flags in the square test.

For part 2 the table `data/z116/hparity/real.txt` gives all 14 rows as $(I,t,G,r,s,d,y_r,y_s)$ where $I=0$ for II and $y$ is the non-$t$ label. The enumeration bounds are CRTWIND §4: in II $3t\le p+4$, $r\le2N/t$; in I $2Gr<p$ and $k_r\mid 1+4Gr^2$ with $k_r<2Gr$. The variable label grows by $4G(2w+t)$ in a lift $w\mapsto w+t$, so stop as soon as it reaches $p$. The small labels are exactly
$$7,11,19,23,31,35,39,55,63,71,99,115,127,131,139,155,163,179,199,$$
all negative by modular powering. For part 3 let $M=(p+k)/4$. The input $p$ is square modulo $k$. On either sheet a K state requires $-G$ square modulo $k$ for some $G\mid M$, by the state equation and invertibility of $2w$. The replay tests every divisor and every residue at the respective lists of $k$ in the `no K roots` lines. ∎

**Scope.** Both qualifications in part 2 matter. At 241 the I row $(t,G,r,s,d)=(23,7,3,20,6)$ has label $k_s=487$ of positive character. At 409 even the label $x=23<p$ works: the I row $(23,7,3,20,12)$ is marked ($m=0,n=4$) and $23\mid409-4^2$ with $4<\sqrt{409}$. The middle coefficient itself is not a form value in general; choosing an arbitrary odd $b<\sqrt p$ on the simple set is unrestricted because $A=1$ always works. Neither using such a coefficient nor changing the character in a transfer is covered by the proposition.

**Replay (exact finite checks; one lane engine).** `panel` columns: $p$, number of distinct candidate $k$ of part 3, total rows, total marks (checked against the separate z115 least-denominator implementation), number of distinct unlifted labels $<p$, number positive among them, number of rows with such a candidate from part 3 at **either** unlifted label, and how many of those rows carry marks. For the other inputs `extra` only exhibits a contact: $p,I,t,G,r,s,d,k,w$, checked using the actual mark. No complete graph claim for those inputs.

```sh
ulimit -v 900000; set -o pipefail
timeout 120 uv run --offline --no-project python -B scripts/z116_hparity_real.py | diff -u data/z116/hparity/real.txt -
```
