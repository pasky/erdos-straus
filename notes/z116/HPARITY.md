Result: At primes p=8m+1 the canonical four-term flip component attains the lower bound of 20 nodes iff 2m+1, 4m+1 and 6m+1 are all prime, and then is barren.            Label: PROVED (elementary and computer-assisted, §3); infinitude CONDITIONAL on Dickson
Scope: Only this seed and two-term flips in §3. Also, no real-form contact at 241 for chamber labels below p (§1); the odd normalized four-term rectangle carrier has a quadratic-character split and all ES marks, but its source can be barren (§2). No ES proof.
Review: RHPARITY (Claude Opus) R2 on §1 at 40e89d4fc, R7 on §2 at 0f10bde21 ACCEPT-WITH-FIXES (incorporated). R10–11 on §3 at 4890d5ee0 and dcd98d5d5 ACCEPT-WITH-FIXES (including the numerical gcd check below, incorporated); R12 at a9dca05d6 ACCEPT. R13–14 on proposed §4 negative cycles and independent 380881 check.
Triage: METHOD-CX (§§1–2); BARRIER-SCOPED (§2 direction-preserving moves, §3)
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

**Scope.** In the single genus of discriminant $p$ all unit values have the one sign. Thus to reach II-$x$ or the positive-$G$ II-$k$ one needs an actual change of quadratic character, not more classes. Part 3 is only a panel fact: already at 577 one can use $k=3$ ($3\mid577-1$), $G=29$, $P=1,w=1,x=39$. Both qualifications in part 2 matter. At 241 the I row $(t,G,r,s,d)=(23,7,3,20,6)$ has label $k_s=487$ of positive character. At 409 even the label $x=23<p$ works: the I row $(23,7,3,20,12)$ is marked ($m=0,n=4$) and $23\mid409-4^2$ with $4<\sqrt{409}$. The middle coefficient itself is not a form value in general; choosing an arbitrary odd $b<\sqrt p$ on the simple set is unrestricted because $A=1$ always works. Neither using such a coefficient nor changing the character in a transfer is covered by the proposition.

**Replay (exact finite checks; one lane engine).** `panel` columns: $p$, number of distinct candidate $k$ of part 3, total rows, total marks (checked against the separate z115 least-denominator implementation), number of distinct unlifted labels $<p$, number positive among them, number of rows with such a candidate from part 3 at **either** unlifted label, and how many of those rows carry marks. For the other inputs `extra` only exhibits a contact: $p,I,t,G,r,s,d,k,w$, checked using the actual mark. No complete graph claim for those inputs.

```sh
ulimit -v 900000; set -o pipefail
timeout 120 uv run --offline --no-project python -B scripts/z116_hparity_real.py | diff -u data/z116/hparity/real.txt -
```

## 2. A two-wing four-term windmill

**Construction.** Keep exactly the nonconstant rank-one rectangles of four unit denominators summing reciprocally to $4/p$. Normalize the directions and put the $p$-divisible direction second. Keep both row orders. In coordinates the set is
$$
 \mathcal R_p=\{(A,B,C,D,U,T):\ TCD=A+B,\quad UAB=C+pD,\quad
  (A,B)=(C,D)=1,\quad 4\mid UT\},\tag{2.1}
$$
all entries positive integers, with denominator matrix
$$h\begin{pmatrix}AC&ApD\\ BC&BpD\end{pmatrix},\qquad h=UT/4.$$
Row swap $S$ has **exactly one fixed point**: $A=B=C=D=1$, $T=2$, $U=p+1$. Thus this is a finite odd set with an involution independent of solutions. The odd source is the old defect $((p+1)/2,(p+1)/2,p(p+1)/2,p(p+1)/2)$ of `notes/z84/EGYPT_DESCENT.md` §§2.4–5. The restriction to rectangles allows a different analysis of its contacts. Compare also the rank-one refinement for rational packets in `notes/z108/REFINE.md` §2. The $4\mid U$ part is the coprime-$C,D$ version of `notes/z113/TRYHARD.md` NF3 with $(e,m)=(D,C)$, not a new identity for ES.

