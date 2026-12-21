Result: At primes p=8m+1 the canonical four-term flip component attains the lower bound of 20 nodes iff 2m+1, 4m+1 and 6m+1 are all prime, and then is barren.            Label: PROVED (elementary and computer-assisted, §3); infinitude CONDITIONAL on Dickson
Scope: Only this seed and two-term flips in §3. Also: no real-form small-label contact at 241 (§1); an odd rectangle carrier with all marks but possibly barren source (§2); a barren negative run pair at 380881 (§4); a quantitative exclusion around real quadratic cycle arms, both types and all lifts (§5, PROVED, sharp powers on a subfamily CONDITIONAL on Schinzel H). Direct Pell coupling through the cubic slack has a conductor obstruction in both types, even for integral conjugacy; above 17 no contact whose order has odd narrow class number can agree exactly with ES in two denominator slots (§6, PROVED; §6.5 oddness step rel. Dirichlet). A square-slack odd chamber with both types has no real unit transfer via either arm, product or off-diagonal quotient; six primes exclude all nontrivial single-state words (§7). No ES proof.
Review: RHPARITY (Claude Opus) R2 on §1 at 40e89d4fc, R7 on §2 at 0f10bde21 ACCEPT-WITH-FIXES (incorporated). R10–11 on §3 at 4890d5ee0 and dcd98d5d5 ACCEPT-WITH-FIXES (including the numerical gcd check below, incorporated); R12 at a9dca05d6 ACCEPT. R15 at a0db00dcd ACCEPT on §4, with independent 380881 check (R14). R21 at 0bea2be9e on §5 ACCEPT. R24 at f11b1e29e on §§6.1–4 ACCEPT. R29 at 4559c6e49 on §6.5 ACCEPT. R30 at 184d0ada4 on the two-slot consequence ACCEPT (wording clarified). R33 at 5297b9f9a, R34 at 65e243ec3 and R35 at 33a46f94b on §7 ACCEPT (including independent length bounds).
Triage: METHOD-CX (§§1–2,4); BARRIER-SCOPED (§2 direction-preserving moves, §§3,5–7)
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

## 5. Real cycles coupled through an arm: an exclusion around near squares

### 5.1 The candidate

Rather than $x,k$, try a positive **arm** as the real norm. Keep all presentations
$$a+b=ct,\qquad 4Gab=\begin{cases}p+t&\mathrm{II},\\pt+1&\mathrm{I},\end{cases}\qquad a,b,c,t,G>0\text{ integral}.\tag{5.1}$$
This is the actual mark test, not the chamber equation with slack. We allow nonsquarefree $G$: replacing $G=g v^2$ by $g$ and multiplying $a,b,c$ by $v$ gives the normalized marks of §1. Either arm may play the role of $a$. By §2, $a$ and $b$ have opposite characters; a positive-character contact here need not contradict §1. A fixed arm $a$ gives positive progressions $t\equiv-p$ (II), $t\equiv-p^{-1}$ (I), modulo $4a$. At each $t$ one asks for a divisor $b\equiv-a\pmod t$ of $(p+t)/(4a)$ or $(pt+1)/(4a)$ respectively. Call the least positive $t$ in each progression the **first fold**. The square, numerator-8, composite and restricted-zero qualifications of §1 apply: in particular the parity below does **not** by itself account for the numerator.

**Real carrier (classical reduction; elementary verification).** Use reduced triples $p=w^2+4aA$, all positive, $|a-A|<w$, equivalently $w+2\min(a,A)>\sqrt p$. Swap $S:a\leftrightarrow A$ has just one fixed point by the sum-of-two-squares theorem. The other turn $T$ holds $a$ and takes the root $-w\bmod 2a$ in the interval $(|\sqrt p-2a|,\sqrt p)$, recovering $A$. This is precisely the reduction window by the equation. For $2a<\sqrt p$ it has length $2a$; otherwise the turn is $w\mapsto2a-w$. Thus $T$ is an involution fixing only the triple at $a=1$ ($a\mid w$ implies $a\mid p$). The union of the two matchings has a unique odd path between those two fixed points; all other components are even. This is the principal reduction path: for example the continued-fraction step for $(w+\sqrt p)/(2a)$ takes the new middle coefficient $2a\lfloor(w+\sqrt p)/(2a)\rfloor-w$, then changes the denominator to twice the new $A$. Compare `Z52D_PELLCYCLE.md` §1 (the W expansion, using cycle data as **forest roots**, not actual arms).

Hence an involution respecting those components and fixing only at marks needs a mark on that path. Even allowing moves between components, marking **all** triples at every successful $a$ gives even parity except when $a=1$ succeeds, since $T$ pairs the other fibres. One needs an asymmetric selection. The issue is worse than just missing a few exact coefficients: at near squares there is a growing forbidden region for (5.1).

### 5.2 A quantitative arm obstruction

**Theorem 4 (PROVED, elementary).** Suppose
$$H p=4L n^2+4B n+D,\qquad B^2<LD,\qquad a=h n,$$
where $B$ is integral and $H,L,D,n,h$ are positive integers. Put $E=D h$ and $V=\max(D,H)$. If $a$ is an arm in (5.1), necessarily
$$n\le 4 H E L\quad(\mathrm{II}),\qquad n\le 43 V^3 E^2 L^2\quad(\mathrm I).\tag{5.2}$$
No bound on $b,G,c,t$ is imposed. No hypothesis on primality is needed for this implication about (5.1).

*Proof.* Throughout the proof, once the leading coefficient in an integer identity $C n=Y$ is shown to be nonzero, we use $n\le |Y|$ and the triangle inequality. This covers negative as well as positive $C$.

