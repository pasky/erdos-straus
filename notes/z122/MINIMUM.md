# MINIMUM — every cheap bottom donor, on both sheets

## §0

Result: At infinitely many soluble hard primes the joint height minimum is attained by exactly three unpaid states; there is a gap by an unbounded factor to *any* other state, and even moving either paid level of any optimizer by an unbounded distance (within §1's range), then using arbitrary fresh primes and any of the three slots, cannot pay.
Label: PROVED relative to the divisor bound and the prime number theorem in fixed progressions (§§1–4, elementary algebra and reciprocity); CONDITIONAL on the prime tuples conjecture for the same conclusion with the product bound dropped entirely (§5). For each sufficiently large P, then arbitrarily large p depending on P.
Scope: A variational obstruction, not ES or a counterexample. The feasible set includes all ordinary triples and all deep one-odd 2/p donors. This is a minimum of the height in §1, **not** of the debt alone. The odd donor denominator is deliberately not a paid level.
Result (R2): Joint opposite-center determinants of max norm ≤3, or equal of absolute value 4, pay at a signed pair. The minimum $\Gamma_{\min}\le 8q_0-5$, where $q_0$ is the least nonresidue. Large primary denominators force complementary labels and, at the optimum absent ES, a restricted Pell equation (the balanced branch admits a strict descent). Label: PROVED (elementary, §§7–10; no supply at the paying threshold).
Result (R2 extension §§11–12, PROVED elementary): At any signed pair with nonzero gaps, an extreme label ratio forces opposite signs, and if unpaid, unequal gaps and a repeated-digit recurrence from two explicit seeds.
EVIDENCE (R2, [reviewer replay §2](../../data/z122/xreview/REVIEW_MINIMUM_OPUSC.md)): The threshold $\Gamma_{\min}\le3$ fails at 41 of the 55 hard primes $1000<p<26000$, including 1201 (6) and 2521 (9). The most frequent minimum, 4, includes uncovered $A=-B=\pm4$ optimizers, e.g. 1009 at $(1,38)$.
Review: R1 §§1–6 cross-model [Opus 5.5](../../data/z122/xreview/REVIEW_MINIMUM_OPUS.md) `531a42788` on `f90e6f480`, ACCEPT-WITH-FIXES (applied): hand check throughout, independent §2 modular replay at scaled-down cutoffs and toy §§3–4 checks, not literal asymptotic ranges, prime distribution inputs, priority or global search. R2 cross-model [Opus review §§1–3](../../data/z122/xreview/REVIEW_MINIMUM_OPUSC.md) `5ff870b7a` on `3c564d073` (§§7–10) and `bfb73422d` (§§7–12), ACCEPT-WITH-FIXES (applied): hand check throughout, independent all-pair C replay at all 55 hard primes $1000<p<26000$ and separate balanced, transfer and Pell checks at hard primes $1000<p<60000$. No wide two-seed pair or complementary optimizer in the pair replay; (12) and the two-seed deduction checked by hand only. No priority check. Diagnostic data are EVIDENCE from the reviewer's scratch engines, not a certified census.
Triage: METHOD-CX (R1); NULL (R2).
STATUS delta: none

|Screen|Application|
|---|---|
|F1 odd squares|Deep donors and targets require a negative unit Jacobi symbol (§1); §7's signed family is empty on square units. No statement excluding mixed or scaled solutions.|
|F2 numerator eight|The extra divisibility is by 4, not 8, and a paid output need not be all even. §7 uses 4 in both denominator budgets; §8 needs only a prime $3\bmod4$. No implication at 8/131 or 8/241.|
|F3 composites|The slot dictionary and §7's inverse permutation use primality; no assertion for the composite zeros, in particular no Type II prediction at 4545.|
|F4 restricted primes|Both full types are included, not just ★ or one López line. The R1 obstruction coexists with ★ elsewhere. In R2 the nonzero equal small-gap step forces ★, hence cannot supply such a pair at e.g. 409. Zero gaps can pay either type.|

## 1. Variational test

Fix a prime $p=1\bmod840$. Minimize over these two populations at the **same** p:

* $w=4$: all positive integral triples for $4/p$, with any one slot distinguished;
* $w=2$: triples for $2/p$ with distinguished **odd** denominator $u$, both others divisible by 4 (deep donors of [z107 POTENTIAL §§1,3–4](../z107/POTENTIAL.md)). Doubling the fractions leaves two paid slots, and debt exactly two on $u/2$. The depth requirement is the negative-sign condition below; without it the height-one initialization $u=p$ is automatic.

For either w call the distinguished denominator u. In lowest terms $w/p-1/u=h/N$, with the following possibilities:

|slot u|N|
|---|---|
|$X=(p+h)/w$|$pX$|
|$pC=p(h+1)/w$|$pC$|
|$pY=p(ph+1)/w$|$Y$|

Indeed distinguish $p\nmid u$ first, then whether $p\mid w(u/p)-1$. For X and C we have $p\nmid h$; for Y there is no such formal restriction. In the sublevels and at the displaced labels below $p\nmid h$. We have $h=3\bmod4$ for targets and $h=1\bmod4$ for deep donors. Write the complementary pair as $g a,g b$, $(a,b)=1$. Exactly the requirements are

$$ab\mid N,\quad h\mid a+b,\quad g=\frac N{ab}\frac{a+b}{h},$$

and for donors $4h\mid a+b$ (N is odd). This follows by clearing; conversely use the displayed g. No denominator of either kind of triple contains $p^2$: otherwise at least two do by clearing at the maximum valuation. The remaining one lies in $(p/w,p^2/(wp-2)]$, empty of integers for $w=4$. For $w=2$ only $(p+1)/2$ is possible and $2/[p(p+1)]$ lies strictly between $3/(2p^2)$ and $2/p^2$ (cf. [POTENTIAL §4](../z107/POTENTIAL.md)). Thus write $a=p^i A,b=B$, interchanging if necessary, with $p\nmid AB$, $i\in\{0,1\}$; slot Y forces $i=0$ since $p\nmid Y$.

The sign test for donors follows by reciprocity. For the X,Y slots and $r\mid AB$ prime, $(r/p)=(-h/r)=(-1/r)(r/h)$, so $\chi_p(AB h^i)=(-1/AB)$ by $p^i A\equiv-B\pmod h$. At C, $(AB/h)=(-1/AB)$ since $h=-1\bmod AB$, so $\chi_p(h)^i=(-1/AB)$. Depth means the right side is $-1$. At an odd square, keeping the input as a single unsplit factor in this dictionary on units, the required negative Jacobi sign is impossible. This does not exclude scaled solutions. For a target use $(r/p)=(r/h)$ on X,Y, including $r=2$ if present by the supplement, and $(AB/h)=1$ on C; $(p^i AB/h)=-1$.

**Objective.** Minimize the joint cost
$$E=h A B.$$
This charges the size of the residual numerator and *both* coprime legs after stripping p. In particular crossing to the other type, taking the p-factor on the opposite leg, and changing both companions and their prime supports simultaneously are allowed. The height reflects the two ties: e.g. on X one needs $wAB\mid p+h$ and $h\mid p^i A+B$. It does not charge g separately. At a donor test for payment at both paid denominators $ga/2,gb/2$ of the doubled equation. Even changing the slot completely is allowed: take the reduced residual numerator k there, replace k by any positive $K=3\bmod4$ with $|K-k|\le H$, and try **all three** target slots in the table (at h = K), with no height restriction on the new split.

**Theorem.** Take any sufficiently large P and $H=\lfloor P/100\rfloor$, $L=P^{2.1}$. There exist primes $Q,R\in[P,1.1P]$ and arbitrarily large primes $p\equiv1\pmod{840}$, with least nonresidue R and with ★, for which:

1. The entire sublevel $E\le L$ consists of **three** donors, up to permuting the complementary slots. All attain $13QR$; each has $u=(p+13)/2$. The coprime legs are $(Q,R),(pQ,R),(Q,pR)$.
2. Neither paid level of **any** of these states admits the payment just described, even with the displacements through H.

**Scale.** In (1) the log lcm through $10L$ excluding multiples of Q,R is $\asymp L$ by PNT, so $13QR\le L\ll\log p$. The factor $L/(13QR)\ge P^{.1}/16$ is asymptotic: even making this lower bound exceed one needs P of order $10^{12}$. This addresses the unused-minimality issue of CROSS only for our own $E=hAB$, not for [MIRROR §18](../z111/MIRROR.md)'s D or ESCAPE's restricted minima.

Thus a descent from a height optimizer can require leaving both labels, even after allowing a height loan by a factor tending to infinity and arbitrarily many switches within the enlarged sublevel. More precisely, the obstruction covers paths remaining in $E\le L$ until the last move as specified, or paying immediately with $E\le L$. There is no restriction on exits changing to a remote level and spending larger height together. Compare [z88 OVERLAP §§4–5](../z88/OVERLAP.md) (fixed-start trap), [z121 ESCAPE §§1–4](../z121/ESCAPE.md) (restricted minima), [z121 CROSS §§2–4](../z121/CROSS.md) (nearby labels of a supplied trial; I use its large-level argument below).

## 2. Pricing every competitor

Choose $Q\equiv17,R\equiv35\pmod{52}$ so that there is no nontrivial $aQ+bR+c=0$ with integral coefficients of absolute value $\le P^{1/4}$. After Q, this excludes $O(P^{3/4})$ choices for R, so fixed-AP PNT suffices. Prescribe

$$p\equiv-13\pmod{QR},\qquad Q,R\parallel p+13,\qquad p\equiv1\pmod n\quad(1\le n\le 10L,\ (n,QR)=1).\tag{1}$$

Here both valuations are one. These are compatible reduced classes. Add $p\equiv-4$ at a fresh prime $f>10L$, $f=15\bmod16$, $f\equiv13\bmod QR$ (fixed-AP PNT), giving ★ via $(4,(p+4)/f,(f+1)/16)$. Fix P before taking p arbitrarily large. Reciprocity gives the stated least nonresidue: Q,R are squares mod 13 but of opposite classes mod 4.

First suppose $(h,QR)=1$. Then $h\mid A+B$, and $4h\mid A+B$ for donors. If $(AB,QR)=1$ too, $wAB\mid h+1$ by (1), impossible by $A+B\le AB+1$ in either population. The same size contradiction always rules out slot C here. Take $J\in\{Q,R\}$ dividing A, relabelling just the stripped legs as necessary. At X, $h=13+jJ$; at Y, $13h=1+jJ$. If $j\ge1$, write $A=aJ,B=b, A+B=l h$; then $ab\ll P^{.1}$ and $l\ll P^{.1}$. Comparing constant terms modulo J gives, as an integer equality,

$$ b=13l\ \text{at X},\qquad 13b=l\ \text{at Y}.$$

Consequently $a=jl$ at X and $a=jb$ at Y. Coprimality forces $(b,l)=(13,1)$ at X and $(1,13)$ at Y. Neither is deep since l is odd, so $4h\nmid A+B$. For targets in both cases $52j\mid 14+jJ$: at X use $4AB\mid p+h$ modulo $52j$; at Y use $4j\mid ph+1$ and multiply by 13. Thus $j\mid14$ and $j=2\bmod4$, but neither 2 nor 14 works for either residue of J modulo 52.

Only X at $h=13$ remains. Now $AB\mid 7QR$ by (1) and the height bound (the part off QR divides 7). Among coprime splits of divisors of $7QR$ only $\{Q,R\}$ has sum zero modulo 52: use residues $7,17,35$ and $17\cdot35=23\bmod52$. This gives exactly the three stated choices since $p\equiv1\bmod52$.

Next take $J\mid h$. We have $(h,AB)=1$. If the other exceptional prime divides AB, then $hAB\le L$ leaves a cofactor $\le P^{.1}$ beyond those two primes. Thus $p^i A+B\equiv0\pmod J$ with $p=-13\bmod J$ contradicts the small-linear-relation exclusion (divide the multiple by J to bound its coefficient by $O(P^{.1})$).

Otherwise $wAB d=h+1$ for some positive d by (1). We have $AB\le P^{1.1}$, $J\le h\le L/(AB)$. If $B\ge P/20$ then $A,d\ll P^{.1}$ (for d use $(h+1)/(wAB)\ll L/(AB)^2$). Modulo J, substitution gives $-w(-13)^i A^2d\equiv1$, impossible by size and sign or divisibility by 13. If $A\ge P/20$ similarly $w B^2d\equiv-(-13)^i$ is impossible, by parity. For smaller A,B we must have $i=1,B=13A$, hence $A=1,B=13$. Depth fails. At a target write $h=\rho m$ with $\rho$ supported on Q,R and $(m,QR)=1$. Then $m\mid14$; since $h\mid p+13$ we have $\rho\mid QR$, so $\rho\equiv17,35$ or $23\bmod52$. No product with such m is $-1\bmod52$, contradicting $52\mid h+1$. This proves part 1.

## 3. Companion levels and the large quadratic

In either order $(A,B)=(Q,R),(R,Q)$ write $p+13=2MAB$, $T=(A+B)/13$. For legs $A,B$ the two paid denominators are $pMAT/2,pMBT/2$. The first is $pC_\lambda$ at $w=4$ and the second uses A,B interchanged. For legs $pA,B$ put $V=(pA+B)/13$; the two are $pMAV/2=pY_\mu$ and $MBV/2=X_\nu$. Substitution gives

$$ \lambda=\frac{Tp+A}{B},\qquad \mu=\frac{Ap+13A+B}{13B},\qquad \nu=\frac{p^2+2MB^2}{13}.\tag{2}$$

These are all $3\bmod4$. At each displacement i, $4\mid i$, $|i|\le H$, all three labels $K=k+i$ are p-units for large p (the constant term after clearing is nonzero). Below $X_K,C_K,Y_K$ always refer to $w=4$.

**Quadratic case.** If $K\sim p^2/13$ none of the three slots can work. At X an actual split with no p on either leg is impossible since $K>X_K+1$. Otherwise write

$$ X_K=D a c,\quad p a+c=K b,\quad (a,c)=1.$$

Then $c\mid a+b$ by reducing modulo c, and $j=4D b c-p$ satisfies $K j=p^2+4D c^2$. As $4D c^2\le K+j+2p$, this forces $13+o(1)\le j\le14+o(1)$, impossible for $j=3\bmod4$.

At C one must have $C_K=D a b,\ a+p b=e K$ (no p fails by size). Thus $j=4D e a-p$ gives $K j=p+4D a^2$. Since $a\le C_K$, $p b\ge(3/4-o(1)) e K$ and $4D e a=O(p)$. At Y write $Y_K=D a b,\ a+b=e K,\ b\le a$; here $j=4D e b-p$ gives $K j=1+4D b^2$ and $4D e b\le2p+o(1)$. In both cases $j=O(1)$ and then $K j=(p+j)^2/(4D e^2)$ plus p or 1, respectively. Thus $j=13/(4D e^2)+o(1)$, impossible for an integer $j\ge3$.

## 4. Affine companions

Write $qK=\alpha p+c_0$ with

$$ (q,\alpha,c_0)=(B,T,A+iB)\quad\text{or}\quad (13B,A,13A+(1+13i)B).\tag{3}$$

Here $(q,\alpha)=1$. With $g=(c_0,\alpha)$ we have $g\le |i-1|$ on the first row and $g=1$ on the second. In particular $|c_0/g|\ge P/2$ (use $A,B\in[P,1.1P]$ and $4\mid i$). Also $|c_0/g|\nmid\alpha+q$: otherwise it divides $14-i$ or $168-13i$ respectively by eliminating A, since $(c_0,B)=1$. The constants in the following estimates may depend on P.

**X.** If $X_K=D a b$, $a+b=eK$, $a\le b$, then $D e a=O(1)$, and $p=(4D e a-1)K-4D a^2$ forces $\alpha\mid q$, impossible. Otherwise use $X_K=D a c,\ pa+c=K b,\ (a,c)=1$ as before; then $e=(a+b)/c$ is integral and $4Dab=pe+1$. Put $t=q a-\alpha b$. Since $c_0b=pt+qc$, $b\asymp a$ and $Dac\asymp p$, we have $D c|t|=O(1)$. If $t\ne0$, then $D,c,t$ are bounded, as is e because $e\mid4Dt^2+(q+\alpha)^2$ by $a\equiv-b\pmod e$. This bounds $a+b$ and p. At $t=0$, coprimality gives $(a,b,c)=(\alpha,q,c_0)$, impossible by $c_0\nmid\alpha+q$.

**C slot.** Now $4D a b=K+1,\ a+p b\equiv0\pmod K$, with $(a,b)=1$. Thus $\alpha a\equiv c_0 b$. If unequal, one of a,b has size $\gg p$, so D and the other are bounded. Multiply by $4Db$ or $4Da$ to force $\alpha=4Dc_0 b^2$ or $c_0=4D\alpha a^2$, impossible by the gcd bounds. Equality needs $c_0>0$ and $(a,b)=(c_0/g,\alpha/g)$. Except for $\lambda$ at $i=0$, $a$ is prime to QR by (3), so $p\equiv1\bmod a$ by (1). Then $a\mid K+1$ forces $a\mid\alpha+q$, impossible. In the exception $4AT\nmid\lambda+1=2MAT$ since M is odd.

**Y.** As in [CROSS §4](../z121/CROSS.md), at $Z_0<p\le2Z_0$ there are only $O_P(Z_0^{2/3+o(1)})$ possibilities even among integers. Use $Y_K=Dab,\ a+b=eK,\ b\le a$, $j=4D e b-p$ as in §3. Eliminating p gives
$$4Db(qb-\alpha e j)=j(c_0-\alpha j)-q.$$
The right side cannot vanish. That would give $j\mid q$, $c_0=\alpha j+q/j$. For $j\ge B$ this exceeds $|c_0|$; no smaller divisor is $3\bmod4$.

For $j\le Z_0^{2/3}$ the divisor bound gives $Z_0^{o(1)}$ choices of D,b per j, then e and p are determined. Otherwise $D e^2\ll p^2/(K j)\ll Z_0^{1/3}$ by $4D e b\ll p$ and $Kj=1+4Db^2$. For each D,e put $G=\alpha D,\ l=G e^2-q$. Then
$$G(a-b)^2=l K^2+c_0 K-\alpha.$$
Negative l is impossible; $l=0$ costs $O_P(\sqrt{Z_0})$ possibilities in total by enumerating the difference. For positive l put $U=2lK+c_0, V=a-b, J=c_0^2+4\alpha l$. Then $U^2-4GlV^2=J>0$. With $U\asymp lZ_0$ the distinct fractions $V/U$ are separated by $\gg (lZ_0)^{-2}$ and within $O(J/(lZ_0)^2)$ of $1/\sqrt{4Gl}$. Equal fractions give equal U by the positive norm. Thus there are $O(1+J)=O_P(Z_0^{1/3})$ possibilities per D,e, as required.

Fixed-AP PNT for (1) with the extra f prescription overwhelms this bound summed over the finite menu (2)–(3). Hence all three donors and all their indicated competitors can be tested at the very same primes. No estimate averaged over p is used to infer ES at an individual p.

## 5. Even the unrestricted minimum in h alone (CONDITIONAL)

Assume the fixed-system prime tuples conjecture for distinct, nonproportional admissible affine forms with positive leading coefficients: for m such forms jointly prime there are $\gg X/(\log X)^m$ arguments per sufficiently large dyadic interval. Mere infinitude in Dickson's conjecture is not enough for this proof.

**Strengthening.** In §1 one can simultaneously replace $E\le L$ by $h\le H$ in the sublevel assertion, with **no** restriction on $A,B$. Thus even if jumps among all low-residual trials in the joint space are free, precisely the same three trials minimize h and none can pay through §1's switches. In particular this time the interval also covers every target slot obtained by rounding the odd donor denominator divided by two, and nearby displacements while $h\le H$.

Excluding ordinary offsets through H alone is in the vein of the already recorded unbounded finite $g$ conditional on Dickson ([STATUS §1D](../../STATUS.md)). The extra conclusion here concerns the joint donor sheet and the companion-level exclusions, not priority for the ordinary gap.

For every odd $h\le H$ require primality of the two quotients
$$ F_h=(p+h)/(h+1),\qquad G_h=(hp+1)/(h+1),$$
except use $F_{13}/(QR)$ instead of $F_{13}$. Include p and discard the duplicate at one. Use the progression (1), including f, with modulus sufficiently divisible at its primes that after division each form is fixed there modulo that prime. This is possible: at primes $l\le10L$ other than Q,R prescribe $p=1$ to precision higher than $v_l(h+1)$ for every h, making the original quotients 1 modulo l; dividing out QR preserves units. At Q,R use the exact valuations for the modified form, and $h-13,1-13h$ are nonzero modulo both whenever relevant, since $h\le H$. At f use $h-4,1-4h$. Elsewhere there are fewer forms than residues; any prime dividing a leading coefficient before substitution is already in the modulus, and the roots over the rationals are distinct. These checks give admissibility. The conjectured lower bound dominates the §4 exceptions.

For all ordinary forms the new prime is $1\bmod 4h$ by (1). Thus all the possible residues for complementary legs come from divisors of $(h+1)/w$, since p itself is also 1 there. They cannot give opposites, by the size test of §2 (for targets use modulus h). For the modified form, $X=(p+13)/2$ factors as $7QR F'$ with $F'=F_{13}/(QR)$ prime. The four residues modulo 52 are $7,17,35,43$ respectively, the last being $1/(17\cdot35)$. Their subset products, with multiplicities, are

    1,1,3,5,7,7,15,17,21,23,31,35,37,41,43,49.

The opposite pairs are $(3,49),(15,37),(17,35),(21,31)$. They are the singleton pair $(17,35)$ multiplied by $43,7,1,7\cdot43$ respectively; each of the eight residues occurs only once, so only the singleton pair uses disjoint subsets. Thus the same three donors are the whole list. This is a joint fixed-input failure of an optimization rule, not evidence against the prime tuples conjecture or against ES.

## 6. Where a rank proof could change the move

A whole paid level is too much to retain, even with no budget restriction there. Retaining a prime **factor** of the optimizing legs crosses this obstruction in the example. Indeed the forced ★ has ordinary denominator $X_f=(p+f)/4$, divisible by **both** Q and R by the prescription of f. Relative to the odd donor this is a displacement $f=13+2QRt$ with t odd. Both paid labels can be discarded; in particular this is not payment using just a small shift of either. The conditional extension should not be read as an unconditional consequence of the same avoidance argument: even excluding only the cheaper ordinary labels would already give arbitrarily large least successful offsets $g(p)$ at primes of [STATUS §1D](../../STATUS.md), where even $g(p)\ge11$ infinitely often is a target.

For a different lane a concrete bridge is to test **resplitting after moving the odd denominator on a single negative prime progression**. At an X donor take any negative prime J dividing $X=(p+h)/2$ (there is one: if $i=1$ and $\chi_p(h)=-1$ then $\chi_p(X)=-1$; otherwise use the sign lemma). Write $X=J m$. At every odd t with $k=h+2Jt>0$ the new denominator is $J(m+t)/2$. For any positive $d\mid (m+t)/2$, try
$$ k\mid p+Jd\qquad\text{or}\qquad k\mid p+4(Jd)^2.$$
Take $p\nmid k$. The first pairs $p,Jd$ in the target $pX_k$. The second pairs $Jd,X_k/(Jd)$ in $X_k$, giving the other type. Equivalently, choose d first: $k\equiv-p\pmod{4Jd}$ must be a divisor of one of these two side numbers. This narrow test need not be necessary; permitting all opposite ratios at the new slot is stronger. In the example $J=R$, $k=f$, and the forced ★ supplies an opposite pair $4,(p+4)/f$ there. Even the narrow test can be made to pass simultaneously: prescribe $p\equiv-QR$ at one more fresh prime $f'>10L+QRH$, $f'\equiv13\bmod QR$, $f'\equiv3\bmod4$. All previous checks persist (at $f'$ in §5 use $h-QR,1-QRh$), and $J=R,d=Q,k=f'$ gives the first test. No argument here forces a divisor in the indicated progression, or even an unrestricted target on some such progression at a general optimizer. The movement introduces new prime factors of $m+t$, not independent draws from a shared supply. A proof still needs the actual class at one p (B2), not just an inequality for the optimized height.