**Normalization and bounds (PROVED).** Factor any rank-one matrix of positive integers uniquely into a scalar $h$ and two primitive positive vectors by taking out the gcd of all entries and the column gcds. If $p\mid h$, all four denominators are $\ge p$, forcing the constant matrix. Otherwise clearing the reciprocal sum shows that $p$ divides some coordinate of one vector. It cannot divide a coordinate in both, since then the product of the two vector sums is a $p$-unit and the two sides would have different valuations at $p$. After a transpose and/or column exchange the vectors are $(A,B)$, $(C,pD)$, giving
$$4hABCD=(A+B)(C+pD).$$
Since $(A+B,AB)=(C+pD,CD)=1$, this is exactly (2.1). Conversely a tuple gives the reciprocal sum by multiplication. To check the $p$-units and finiteness, take $A\le B$, $x=hAC$, $k=4x-p$. Directly,
$$ kD=U A^2+C,\qquad (k-p)D=2C-UA(B-A).\tag{2.2} $$
When $B>A$, the right side is at most 2: for $U\ge4$ use $C\le A+B$ and $2(A+B)-4A(B-A)\le2$; for $U<4$ use $2C\le U(A+B)/2$ and the same inequality. When $A=B$ both are 1, $TCD=2$ and $4\mid UT$ leaves just the stated fixed point, also satisfying $k\le p+2$. Thus $0<k\le p+2$, $x\le(p+1)/2$, hence $p\nmid hAC$, and $p\nmid B$ by $UAB=C+pD$. This proves the claimed normalization, and bounds $U,T,A,C$; (2.2) then fixes $D,B$. Notice that $p\nmid D$ was **not** required.

**Theorem 2 (PROVED).** On $\mathcal R_p$ the following three conditions are equivalent:

* $\chi(AB)=-1$;
* the tuple belongs to at least one of the two wings $4\mid U$, $4\mid T$;
* at least one denominator is even.

The marks, defined as a pair of entries merging to one unit fraction, are exactly
$$
 4\mid U:\ D=1\text{ or } C=1,\qquad
 4\mid T:\ A=1\text{ or } B=1.
$$
Modulo $S$, the $U$-marks give every unordered solution once ($D=1$ for II, $C=1$ for I); the $T$-marks give every unordered II solution twice. Count **merging pairs**, not just the rectangles that have one. On both wings $S$ is free and the orientation $\chi(A)=1$ selects exactly one representative.

*Proof.* This extends the sign orientation in EGYPT_DESCENT Lemma 2 from solutions to all wing points. We have $(AB,CD)=1$ and $(U,CD)=(T,AB)=1$. For $4\mid U$, $C,D$ are odd, $CD\equiv3\bmod4$ by $pD\equiv-C\bmod4$ and $p\equiv-C/D\bmod4AB$. By reciprocity $(AB/p)=(AB/CD)$: at odd primes of $AB$ use $(p/q)=(-CD/q)=(q/CD)$, and if $AB$ is even use $p\equiv-CD\bmod8$. But $AB\equiv-A^2\bmod CD$ gives sign $-1$. For $4\mid T$, $AB\equiv3\bmod4$ and $AB\equiv-A^2\bmod4CD$, so $(AB/p)=(p/AB)=(-CD/AB)=-1$ since the even character $(CD/\cdot)$ modulo $4CD$ takes value $1$ at $AB$ (if $CD$ is even then $8\mid4CD$). Off both wings $U,T\equiv2\bmod4$. All four directions are odd, $A+B\equiv C+D\equiv2\bmod4$ imply $AB,CD\equiv1\bmod4$, and $(p/AB)=(-CD/AB)=(AB/CD)=1$. Here every denominator is odd. Conversely if all are odd, then $A,B,C,D,h$ are odd, $U,T$ both even and $UT=4h$ forces each to be $2\bmod4$.