*II.* Write $H t=4n j-D$ with $j$ a positive integer by the equation. Then $H b=Rn-cD$ with $R=4cj-Hh>0$ and
$$(h G R-L)n=hGcD+B+j.$$
If $hGR=L$, then $hGcD+j\ge 2\sqrt{hG c jD}>\sqrt{LD}$ since $4cj>R$, impossible. Moreover
$$hGcD+j\le (hGD+1)(R+Hh)/4\le hGR\cdot HE$$
since $c,j\le cj$, $R,Hh\ge1$. Suppose $n>4HEL$. Then $|B|<\sqrt{LD}\le HEL$ and $hGR(n-HE)\le Ln+|B|$, giving $hGR<2L$. Now $n\le hGR\cdot HE+|B|<3HEL$, impossible.

*I.* Set $k=(4G a^2+1)/t$, an integer since $b\equiv-a\bmod t$. Then $p+k=4Gac$. Write
$$H k=4n d-D,\qquad D t=4n j-H,$$
with $d,j$ positive integers by these congruences and $p t\equiv-1\bmod 4n$. Expand $kt=4G a^2+1$ and use the sum with $p$:
$$D j+H d=u n,\qquad D H G h^2=4jd-u,\qquad L n+B+d=H G h c,$$
with $u$ a positive integer. Thus
$$R d=E(L n+B)+cu,\qquad R=4c j-E>0,$$
where $D b=Rn-Hc>0$. Suppose $n>43V^3E^2L^2$, so in particular $n>2|B|$, $n>H(E+1)$ and $n>2D E$.

* If $Hd\ge Dj$, then $d\ge un/(2H)$. With $M=HEL$,
$$Ru\le3M+2Hcu/n\le 3M+Ru/2,$$
using $4c\le R+E\le R(E+1)$. Now
$$(Ru-M)n=RDj+HEB+Hcu.$$
The coefficient on the left cannot vanish: if $Ru=M$, then $RDj+Hcu\ge 2\sqrt{DH c j M}>HE\sqrt{LD}$ by $4cj>E$. Thus $n\le (R+E)(RD+Hu)/4+HE|B|\le 14 V M^2$, using $R+u\le Ru+1\le7M$, $R+E\le7M$, $|B|\le M$.
* If $Dj\ge Hd$, then $j\ge un/(2D)$, $R\ge2cj$ and $cu\le cj$. Hence $cdj\le 3ELn/2$, so $cdu\le 3N$ with $N=DEL$. Now
$$(4cdu-N)n=4cHd^2+DE(B+d)+Dcu.$$
If $4cdu=N$, then $DEd+Dcu\ge 2D\sqrt{E c d u}=DE\sqrt{DL}$, again excluding equality of the coefficient to zero. Consequently $n\le36HN^2+3N^2+N^2+3N^2\le43 H N^2$, using $d,cu,cd\le3N$ and $|B|\le N$.

Both contradict the assumed size. ∎

**Corollary 5 (PROVED).** Let $p=4X^2+1$. If $a/X=h/\ell$ in lowest terms, then
$$X\le4 h\ell^3\quad(\mathrm{II}),\qquad X\le43 h^2\ell^5\quad(\mathrm I).$$
Indeed use $n=(a,X)$, $H=D=1$, $B=0$, $L=\ell^2$. Thus **every** arm has $\max(h,\ell)\ge(X/43)^{1/7}$. Even for a relation $\ell a=r X+s$ with $r,\ell>0$, $s$ signed, all integral, put $Y=\max(r,\ell,|s|)$. Then
$$X\le (43\cdot5^5+1)Y^{15}.$$
Use $n=a$, $h=1$, $H=r^2$, $L=\ell^2$, $B=-2s\ell$, $D=r^2+4s^2\le5Y^2$, and $X\le\ell a+|s|$. Thus fixed shifts and fixed rational dilations of the growing principal coefficient are also excluded, with no restriction to first folds. This is not a bound for arbitrary functions of the period data.

**Sharp powers for $h=1$ (CONDITIONAL on Schinzel H).** In the first two bounds of Corollary 5 the powers of $\ell$ cannot be reduced, even at primes $1\bmod840$. Take $\ell$ odd divisible by 105, $j=(\ell^2+3)/4$, and use $X=\ell n$, $a=n$, $t=4jn-1$, $b=t-a$, $c=1$.

* II: $G=1$, $n=(j+1)/2=(\ell^2+7)/8$. Then $b=\ell^2 n+j$, giving (5.1).
* I: $n=((4j-1)j+1)/2=(\ell^4+5\ell^2+10)/8$, $d=n-j$, $G=4jd-1$. Then $G-d=\ell^2 n$, $(4nd-1)t=4Gn^2+1$ and $p+4nd-1=4Gn$, giving (5.1).

Take $\ell\equiv3\bmod8$ for II, $1\bmod8$ for I, so $n$ is even. Each polynomial $p(\ell)=4X^2+1$ is irreducible: modulo 3, $16p$ is respectively $z^6-z^4+z^2+1$ and $z^{10}+z^8+z^4+z^2+1$ with $z=\ell$. In these two quotients $z^{3^{m/2}}=-z$ for degree $m$, and the gcd with $z^9-z$ is 1 (direct cubing and division). Thus $z^{3^m}=z$ and the gcd tests at both maximal proper degree divisors give irreducibility. The specified progression modulo 840 gives integral polynomials with no fixed prime divisor: $p\equiv1$ at the primes dividing 840, and one can set $\ell\equiv0$ at any other prime. Apply H separately. No optimality claim in the two-variable height or affine bound.

### 5.3 Consequence for the odd component

**Exact cutoff (PROVED).** If $p=4aA+1$, (5.1) requires $A\ge3a-2$ in II and $A\ge3a-4$ in I. Indeed $t=4aj-1$ so in II $A=Gb-j\ge(4aj-1)-a-j\ge3a-2$. In I $k=4ad-1$ gives $j+d=ua$, $G=4jd-u$, $A=cG-d$. Hence $A\ge (4j-1)d-u\ge 3(j+d-1)-u\ge 3a-4$. Both cutoffs are attained as identities for $a\ge2$: take $j=c=1$, $G=1$ in II, $G=4a-5$ in I. No prime-value assertion here.