## 7. Round two: two-layout extremum at one p

This part is independent of §§1–6. Starting points: [ORDER §§1,6](ORDER.md) `665ea4f18`, [WILD2 §6](WILD2.md) `f8413fbea`, [WILD §9](WILD.md) `669e02642`, [MIRROR §18](../z111/MIRROR.md). The complementary seed was communicated by the director from ORDER. The identities and the payment implications used here are proved below, not assumed from the provisional notes. In particular WILD's joint unit-gap result is a special case of §8. No use of interval coverage or of positive tapes for the extended range.

Let p be a hard prime ($p\bmod840\in\{1,121,169,289,361,529\}$), $\chi=(\cdot/p)$, $q_0$ the least positive nonresidue. Thus $p\equiv1\pmod{24}$, $\chi(2)=1$, and $q_0\ge11$ by reciprocity at 3, 5 and 7. The notation restarts here independently of R1. For **all** $1\le u<p$ put

$$a=4u,\quad S=\lceil p/a\rceil,\quad E=aS-p,\quad K=[-1/p]_a,\quad R=(pK+1)/a,\quad F=(EK-1)/a=KS-R.$$

Brackets denote least positive residues. Use $(b,Z,W,H,V,G)$ for w. The labels of u are the reduced centers $F/E,F/K$ in $(0,1)$ (positive lifts mod one); indeed $E,K<a$ are both $3\bmod4$. The indices $u,R$ are exchanged by the involution $R=[1/(4u)]_p$, which preserves K. By reciprocity