A diagonal merge would require $AC+BpD\mid h$ or $BC+ApD\mid h$ by coprimality. Each sum exceeds $p$, but $h\le x<p$. Merging the first column requires $A+B\mid h C$, i.e. $4D\mid U$, equivalent to $D=1,4\mid U$. The second requires $4C\mid pU$, equivalent to $C=1,4\mid U$. The two row merges require respectively $4B\mid T,4A\mid T$. For $U=4G$ and $D=1$ or $C=1$ these are the two usual coprime normalizations in `notes/z84/EGYPT_DESCENT.md` §1. For $T=4t$ orient $A=1$; then $B=4tCD-1$ and $C+pD=UB$, so $4tCUD=C+U+pD$. This is a II tuple with coprime outer pair $C,U$ and parameters $D,t$. Conversely either order of the outer pair recovers the rectangle; these are distinct since a II outer pair is unequal. The merged denominators are $tUC,ptUD,ptCD$. ∎

**Obstruction (PROVED).** On the quotient by row swap, allow arbitrary moves keeping either primitive direction: same unordered $\{A,B\}$ or same $(C,D)$. The entire source component is $C=D=1$. It meets a mark iff $(p+1)/2$ has a prime divisor $3\bmod4$.

Indeed, for $C=D=1$ one has $AB\mid p+1$. In any other tuple with the same $A,B$, we must have $C\equiv D\bmod AB$. If different, $AB+1\le CD\le A+B\le AB+1$, forcing $T=1$, $\{C,D\}=\{1,AB+1\}$. But on the original tuple $AB$ must be odd: otherwise $U=(p+1)/AB$ and $T=A+B$ would both be odd. Hence the new $C+pD$ is odd, incompatible with $4\mid U$. If $C=D$ they are both 1. This proves closure, and the same $(C,D)$ move reaches every stated point. In the component $4\nmid U$, so only $A=1$ or $B=1$ with $4\mid A+B$ can give a mark, exactly the divisor criterion (take one prime). This is the classical family of EGYPT_DESCENT Cor. 7.1, here with necessity for these moves.

**Even adding all shared terms and pair sums fails (finite enumeration; METHOD-CX).** Permit in addition any common denominator or any common sum of two unit fractions from the two rectangles. At $73$ the source component consists of five unordered rectangles, listed in `data/z116/hparity/rect.txt`, none marked. This includes arbitrary paths of such contacts. Passing back to ordered rectangles, that component has $2\cdot5-1=9$ points. Consequently no second involution supported on its components can have only mark fixed points. Other barren inputs include $193,2521,51913,102001$ and the EGYPT_DESCENT §6.3 examples $1321,14281$. This is **not** the unrestricted four-term flip graph — the latter can even escape at 73 (EGYPT_DESCENT §3.3).

**Screens.** The odd source alone is present at odd squares. The required change to a negative wing is impossible there: the character proof works with Jacobi symbols on unit tuples with $(AB C,p)=1$. This distinguishes the coprime $4\mid U$ subfamily from the full NF3 square example. At 8 one would need $8\mid UT$; the sole row-fixed source survives iff $8\mid 2(p+1)$. It is lost at $241$ but **present at $131$**, where $8/131$ is impossible. Thus oddness cannot be the whole mechanism; $131$ is outside the character hypotheses and the square-4 K transfer in §1 fails there. The prime normalization and two-type converse are not asserted at composites (including $4545$). Neither type nor $G$ is restricted; (★) can vanish while other boundary marks persist. Neither the orientation nor existence of the rank-one array supplies a boundary point. The whole complement of the two wings is odd and both wings are even **on ordered tuples**; one would need a new matching across the character split that breaks the order symmetry at some marks.