For $p=4X^2+1$ with $X\ge3$ the path in §5.1 consists precisely of
$$(a,w,A)=(1,2X-1,X),\quad(X,2X-1,1),\quad(X,1,X).$$
This is the classical short period in `Z52D_PELLCYCLE.md` Lemma 1.4. The cutoff kills $a=X$ for **every** lift. At the prime $p=14401$ ($X=60$), the $a=1$ first fold also fails: $(p+3)/4=3601=13\cdot277$ and $(3p+1)/4=10801=7\cdot1543$ have no divisor $2\bmod3$ (primes by trial division). Thus the principal component is barren for the first-fold rule.

**CONDITIONAL on Schinzel H.** For any fixed $K$, infinitely many such primes $p\equiv1\bmod840$ have no mark even allowing, simultaneously:

* any actual arm $1\le a\le K$, either progression through its first $K$ choices;
* every affine arm of Corollary 5 below the stated height threshold, both types, **all** lifts.

Indeed take $X$ a multiple of 210 and of every $4ajt$ with $1\le a,j\le K$, $t=4aj-1$. The first $K$ choices of each progression are exactly these $t$. Demand simultaneous primality of the distinct polynomials
$$4X^2+1,\qquad X^2/(aj)+1,\qquad t X^2/(aj)+1$$
in the progression variable. They are integral positive quadratics without roots over the rationals, jointly admissible by constant term 1. In either fold the quantity to be divided by $b$ is $j$ times the corresponding prime, which is $1\bmod t$. Every divisor therefore reduces to a divisor of $j$, incompatible with $b\equiv-a\bmod t$ since $a+j<t$. The growing-arm exclusion is unconditional by Corollary 5. This uses the near-square strategy of `Z52D_PELLCYCLE.md` Theorem 1.1 but a different support test. It leaves unrestricted lifts at bounded arms, and arms from other real cycles, untouched. The missing step is still a second involution forcing a mark, not a way of routing to an already known one.

## 6. Direct coupling through the trace: conductor growth

### 6.1 From a cubic to the real form

Instead of matching one coordinate, try to put the **whole** flag on a real form and specialize its hyperbolic matrix to a parabolic one. The proposed fibres are positive integers $X,Y,Z$ with
$$4XYZ=p(XY+YZ+ZX)+p^3s,\qquad s\in\mathbf Z_{\ge0}.\tag{6.1}$$
At $s=0$ these are exactly ES triples. At any fixed $s$ the fibre is finite: the least coordinate is at most $(1+s)p$ by division by $XYZ$; at fixed $X$ use
$$( (4X-p)Y-pX)( (4X-p)Z-pX)=p^2(X^2+p(4X-p)s).$$
Both factors are positive by (6.1). On the union of the $s=0,1$ fibres swapping $Y,Z$ has the sole fixed point $(p,p,p)$, hence gives odd cardinality. Indeed at zero there are no repeats; at one, $Y=Z$ gives $Y\mid p^3$, $Y>p/4$. For $Y\ge p^2$ we would have $0<X-p/4=(2p^3+p^2Y)/(4Y(2Y-p))<3/4$, impossible. The remaining $Y=p$ gives $X=p$. Even arbitrary common-coordinate moves on these two fibres leave the source barren at 193 (finite check below). We therefore looked for additional fibres supplied by the real quadratic field.

**Matrix dictionary (PROVED).** At least one coordinate is divisible by $p$. Take $X=pC$, and if exactly two are divisible, put the other one at $Y$. Write
$$x=4C-1,\quad y=4Y/p-1,\quad z=4Z/p-1,\quad S(w)=\begin{pmatrix}w&-1\\1&0\end{pmatrix}.$$
All three letters are positive. Take $h=p$ if exactly two coordinates are divisible, $h=1$ otherwise, and $L=\operatorname{diag}(h,1)$. Then
$$M=L S(z)S(x)S(y)L^{-1}=R I+4\begin{pmatrix}W&-e\\d&-W\end{pmatrix},\qquad R=8s+1,\quad W=C+2s,$$
$$d=(xY-pC)/(ph),\qquad e=h(xZ-pC)/p,\qquad de=C^2+xs=W^2-s(4s+1).\tag{6.2}$$
Indeed $xyz-x-y-z=2R$ by expansion; matrix multiplication gives the display. The conjugation removes the denominators:

* Type I ($p\nmid YZ$): $xYZ=pC(Y+Z)+p^2s$ forces $x=p t$, so $d=tY-C$, $e=tZ-C$.
* Type II ($Y=pN$, $Z=B$, $p\nmid B$): $d=(4CN-C-N)/p$, $e=xB-pC$, and $Bd=CN+s$, proving integrality.
* If all three are multiples of $p$, both entries are integral directly.

Here the names refer only to the divisibility pattern for positive $s$. Both $d,e$ are positive. Cyclic rotations of the word give conjugacy over $\mathbf Z[1/p]$ and need not be integral changes of basis.

**Pell contact** will mean (6.1) with $s>0$ and $s(4s+1)=p j^2$ for a positive integer $j$. This is precisely the trace condition $R^2-16p j^2=1$ for the real field of discriminant $p$. Put
$$g=\gcd(d,e,W),\qquad f=j/g.$$
Then $g\mid j$ by (6.2) and squarefreeness of $p$. In particular $f$ is invariant under integral unimodular conjugacy of $M$ by the entry ideal of $(M-RI)/4$. The form $[d/g,2W/g,e/g]$ has discriminant $4pf^2$; its usual content divides 2, so the **primitive order conductor** is $2f$ or $f$. In particular the maximal order requires $f=1$. Below, “conductor parameter” means $f$; the bounds also apply to the primitive conductor. We do not require primitivity before taking $g$.

### 6.2 A height inequality at every prime