$$ (F/E)=(F/K)=-\chi(u) \qquad\text{(Jacobi symbols)},$$

since $aF\equiv-1$ on both, $E\equiv-p,\ pK\equiv-1\bmod 4u$ give $(u/E)=(u/K)=\chi(u)$ prime by prime, including the supplement at two. If $\chi(u)=-1$, $F\le3$ suffices for payment. Indeed $F=2,3$ gives respectively $E\equiv7\bmod8$, $E\equiv-1\bmod3$ by $(F/E)=1$, so $F\mid uS$. More generally the exact identity

$$ \frac4p=\frac1{uS}+\frac1{puR}+\frac{F}{uSR}$$

pays whenever $F\mid u S^2$ since $R\equiv KS\bmod F$ and $(K,F)=1$. This tests both layouts with one common charge, not two draws. In a minimum F over negative u, a divisor $1<j\mid(F,S)$ of positive sign cannot occur: $u'=ju$ has the same E,K and charge $F/j$, with $u'\le uS<p$ (use $E<3p$). This is the least-lift absorption, not a proof of supply.

**Pair objective.** Minimize $\Gamma=\max(|A|,|B|)$ over the full range with **at least one** negative label, where

$$ A=FW+GE-EW,\qquad B=FH+GK-KH. \tag{4}$$