**Replay.** For a second enumeration of the U- and T-mark multiplicities the script compares with the z115 least-denominator method. From (2.2), $C\mid x$, $L=4x/C=UAT$, $R=UA^2\mid L^2$, $k\mid R+C$ and $(L,R)=UA$ since $(T,A)=1$; these recover the full tuple. The script tests every pair by rational arithmetic. Columns after the five tuples: $p$, unordered size, sizes of the two wings (may overlap), size off both, marked rectangles, size and marked count for each of the two source components (directions; enlarged). One enumeration engine for the components.

```sh
ulimit -v 900000; set -o pipefail
timeout 135 uv run --offline --no-project python -B scripts/z116_hparity_rect.py | diff -u data/z116/hparity/rect.txt -
```

## 3. Leaving the rectangles: a prime-quartet trap even for unrestricted flips

Take **all** multisets of four positive integer denominators summing reciprocally to $4/p$, not necessarily rectangular. Edges re-split any two terms into any two with the same sum. Call a component barren if no pair in any node sums to a single unit fraction. The component of $(p,p,p,p)$ contains the odd source of §2 (re-split each of two disjoint pairs). EGYPT_DESCENT §6.3 found fourteen barren inputs, thirteen with exactly 20 nodes, leaving infinitude open. Here the 20-node case has a precise description. The proof uses the actual factorization of four linear forms only; no primality of the quadratic or other factors encountered in a flip is required.

**Theorem 3 (PROVED, computer-assisted; one SymPy engine plus reviewer numerical checks).** For every prime $p=8m+1$ the canonical component has at least 20 nodes. It has exactly 20 iff
$$u=2m+1,\qquad h=4m+1,\qquad w=6m+1$$
are all prime. In that case the component is barren. Thus **CONDITIONAL on Dickson** there are infinitely many such barren primes, even $p\equiv1\bmod840$: take $m$ a multiple of 105, so the four forms $u,h,w,p$ are admissible by constant term 1. No equivalence for *larger* barren components is claimed. We first prove the eventual statement, then remove all exceptions.

**Polynomial search.** Work in $\mathbf Q[m]$ starting with the constant quadruple of entries $p$. For two entries $a,b$ write $1/a+1/b=\alpha/\beta$, cancelling the polynomial gcd in $(a+b,ab)$, normalized so $\beta(0)=1$. In every case here $\alpha,\beta\in\mathbf Z[m]$ and $\alpha(0)=2$. For any split into positive integers $y,z$ at a numerical input we have
$$
 (\alpha y-\beta)(\alpha z-\beta)=\beta^2,\qquad \alpha y-\beta,\alpha z-\beta>0.\tag{3.1}
$$
This is the classical residual identity, **without** needing numerical coprimality. First allow just ordered polynomial factorizations $rs=\beta^2$ with $r(0)=s(0)=1$. Test whether $y=(\beta+r)/\alpha, z=(\beta+s)/\alpha$ are polynomials. Take the closure under all successful replacements.

The exact computation in `scripts/z116_hparity_flips.py` using SymPy over $\mathbf Q$ gives the following finite facts (one engine; full output `data/z116/hparity/flips.txt`):

* The closure has 20 distinct polynomial multisets; all entries are integral polynomials with positive leading coefficients and constant term 1. All irreducible factors used are normalized with constant term 1 and have integral coefficients. The script starts at the source, visits all six pairs in each discovered multiset, and inserts all successes. Thus for all large $m$ the 20 nodes are distinct and actually reached, without any further prime requirements.
* Among these multisets exactly two contain $hp,hp$, including $(h,h,hp,hp)$, and exactly five contain $u,wp$, including $(u,wp,uw,uw)$. Polynomial equalities and non-equalities persist at every sufficiently large integer. For odd $d$, the split of $2/d$ has $(\tau(d^2)+1)/2$ unordered choices by (3.1) with $\alpha=2,\beta=d$. Thus if $h$ is composite, re-splitting $h,h$ produces more than two nodes with the indicated untouched entries. If $u$ or $w$ is composite, $(u,w)=1$ gives $\tau((uw)^2)>9$, so more than five nodes are obtained in the other test. This proves necessity.