**Theorem 6 (PROVED).** Let $i$ count the coordinates not divisible by $p$ ($0\le i\le2$). Every Pell contact satisfies
$$R+4j\sqrt p\le (2f\sqrt p+1)^{3-i}(2fp\sqrt p+1)^i.\tag{6.3}$$
Thus if $U$ is the least integer $>1$ with $U^2-pV^2=1$ for some integer $V$, then $729p^7 f^6>U^2$. At **28921 and 51913** this already forces $f>10^{91}$ and $f>10^{102}$ respectively (finite replay below), without assuming any particular power of a Pell unit.

*Proof.* First
$$g\mid C+2s,\quad g\mid Y+2ps,\quad g\mid Z+2ps;\qquad p\mid Y\ \Longrightarrow\ g\mid Y/p+2s$$
and likewise for $Z$. In fact $x\equiv-R\pmod g$, $R^2\equiv1\pmod g$, and $xY\equiv xZ\equiv pC\pmod g$ by (6.2). Use $2s(R+1)=4s(4s+1)$. For a multiple $Y=pN$ we have $xN-C=hd$ directly; for $p\mid Z$ in the chosen ordering $h=1$.

Put $\lambda=R+4j\sqrt p$. Expansion and $xyz-x-y-z=\lambda+\lambda^{-1}$ give
$$\prod_{w=x,y,z}\frac{w+\lambda}{w+\lambda^{-1}}=\lambda^2.$$
For a letter $w$, $(w+R)/(4j\sqrt p)=m/F$ with $m$ integral and $F=f\sqrt p$ or $fp\sqrt p$ according as its coordinate is divisible by $p$ or not, by the congruences. Here $m>F$. The factor is $(m+F)/(m-F)$, decreasing in $m$; at the least integer above $F$ its square root is at most $2F+1$ since $m^2-F^2\ge1$. Multiply and use $U\le R<\lambda$. ∎

### 6.3 Even small units: exclusion for Type II at full content

**Theorem 7 (PROVED).** For $p>17$ there is no Type II Pell contact with $f=1$. At $p=17$, $(X,Y,Z,s)=(34,170,6,4)$ has $(d,e,g,j)=(4,8,2,2)$.

*Proof.* As $(s,4s+1)=1$, there are two cases.

1. $s=p z_0^2$, $r^2=4p z_0^2+1$, $j=r z_0$. With $X=pC,Y=pN,Z=B$ the congruences above at $g=j$ give $C=z_0 a,N=z_0 b,B=z_0 c$, $c\equiv-2p^2z_0\pmod r$. Put $m=d/z_0$, $q=4z_0c-p$. Then $r\mid m$, $cm=ab+p$, $qm=a+b+4z_0p$ by (6.2). Since $q\equiv p\pmod r$ and $r\ge 2p-1$ (one of $r\pm1$ is a positive even multiple of $p$), $q\ge p$. Hence $q-c\ge p/2$, but $(q-c)m\le4z_0p$ by $a+b\le ab+1$, giving $q-c<2\sqrt p$.
2. $s=u^2/4$, $u^2+1=pv^2$, $j=uv/2$ with $u$ even. Put $(C,N,B)=(u/2)(a,b,c)$, integral in $a,b,c$ by the same congruences, $m=2d/u$, $q=2uc-p$. Then $v\mid m$, $cm=ab+1$, $qm=a+b+2u$ and $(q-c)m\le2u$. Write $D=v^2c-u/2$. We have $v^2q=2uD-1$, so $D\ge1$, and $v^2\mid4D^2+1$. If $v>1$, the quotient is $1\bmod4$ and greater than 1 (the numerator is not square). Thus $4D^2+1\ge5v^2>4v^2+1$, giving $D\ge v+1$ by integrality. In that case, or if $v=1,D\ge2$,
$$v^2(q-c)=(2u-1)D-u/2-1>2uv$$
since $u\ge4v$, contradicting $m\ge v$. Finally $v=D=1$ gives $q-c=3u/2-2>u$ since $u>4$, forcing $m=1$ and $2u-1=q=a+b+2u$, again impossible. ∎

### 6.4 Small conductors cannot supply a uniform bridge, even allowing Type I

**Theorem 8 (PROVED, elementary with the standard divisor bound).** For any fixed $\epsilon>0$, outside $O_\epsilon(T^{1-\delta})$ primes $p\le T$, $p\equiv1\bmod8$, **every** Pell contact has $f>p^{7/18-\epsilon}$ for some $\delta=\delta(\epsilon)>0$. This is an obstruction to the contact, not a density estimate for ES exceptions.

*Proof.* It suffices to take $0<\epsilon<1/36$. Work on $P<p\le2P$ and assume $f\le F=(2P)^{7/18-\epsilon}$. First discard primes admitting
$$u^2\pm1=p v^2,\qquad 1\le v\le P^{1-\epsilon},\quad u>0.$$
There are $O(P^{1-\epsilon+o(1)})$ of them: for each $v$, count $u\ll\sqrt P v$ in the $v^{o(1)}$ roots of $\pm1\bmod v^2$ (CRT, at most four at 2). We show that only one further exceptional set is needed.

**Positive-square branch** $s=p z_0^2$, $r^2=4p z_0^2+1$. By §6.2
$$ (C,Y,Z)=\frac{z_0}{f}(a,b,c),\qquad a\equiv-2p z_0 f,\quad b\equiv c\equiv-2p^2 z_0 f\pmod r$$
with $a,b,c$ positive integers. Substitution gives
$$4z_0abc=f(pa(b+c)+bc)+p^3 f^3.$$
If $z_0>2pf$, then $z_0abc\le p^3 f^3$. For $b\ne c$, $bc\ge r$. For $b=c$ we have $d=e$, so $W/g\ge p/2$ by factoring $(W/g)^2-(d/g)^2=pf^2$. Hence $a=r W/g-2p z_0 f\ge rp/4$ for large $P$. Thus in either case $abc\ge r$, and $z_0\ll pf+p^{5/4}f^{3/2}$. The coprime consecutive numbers $(r\pm1)/2$ have product $p z_0^2$; writing them as $u^2,pv^2$ in either order gives $z_0=uv$ and $v\ll (z_0/\sqrt p)^{1/2}\ll P^{2/3}$, already discarded.