These are signed unit-circle reflection defects after clearing denominators; the signs of both labels are retained, not averaged. If A vanishes then $E=W$ by reduction and $u+w\equiv0\bmod E$ since $4u F,4wG\equiv-1\bmod E$. Both divide $(p+E)/4$, so there is a direct Type II payment. Indeed opposite divisors, reduced to a coprime pair, give the two remaining denominators by §1. If B vanishes the same argument works on $Y_K=(pK+1)/4$ with the initial denominator $pY_K$, paying I. Other solutions are allowed too; I do not claim these literal center matches are necessary.

**Pairwise and extremal results.** Any signed pair with $\Gamma\le3$, or with $A=B$ and $\Gamma=4$, pays. In all those cases with both determinants nonzero there is even a ★ boundary solution. In general

$$ \Gamma_{\min}\le 8q_0-5. $$

For **every** signed pair the following stability alternative holds:

* $\min(E,W)\le\sqrt{p(|A|+9)}$; or
* $u+w=p$, both labels negative. In the unbalanced case, up to interchange $Z=1<S$ and $t=2u-p$ satisfies a Pell equation $(S-1)p^2-St^2=\nu$ whose nonzero right side comes from a divisor list determined by **A,B alone**, $|\nu|\ll \Gamma^2$.

On the balanced complementary side $S=Z=1$, a **global optimizer** comes from a prime d with $q_0\le d\le 4q_0-3$ obeying the joint exclusion (9) below, and necessarily pays (§10).