**Exhaustion under the prime assumptions.** For each of the 120 pairs let $F$ be the product with multiplicities of the factors $u,h,w,p$ in $\beta$ and $Q=\beta/F$. The finite check gives
$$\deg Q\le\deg\alpha$$
for **every pair** (table `degrees`). In particular, if $\alpha$ is constant then it is 2 and $\beta=F$ is odd; there is no merge. If $\alpha$ is nonconstant then $\beta/\alpha$ is not a polynomial, so is nonintegral at all sufficiently large $m$. Indeed after polynomial division the polynomial part has bounded denominator and the nonzero remainder fraction tends to zero. This argument will be used again for other fixed rational functions.

Now consider all numerical factorizations in (3.1). Write $\alpha y-\beta=c d$, $\alpha z-\beta=c' d'$ with $cc'=F^2$, $dd'=Q^2$. The numerical $c,c'$ are values of polynomial factors of $F^2$ of constant term 1 by the prime hypotheses. Take the orientation with $0<d\le Q$ (all factors positive for large $m$). If $Q=1$ the search already covers these factors, since rational functions giving integral $y,z$ at unbounded inputs must be polynomials.

Otherwise, fix the polynomial pair and the choice of $c$. Since $(\alpha,c)=1$ over $\mathbf Q[m]$, polynomial Bézout and $cd\equiv-\beta\bmod\alpha$ give
$$L d\equiv P(m)\pmod{\alpha(m)},\qquad L\in\mathbf Z_{>0},\ P\in\mathbf Z[m],\quad \deg P<\deg\alpha.$$
Indeed take a polynomial inverse of $c$ modulo $\alpha$, reduce its product with $-\beta$, and clear constant denominators **in both identities**, including the quotient by $\alpha$. This uses no numerical inversion. The degree bound and $d\le Q$ show that the integer quotient $(Ld-P)/\alpha$ belongs to a fixed finite set. Hence $d$ belongs to a finite list of polynomial values. Any one that occurs at unbounded inputs divides $Q^2$ in $\mathbf Q[m]$ by the rational-function argument applied to $Q^2/d$. For this candidate also $(\beta+c d)/\alpha$ and the analogous complement must be polynomials.

It remains to justify the constant-term restriction on $d$. Write $d=q f$ where $f(0)=1$, $f$ a normalized polynomial factor of $Q^2$ with $\deg f\le\deg Q$, $q\in\mathbf Q_{>0}$. In $\mathbf Q[m]$ one needs
$$\beta\bmod\alpha=-q\big((c f)\bmod\alpha\big).$$
Both remainders are nonzero and the ratio of leading coefficients fixes $q$. The script tests every $c,f$ above, without even requiring integrality of the complementary split in this exclusion test. For every candidate $q\ne1$, either its reduced numerator or denominator is divisible by 3 or 5, **or** $f=1$ and $q$ is not an integer (`excluded scalars`). The latter is impossible. This scalar step is essential for constant $d$, for which polynomial divisibility by itself excludes nothing. In the former case, $15\mid m$ since the four prime lines at large $m$ would otherwise include a multiple of 3 or 5. Thus $Q(m)\equiv f(m)\equiv1\bmod15$, contradicting the integrality of $d\mid Q(m)^2$. Therefore $q=1$. The search already includes every surviving possibility for sufficiently large $m$.

**Removing the size proviso (PROVED, computer-assisted).** Here are exact details of the second script. For a nonzero polynomial $g$ put $H(g)=1+\lfloor\sum_{j<\deg g}|g_j|/|\operatorname{lc}(g)|\rfloor$. Beyond this integer its leading term dominates. The 26 individual entry polynomials have nonnegative coefficients. For every pair of distinct entries the script checks their difference has no integral root from $2$ through its $H$; $m=1$ gives $p=9$. Thus the 20-node lower bound and the necessity argument have no exceptions.