**Negative-square branch** $s=u^2/4$, $u^2+1=pv^2$. Now $v>P^{1-\epsilon}$, so $u\gg\sqrt p v$ and $u/(pf)\to\infty$. With $(C,Y,Z)=u(a,b,c)/(2f)$ the integers satisfy
$$a\equiv-uf,\quad b\equiv c\equiv -puf\pmod v,\qquad 2uabc=f(pa(b+c)+bc)+p^2 f^3.$$
In particular $v\mid a^2+f^2$. If $p\mid Y$, replace $b$ by $b'=b/p$, integral by the strengthened congruence, $b'\equiv-uf\pmod v$. Thus $a,b'\gg\sqrt v$ since $f^2=o(v)$. The equation after division by $p$ gives $ua b' c\le p f^3$, hence $v\ll p^{1/4}f^{3/2}$, impossible. If $b=c$, again $W/g\ge p/2$, so $a=v W/g-uf\ge vp/4$ and $uabc\le p^2 f^3$ gives the same contradiction.

It remains to consider Type I with $b<c$. Now $p\mid4C-1$ gives $2u a\equiv f\pmod p$, so $A=(4a^2+f^2)/p$ is integral. As $c\ge v$, we get
$$ab\le p^2 f^3/(uv)\ll P^{2/3-\epsilon}=K,\qquad A b\ll K^2/P$$
using $a\gg\sqrt v\gg f$. Also $b\equiv pa\pmod v$, whence
$$Ab\equiv (Ap)a=(4a^2+f^2)a\equiv3a^3\pmod v$$
by $v\mid a^2+f^2$; no division by $p$ modulo $v$ is used. Thus $v\mid3a^3-Ab$, a strictly positive integer for large $P$ by the displayed size bounds. There are $O(K^3/P)$ possible pairs $(a,Ab)$ and, for each, at most $P^{o(1)}$ choices of $v$ by the divisor bound. For fixed $a,v$ the congruence determines $f^2<v$ uniquely. Now $p\mid4a^2+f^2$ leaves at most $P^{o(1)}$ primes. This costs $O(P^{1-3\epsilon+o(1)})$ in addition to the first discard. Summing dyadically proves the assertion, e.g. with $\delta=\epsilon/2$ in the stated small-$\epsilon$ range. ∎

### 6.5 Which Pell powers can occur?

**Scope of the trace test (PROVED).** In fact start with *any* positive integral triple and compute $s$ from (6.1) as a rational number. If the eigenvalue field of $S(z)S(x)S(y)$ is $\mathbf Q(\sqrt p)$, then $s(4s+1)=pj^2$ for a nonzero rational $j$, by the trace identity. Only $p$ can divide the denominator of $s$; negative $p$-valuation would give **even** valuation on the left versus odd on the right. Thus $s$, and then $j$, are integral. For $s=-n<0$, coprimality in $n(4n-1)=pj^2$ would make $4n-1$ a square or $p$ times one, impossible modulo 4. Hence (up to permuting slots and taking $j>0$) this is a Pell contact in §6.1. The eigenvalue field is unchanged by permuting the letters since the trace is symmetric.

**Theorem 9 (PROVED).** At every Pell contact, $\lambda=R+4j\sqrt p$ is the **least** unit $U+V\sqrt p>1$ of norm 1 with $U,V$ integral and $f\mid V$. In particular $M$ is not a proper power in $\mathrm{PSL}_2(\mathbf Z)$. No class number hypothesis is used.

*Proof.* Let $\lambda_0=U+V\sqrt p$ be the indicated minimum. These units form the part above 1 of a discrete multiplicative group (finitely many in a bounded interval above 1); division by the largest possible power gives $\lambda=\lambda_0^m$. Since $p\equiv1\bmod8$, $V$ is even and $U$ is odd. Also $U\equiv\pm1\bmod p$, so $U\ge2p-1$.

Use the product in Theorem 6. For each letter $w$, let $e_w=0$ if its coordinate is divisible by $p$, $1$ otherwise, and $m_w=p^{e_w}(w+R)/(4g)$, a positive integer by §6.2. Put $D=V/f$. Then
$$D m_w>p^{e_w} V\sqrt p=p^{e_w}(U-\lambda_0^{-1})>p^{e_w}U-1,$$
so $D m_w\ge p^{e_w} U$. Consequently
$$\frac{w+\lambda}{w+\lambda^{-1}}=\frac{D m_w+p^{e_w}V\sqrt p}{D m_w-p^{e_w}V\sqrt p}\le\frac{U+V\sqrt p}{U-V\sqrt p}=\lambda_0^2.$$
Thus $m\le3$. For $m=3$ equality holds throughout; in particular $x=4jU/V-R=2U$ by cubing, impossible since $x=4C-1$.

For $m=2$, $j=UV/2$ and $D=2g/U$ is even since $U$ is odd. Now $D m_w-p^{e_w}U$ is a **positive** odd integer. Using $4g=2UD$ and $R=2U^2-1$ gives
$$x=1+2U A,\qquad y=1+2U B/p,\qquad z=1+2U C'/p$$
for positive integers $A,B,C'$, with $p\mid B$ if $p\mid Y$, and similarly for $C'$. The trace equation becomes
$$p^2=p A(B+C')+B C'+2U A B C'.$$
This rules out $p\mid B C'$. Hence we are in Type I and $p\mid x$. Since $U\equiv\pm1\bmod p$, this gives $2A\equiv\pm1\bmod p$, so $2UA\ge (2p-1)(p-1)>p^2$, again impossible.

For the projective assertion, a proper root $N\in\mathrm{SL}_2(\mathbf Z)$ would commute with $M$ and have eigenvalues in the same quadratic field (act on the two eigenlines). Choose its sign for an expanding eigenvalue $U'+V'\sqrt p>1$ on the expanding line. Then $2U'$ is integral and $(2U')^2-p(2V')^2=4$ forces $2V'$ integral by squarefreeness. Odd $2V'$ would give a square $5\bmod8$; hence $U',V'$ are integral. In the common eigenbasis and therefore identically,
$$N-U'I=\frac{V'}{j}\frac{M-RI}{4}.$$
This implies $f\mid V'$ by the definition of $g$, contradicting minimality. ∎