This controls the extremum, not just a pair in a constructed family. It does not force the threshold or an ES exit on every remaining branch.

## 8. Equal defects: the compensating ratio is small

Suppose $A=B=D\ne0$. Write

$$ E-F=dr,\quad K-F=ds,\quad W-G=es,\quad H-G=er,\quad (r,s)=1,\quad Q=rs.$$

These positive integers exist by $(E-F)(W-G)=(K-F)(H-G)=FG-D$. Thus $FG=deQ+D$, $(F,d)=(G,e)=1$, $F\mid d^2 Q-1$ and $G\mid e^2 Q-1$ by the label equations. When $Q=1$ the two layouts coincide on both labels: $E=K,W=H$. Then $a,b\mid p^2-1$. Any negative label supplies a prime $l=3\bmod4$ dividing $p+1$ by reciprocity. This is the ★ word $p=4Cz-z-1$ with $l=4C-1,z=(p+1)/l$.

**Stability theorem.** Put $\kappa=|D|$. Then

$$ m=(Dd+e)/F,\qquad n=(De+d)/G,\qquad N=mn,\qquad T=(NQ-D^2-1)/D \tag{5}$$

are integers with $N\ne0$. The exact identity and bounds are

$$ d^2+e^2-Tde=N,\qquad
\begin{cases}
 Q\le \kappa+(\kappa-1)^2/N & N>0,\\
 Q\le \kappa-(\kappa-1)^2/|N| & N<0.
\end{cases} \tag{6}$$

In particular the reduced numerator and denominator of $(E-F)/(K-F)$ have product at most $\kappa^2-\kappa+1$, independently of p and of either label size.

**Integrality.** Since $L=(Da+W)/E$ is integral by (4) and $aF\equiv-1\bmod E$, expanding gives $L-D=ms$. Interchange the layouts and then the labels. Coprimality yields integrality and

$$ mr\equiv ms\equiv nr\equiv ns\equiv1-D\pmod4.\tag{7}$$

If $m=0$ then $D=-\kappa$, $e=\kappa d$, $G=\kappa(d^2Q-1)/F$, so $\kappa\mid G$ whence $\kappa=1$ by $(G,e)=1$, contrary to (7). Likewise for n. Now $m d Q=G+D(d^2 Q-1)/F$ and $nG=De+d$ show $D\mid d(NQ-1)$. Likewise $D\mid e(NQ-1)$; $(D,d,e)=1$ since $FG=deQ+D$. This proves integrality of T even if D and Q were not assumed coprime. Expanding $NFG=(Dd+e)(De+d)$ proves the equation.

**Vieta descent and the p condition.** If $N<0$ then $D=-\kappa$, $T>2$. Among positive solutions of the equation with the original gcd choose one with least sum and order $d_0\le e_0$. Replacing $e_0$ by $Td_0-e_0=(d_0^2-N)/e_0$ preserves positivity and gcd. Hence $e_0\le T d_0/2$ and $|N|\ge(T-2)d_0^2$ by concavity between $d_0$ and $T d_0/2$. This gives (6). If $N>0,D=-\kappa$ use $N\ge2-T$ directly.