For sufficiency, sieve the four lines for $1\le m\le1,400,000$; the first admissible $m$ is $m_0=165$. For the *particular* denominator clearing used here (unlike the eventual argument) check numerical coprimality: for each line $\ell$ occurring in $F$, $|\operatorname{Res}(\alpha,\ell)|$ is nonzero with prime factors at most 19 (`resultants` lines of the replay). The prime $\ell(m)\ge331$ therefore cannot divide $\alpha(m)$. Thus $(c(m),\alpha(m))=1$. For a fixed $c$ with $Q\ne1$, take $r=-c^{-1}\beta\bmod\alpha$ over $\mathbf Q[m]$, $L$ the lcm of all coefficient denominators of $r$ and $(cr+\beta)/\alpha$. Then $\alpha(m)\mid c(m)(Ld-Lr(m))$ and cancellation gives
$$d=r+\frac{j\alpha}{L},\qquad
-\frac{L\|r\|}{a m_0^s}\le j\le \frac{L(\|r\|+\|Q\|)}{a m_0^s},\quad j\in\mathbf Z,$$
where $s=\deg\alpha$, $a=\operatorname{lc}(\alpha)$, $\|g\|=\sum_i|g_i|m_0^i$. Indeed $\alpha$ has nonnegative coefficients and both degrees are $\le s$, so the bounds follow from $1\le d\le Q$ at $m\ge m_0$. With $Q=1$ take only $d=1$.

