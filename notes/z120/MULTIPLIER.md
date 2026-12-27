# z120 MULTIPLIER — independent square lifts at one prime

## §0

Result: Two short clean Type I lifts with coprime square multipliers can interpolate to ES only at a shared normalized prime slot; there is a cross-gcd splice there, but even the clean counts at every nontrivial subproduct can be prescribed independently of descent at that slot.
Label: PROVED (A, B, B′ and splice elementary; supply observation rel. Linnik; C and its consequences rel. §6 sieve, Linnik and zero-density inputs); EVIDENCE (one-engine examples §7).
Scope: Convex combinations in reciprocal coordinates, and a joint obstruction at one inverse level. Neither a proof nor a disproof of ES; no general large-prime assertion of solubility.
Review: none
Triage: BARRIER-SCOPED
STATUS delta: none

## 1. The common prime sees the weights

Fix a prime $p\equiv1\pmod8$. For $n=p s^2$, $s>1$ odd and prime to $p$, start with a clean Type I triple $(X,Y,nZ)$, i.e. $n$ coprime to $XYZ$. The order of the first two slots may be chosen. With
$$
 f=4X-n,\qquad k=(4Z-1)/n,\qquad F=f/s^2,\quad Q=s^2 k,\quad G=1/Q,
$$
$f,k$ are positive integers, both 3 modulo 4: multiply the equation by $nZ$ and use the units. Also $(s,f)=1$. After division of denominators by $s^2$, the reciprocals are, up to permutation,
$$
 R(p)=\left(\frac4{p+F},\quad\frac4{p+G}-\frac4{p+F},\quad\frac4p-\frac4{p+G}\right).
 \tag{1}