For $D=\kappa>0$ we need $N\ge T+2$. If $T\le0$ this is automatic. At $T=1$ it holds unless $d=e$. At $T\ge2$ again minimize the sum at fixed gcd. If $e_0<Td_0$, positivity of the other root forces $e_0\le Td_0/2$, impossible for positive N. If $e_0\ge T d_0+1$, then $N\ge d_0^2+T d_0+1$ as desired. Both the remaining equality case and $T=1,d=e$ give $N=g^2$ with $g=(d,e)$ in the **original** labels. Thus $m=n=g$ since g divides both. Substituting (5) in $a=F+d(r+s)+(d^2Q-1)/F$ and its mate gives

$$ P=g(r+s)+2D+T,\qquad a=P d/g,\quad b=P e/g,\quad (D+gs)E-W=Da.$$

But $P\mid E-W$ by the common input p, and $(P,E)=1$, so $P\mid D+gs-1$, impossible by size. This excludes the apparent boundary of the descent. No assumption that the auxiliary Vieta steps themselves preserve p is needed.

**Small cases.** Here are details so the exact threshold can be checked without a census. Assume $Q>1$. Always $NQ\equiv1\bmod \kappa$.

* $\kappa=1$ is immediate from (6). For even D the four entries in (7) are odd and $r\equiv s\bmod4$, so $Q\ge5$. This handles $\kappa=2$.
* At $D=3$, $4\mid N$, $r,s$ odd by (7), and $Q\le4$, impossible by coprimality to 3. At $D=-3$, $4\mid m,n$, so (6) leaves only $Q=2$. Then $4\mid d,e$ since $4\mid E-K,W-H$. Consequently $F,G\equiv3\bmod4$, and both have Jacobi symbol $+1$ for 2 since $F\mid2d^2-1$, $G\mid2e^2-1$. Thus $FG\equiv1\bmod8$, contradicting $FG=2de-3$.
* At $\kappa=4$, (6)–(7) leave $N=1,5,9$ since $N>0$, $N\equiv1\bmod4$. For $D=-4$ both m,n are negative; for 1 or 5 they force $r,s\equiv3\bmod4$, hence $Q\ge21>13$. For 9 we have $Q=5$, $m=n=-3$, $T=-7$, forcing $d=e=1$, $F=1$, $E=1+r\not\equiv3\bmod4$. For $D=4,N=1$ we have $Q\le13$ so $T<0$, impossible. At $N=5,9$ the only Q is 5, hence $r,s\equiv1\bmod4$. For 5, $T=2$ makes N square. For 9, $T=7$, and up to interchange $n=9$ by (7). Put $d=9G-4e$ by (5); then $9G^2-15Ge+5e^2=1$, impossible modulo 3.

**Unequal gaps through three.** We have $A\equiv B\bmod4$. For A odd, F,G have the same parity. If both even then $E\equiv K,W\equiv H\bmod8$ by $EK=aF+1,WH=bG+1$. If both odd, $E-F\equiv K-F\bmod4$ are even and likewise $W-G,H-G$, so their paired products agree modulo 8. Either way $A\equiv B\bmod8$. This leaves just $A=-B=\pm2$. In that case $(E,W)=(K,H)=1$, and the sign law of §7 and reciprocity give

$$ \chi(uw)=-(2/(EW))=-(2/(KH)).$$

Indeed multiply $(F/E),(G/W)$ using $FW\equiv A\bmod E$, $GE\equiv A\bmod W$, and $(W/E)(E/W)=-1$. One of F,G is even, say F. Then $E\equiv K\bmod8$, hence $W\equiv H\bmod8$ as both are $3\bmod4$ with equal supplements. Again $A\equiv B\bmod8$, a contradiction. This proves the payment assertion. No conclusion for unequal gaps of max norm four.

## 9. Global minimum: complementary or a small primary denominator

We keep the same objective (4), now with no agreement or smallness assumption on the defects. The elementary identity is

$$ p A=(R+V-p)EW-SW-ZE. \tag{8}$$

Indeed $pF=ER-S$. For any pair with $\min(E,W)>\sqrt{p(|A|+9)}$, then, using $S=(p+E)/a<p/E+1$ and likewise at w,

$$|R+V-p|\le p|A|/(EW)+S/E+Z/W<1.$$

Here $E,W<3p$, so $1/E,1/W<3/(|A|+9)$. Thus $R+V=p$, equivalently $u+w=p$ by inversion. This is impossible for opposite colors. In the signed search both are now negative. Orient so $Z=1$, automatic on at least one side. Then $A=1-3S$ by (8).

**Complementary formulas.** Write $t=2u-p$, $z=2R-p$, $j=(tz-1)/p$ integral since $4uR\equiv1\bmod p$. Thus $K=p+t+z+j$, $H=p-t-z+j$. Define

$$ \nu=(S-1)p^2-St^2,\qquad \nu'=(S-1)z^2-Sj^2,\qquad b_0=(S-1)pz-Stj.$$

Using $F=KS-R$, $G=H-V$ gives

$$ B=S K H-RH-VK=\nu-\nu'-(2S-1),\qquad \nu\nu'-b_0^2=-S(S-1). $$

If $S\ge2$, put $C=B+2S-1$. Then
$$ (\nu+\nu'-2b_0)(\nu+\nu'+2b_0)=C^2-4S(S-1). $$
The right side is nonzero since $4S(S-1)$ lies strictly between consecutive squares. Thus $\nu$ comes from a signed **divisor** of this one integer: add the divisor and cofactor, add $2C$, and divide by 4. In particular $0<|\nu|\ll \Gamma^2$ since $S=(1-A)/3$ and $\nu=4Suw-p^2\equiv-1\bmod4$. If $\nu=-1$ we pay by the $p^2-1$ exit in §8. An unrestricted Pell solution at other $\nu$ is not itself a payment.

**Balanced case.** For $S=Z=1$ orient by $t=d>0$, so $d<p/2$ is odd and $\chi(d)=-1$. Conversely every such d gives an allowed pair via $u=(p+d)/2$, $w=(p-d)/2$. Put

$$ k=d+j=[-1/p]_{2d},\qquad l=d-j=2d-k.$$

Indeed $pk+1=2d R$, $pl-1=2d V$ with $R,V\in[1,p)$, so k,l are positive odd. Now $A=-2$, $B=-1-kl$, hence $\Gamma=1+kl$. The choice $d=q_0$ is available since $q_0<\sqrt p$ by dividing p by $q_0$: otherwise the positive quotient and remainder would both be smaller than $q_0$ and have opposite signs.