**Corollary 10 (PROVED rel. Dirichlet and the usual ideal theory of quadratic orders).** Suppose the **primitive order of this particular contact** has odd narrow class number. Then $f=1$, and the unit is the base positive norm-one unit of $\mathbf Q(\sqrt p)$. For $p>17$ only Type I can remain. This is a necessary condition on a proposed use of odd class parity, **not** an assertion that all contact orders have odd class number.

*Proof.* Write $F$ for the primitive order conductor. If an odd prime $l\ne p$ divides $F$, choose a split prime $r\nmid Fp$ nonsquare modulo $l$, by Dirichlet and CRT (take $r\equiv1\bmod p$). The invertible ideal of norm $r$ in this order would have an odd power generated by a totally positive element, of norm an odd power of $r$. But elements of $\mathbf Z+F\mathcal O_{\mathbf Q(\sqrt p)}$ have norms square modulo $l$. Similarly $4\mid F$ is excluded by taking $r\equiv3\bmod4$. If $f$ is even then $d/g,e/g$ cannot both be even, since $(W/g)^2-(d/g)(e/g)=p f^2$ would force $W/g$ even too. Hence then $F=2f$, impossible. We conclude $f$ is a power of $p$.

In the branch $s=p z_0^2$, $r^2=4pz_0^2+1$, one has $f\mid z_0$ since $f\mid r z_0$ and $p\nmid r$. But $\lambda=(r+2z_0\sqrt p)^2$ contradicts Theorem 9. Thus $s=u^2/4$, $u^2+1=pv^2$, $j=uv/2$, and $f\mid v$. In particular $u/2\mid g$. The §6.2 congruences give
$$(C,Y,Z)=\tfrac u2(a,b,c),\qquad 2uabc=pa(b+c)+bc+p^2$$
for positive integers $a,b,c$. If $f>1$, then $v\ge p$ and $u\ge\sqrt{p^3-1}$. Thus
$$abc\le\frac{p^2}{2u-2p-1}<\frac34\sqrt p$$
using $p\ge17$ and $u>p\sqrt p-1$. Neither $Y$ nor $Z$ is divisible by $p$, so $p\mid x$ and $2ua\equiv1\bmod p$. Hence $p\mid4a^2+1$, an odd number $<3p$, so $4a^2+1=p$ and the product bound gives $b=c=1$. The equation now requires $a\mid p^2+1$, hence $a\mid2$; even $p=17,a=2$ fails since $4u=4p+p^2+1$ is impossible modulo 4.

We have $f=1$ and Theorem 9 applies (the integrality argument there excludes half-integral norm-one units). Type II is excluded above 17 by Theorem 7. If all coordinates are multiples of $p$, write $(C,Y/p,Z/p)=(u/2)(a,b',c')$. Then $2u a b' c'=a(b'+c')+b'c'+1\le4a b'c'$, impossible. ∎

**Two-slot consequence (PROVED, with the same inputs).** For $p>17$ a Pell contact with odd narrow class number of its primitive order **cannot have two coordinates equal to two corresponding denominators of an ES solution**, even allowing a permutation. If $p=4X_0^2+1>17$, there is no such contact at all.

First the surviving Type I case requires $\chi(v)=-1$. Indeed $x=pt$, $d=tY-C$ and $de=C^2+x(u/2)^2$. We have $(d/x)=1$: at an odd prime $l\mid d$, either $l\mid C$ so $x\equiv-1\bmod l$, or $-x$ is a nonzero square modulo $l$ by the product equation. In either case $(l/x)=(-x/l)=1$. If $2\mid d$ then $C$ is even since $4\mid u$ by $u^2+1=pv^2$, so $x\equiv7\bmod8$. But $(d/t)=(-C/t)=-1$ since $4C\equiv1\bmod t$ and $t\equiv3\bmod4$. Thus $\chi(d)=-1$. Since $g=j$ and $d/j$ is represented by the integral form of discriminant $4p$, Proposition 1 gives $\chi(j)=-1$. Now $j=uv/2$ and $u^2\equiv-1\bmod p$ gives $\chi(u)=1$, proving the requirement. In particular at $p=4X_0^2+1$ the base unit is $(2X_0+\sqrt p)^2$ by the bound $U\ge2p-1$ in Theorem 9; it has $v=1$, excluded.

More generally, without any class number restriction, if a prime $l\ne p$ divides both $g$ and $4s+1$, §6.2 gives $X,Y,Z\equiv p/2\bmod l$. No two coordinates $A,B$ of an ES solution can even share those residues: $4AB-p(A+B)$ would vanish modulo $l$, yet its product with the remaining denominator must be $pAB\not\equiv0\bmod l$. Consequently sharing two coordinates requires $r\mid f$ in the branch $s=p z_0^2$, and the entire prime-to-$p$ part of $v$ dividing $f$ in the branch $s=u^2/4$, since these divide $j=gf$. For odd narrow class number we have $f=1$ and $\chi(v)=-1$, which rules this out. ∎