At each nonzero candidate test successively $Q^2/d,(\beta+cd)/\alpha,(\beta+c'Q^2/d)/\alpha$ for polynomiality. If all three are polynomials, the earlier scalar exclusion works at every admissible $m$: the script checks that the normalized factors of $Q$ have nonnegative coefficients and, for $d(0)>0$, $\deg d\le\deg Q$. If some test gives a nonpolynomial $f/g$, divide $f/g=b+R/g$ and clear just the coefficient denominators of $b$ by an integer $J>0$. Beyond
$$H_* = \max\{H(JR),H(g+JR),H(g-JR)\}$$
we have $0<|JR|<|g|$, excluding integrality. Use the same rule for $\beta/\alpha$ in the merge test at nonconstant $\alpha$. Over the 2,632 lifts (including $Q=1$, deduplicating equal input fractions) and the merge tests the maximum $H_*$ is $1,378,096$. For each nonpolynomial test the script checks all prime quartets through its bound by direct substitution: no merge and no extra split. This completes the proof at every prime in the statement. ∎

**Independent numerical evidence.** RHPARITY R10–11 reports an independent, non-polynomial BFS check of the iff and lower bound through primes $1\bmod8$ below $10^6$ and of 20-node barrenness at all 673 quartet primes through $4\cdot10^7$. This is not a second symbolic exhaustion.

**Scope.** This is a closure theorem for the canonical four-term component, not for arbitrary seeds. In particular it does not bar the other escapes of EGYPT_DESCENT. The fact that all moves can be iterated arbitrarily often here is a consequence of the finite closure calculation, not just of the fixed-depth polynomial-menu barrier. The hypotheses do not supply a solution or a disproof at *any* of these primes. No primitive implication at squares or composites, no numerator-8 conclusion, and no restriction to a subfamily of three-term solutions.

```sh
ulimit -v 900000; set -o pipefail
timeout 60 uv run --offline --no-project python -B scripts/z116_hparity_flips.py | diff -u data/z116/hparity/flips.txt -
timeout 90 uv run --offline --no-project python -B scripts/z116_hparity_effective.py | diff -u data/z116/hparity/effective.txt -
# Optional: all 120 pair steps, including symbolic divisors and neighbor IDs
timeout 90 uv run --offline --no-project python -B scripts/z116_hparity_effective.py --pairs
```

## 4. A prime-specific odd set outside the flip trap

**Motivation (PROVED by substitution).** Each rectangle in §2 has two rational labels on the row with first entry $x=hAC$:
$$j=UA^2/C,\qquad b=TC^2/A,\qquad jb=4x,\quad j+1=kD/C,\quad b+p=kB/A.$$
In particular $xj\mid4x^3$ since $xj=hUA^3$ and $xb=hTC^3$ are integers of product $4x^3$. At $p$, $j\equiv A/B$; so $j$ has negative character on both wings. Exact matching on these rational labels need not cross to either wing: at $12721$, adding every possible common $j$ **or** $b$ (including cross-matches in both row orders) to the enlarged §2 rule leaves just six unordered rectangles in the source component, all off the wings (finite replay below). These labels are reduced by the coprimalities in §2.

Now match **in the field**, without restricting to residues of rectangles. Let $q$ be the least positive nonresidue. Take
$$\mathcal X=\mathbb P^1(\mathbf F_p)/(z\sim q/z).$$
This is odd: inversion with product $q$ is free, giving $(p+1)/2$ classes. Negation $S$ has just the pole $\{0,\infty\}$ fixed since $-q$ is nonsquare. Each other class contains a unique negative representative $z$. In particular this source uses a nonresidue from the start; there is no Jacobi analogue with such a $q$ at an odd square.

**Marks.** Use the inverse pair $[z]=\{z,z^{-1}\}$ of a negative representative as a location. Tag $[a/b]$ at every §1 mark $a,b$. This label is negative by the orientation in §2 (the $U$ wing, removing a common factor does not change $a/b$). With $e=(a+b)/t$, in II it equals $4Gea-1$ and in I it equals $4Ga^2$ in $\mathbf F_p$, by $4Gab=p+t$ and $4Gab=pt+1$ respectively. No claim is made that an arbitrary negative label gives a mark. The 4-specific test remains the actual mark, not the finite field arithmetic; nothing forces numerator 8 or gives a prime-only denominator decomposition at composites.

**Run pairing (PROVED).** On negative inverse pairs define $J[z]=[-z]$. Exactly one representative $r$ has $\chi(r+1)=-1$ by $(z+1)(z^{-1}+1)=(z+1)^2/z$. Put $F[z]=[r+1]$. Its inverse uses $-1$ instead of $+1$ by the same sign calculation, so $JFJ=F^{-1}$. Both $J$ and $JF$ are free involutions. Indeed $z^2=-1$ would make $z$ positive since $p\equiv1\bmod8$, and $JF$ fixing a pair would force $r=-1/2$ or $r^2+r+1=0$, both positive. Thus $J$ exchanges distinct $F$-cycles: on an invariant cycle it acts by $i\mapsto c-i$ in cyclic indices, and one of this reflection and $i\mapsto c-i-1$ has a fixed point. In the $r$ representatives the permutation goes along runs of consecutive negative residues and turns by inversion at the end of each run.

Attach the pole to $[q]$ (the class of 1 in $\mathcal X$ has negative representative $q$). Permit any second involution respecting components of the two run pairings $J,JF$, with this extra pole contact. Every component has even cardinality upstairs except that of $[q]$, since every inverse pair has two negative representatives upstairs. Hence a second involution fixing only at marks requires a mark on the two cycles through $[q],[-q]$. Conversely one could fix just one representative at such a known mark and pair off everything else in each component. This is a support test, not a way to find the required mark.

**Outcome (METHOD-CX, finite enumeration).** The two cycles together meet marks throughout the panel. At $28921,51913$ they already hold respectively $6708/7230,11964/12978$ of all locations. But at **380881** ($q=11$) both have length 27 and are barren, with 100 unordered solutions at 98 locations elsewhere. This retires the pairing even with arbitrary rearrangement within these cycles. One engine with the z115 least-denominator enumeration and independent reviewer enumeration at the failure (R14). `cycles` columns: $p,q$, number of cycle pairs, solutions, marked locations, length through $[q]$, marked locations there and in the reversed cycle.

```sh
ulimit -v 900000; set -o pipefail
timeout 135 uv run --offline --no-project python -B scripts/z116_hparity_cycles.py | diff -u data/z116/hparity/cycles.txt -
```