This also gives strict descent among these pairs. If d is composite, take a negative prime factor $d'<d$. The two new prices are the least residues of k,l modulo $2d'$, each nonincreasing and at least one strictly smaller by their sum. Thus at a balanced global optimizer d is prime, with $2d\le1+kl\le8q_0-5$ by §10. Moreover, at **any** optimizer with $\Gamma>1$, every negative odd divisor b of **either** $p i+1$ or $p i-1$ for odd $1\le i\le2\sqrt{\Gamma-1}$ satisfies

$$ b\ge\tfrac12\left(i+\frac{\Gamma-1}i\right). \tag{9}$$

Indeed $\Gamma\le8q_0-5<q_0^2$ since $q_0\ge11$, hence $i<2q_0\le2b$. For $b<p/2$ start again at b, one of whose prices is then i. For $b\ge p/2$ the inequality holds directly since $i+(\Gamma-1)/i\le\max(\Gamma,\tfrac52\sqrt{\Gamma-1})<p$. This applies simultaneously to every actual divisor on both rows. A violation produces a cheaper pair; no need to identify the components of a supplied cycle.

## 10. Strict descent from the whole balanced branch, and the gap

**Compensate with the other color.** For any negative u test $w=1$, with $W=H=3,G=2$. This gives exactly
$$ A=3F-E,\qquad B=3F-K. $$
As $F<\min(E,K)\le4u-1$, each positive defect is at most $2F-1\le8u-5$, and each negative one has magnitude below $4u$. This proves the bound with $u=q_0$. Unless $E=K$ (the §8 boundary payment), one of E,K is at most $4u-5$, hence $F\le4u-6$ and the norm is at most $8u-13$ for $u\ge11$.

Now start at **any** complementary balanced signed pair of §9. Reset to $u=d,w=1$, allowed since $\chi(d)=-1$ and $d\ge q_0\ge11$. If $\min(k,l)\ge5$, the old cost is at least $1+5(2d-5)>8d-13$, so there is a strict drop or a payment. If $\min(k,l)=3$, then $k\equiv3\bmod4$ and $k\le2d-3$. Hence $K=k$ at the new u, $F=(Ek-1)/(4d)<E/2$, and the new norm is $<4d$ since $E<4d$ and $F<k<2d$. This beats $6d-8$. Finally $l=1$ is impossible since $d\mid p-1$, whereas $k=1$ pays by $d\mid p+1$. Thus every balanced global optimizer pays. This proof uses a *positive* label as the new companion.

Two other transfers do not require optimality; take any balanced pair of §9 with d prime.

1. If $k\equiv3\bmod4$, put $U=(pk+1)/(4d)$. Then $U<p$ is negative and it and d are exchanged by the involution of §7. Both have second denominator $K=k$ since $k<2d$, $4U>k$. Thus $F_U=[-d]_k$ and $F_d=[-U]_k$ (subscripts denote the corresponding indices), with $4F_U F_d\equiv1\bmod k$. Both are actual fresh trials in the two layouts. In particular a price at most 3 on either pays, and $F_U\mid d^2 U$ or $F_d\mid U^2d$ suffices by the common gcd test in §7. At $k=7$ payment is automatic: $(d/7)=\chi(d)=-1$ since $d\mid Y_7$, and $Y_7$ is even. For each of $3,5,6\bmod7$ one of $2d,d/2,d$ is $-1$ as a ratio modulo 7 (the ratio $d/2$ uses the divisors d and 2). Thus $k=3,7$ are both excluded without an ES hit.
2. In all classes put $r=[-p]_{2d}$, $D=(r k-1)/(2d)$, $v=(p+r)/(2d)$. This is [MIRROR §18](../z111/MIRROR.md)'s charge, $0\le D<k$. If $D=0$, $2d\mid p+1$ pays as in §8. If $D>0$ and $k\le q_0$, every divisor of D has positive sign. For $g=(v,D)$, the modulus $2dg$ therefore remains negative, $r,k$ are still the two least residues of $-p,-1/p$ and the charge is $D/g$. If $D\mid v$ there is an actual exit: $p=r k(v/D)-r-v/D$ with $rk-1=2dD$ negative. This is the five-slot lemma ([FOREST_DEEP_ASTRA §2](../../FOREST_DEEP_ASTRA.md)): the two ends of this word have opposite signs by reduction modulo p, so a slot is divisible by four and its displayed formulas pay. Unlike the balanced descent, the new modulus need not be twice an odd prime or below p. This use only needs the congruences, not eligibility for the original search.

**Remaining problem.** The joint norm through 3 suffices but is not universal. EVIDENCE ([Opus replay §2](../../data/z122/xreview/REVIEW_MINIMUM_OPUSC.md), same 55 hard primes as §0): the minimum was 4 at 27 primes, including unequal nonzero gaps $A=-B=\pm4$ outside §8's test, and larger at 14. Even 1201 and 2521 miss the threshold. No optimizer in this replay was complementary. A proposed improvement from one layout should respect that the balanced seed itself attains primary error two, even when $q_0$ is arbitrarily large, while its other error is at least $2q_0$. An opposite-color approach must therefore use the small-primary-denominator alternative of §9. There is still no force for the necessary opposite residues there. Even on the balanced branch (9) restricts negative factors, not the actual inverse digit in either companion row. In particular a small **l** is not a small **k**; the divisibilities at $pl-1$ cannot simply be used at $pk+1$. The argument uses p fixed and actual classes and factors throughout, with no passage from near coincidence to coincidence by density. No proof of ES or eventual ES.

## 11. Small-primary alternative: a second reduction on the actual minimizer

I use the director's question about $W\mid E+A(b-W)$ from the ORDER lane. The sign matters: one can get a **linear** bound for two negative labels. With one negative I get a rigid residual branch instead. Here and below a drop in *auxiliary* data is not assumed to be a new eligible pair at p.

Orient by $E\le W$. Assume $AB\ne0$, and write $\delta=b-W$, $y=H-G$, $M=a/E$. Then
$$ W\mid E+A\delta,\qquad F \delta+E(y-\delta)=(E+A\delta)/W,\qquad
 \frac \delta b<\frac y H=\frac F K-\frac B{K H}. \tag{10}$$
Indeed $by=\delta H+1$ and $EK=aF+1$ give these formulas on substitution. If $E+A\delta=0$, then $F \delta=E(\delta-y)$ and $(F,E)=(y,\delta)=1$ give $E=\delta$, impossible modulo four.