**Why unrestricted powers are different (PROVED).** At $p=73$, $s=285156$, $j=66750$, $(X,Y,Z)=(146,3066,71310)$ gives $(d,e,g)=(4,499024,2)$, $f=33375$ divisible by 3. More generally **every ES solution gives Pell contacts at unbounded conductor**, without taking matrix powers. Keep $X,Y$ fixed, $D=(4X-p)Y-pX>0$, and take positive powers $R+V\sqrt p$ of a Pell unit congruent to 1 modulo $8D$ (finite unit group modulo $8D$ in $\mathbf Z[\sqrt p]$). Then $s=(R-1)/8$ is a multiple of $D$, $j=V/4$, and replacing $Z$ by $Z+p^3s/D$ gives (6.1). Apply (6.3). So a positive proof from this pencil would need more than one fixed order and more than a supply of hyperbolic units.

**Verdict (Assessment).** The odd principal path of §5 does not force an arm; leaving it requires a genuinely different transport. Even replacing the exact-coordinate test by conjugating a whole cubic flag to the real pencil encounters a conductor obstruction. In particular transporting the maximal-order parity directly by (6.2) fails, not just for a few short cycles. This says nothing against allowing arbitrary conductors and does not pair the noncertificate flags. The only ES marks used here are at $s=0$; no application to squares, to composite zeros, to numerator 8 or to one restricted slice is inferred. Replacing 4 by 8 would change the trace to $2+64s$ and remove the $s=1$ all-$p$ anchor. There is no positive forcing claim.

**Replay (one lane engine; R23 independent checks at 193 for the component and 28921, 51913 for the conductor floors).** `fibre` checks the factorization above, and the 193 component allows every common slot. `floor` gives $p$, zero-based convergent index, $U$ and the strict integer lower bound from (6.3). The first Pell solution occurs among the ordinary convergents of $\sqrt p$ by Legendre's criterion $|U/V-\sqrt p|<1/(2V^2)$. No search over large slack values or real conductors is required.

```sh
ulimit -v 900000; set -o pipefail
timeout 60 uv run --offline --no-project python -B scripts/z116_hparity_pell.py | diff -u data/z116/hparity/pell.txt -
```

## 7. A square-slack chamber and real unit transfers

**Construction (PROVED).** Instead of the cubic trace, make the two factors over the real field visible *before* a solution. Take
$$
 0<k<p,\quad k\equiv3\pmod4,\quad M=(p+k)/4,\quad D=(p-k)/2,
 \quad d=2w^2-D,\qquad 0\le w^2\le D
$$
with $w$ a nonnegative integer. Use the ordered pair $a,b/h$, with $a,b$ positive odd integers, $h=1$ or $p$, and $p\nmid b$ if $h=p$. Allow both orders (use the integral arm first in formulas when $h=p$). Impose
$$
 ph=kab+d(ha+b). \tag{7.1}
$$
Set $A=(a+1)/2$, $B=(b+h)/2$, $\Delta=4AB-hA-B$ and
$$
 r=(ka+d)/(2h),\qquad s=(kb+hd)/2,\qquad T=M+w^2+w\sqrt p.
$$
These are positive $r,s$ since $(ka+d)(a+b/h)=p+ka^2$ and similarly on the other arm. They are integral: when $h=p$, reduce (7.1) modulo $p$ and use $p\nmid b$. Thus the chamber is finite by the first of the identities
$$
 rs=(kp+d^2)/4=N(T),\qquad
 \alpha=aw+A\sqrt p,\quad \beta=bw+B\sqrt p,\qquad \alpha\beta=\Delta T,
 \qquad -N(\alpha)=r\Delta,\quad -N(\beta)=s\Delta. \tag{7.2}
$$
These follow by expansion using $k\Delta=p(hA+B)-4w^2(hA+B-h)$ from (7.1).

Swap fixes exactly $h=a=b=1$, $d=D=w^2$: indeed $a=b$ on the integral sheet requires $a\mid p$, and even $a,b\ge p$ is impossible since $k+d(1/a+1/b)\ge k-2D/p>1$. Retain all off-diagonals and only the diagonal $w=1$ ($k=p-2$). This gives a finite **odd** set. The obstruction below works even if the other diagonals are allowed as intermediates.

Marks are $w=0$, exactly the ES solutions with the last two slots ordered: use $(M,pA,pB/h)$ by (7.1). To check the converse, at least one but not all denominators are divisible by $p$. With two divisible denominators, the remaining $M$ satisfies $p/4<M<p/2$ by the reciprocal sum. With just one divisible denominator $pA$, write the others $M=gu\le B=gv$, $(u,v)=1$. Then $4A-1=pt$ and $tguv=A(u+v)$, so $A=Guv$ and $tg=G(u+v)$. Equality $u=v=1$ would give $t\mid2$ by $(t,G)=1$, impossible as $t\equiv3\bmod4$. Thus $t(p-2M)=2Gu(v-u)-1>0$, $t(2B-p)=2Gv(v-u)+1>0$. Hence $a=2A-1$, $b=2B-p$ are allowed. This also shows that $M$ is always the least denominator. The signs and integrality here are specific to $4/p$ and primality; e.g. replacing $4$ by $8$ in $M$ breaks the discriminant identity $D^2+kp=4M^2$. No restriction to one CRTWIND type, and no assertion about composite or square inputs.

**Theorem 11 (PROVED).** Work modulo rational rescaling, multiplication by arbitrary powers of $\sqrt p$ and arbitrary real quadratic units, and allow conjugation. At a mark all three factors $\alpha,\beta,T$ are equivalent to 1. At a nonmark **none** is, and neither is $\alpha/\beta$ off the diagonal. Thus a second pairing cannot reach a mark by matching one of these classes, even changing which factor is used. The identically rational diagonal quotient is not an allowed nonmark label.

*Proof.* At $w>0$ the norms in (7.2) are $p$-units. Indeed $d$ is odd, $|d|<p$, so $p\nmid rs$; also $p\nmid ab$ by (7.1) (on the integral sheet either divisibility implies both, already excluded). As in Theorem 9, all units, even of norm $-1$, have integral coefficients in $1,\sqrt p$ by reduction modulo 8. An element equivalent to 1, made primitive by removing the gcd of these two coefficients, must therefore have absolute norm $1$ or $p$: a unit or $\sqrt p$ times a unit already has coprime coefficients. Only $1$ could apply here.