$$
Call the last position, $1/(pZ)$, the prime slot. Indeed $4Z=pQ+1$. The first position is the leading slot if the parameters are small. In Liu II ([Zenodo 25677214](https://doi.org/10.5281/zenodo.25677214), unrefereed) §§6.1–2 one has $X=gAC, Z=gAB, fk=4gA^2+1$; it is this determinant, not just the gcd, that controls the supply. I use the identities, not the paper's almost-all results.

For orientation take any number of rows with positive weights $w_i/N$, $w_i$ integral, $N=\sum w_i<p$. If all three means are unit fractions, write $T_j$ for their denominators and $a_j$ for the sum of weights $w_i$ putting the prime slot in column $j$. Reducing $Np/T_j$ modulo $p$ shows that
$$
 p\mid T_j\ \Longleftrightarrow\ a_j>0,\qquad 4 a_j (T_j/p)\equiv N\pmod p\quad(a_j>0).
$$
Indeed $v_p(T_j)\le1$ by the row valuations. All three columns occupied is impossible since then $4\le3$. If two are occupied in a midpoint, the output would be $(u,pv,pw)$ with $2v\equiv2w\equiv1\pmod p$. Thus $1/v+1/w\le4/(p+1)$, whereas $u\ge(p+3)/4$ requires $1/v+1/w=4-p/u\ge12/(p+3)$. This uses **no size bound** on the two lifts. Compare [z100 MULTIPLE](../z100/MULTIPLE.md), where both rows use a common multiplier but need not be clean of this type.

**Supply check (Liu II §6.2, rel. Linnik; included to locate exactly what can be chosen).** For fixed eligible $g$, $(-g/p)=-1$, and any $M\ge1$, one can take $s$ prime, $s\equiv1\pmod M$, with $s,f,k\ll(2gM)^{O(1)}$. Indeed take two distinct primes $f_i\equiv-p\pmod{4g}$ of size $(2g)^{O(1)}$ by Linnik, imposing 1 modulo the first for the second. They split for $-g$ since the associated odd character has conductor dividing $4g$ and takes 1 at $-p$. Each $f_i$ is 3 modulo 4, so choose roots of $4gA^2=-1$ modulo the two primes with opposite Legendre signs. Take $A$ prime in these classes, 1 modulo $4g$, larger than $M,f_1,f_2$ by imposing 1 modulo a large enough power of two. Linnik gives polynomial size; $A\ne p$ by its character. Reciprocity gives $(f_1 f_2/A)=-1$, so for one $f$ the congruence $ps^2=-f\pmod A$ has a unit solution. Fix a lift modulo $A^2$ avoiding divisibility by $A^2$ and impose $s\equiv1\pmod{\mathrm{lcm}(4g,M,f)}$. Take $s$ prime there by Linnik; $s\ne p$ by the character. Now $k=(4g A^2+1)/f$, $C=(ps^2+f)/(4gA)$ and $B=(ps^2 A+C)/f$ are integral, with $(A,C)=1$ and $4gAB=ps^2k+1$. Thus $(gAC,gBC,ps^2gAB)$ is clean of exact gcd $g$: $C$ is a unit at $ps$, and $(A,B)=(B,C)=1$ by the formulas. Every prime in the progression works, with the size bound for the chosen least one. With $g,M=p^{o(1)}$, even a fixed number of successive such launches, including earlier $Q$'s in later $M$'s to ensure increasing $Q$, can have $f,Q=p^{o(1)}$. This is precisely where a transverse transfer would be useful.

## 2. Short secants: no bound on either weight denominator

**Theorem A.** Take two rows (1) with coprime $s_1,s_2>1$, allowing *all* permutations. Put $H=\max_i(f_i,Q_i)$. For $p>H^{C_0}$, with an absolute constant $C_0$, **any convex combination** giving three positive unit fractions must use the same prime slot in the same position, with $Q_1=Q_2$. Thus it retains $pZ$ and is Type I. In particular every transverse secant, even with arbitrarily chosen real weights, costs a fixed power of $p$ in these parameters. This is not a bound for unrestricted large lifts. Compare [z93 DIRECT §§6–8](../z93/DIRECT.md) (different donors, finite tests) and [z116 REMDESC §§5–6](../z116/REMDESC.md) (small modular slopes). Here we use exact identities at other values of the parameter after forcing a short chart.

Throughout this proof **short** means bounded in absolute value by $H^{O(1)}$, for rationals bounding both numerator and denominator. Every use involves a bounded number of fixed-degree operations. We take $C_0$ sufficiently large for all the inequalities; equivalently argue on a putative countersequence with $\log H=o(\log p)$. Equalities modulo $p$ between short rationals are then equalities over $\mathbb Q$.

Multiply the reciprocals by $p/4$ to give shares summing to one. As functions of a variable $P$ replacing $p$, a row has entries
$$
 U_i=\frac P{P+F_i},\qquad V_i=\frac{P(F_i-G_i)}{(P+F_i)(P+G_i)},\qquad W_i=\frac{G_i}{P+G_i}.
$$
At $P=0$ it is the vertex $W_i$, with derivatives in the other positions
$$
 J_i(U)=1/F_i,\qquad J_i(V)=Q_i-1/F_i.
$$
At infinity it is the vertex $U_i$. Each share at $p$ is $\ge1/(4Hp)$, since $F_i/G_i=f_i k_i\ge9$, $1/H\le G_i<F_i\le H$; the two nonleading ones are $O(H/p)$. Hence each target denominator is $\le Hp^2$. The $F_i$ are distinct nonintegers (reduced denominators $s_i^2$), and none is $1/m$ for integral $m$. No $J_i$ is $1/m$ either: the reduced numerators are $s_i^2$ and $s_i^2(f_i k_i-1)$. The rows are distinct so the weight $\lambda$ on row 1 is rational; neither endpoint alone is integral.

### 2.1 Forcing a short target chart

Use the elementary prime normalizations of [z84 GEOM_LATTICE §2](../z84/GEOM_LATTICE.md), with letters renamed; $(a,b)=1$. In Type I the two units are $gac,gbc$ and the prime slot $pZ_*=pgab$, with $4gab=pq_*+1$, $a+b=q_*c$, $q_*\equiv3\pmod4$. In Type II the unit is $u=gab\le p/2$ and the other slots $pv,pw$ with $v=gac,w=gbc$, $4gab=p+t$, $a+b=tc$. All labels are $p$-units (for II, $p\mid c$ would give $a+b\ge p$, impossible since $a+b\le ab+1$). The labels are positive. Denote the share vector of the output by $T$ below.

**Coincident prime positions.** If the $Q_i$ also agree, their common fraction is unchanged, and the remaining sum $Q_1/Z_1$ has valuation zero at $p$; neither one remaining $p$-multiple nor three in total is possible. This is the conclusion. Otherwise $W_1(p)-W_2(p)$ has valuation one. The weight must be $p$-integral. In fact if both leading positions are the same, this position is the unique large share, so its target denominator is prime to $p$; the $U$ difference has valuation one. If the leading positions differ, each of the two differences outside the common prime position has valuation one (the $J$'s differ by numerator parity). A weight of negative $p$-valuation could only have valuation $-1$ (the output shares are $p$-integral), and would put a $p$-multiple in **both** those positions, leaving the tiny common position as the Type II unit, impossible since its share would have to be at least $1/2$. Thus the output is Type I with the common prime position; $q_*\le4H$. Comparison there modulo $p^2$ gives $q_*\equiv\lambda Q_1+(1-\lambda)Q_2\pmod p$, so $\lambda\bmod p$ is a short rational.

**Distinct prime positions.** Call the shared ordinary position $x$, and the two prime positions $y,z$ respectively. The difference in column $y$ is a $p$-unit, so again $\lambda$ is $p$-integral (every output share is $p$-integral). Modulo $p$ the shares are $(0,\lambda,1-\lambda)$. In Type I rename the donors so $y$ is the prime position and $\lambda\equiv1$. In Type II, $4\lambda v\equiv4(1-\lambda)w\equiv1$.

**Type I short list.** In either placement of the prime positions the target has $q_*\le4H$; in a column ordinary for **both** donors (use $x$ for distinct placements), say $gac$, divide the share by $p$ and reduce. Thus $b/c\equiv1/(4gac)\equiv J\pmod p$ for a short rational $J$ (the indicated mean of two $J_i$'s using the short weight representative). If $b/c=J$ over $\mathbb Q$, then $a/c=q_*-b/c$ is also short, hence $a,b,c$ are short by coprimality. With $G_*=1/q_*$ the shares are
$$
 \mathrm{I_b}:\qquad \rho\frac P{P+G_*},\quad (1-\rho)\frac P{P+G_*},\quad \frac{G_*}{P+G_*},\qquad \rho=b/(a+b).
$$
Otherwise some $a$ or $b$ is $\ge p/H^{O(1)}$ by clearing the congruence and $c\le a+b$. Say it is $b$. Then $ga$ is short by $4gab=pq_*+1$. Hence $h=4gac-p=(4ga^2+1)/q_*$ is a short positive integer. The chart $\mathrm{I_a}$ is exactly $(U_*,V_*,W_*)$ with $F_*=h,G_*=1/q_*$, up to ordering.

**Type II short list.** Only distinct placements remain. In column $x$, division by $p$ and reduction now give
$$
 1/u\equiv J_1(x)/v+J_2(x)/w,\qquad c\equiv J_1(x)b+J_2(x)a\pmod p.
$$
If exact over $\mathbb Q$, then $t\le1/\min J_i(x)$ is short by positivity, and $(1-tJ_1(x))b+(1-tJ_2(x))a=0$ forces $a,b$ short, as neither coefficient vanishes. This gives
$$
 \mathrm{II_a}:\qquad \frac P{P+t},\quad \frac{\beta t}{P+t},\quad \frac{(1-\beta)t}{P+t},\qquad \beta=b/(a+b).
$$
Otherwise again some label, say $b$, is $\ge p/H^{O(1)}$. Both $ga$ and $c$ are short by $u\le p/2$ and $w\le Hp$. Then $v=gac$ is short, $(4v-1)b=cp+a$ and
$$
 \mathrm{II_b}:\qquad \frac{\kappa P}{P+\tau},\quad B,\quad \frac{\kappa\tau}{P+\tau},\qquad B=1/(4v),\quad \kappa=1-B,\quad \tau=a/c.
$$
These are in $x,y,z$ order, swapping rows and $y,z$ together as needed.

### 2.2 The secant would have to be an identity

The three share vectors have zero determinant at $P=p$. After clearing denominators the polynomial is of bounded degree with short integral coefficients. Hence it vanishes identically by the integer root bound. We can work over $\mathbb Q(P)$ with a **variable** affine weight $\lambda(P)$. At 0 or infinity, when the donor vertices differ, the weight is regular there with the indicated affine limit (compare a coordinate where they differ). Even if the leading vertices agree, the target limit at infinity must be in their convex hull: at the actual $p$ all shares are within $H^{O(1)}/p$ of these limits and any nonzero limiting share is at least $H^{-O(1)}$.

One pole rule will be useful. At $P=-F_i$ the two nonprime entries of row $i$ have opposite simple poles. If $T$ is regular there, the target entry in row $i$'s **prime position** must equal the other donor's entry there. Indeed the other row is regular, so the coefficient of row $i$ vanishes there. Likewise at $-G_i$ when the other row is regular, it is the **leading position** that must agree.

**Aligned Type I, $Q_1\ne Q_2$.** In the common prime position equality gives $\lambda=C(P+G_1)/(P+G_*)$, $1-\lambda=C'(P+G_2)/(P+G_*)$ for nonzero constants. In either other column multiplying the target by $P+G_*$ leaves at most one pole. The weighted sum has two, at the distinct $-F_i$. Impossible.

**Separated Type I.** The prime position of $T$ is $y$. For $\mathrm{I_a}$, comparison at zero gives $T_x'(0)=J_1(x)$ since $\lambda(0)=1$. This cannot be $1/h$. If it is $q_*-1/h$, its reduced numerator is even, so $x$ is the $V$ position in both $T$ and row 1. Thus $z$ is leading for both. At $-F_2$ the pole rule gives $U_*=U_1$ there, impossible since $h\ne F_1$. For $\mathrm{I_b}$ use order $x,z$ for the two nonprime shares. The leading positions must be $z,x$ respectively with limiting weights $1-\rho,\rho$. At $-F_2$ agreement in $z$ gives $G_*=(1-\rho)F_1+\rho F_2$. But the leading term at infinity in $y$ gives $G_*=(1-\rho)G_1+\rho(F_2-G_2)$, strictly smaller.

**Separated $\mathrm{II_a}$.** At least one leading position is $x$, say row 1's. If row 2 leads at $y$, comparison at infinity in $z$ gives $(1-\beta)t=F_1-G_1$. Agreement at $-F_2$ in $z$ therefore gives
$$
 t=F_1+G_1-F_1G_1/F_2.
$$
Multiplying by $s_1^2 k_1 f_2$ leaves the noninteger term $-f_1s_2^2/s_1^2$, impossible. If both lead at $x$ and $G_1\ne G_2$, agreement at $-G_1$ in $x$ would give $t=F_2$. If both lead at $x$ and $G_1=G_2=G$, comparison in $x$ gives $\lambda=C(P+F_1)/(P+t)$, $1-\lambda=(1-C)(P+F_2)/(P+t)$, $t=CF_1+(1-C)F_2$. Cancellation of the pole at $-G$ in $y$ requires $C(F_1-G)=(1-C)(F_2-G)$. Thus
$$
 t=\frac{2F_1 F_2-G(F_1+F_2)}{F_1+F_2-2G}.
$$
At any prime dividing $s_1$, $v(F_1)<0$, $v(F_2)\ge0$, $v(G)\le v(F_1)$. The numerator has valuation $v(G)+v(F_1)$, the denominator at least $v(G)$, contradicting integrality.

**Separated $\mathrm{II_b}$.** Leading positions are $x,y$ respectively. If $\tau\ne F_1$, agreement in $y$ at $-F_1$ requires $B=F_1/(F_1-F_2)\notin(0,1)$. Otherwise at 0 we have $\lambda(0)=B$. Comparing first derivatives in $x$ gives
$$
 (\kappa-B)/\kappa=F_1(1/G_2-1/F_2).
$$
The left side $(4v-2)/(4v-1)$ has 2-valuation one, the right at least two by $4\mid f_2 k_2-1$. This finishes the proof. ∎

### 2.3 A shared level, even allowing repeated multipliers

**Addendum.** If $Q_1=Q_2=Q$ but the prime positions are different, drop the coprimality of $s_1,s_2$, even allowing the same row twice with permutations. Under the same size hypothesis a match requires $F_1\ne F_2$, both rows leading at $x$, and
$$
 \frac{2F_1 F_2-G(F_1+F_2)}{F_1+F_2-2G}\in\mathbb N,\qquad G=1/Q. \tag{2}
$$
Indeed §2.1 for distinct placements used no coprimality, nor did the passage to an identity. At $-G$ each donor has a pole with opposite nonzero residues outside its leading position. If the leading positions differ, the two residue vectors span the plane of sum zero. A regular target there is impossible by the double-pole coefficient in the determinant. For Type I a pole there would give $G_*=G$ and the paid entry at $y$ unchanged from row 1, impossible since the other donor has a nonintegral normalized denominator there. For $\mathrm{II_b}$ a pole requires $\tau=G$ and the leading positions are $x,y$. The derivatives at zero would then give $B/F_1=\kappa/F_2$, impossible since $F_2/F_1\equiv1\pmod4$ while $\kappa/B=4v-1$. Type $\mathrm{II_a}$ has no pole there. Thus both donors lead at $x$. Equal $F_i$ would fix a nonintegral denominator; $\mathrm{I_b},\mathrm{II_b}$ are excluded at infinity and $\mathrm{I_a}$ by $T_x'(0)=1/F_1\ne 1/h$. The common-leading calculation for $\mathrm{II_a}$ gives (2). ∎

## 3. More than two donors

**Theorem B (bounded arithmetic weight).** For any number $r\ge2$ of rows with distinct $s_i$ and positive integral weights of total $N$, a unit-fraction mean implies
$$
 p\le16 N^3 B^3,\qquad B=\prod_{a/b}(a+b),
$$
where the product uses each distinct reduced shift $0,F_i,G_i$ once. No choice of active columns is imposed. Thus for fixed $r$ the weights or some lift parameter must have power size, even in the aligned case.

Choose a column with a leading term. In that column the weighted sum of reciprocals divided by 4, as a function of $P$, is $L(P)/D(P)$ with $D=\prod (bP+a)$ and $L$ an integral polynomial of degree $m-1$, $m=\deg D$. It has nonnegative coefficients by taking the differences in (1) before clearing. Its coefficient 1-norm is $\le 2NB$. There are at least two distinct poles: each nonprime-position donor gives its private $-F_i$, and any prime-position donor gives a positive residue at 0. Thus $D/L$ is not linear. Write $A$ for the leading coefficient of $L$, and $A',d,d'$ for its next coefficient and the top two of $D$. Then
$$
 E=A^2D-(A d P + A d'- A'd)L
$$
is nonzero of degree at most $m-2$ with norm $\le16N^2B^3$. Integrality forces $L(p)\mid N E(p)$. Above the stated bound this is a nonzero multiple of absolute value $<p^{m-1}\le L(p)$, impossible. ∎

### 3.1 A larger weight range by matching signed moments

**Theorem B′.** Permit any number of rows with positive weights $w_i/N$ as above, including repeated rows or multipliers. Set $H=\max_i(f_i,Q_i)$ and $d=\#\{Q_i\}$. If
$$
 p>C H^{60(d+1)^2} N^{3/2}
$$
for a sufficiently large absolute constant $C$, any unit-fraction mean has **all** prime slots in the same position with **identical** $Q_i$. In particular at the failed level of §5(2), even using the whole supply, a match would need weight denominator $N\gg p^{2/3}/(\log p)^{O(1)}$. The exponent 60 is just slack. The key distinction from B is that the cost counts different $Q$'s, not the number of $F$'s.

Write $h(r)=r/(p+r)$. The shares are $1-h(F_i), h(F_i)-h(G_i), h(G_i)$. All arguments lie in $[1/H,H]$ on the grid $1/D$ for $D=\mathrm{lcm}_i Q_i\le H^d$. Use weights $w_i$ of total $N$. By §1, if the prime positions agree the target is Type I. Then $h(1/q_*)$ is the mean of $h(G_i)$, so $q_*\le H$. Replacing $p h(r)$ by $r$ costs at most $H^2/p$, below the spacing $1/(N D q_*)$. Thus $1/q_*$ is the exact mean of the $G_i$, forcing all equal by strict concavity.

Otherwise by §1 there are two occupied prime positions $y,z$ and the target has denominators $(u,pv,pw)$ as in §2.1. Use $a_i,b_i$ now for the **total weights** assigning a prime and a leading slot to column $i$, respectively. Every share differs from $b_i/N$ by at most $H/p$. If neither $y$ nor $z$ ever leads, $h(t)$, $t=4u-p$, is the mean of $h(F_i)$. Then $t\le H$ and the same spacing and concavity force $F_i=t$, impossible by nonintegrality.

**Two leads.** Suppose $b_y,b_z>0$. Put $v_y=v,v_z=w$. For $i=y,z$ we have $v_i\le N/2$, since $1/(4v_i)\ge1/N-H/p$. Write
$$
 4v_i a_i=N+p k_i,\qquad e_i=N-4v_i b_i,\qquad |e_i|\le4v_i N H/p
$$
with $k_i$ integral by §1 (local notation). By the Type II formulas, $v w=u r$ for an integer $r$ and $4v w=v+w+rp$. Thus $v_i>p/(2N)$ and $b_i\ll N^2/p$ (here $N^2>p$). In particular $e_i>0$: the nonleading rows give at least $(N-b_i)/(4Hp)$ in total shares while the leading deficit is at most $b_i H/p$. Consequently $k_i>0$ as well: $k_i\ge0$, and $k_i=0$ implies $|a_i-b_i|\le NH/p<1$. Now $N r=k_y w+k_z v$, so
$$
 N(4r b_y b_z-k_y b_y-k_z b_z)=-k_y b_y e_z-k_z b_z e_y.
$$
The right side is strictly negative but $O(HN^4/p^2)$, hence $<N$ in absolute value for the stated sufficiently large $C$: use $k_i b_i\le N^2/p$. This is impossible.

**One lead.** Suppose $b_y=b>0$, $b_z=0$, $a_y=a$. Use $v\le N/2$, $4v a=N+p k$, $e=N-4v b$, $|e|\le4vNH/p$. Put $A=a-b$, $B=N-b$, and $J=e/k$ if $k>0$. If $k=0$ then $a=b,e=0$ and take $J=0$; if $k>0$ then $b/a\ll N/p$ since $4vb\le 2N$. Use the exact Type II expression $1/(4w)=(1-1/(4v))h(\tau)$ with $\tau=a'/c'$ in the labels $v=g a' c'$ of §2.1. The $z$ share is between $1/(4Hp)$ and $H/p$, so $1/(4H)\le\tau\le 2H$, $c'\le2\sqrt{HN}$ by $v\ge\tau c'^2$.

Let $Y,Z$ be the signed measures giving the corrections in $y,z$: each row of weight $w_i$ contributes $w_i$ times $-\delta_{F_i}$ at a leading position, $\delta_{F_i}-\delta_{G_i}$ at the other ordinary position and $\delta_{G_i}$ at the prime position. Write $Y_j,Z_j$ for their $j$th moments, $Y(h),Z(h)$ for their integrals against $h$. Then
$$
 Y(h)=e/(4v)=A h(J),\qquad Z(h)=(B-Y(h))h(\tau),
$$
since $4v A=pk+e$. Even if $J$ is signed, $p+J$ is nonzero for $k>0$ by this equality and $a>b$.

**Exact moments.** Through degree $n=2d+5$ we have
$$
 Y_1=AJ,\quad Y_{j+1}=JY_j,\qquad Z_1=B\tau,\quad Z_{j+1}=\tau(Z_j+Y_j)\qquad(1\le j<n).
$$
Here are the rounding details. Using $p h(x)=x-xh(x)$, the first identity for $Y(h)$ gives $Y_1-AJ=Y((x-J)h)$. Clear $D\max(1,k)$; then the right side is smaller than one since $k+|e|\ll HN^2/p$. Thus $Y((x-J)h)=0$. Iterating, a zero $Y(x^{j-1}(x-J)h)$ gives $Y_{j+1}-JY_j=Y(x^j(x-J)h)$; clear $D^{j+1}\max(1,k)$ and round again. For $Z$, start with $Z_1-B\tau=Z((x-\tau)h)-\tau Y(h)$, and repeat with $Z(x^j(x-\tau)h)-\tau Y(x^j h)$, clearing $D^{j+1}c'$. Uniformly for $0\le j<n$ the cleared bounds are
$$
 \ll D^{j+1} N H^{j+2} (1+HN^2/p)/p,\qquad
 \ll D^{j+1} N H^{j+2}\sqrt{HN}/p
$$
respectively by total variation $\le2N$. Both are below one by the hypothesis. At fixed $d$ the moment order does not grow with the number of rows.

**Support contradiction.** These identities give $Z(x^j(x-J)(x-\tau))=0$ through the available degrees for $j\ge1$. With $\mathcal G=\{G_i\}$, test
$$
 x(x-J)^2(x-\tau)^2\prod_{G\in\mathcal G}(x-G)^2.
$$
In $Z$ the $F$-atoms are all positive (total $a$), since $z$ never leads, and no $F_i$ is a $G$. Thus each such atom lies at $J$ or $\tau$. The same is true of every nonzero $G$-atom: isolate it using $x(x-J)(x-\tau)$ times the factors $x-G'$ for all other $G'$. The signed mass on $\mathcal G$ is $N-2a\ne0$ since otherwise $2v\equiv1\pmod p$, impossible for $2v\le N$. Thus one of $J,\tau$ is an $F$, the other a $G$, and $k>0$.

If $\tau$ is the $G$, $B\tau=Z_1=aJ+(N-2a)\tau$ forces $b/a=2-J/\tau$, a positive rational at least $1/H$ since $1/\tau$ is integral and $J$ has denominator $\le H$. This contradicts $b/a\ll N/p$. If $J$ is the $G$, put $c=N-a-b$. Then $c\tau=(c-A)J$, hence $c>A$ since $A>0$. But the $Y$ identities give zero against $x\prod_{G\in\mathcal G}(x-G)^2$ since it vanishes at $J$ and has no constant term. Among the $F$ terms of this test there is positive weight $c$ and negative weight $b$, and each test value lies between $H^{-4d-1}$ and $H^{2d+1}$ by separation of distinct rationals of height $\le H$. Hence $c\le H^{6d+2} b$, contradicting $c>a-b$ and the same small ratio. This proves B′. ∎

### 3.2 Why unrestricted triangles differ

At fixed $p$, any one Liu progression with $f,k$ fixed and $s$ growing gives rows approaching a prescribed vertex. Use three independently chosen such rows, one at each vertex. Every prescribed strictly positive rational share vector inside the simplex belongs to some such triangle with positive rational weights: the matrices approach the identity, so their inverses do also. This includes any already known ES solution; it supplies no reason that a reciprocal-integral vector exists. The argument does not require the three determinants to coincide. This is a reverse control, not a transfer.

## 4. A cross-gcd splice that does pay

Fix $Q\equiv3\pmod4$, $Z=(pQ+1)/4$. At a multiplier $s$ with $s^2\mid Q$ hold the denominator $p s^2 Z$ fixed. The remaining two reciprocals must sum to $k/Z$, $k=Q/s^2$. The full list of completions is given, up to exchange, by
$$
 D\mid Z^2,\qquad 4D\equiv-1\pmod k,\qquad D\leftrightarrow Z^2/D. \tag{3}
$$
Indeed $(kX-Z)(kY-Z)=Z^2$ and $4Z\equiv1\pmod k$. Write $D/Z=A/B$ in lowest terms, so $Z=gAB,D=gA^2$ and $C=(A+B)/k$ is integral. Then $(X,Y)=(gAC,gBC)$. Cleanliness is precisely $(C,ps)=1$, since $Z$ is a unit at $ps$, and then $g$ is the **full** gcd. For such a lift $F=(4D+1)/Q$ in (1). At $s=1$, (3) is the missing assertion of completion at this particular prime slot; it need not follow from any number of separate tests at $s>1$.

**Splice.** Take clean donors $(s,g,A,B)$ and $(t,h,A',B')$ at this same $Z$, with $(s,t)=(s,Q/s^2)=(t,Q/t^2)=1$. If $A'\mid B$, then the mixed choice $D_*=gAA'$ pays at $p$ **iff**
$$
 A'\equiv A\pmod{Q/s^2},\qquad h A'\equiv g A\pmod{s^2}.            \tag{4}
$$
Without $(s,Q/s^2)=1$, (4) only tests the lcm. In fact $4gA^2=-1$ modulo the first modulus, $4hA'^2=-1$ modulo the second, and $gAA'\mid Z$, so division by units and CRT give (3). The new gcd is $gAA'$; the other two labels are $1,B/A'$. Cleanliness at $p$ follows even without a size bound: if $p\mid C_*$ all three denominators would be $p$-multiples. In fact (4) requires $(g-h,st)=1$. At a prime dividing $s$, equality of the gcds there would imply $A=A'$ there and hence $4gA^2+1=0$ there by the second donor, contradicting cleanliness of the first since $s$ is prime to $Q/s^2$. At a prime dividing $t$ one similarly contradicts the second donor, using $(t,Q/t^2)=1$. The same calculation works conditional on the two donor congruences without assuming any group is generated by the factors. If $A<A'$ and $g A<h A'$, then $F_1<F_*<F_2$, so the resulting point really is a strict convex interpolation: match the first reciprocal by (1), the last is common, and the sum fixes the middle.

For example at $p=384874729$, $Q=3675=3\cdot5^2\cdot7^2$, use $(s,g,A)=(5,257,1)$ and $(t,h,A')=(7,29,883)$. Here $Z=353603657269$. The unique unordered completion at $pZ$ has gcd $226931$, neither input gcd (§7). This works also at every sufficiently large prime in the same class modulo $840\cdot4g h A A'$: the congruence keeps the divisors of $Z$ used in (4), the donor conditions modulo $s,t$ are unchanged by (3), and all three $4D+1$ are eventually smaller than $p$. No claim of uniqueness in the progression. The family alone is a congruence family; the point is the forward selection rule, not new coverage by fixed progressions.

## 5. What can coexist at the same prime and the same slot?

**Theorem C (prime realization, rel. §6).** Fix distinct primes $s_1,\ldots,s_m\ge11$, $m\ge1$, and put $S=\prod s_d$, $s_T=\prod_{d\in T}s_d$ for subsets $T\subseteq\{1,\ldots,m\}$. They can in particular be chosen independently in prescribed reduced progressions. Fix a nonnegative integer $K$ (zero permits the empty table). There are arbitrarily large scales $P$, primes $\ell\equiv3\pmod8$ with $\ell\asymp_{S,K}\log P$, and $Q=\ell S^2$ as follows.

Choose any $1\le L\le\ell/\log\ell$ and **any** vectors $w_1,\ldots,w_K,z_1,\ldots,z_L$ in $\prod_{d=1}^m\mathbb F_{s_d}^{\times}$. There exist primes $P<p<2P$, $p\equiv1\pmod{840}$, of least quadratic nonresidue $\ell$, and distinct auxiliary primes $g_1,\ldots,g_K,A_1,\ldots,A_L\le Q^{O(1)}$, all dividing $Z=(pQ+1)/4$ exactly once, such that:

* At input $p s_T^2$ with denominator $p s_T^2 Z$, **all** unordered completions are indexed without duplication by
$$
 D=g_\nu A_i A_j,\qquad 1\le i\le j\le L,\qquad
 E_{\nu ij}:=\{d:w_{\nu,d} z_{i,d} z_{j,d}\ne1\}\subseteq T.         \tag{5}
$$
They are clean **iff** $E_{\nu ij}=T$. On a clean diagonal $i=j$ the gcd is $g_\nu$; on a clean off-diagonal it is $g_\nu A_i A_j$.
* At the original prime $p$, no **other** slot with forced reduced residual numerator through $Q$ completes, even switching types. That is, for an integer $x>p/4$ let $r$ be the reduced numerator of $4/p-1/x$; if $r\le Q$ and $(p/r)=-1$ (Jacobi), a completion requires $x=pZ$ and exactly the empty-set choices of (5). Unforced or later slots can work; in fact $p$ is selected soluble.

Thus the obstruction need not be that one prescribed gcd fails, as at $17,6$ in Liu II §6.6. Compare §3 there (many prime genus offsets), [z116 REMDESC §22](../z116/REMDESC.md) (programmed caps at different levels), [z117 CAT4 §9](../z117/CAT4.md) (proper group quotients), and [z90 BRIDGE §18](../z90/BRIDGE.md) (CRT projections at integer inputs). Here the lists concern **genuine clean lifts** on a single inverse budget at a prime. Nonempty lists include simultaneous lifts with the same exact gcd as well as many different gcds.

**Consequences.**

1. With $L=1,z_1=1$, assign the supports of the $w_\nu$ freely. This gives any fixed nonnegative counts of clean completions at **all** $T$ independently, taking $K$ equal to the sum. In particular switching the count at $\varnothing$ from 0 to 1 can leave all nonempty counts and even their gcds unchanged: use the same $\ell,A_1$ and the same indicated $g_\nu$ in the two constructions, adding just one new $g_\nu$ with trivial tag (reserve the extra index when choosing the sizes in §6). These are different primes $p$, not claimed to have identical integer triples. The unfiltered completion counts are *not* independent: every smaller support contributes too.
2. Take $K=1,w_1=1$. Divide $L=\lfloor\ell/\log\ell\rfloor$ indices as evenly as possible among **all nonempty** subsets, using $z_i$ equal to 2 on its subset and 1 elsewhere. Then $E_{1ij}$ is the union. At every nonempty $T$ there are $\gg_S\log p/\log\log p$ clean lifts with the same gcd $g_1$, and $\gg_S(\log p/\log\log p)^2$ further clean lifts with distinct gcds. Yet there is **no** completion at $pZ$, nor anywhere with a forced reduced numerator through $Q$. Every donor here has $f,Q\le(\log p)^{O(1)}$ in the orientation given by (5). Thus by Theorem A no two donors at disjoint nonempty $T$'s can interpolate, even changing the output type or permuting freely.
3. In fact in case 2 **no two** of the whole supply can interpolate, allowing overlaps, repetitions and permutations. Use the extra choice of $A_i$ in §6: all exceed $g=g_1$, are 1 modulo 8, congruent to each other modulo $\ell$, and have no nonconstant three-term arithmetic progression. Also $g$ is nonsquare modulo $\ell$. Alignment is excluded by (5). For separated positions the addendum to A requires distinct $D_1,D_2$ with $F_i=(4D_i+1)/Q$ satisfying (2); substituting gives $D_1+D_2\mid8D_1D_2$. Write $D_1=d a,D_2=d b$, $(a,b)=1$. Then $a+b\mid8d$. If the two $A$-products have no common factor, $d=g$ and $a+b>8g$ for large $g$. If they share one factor $A_h$, then $d=g A_h$, $a,b$ are distinct $A$'s and $a+b=2 A_h$ or $2g A_h$ by size and the dyadic classes. The former contradicts the progression condition, the latter $g\not\equiv1\pmod\ell$. This covers repeated factors within each product.
4. **Sharpness in row count, not a way to find the first solution.** Even on the primes in 3, *three* rows from this supply interpolate to an actual ES triple with positive rational weights. Section 6 plants $p\equiv-1\pmod w$ at $w\equiv3\pmod4$, $w\asymp Q^2$. With $a=(w+1)/4$, $b=(p+1)/w$ the known solution $(ab,pa,pab)$ has shares $p w/((w+1)(p+1)),1/(w+1),w/((w+1)(p+1))$. Lead at positions $1,2,3$ respectively, putting both first rows' prime slots last. The third target share is strictly above their common $1/(pQ+1)$ and below the last row's leading share; match it by a third weight $O(1/p)$. The second share now lies strictly between the endpoints obtained by putting all remaining weight on row 1 or row 2: it is $\asymp Q^{-2}$, whereas every nonleading donor share is $(\log p)^{O(1)}/p$. Solve linearly. One may take three different prime-square multipliers if $m\ge3$. The target here was supplied separately, exactly the caveat in §3.
5. **Alternatively, one genuine joint exit and no rival in the forced list.** For $m=K=L=2$ take $w_1=(1,1)$, $w_2=(4,2)$, $z_1=(2,1)$, $z_2=(1/2,1)$. Diagonals $(1,1,1),(2,2,2)$ give clean prime-square lifts at $s_1,s_2$ with gcds $g_1,g_2$. Only the crossing $(1,1,2)$ has empty support. It is exactly (4) and changes the gcd to $g_1 A_1 A_2$. Take $A_2>g_1 A_1$ by a further size tag in §6, so this is also a convex secant. This gives infinitely many such primes with the splice parameters $Q,g_\nu,A_i$ polylogarithmic; it does not supply the lifts at a prescribed prime.

## 6. Proof of Theorem C

### 6.1 The code on the inverse budget

Use arbitrarily large prime $\ell\equiv3\pmod8$ with $\ell S^2\equiv1$ at every odd prime $r\le10 S^4$ not dividing $S$. We will specify its size below (fixed progression PNT). Write $Q=\ell S^2$. Lift the tag coordinates to units modulo $s_d^2$ of order dividing $s_d-1$, by the unique simple-root lift of $x^{s_d-1}=1$. Reduction is a group isomorphism on this subgroup. Give every tag coordinate 1 at $\ell$, so they specify units modulo $Q$ by CRT.

Use a unit $R$ modulo $Q$, 1 modulo $S^2$ and primitive modulo $\ell$. Require, modulo $\ell$,
$$
 R^b\ne\pm4^v\quad(0<|b|\le2L+4K,\ |v|\le1+2K).
 \tag{6}
$$
To see this, set $d=\operatorname{ord}_\ell(4)$, which tends to infinity, and $B=1+2K$. The logarithm of 4 to a primitive base, divided by $\ell-1$ modulo 1, can be any $u/d$ with $(u,d)=1$: change a primitive base by a unit power, using surjectivity of unit reduction for $d\mid\ell-1$. Choose $u/d\in(1/(10B),1/(5B))$ by inclusion-exclusion (main term $\varphi(d)/(10B)$, error $O(2^{\omega(d)})$). The logarithms of $\pm4^v$ for $0<|v|\le B$ then stay a fixed distance from zero modulo 1. For $v=0$ use primitivity. This proves (6) for the stated range of $L$.

Plant pairwise distinct primes in classes
$$
 g_\nu\equiv-\frac{w_\nu}{4R^2},\qquad A_i\equiv R z_i\pmod Q,      \tag{7}
$$
all $>2Q^2$ and $\le Q^{O(1)}$. In particular $g_\nu$ is nonsquare at $\ell$. To impose the extra conditions of §5 use Linnik's least prime theorem: first take the $g_\nu$ with distinct auxiliary residues $2Q^2+\nu$ modulo a common prime $>4Q^2+2K$ of comparable size. Then prescribe $A_i\equiv1\pmod8$ and residues $M+i+3Li^2$ modulo a common prime exceeding twice their maximum by a bounded factor, where $M=\max g_\nu$ (or $2Q^2+1$ for $K=0$). An arithmetic-progression equality between labels forces one between residues as integers, hence between indices modulo $3L$, thus over the integers, and then between their squares, so all indices agree. For the optional different size in consequence 5 use the same size device again after choosing $A_1$; no progression condition is needed there. These height choices use Bertrand's postulate. They do not involve $p$.

Put $D_0=\prod g_\nu\prod A_i$ and arrange $Z=D_0 H_0$, the displayed primes each to valuation one. Below we will arrange a squarefree tail $H_0>1$ and exclude every solution of $4D\equiv-1\pmod\ell$, $D\mid Z^2$, which uses **nonconstant** exponents on the primes of $H_0$. For a constant tail exponent $j=0,1,2$, let $h$ be the sum of the $g$-exponents minus $Kj$, and $e$ the sum of the $A$-exponents minus $Lj$. Since $4Z\equiv1\pmod Q$, reduction modulo $\ell$ gives
$$
 -1\equiv 4D\equiv (-1)^h4^{1-j-h}R^{e-2h}.
$$
By (6) we need $e=2h$, and then $1-j-h=0$ and $h$ odd (the exponent of 4 is bounded, $\ell$ large). Thus $j=0$ or 2. Interchanging $D,Z^2/D$ gives uniquely $j=0$, so $h=1,e=2$: precisely the products in (5), without duplication by primality and the oriented tail. This is why a two-label interaction, not an arbitrary subset product, survives here.

Modulo $Q$, $4D\equiv-w_\nu z_i z_j$. In (3) at $s=s_T$ this gives exactly $E_{\nu ij}\subseteq T$. For $d\in T$, $s_d\nmid k$, so $s_d\nmid C$ is equivalent to $4D+1\not\equiv0\pmod{s_d}$, i.e. $d\in E_{\nu ij}$. Also $p\nmid C$ since $4D+1$ is positive and polylogarithmic (use $4Z\equiv1\pmod p$). The formula $D=gA^2$ of §4 now gives the gcd assertions. In all these checks we used the integer $Z$, not a transport of its factors to any other denominator.

### 6.2 Shut the other forced levels

Prescribe $p$ to be a unit square at every prime through $Q$ except $\ell$, a nonsquare there, and $p\equiv1\pmod{840}$. By reciprocity the forced levels through $Q$ are exactly
$$
 \mathcal M=\{m'=\ell u:1\le u\le S^2,\ u\equiv1\pmod4\}.
$$
Use $l$ for one such level and put $B_l=(l+1)/4$. The three slots and residual denominators (numerator $l$) are
$$
 (X_l,p X_l),\quad(p B_l,p B_l),\quad(p Y_l,Y_l),
 \qquad X_l=(p+l)/4,\quad Y_l=(pl+1)/4.
$$
Indeed if $p\nmid x$ use $4x-p$; otherwise write $x=pa$ and cancel at most one $p$ from $(4a-1)/(pa)$. By the two-denominator factorization, a completion requires $-1$ among signed divisor ratios of the corresponding residual denominator modulo $l$ (prime exponents between $-v$ and $v$ for valuation $v$). This is [z116 REMDESC §22.1](../z116/REMDESC.md) at cap zero.

At $l\ne Q$ split $X_l=B_l R_l$, $Y_l=B_l R'_l$. For $Q$ take $R_Q=X_Q$, $R'_Q=Y_Q/D_0=H_0$. These $d=2|\mathcal M|$ tails are affine forms in $p$ after constant divisions. We require each to be an integer and a unit at every prime of a modulus $W$. Include in $W$:

* all primes through $Q$, and all prime divisors of pairwise determinants of the undivided forms $p+l,lp+1$ (nonzero, absolute values $\le Q^2$);
* the squares of all planted primes, and an extra prime $Q^2<w<2Q^2$, $w\equiv3\pmod4$, by fixed-AP PNT.

Take $p\equiv-1\pmod w$, so none of the undivided forms vanishes there, and $p\equiv-Q^{-1}+r\pmod{r^2}$ at a planted prime $r$, using the inverse modulo $r^2$. This gives exactly one copy in $Y_Q$ and none elsewhere. At all remaining primes other than $\ell$ and those of $B_Q$, take $p\equiv1$ with precision at least one beyond the maximum valuation of $4B_l$ (and at least 3 digits at 2). The number $B_Q$ is odd with all prime factors $>10 S^4$, by the choice of $\ell$; none divides another $B_l$ since the difference in cofactors $u$ is nonzero of size $<S^2$. At each such factor choose a nonzero square avoiding all $d$ roots. The index $\ell$ itself divides every $l$, so each form is a unit there. These prescriptions give the required integral unit tails. For a tail $(a p+b)/B$, $B\mid W$ with $\operatorname{rad}(W)\mid W/B$. Also $\log W\ll_{S,K}\ell$: the primes through $Q$ cost $O(Q)$, extra precisions and determinant factors $O_S(\log Q)$, plantings $O((K+L)\log Q)$. Further enforce $p\equiv1$ at powers dividing $S^2$ in $W$, increasing precision if needed.

**Constant tail digits.** Every prime of $B_l$ has Jacobi symbol $+1$ at $l$, by reciprocity and the supplement at 2. On $l\ne Q$ the two tails are $p,1$ modulo $l$ respectively. Hence a constant exponent across either tail leaves the equation $p^i b_0=-1$ modulo $l$, where $|i|\le2$ and $b_0$ is a signed word on $B_l$. This includes the static face for all $l$. At $i=0$ the sign forbids it, otherwise avoid at most two values of $p\bmod\ell$ per equation. There are only $\ell^{o(1)}$ words by the divisor bound. At the direct $Q$-face $X_Q\equiv p/4\pmod Q$; avoid likewise $p^i 4^{-j}=-1$ for $|i|\le2, |j|\le1$ ($i=0$ impossible modulo $\ell$). Some nonsquare remains. This completes the class modulo $W$. The inverse $Q$-face is §6.1.

### 6.3 Prime transfer and individual tail primes

We give the size and last-factor details, since the special inverse form has growing leading coefficient, and counting the planted words naively would lose the conclusion. Use the clean-scale prime transfer of [z111 STEER §4](../z111/STEER.md), including the clean scales of z79 and (7) there (standard zero-free region, Landau–Page, smoothed explicit formula, log-free zero density). As in [z117 CAT4 §9](../z117/CAT4.md), for arbitrarily large $U$, $P=U^A$ with sufficiently large fixed $A$, and a fixed nonnegative smooth bump in $(1,2)$ of integral $I>0$, the sum over primitive conductors through $U$ and their primitive characters of absolute errors of smoothed prime-log sums from their principal term is $<IP/5$. We use that internal result without re-auditing it. Use the ordinary upper/lower fundamental lemma in fixed dimension as in [z84 BUDGET_MULTI §1.2](../z84/BUDGET_MULTI.md), Mertens and Brun–Titchmarsh.

Set $z=P^\delta$, $\delta>0$ sufficiently small in terms of $A,d$, and choose $\ell\asymp c\log P$ in its fixed progression with $c$ small enough for $W\le P^{\delta/4}$, $W U^{1/2}\le U$. The class and sizes above can be chosen uniformly over the tags. Outside $W$ the tails have $d$ distinct nonzero forbidden roots at each prime $r<z$. On prime inputs their local masses are $d/(r-1)$; the sieve product is
$$
 V\asymp_d ((W/\varphi(W))/\log P)^d
$$
with $\delta$ fixed, by Mertens and the convergent quadratic errors (all primes of $W$ are $<z$). At level $U^{1/2}$ the lower sieve including the $W$ condition has mean $\mu\ge V/(2\varphi(W))$ on independent uniform units. Its positive part is bounded by the survivor indicator, so its absolute first moment is $\le 2V/\varphi(W)-\mu\le3\mu$. All character coefficients therefore have modulus $\le3\mu$ and primitive conductor $\le W U^{1/2}$. All sampled primes are units in the product. The transfer yields smoothed mass $\ge (1-3/5)IP\mu$ and hence
$$
 \gg_{S,K} M,\qquad M=\frac P W\left(\frac{W/\varphi(W)}{\log P}\right)^{d+1}
$$
primes with every tail $z$-rough. Removing any square of a prime $\ge z$ in those tails costs $O_d(P/z+\sqrt{PQ})=o(M)$ by counting integers. Each tail exceeds 1 ($B\le W$), is $\le 3PQ$, and has $O_\delta(1)$ prime factors.

Write one tail as $(a p+b)/B=u L_*$, $L_*$ its largest prime. For fixed preceding primes of product $u$, $L_*$ runs in one class modulo $aW/B$, since $u$ is prime to $aW$. The progression has length $P/(Wu)+O(1)\gg z/(QW)$ when feasible. In its index sieve $L_*,p$ and the other tails up to $P^\eta$ with $0<\eta\ll_d\delta$. All are units at $W$ (for $L_*$ use $\operatorname{rad}(W)\mid W/B$). Outside $W$ below this cutoff the slopes are units and the $d+1$ roots distinct: the roots in $p$ are 0 and the original $d$ roots. The interval upper sieve at level $P^{\delta/3}$ therefore gives $O_{S,K}(M/u)$ possibilities. Indeed its main bound is the interval length times $O_d(((W/\varphi(W))/\log P)^{d+1})$ and the summed errors $O(P^{\delta/3+o(1)})$ are absorbed by the length bound.

For nonconstant digits on this tail, eliminate $L_*$ modulo $\ell$ using the fixed tail residue and mark a preceding prime whose digit differs. The exponent left on that prime is nonzero of absolute value at most two, also for the $0,1,2$ test on $H_0$. With all other preceding primes and digits fixed, a single projected test allows at most two classes modulo $\ell$. The harmonic sum over primes $[z,3PQ]$ in either class is $O_\delta(1/\ell)$ by Brun–Titchmarsh and partial summation; unrestricted factors cost $O_\delta(1)$ each by Mertens. Sum the preceding upper bound over choices, ignoring order restrictions. At ordinary tails the other words cost $\ell^{o(1)}$. At $H_0$ **all** tests in (5) require $4D=-1$ at $\ell$, and all planted contributions there have just $O_K(L+1)$ values by the two exponent sums in §6.1. Thus the loss is
$$
 \ll_{S,K} M\,\frac{\ell^{o(1)}+L+1}{\ell}=o(M).
$$
This is a sieve to construct actual prime examples. Nothing was transferred from a mean to a preassigned $p$. It proves Theorem C. ∎

## 7. Falsifiers, replay and what remains

**EVIDENCE (exact, one implementation; no independent check).** Replay `scripts/z120_multiplier.py` from the repository root:

```sh
(ulimit -v 900000; timeout 240 uv run --offline --no-project python -B scripts/z120_multiplier.py)
```

* At §4's positive example the weight on the first reciprocal row is $790902593/798912248$, giving $(96218744,149927950682056,136093111764815255101)$. The script checks the column interpolation exactly. At $p=81001$ (least nonresidue 11), $Q=11\cdot3^2\cdot5^2=2475$, $Z=50119369$, the full clean lists at $s=3,5,15$ are respectively the single $(g,A,B)$ triples $(61,139,5911),(1403,139,257),(61,257,3197)$. There is **no** completion at $pZ$. Even the first two sharing $A$ does not pay. This small example does not test the growing forced prefix in C. Both examples use all factors of $Z^2$ in (3).
* Among all 14 primes in `data/z58/screens/star_prime_zeros.txt`, and at 2521 and 3361, **none** admits the shared-$pZ$ exit via two clean donors with coprime $s,t>1$, of any size. To enumerate possible outputs, take the smaller ordinary Type I slot $x$. Then $p/4<x\le p/2$, since $2/x\ge4/p-1/(pZ)=4Q/(pQ+1)$ and $Q\ge3$. At $f=4x-p$ enumerate $D\mid x^2$, $Q=(4D+1)/f$ integral, $Z=(pQ+1)/4$, $y=xZ/D\ge x$; this exhausts Type I by §4 ($D=gA^2$). Retain levels with at least two distinct prime squares dividing $Q$. Only 8813281 has any: $Q=3087,15975,803943$ with square pairs $(3,7),(3,5),(3,7)$ respectively, no larger coprime choices. The two clean counts are $(0,6),(0,0),(0,0)$ by (3). At 2521 the levels are $15,27,35,83$; at 3361 they are $7,11,39,119,143,551,687,4359,32519$. This does **not** test transverse secants at unbounded height, or refute an eventual claim starting above this range.

|Screen|Outcome|
|---|---|
|F1 odd squares|At an odd square in place of $p$, $ps^2 k=4Z-1$ makes every prime of $Z$ Jacobi-positive at $k\equiv3\pmod4$ by reciprocity (if even, $k\equiv7\pmod8$). Thus its ratios cannot equal $-1$: already the clean donor fails. No claim against scaling.|
|F2 numerator eight|The splice uses $4D=-1$ and the $(4Z-1)/n$ level, not the extra dyadic divisibility. For $8/p$ even two independent clean inputs are no guarantee: in notation $(s,X,Y,Z)$, at 131 take $(7,803,1032658,93878),(13,2771,2117044,124532)$; at 241 take $(5,784,19124,535472),(7,1496,111112,305558)$. Direct substitution gives $8/(ps^2)$ with last denominator $ps^2Z$; these do **not** share $Z$. Neither failure is a claim about just the C-even part of (★).|
|F3 composite zeros|The target-chart reduction uses primality. Nothing gives clean Type II at 4545 (ordinary ES there by scaling), or predicts positivity at the 285 composite (★) controls.|
|F4 restricted primes|Both target types were allowed in A and B′; the full common-slot pressure test above includes 3361 and every listed (★) miss.|

**Gap (Assessment).** All transfer statements keep the prime fixed. The only averaging over primes constructs examples, not winners at an arbitrary prime. In particular the many genus offsets of Liu II §3.4 are not many usable auxiliary determinants in a single factorization. The new positive step (4) uses **both** congruences and an actual shared factorization; the construction in C shows exactly how much simultaneous clean supply can lack that last condition. No pooling of private primes, lower-tail estimate, or inference from a fixed menu is involved.

**Next test.** Instead of increasing the count of lifts, try to produce a *specific complementary defect* before searching all slots. For two lifts with $Q=\ell s^2 t^2$, $(\ell,st)=1$, (4) requires $-4gA^2\equiv h/g\pmod{s^2}$ and $-4hA'^2\equiv h/g\pmod{t^2}$, by dividing their determinants by $4gAA'$. These force the squares of the two splice congruences locally, not the signs or $A'\mid B$. The remaining common coordinate at $\ell$ also needs the same root. A live question is whether one can choose the second multiplier *after* observing a first actual factorization, use the forced defect digit to select factors there and prove the two signs agree, or force an exit outside that level when they disagree. Theorem C precludes local abundance alone; Theorem A makes a genuinely different operation necessary if using short, nonaligned lifts. No universal selection or descent is established.