If $M>2(\Gamma+1)$ then $K>MF$, $H\ge(K-|B|)/F>\Gamma$, hence $\delta/b<2/M$ and $\Gamma \delta<W$. Thus (10) gives
$$ E+A\delta=W,\qquad A>0,\qquad 4\mid A,\qquad F\delta=E(\delta-y)+1. \tag{11}$$
In particular $a\equiv-\delta\bmod E$ and $b\equiv \delta\bmod W$, so $\chi(u)=-(\delta/E)=-\chi(w)$ by reciprocity since $\delta\equiv1\bmod4$ and $E\equiv W\bmod \delta$. **Two negative labels therefore force $4u\le2(\Gamma+1)E$**. At an optimizer with two negative labels, $AB\ne0$ and $E\le W$ in §9's small-primary alternative, $\Gamma_{\min}<8q_0$ therefore gives $u\ll q_0^{3/2}\sqrt p$.

For **either** sign pattern assume the wider exception $M>8(\Gamma+1)$. Now $E/\delta=b/\delta-A-1>3(\Gamma+1)$. Put
$$ r=(a+\delta)/E,\quad t=r-A-1,\quad x=\delta-y,\quad X=tx-F,\quad Y=r y-H. $$
Here r is integral, $r\equiv3\bmod4$, and $t>2+2\Gamma$, $t\equiv2\bmod4$. We have
$$ E=t\delta-X-Y,\quad K=rF-x,\quad xY-yX=1,\quad B=xy-FY. \tag{12}$$
Indeed (11) gives $x\ge0$, $K=rF-x$. Also $\delta H=b y-1$ gives $H=E-F+(A+1)y$, which yields (12). At $x=0$ we have $F=\delta=1$ and $\chi(u)=-1$ by (11), so §7 pays.

**Two-seed theorem.** Except for that payment, $x,y$ come from one of just these data $(x_n,y_n;x_{n+1},y_{n+1})$:

|depth n|seed|
|---|---|
|even, $B>0$|$(B,1;-1,0)$|
|odd|$(1,t+B;0,1)$|

In either case iterate $x_{i-1}=t x_i-x_{i+1},\ y_{i-1}=t y_i-y_{i+1}$ to index zero. Then $(x,y;X,Y)=(x_0,y_0;x_1,y_1)$, and (10)–(12) fix all original labels. In particular this describes **every** large-ratio exception at the minimum with one digit t, a parity and a repetition count once A,B are given. It is not a converse: the two original divisibilities involving p still have to hold.

*Descent.* If $Y<0$, then $B\ge F>\Gamma$ by (11), impossible. At $Y=0$ we are in the first seed. If $Y>0$ then
$$ Y=(xy-B)/F< y,\qquad 0\le X=(xY-1)/y<x,$$
using $F/x>E/\delta>3(\Gamma+1)$. At $X=0$, $x=Y=1$ and $y=t+B$, as in the second seed. Otherwise replace the pair of vectors $(x,y;X,Y)$ by $(X,Y;X',Y')$ where $X'=tX-x$, $Y'=tY-y$. Both identities $XY'-YX'=1$ and $B=XY-xY'$ hold; the latter also equals $XY-(tX-X')Y'$ as required. This is a strictly decreasing step in the first vector.

To continue, $Y'<0$ would give $X'<0$, $x>tX$, and $B=XY+x|Y'|>\Gamma$. If $Y'\ge Y$, then $x\le X+\Gamma/Y$ and $Y'\le Y+\Gamma/X$ by $x>X$ and $B=XY-xY'$. Hence $X'=(XY'-1)/Y\le X+\Gamma/Y$, contradicting $tX=x+X'$. Thus $Y'=0$ or $0<Y'<Y$; in the latter case $0\le X'<X$, as needed. Finally $\delta_i=x_i+y_i$ has $\delta_{-1}=E$, $\delta_0=\delta$, so $\delta_i\equiv(-1)^i\bmod4$ by $t\equiv2$. The value of $\delta_{n+1}$ in each seed forces the indicated parity.

## 12. What remains of p after the second descent

For the exception of §11 write $U=A+1$, $C=1+rU$ (a positive multiple of four). Then $b=E+U \delta,\ a=r E-\delta$, so $CE=Ua+b$. Since $p=aS-E=b(Z-1)+\delta$, we have $aS\equiv-A\delta\bmod b$ and $a\equiv-C\delta\bmod b$. Here $(\delta,b)=1$ by (11), so there is a positive integer $v$ with
$$ v b=CS-A,\qquad Cp=vab-a-b. \tag{13}$$
This is the actual candidate $p(C/4)=4uvw-u-w$, not a word with erased multiplier. Set $b_i=\delta_{i-1}+U \delta_i$, so $b_0=b$. Then $b_{i+1}\equiv-U b_i\bmod C$ by the recurrence. At the two seeds $b_{n+1}$ is respectively $B-A$ and $t+B+1+U$. Since $U(t+U)\equiv-1\bmod C$, it follows that
$$
\begin{array}{ll}
 v(B-A)\equiv A U^{n+1}\pmod C & (n\text{ even}),\\
 v((B+1)U-1)\equiv-A U^{n+2}\pmod C & (n\text{ odd}).
\end{array} \tag{14}$$
Either equality holds in the integers or the sum of the two absolute sides is at least C. Neither congruence can just be discarded on returning from the auxiliary descent.

**Equal defects leave no wide exception without payment.** In the even case $B=A$ contradicts (14), since $(U,C)=1$ and $0<A<C$. In the odd case let $P_{-1}=0, P_0=1$, $P_{j+1}=tP_j-P_{j-1}$. The second seed gives $x=P_n, X=P_{n-1}, y=P_{n+1}+B P_n$. Thus $W-H=(r-1)x-X-y=(A-B)x=0$, forcing $E=K$ by (4) and $H>G$. The §8 boundary payment follows. In particular every signed pair with $A=B$ and $E\le W$ either pays or satisfies $4u\le8(\Gamma+1)E$, without optimality. This uses the two orders simultaneously; a single Farey gap imposes no second recurrence (12).

The unresolved small-side cases are the moderate ratio and the two priced seeds with unequal gaps. The recursion makes the latter explicit but it need not preserve p on intermediate steps. There is still no proof that an optimizer can be made terminal, here or in the unbalanced Pell case of §9.