For $\alpha$ the gcd is $g=(A,w)$ since $(a,A)=1$. Then $g\mid r\Delta$, hence $g\mid rB$. But $\Delta>AB$ since $\Delta-AB=(2B-h)A+(A-1)B>0$. Consequently
$$
 r\Delta/g^2>(A/g)(rB/g)\ge1.
$$
Similarly $g'=(B,w)$ for $\beta$ since $(b,h)=1$, and $g'\mid shA$ implies $g'\mid sA$ since $w<p$. For $T$, $rs\ge3p/4>w^2$. Finally $\alpha\overline\beta$ has $\sqrt p$ coefficient $(B-hA)w$, nonzero off the diagonal, and norm $rs\Delta^2>(B-hA)^2w^2$ since $\Delta>|B-hA|$. This excludes primitive norm 1 throughout. ∎

**All word lengths (CERTIFIED at 241, 2521, 3361, 12721, 28921, 51913; rel. ordinary quadratic ideal factorization).** At each off-diagonal nonmark at these primes, no $\alpha^i\beta^j$ with integers $(i,j)\ne(0,0)$ is equivalent to 1. This includes arbitrary products and quotients using $T$ or conjugates at that same state by (7.2). At a diagonal omit the identically rational relation $i+j=0$.

Indeed, for each split prime take the difference of the two ideal valuations, in a fixed order. The vector is additive; equivalence to 1 requires zero, and conversely zero suffices since the only ramified prime ideal is $(\sqrt p)$ and inert factors are rational. For an integral element $x+y\sqrt p$, the absolute differences are the prime exponents of
$$
 n(x+y\sqrt p)=|x^2-py^2|/\gcd(x-y,2y)^2
$$
when the norm is prime to $p$: the denominator removes the rational integer content in the **maximal** order. This handles 2 as well. In particular Theorem 11 also excludes nonzero powers of its elements. Put $X=n(\alpha),Y=n(\beta),Z=n(T)$; a relation requires nonzero proportional vectors for the two arms. Taking absolute values coordinatewise, either $Z=XY$ or $\max(X,Y)=Z\min(X,Y)$. Also $Z$ and $\min(X,Y)$ must be comparable by divisibility. No state passes both tests. This is only an obstruction to a transfer by a word **from one state**. Neither products across different states nor changes of ideal valuations by other moves are excluded.

**Why the prime restriction matters (PROVED).** For any positive odd $m$ put $A=(2^m+1)/3$ and suppose $p=(6A+1)^2-8$ is prime (e.g. $41,353,4481$ for $m=1,3,5$; no infinitude assertion). Take $k=7,h=1,B=3A,w=3A,d=7-6A$; these satisfy (7.1) and $D-w^2=9A^2+6A-7>0$. With $t=(6A+1+\sqrt p)/2$,
$$
 \alpha=2A(t-2),\qquad \beta=6A(t-1),\qquad T=6At.
$$
The three parenthetical factors $t-2,t-1,t$ have content 1 in the maximal order and norms $-2^{m+2},-2^{m+1},2$. Thus the difference vectors have only one coordinate, above 2; those of the arms have opposite signs since they sum to the vector of $T$. Exactly the multiples of $(m+1,m+2)$ give relations. For instance at 41, $\alpha^2\beta^3=55296(32+5\sqrt{41})$. A formal unit match here does not supply an ES solution.

**Mixing states (PROVED, numerical instances by §6 replay).** A weaker length obstruction survives even with letters from arbitrarily many states at the same prime. Take a product of $L$ letters $\alpha,\beta,T,\alpha/\beta$ or their inverses or conjugates. Suppose the product is $q(\sqrt p)^j\epsilon$ with $q\in\mathbf Q^\times$, $j\in\mathbf Z$, $\epsilon$ a unit other than $\pm1$. Then
$$
 (4p/3+2)^L> U^e,\qquad e=1\text{ if }N(\epsilon)=-1,\quad e=2\text{ if }N(\epsilon)=1,
$$
where $U$ is from Theorem 6. Indeed $\rho(x)=|x/\bar x|$ is multiplicative; at a nonmark both arm ratios exceed 1 and multiply to
$$
 \rho(T)\le\frac{\sqrt{p+k}+\sqrt p}{\sqrt{p+k}-\sqrt p}<4p/k+2
$$
by $M+w^2\ge2w\sqrt M$. This bounds both $\rho$ and its reciprocal for every allowed letter, also at marks. On the product the larger ratio is $\max(|\epsilon|,|\epsilon|^{-1})^2>U^e$ by the least norm-one unit (squaring first for norm $-1$). Thus at $28921,51913$ one needs respectively at least **64, 68** letters, or **127, 136** for norm $+1$: compare powers of $38564,69220$ with the two recorded $U^e$. The nontrivial-unit hypothesis is automatic for a product of unconjugated $\alpha,\beta,T$ with positive exponents including a nonmark, if equivalent to 1. Signed products can instead cancel to a rational; this bound says nothing in that case.

**Replay (one lane engine; R33 independently checked the identities at 73, 193, 241 and the mark decoder also at 409, 2521, 3361, 28921).** For each $k,w$, skip $(k,d)>1$ by (7.1). Enumerate the smaller divisor of $(kp+d^2)/4$ in the progression $2hr\equiv d$ or $2s\equiv hd\pmod k$ according to which factor is smaller, and recover $a,b$. Count one orientation. Columns: prime, marks (independently checked against z115 `exits`), all diagonals before selection, off-diagonal nonmarks, those passing the product/ratio test, survivors after divisibility.

```sh
ulimit -v 900000; set -o pipefail
timeout 60 uv run --offline --no-project python -B scripts/z116_hparity_words.py | diff -u data/z116/hparity/words.txt -
```
