# MINIMUM — every cheap bottom donor, on both sheets

## §0

Result: At infinitely many soluble hard primes the joint height minimum is attained by exactly three unpaid states; there is a gap by an unbounded factor to *any* other state, and even moving either paid level of any optimizer by an unbounded distance (within §1's range), then using arbitrary fresh primes and any of the three slots, cannot pay.
Label: PROVED relative to quadratic reciprocity and the prime number theorem in fixed progressions (§§1–4); CONDITIONAL on the prime tuples conjecture for the same conclusion with the product bound dropped entirely (§5).
Scope: A variational obstruction, not ES or a counterexample. The feasible set includes all ordinary triples and all deep one-odd 2/p donors. This is a minimum of the height in §1, **not** of the debt alone. The odd donor denominator is deliberately not a paid level.
Review: none
Triage: BARRIER-SCOPED
STATUS delta: none

|Screen|Application|
|---|---|
|F1 odd squares|Deep donors and targets require a negative unit Jacobi symbol (§1). No statement excluding mixed or scaled solutions.|
|F2 numerator eight|The extra divisibility is by 4, not 8, and a paid output need not be all even. No implication at 8/131 or 8/241.|
|F3 composites|The slot dictionary uses primality; no assertion for the composite zeros, in particular no Type II prediction at 4545.|
|F4 restricted primes|Both full types are included, not just ★ or one López line. The obstruction coexists with ★ elsewhere; no fixed-line inference e.g. at 3361.|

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

and for donors $4h\mid a+b$ (N is odd). This follows by clearing; conversely use the displayed g. No denominator of either kind of triple contains $p^2$: otherwise at least two do by clearing at the maximum valuation. The remaining one lies in $(p/w,p^2/(wp-2)]$, empty of integers for $w=4$. For $w=2$ only $(p+1)/2$ is possible and $2/[p(p+1)]$ lies strictly between $3/(2p^2)$ and $2/p^2$ (cf. [POTENTIAL §4](../z107/POTENTIAL.md)). Thus write $a=p^i A,b=B$, interchanging if necessary, with $p\nmid AB$, $i\in\{0,1\}$.

The sign test for donors follows by reciprocity. For the X,Y slots and $r\mid AB$ prime, $(r/p)=(-h/r)=(-1/r)(r/h)$, so $\chi_p(AB h^i)=(-1/AB)$ by $p^i A\equiv-B\pmod h$. At C, $(AB/h)=(-1/AB)$ since $h=-1\bmod AB$, so $\chi_p(h)^i=(-1/AB)$. Depth means the right side is $-1$. These computations work for an indivisible odd square input on units too. For a target use $(r/p)=(r/h)$ on X,Y, including $r=2$ if present by the supplement, and $(AB/h)=1$ on C; $(p^i AB/h)=-1$.

**Objective.** Minimize the joint cost
$$E=h A B.$$
This charges the size of the residual numerator and *both* coprime legs after stripping p. In particular crossing to the other type, taking the p-factor on the opposite leg, and changing both companions and their prime supports simultaneously are allowed. The height reflects the two ties: e.g. on X one needs $wAB\mid p+h$ and $h\mid p^i A+B$. It does not charge g separately. At a donor test for payment at both paid denominators $ga/2,gb/2$ of the doubled equation. Even changing the slot completely is allowed: take the reduced residual numerator k there, replace k by any positive $K=3\bmod4$ with $|K-k|\le H$, and try **all three** target slots in the table (at h = K), with no height restriction on the new split.

**Theorem.** Take arbitrarily large P and $H=\lfloor P/100\rfloor$, $L=P^{2.1}$. There exist primes $Q,R\in[P,1.1P]$ and arbitrarily large primes $p\equiv1\pmod{840}$, with least nonresidue R and with ★, for which:

1. The entire sublevel $E\le L$ consists of **three** donors, up to permuting the complementary slots. All attain $13QR$; each has $u=(p+13)/2$. The coprime legs are $(Q,R),(pQ,R),(Q,pR)$.
2. Neither paid level of **any** of these states admits the payment just described, even with the displacements through H.

Thus a descent from a height optimizer can require leaving both labels, even after allowing a height loan by a factor tending to infinity and arbitrarily many switches within the enlarged sublevel. More precisely, the obstruction covers paths remaining in $E\le L$ until the last move as specified, or paying immediately with $E\le L$. There is no restriction on exits changing to a remote level and spending larger height together. Compare [z88 OVERLAP §§4–5](../z88/OVERLAP.md) (fixed-start trap), [z121 ESCAPE §§1–4](../z121/ESCAPE.md) (restricted minima), [z121 CROSS §§2–4](../z121/CROSS.md) (nearby labels of a supplied trial; I use its large-level argument below).

## 2. Pricing every competitor

Choose $Q\equiv17,R\equiv35\pmod{52}$ so that there is no nontrivial $aQ+bR+c=0$ with integral coefficients of absolute value $\le P^{1/4}$. After Q, this excludes $O(P^{3/4})$ choices for R, so fixed-AP PNT suffices. Prescribe

$$p\equiv-13\pmod{QR},\qquad Q,R\parallel p+13,\qquad p\equiv1\pmod n\quad(1\le n\le 10L,\ (n,QR)=1).\tag{1}$$

Here both valuations are one. These are compatible reduced classes. Add $p\equiv-4$ at a fresh prime $f>10L$, $f=15\bmod16$, $f\equiv13\bmod QR$ (fixed-AP PNT), giving ★ via $(4,(p+4)/f,(f+1)/16)$. Fix P before taking p arbitrarily large. Reciprocity gives the stated least nonresidue: Q,R are squares mod 13 but of opposite classes mod 4.

First suppose $(h,QR)=1$. Then $h\mid A+B$, and $4h\mid A+B$ for donors. If $(AB,QR)=1$ too, $wAB\mid h+1$ by (1), impossible by $A+B\le AB+1$ in either population. The same size contradiction always rules out slot C here. Take $J\in\{Q,R\}$ dividing A, relabelling just the stripped legs as necessary. At X, $h=13+jJ$; at Y, $13h=1+jJ$. If $j\ge1$, write $A=aJ,B=b, A+B=l h$; then $ab\ll P^{.1}$ and $l\ll P^{.1}$. Comparing constant terms modulo J gives, as an integer equality,

$$ b=13l\ \text{at X},\qquad 13b=l\ \text{at Y}.$$

Consequently $a=jl$ at X and $a=jb$ at Y. Coprimality forces $(b,l)=(13,1)$ at X and $(1,13)$ at Y. Neither is deep. For targets in both cases $52j\mid 14+jJ$: at X use $4AB\mid p+h$ modulo $52j$; at Y use $4j\mid ph+1$ and multiply by 13. Thus $j\mid14$ and $j=2\bmod4$, but neither 2 nor 14 works for either residue of J modulo 52.

Only X at $h=13$ remains. Now $AB\mid 7QR$ by (1) and the height bound (the part off QR divides 7). Among coprime splits of divisors of $7QR$ only $\{Q,R\}$ has sum zero modulo 52: use residues $7,17,35$ and $17\cdot35=23\bmod52$. This gives exactly the three stated choices since $p\equiv1\bmod52$.

Next take $J\mid h$. We have $(h,AB)=1$. If the other exceptional prime divides AB, then $hAB\le L$ leaves a cofactor $\le P^{.1}$ beyond those two primes. Thus $p^i A+B\equiv0\pmod J$ with $p=-13\bmod J$ contradicts the small-linear-relation exclusion (divide the multiple by J to bound its coefficient by $O(P^{.1})$).

Otherwise $wAB d=h+1$ for some positive d by (1). We have $AB\le P^{1.1}$, $J\le h\le L/(AB)$. If $B\ge P/20$ then $A,d\ll P^{.1}$ (for d use $(h+1)/(wAB)\ll L/(AB)^2$). Modulo J, substitution gives $-w(-13)^i A^2d\equiv1$, impossible by size and sign or divisibility by 13. If $A\ge P/20$ similarly $w B^2d\equiv-(-13)^i$ is impossible, by parity. For smaller A,B we must have $i=1,B=13A$, hence $A=1,B=13$. Depth fails. At a target write $h=\rho m$ with $\rho$ supported on Q,R and $(m,QR)=1$. Then $m\mid14$ and $\rho\equiv17,35,29$ or $23\bmod52$ since $h\le L$. No product with such m is $-1\bmod52$, contradicting $52\mid h+1$. This proves part 1.

## 3. Companion levels and the large quadratic

In either order $(A,B)=(Q,R),(R,Q)$ write $p+13=2MAB$, $T=(A+B)/13$. For legs $A,B$ the two paid denominators are $pMAT/2,pMBT/2$. The first is $pC_\lambda$ at $w=4$ and the second uses A,B interchanged. For legs $pA,B$ put $V=(pA+B)/13$; the two are $pMAV/2=pY_\mu$ and $MBV/2=X_\nu$. Substitution gives

$$ \lambda=\frac{Tp+A}{B},\qquad \mu=\frac{Ap+13A+B}{13B},\qquad \nu=\frac{p^2+2MB^2}{13}.\tag{2}$$

These are all $3\bmod4$. At each displacement i, $4\mid i$, $|i|\le H$, all three labels $K=k+i$ are p-units for large p (the constant term after clearing is nonzero). Below $X_K,C_K,Y_K$ always refer to $w=4$.

**Quadratic case.** If $K\sim p^2/13$ none of the three slots can work. At X an actual split with no p on either leg is impossible since $K>X_K+1$. Otherwise write

$$ X_K=D a c,\quad p a+c=K b,\quad (a,c)=1.$$

Then $c\mid a+b$ by reducing modulo c, and $j=4D b c-p$ satisfies $K j=p^2+4D c^2$. As $4D c^2\le K+j+2p$, this forces $13+o(1)\le j\le14+o(1)$, impossible for $j=3\bmod4$.

At C one must have $C_K=D a b,\ a+p b=e K$ (no p fails by size). Thus $j=4D e a-p$ gives $K j=p+4D a^2$. Since $a\le C_K$, $p b\ge(3/4-o(1)) e K$ and $4D e a=O(p)$. At Y write $Y_K=D a b,\ a+b=e K,\ b\le a$; here $j=4D e b-p$ gives $K j=1+4D b^2$ and $4D e b\le2p+o(1)$. In both cases $j=O(1)$ and then $K j=(p+j)^2/(4D e^2)$ plus p or 1, respectively. Thus $j=13/(4D e^2)+o(1)$, impossible for an integer $j\ge3$.

## 4. Affine companions

Write $qK=\alpha p+C$ with

$$ (q,\alpha,C)=(B,T,A+iB)\quad\text{or}\quad (13B,A,13A+(1+13i)B).\tag{3}$$

Here $(q,\alpha)=1$. With $g=(C,\alpha)$ we have $g\le |i-1|$ on the first row and $g=1$ on the second. In particular $|C/g|\ge P/2$ (use $A,B\in[P,1.1P]$ and $4\mid i$). Also $|C/g|\nmid\alpha+q$: otherwise it divides $14-i$ or $168-13i$ respectively by eliminating A, since $(C,B)=1$. The constants in the following estimates may depend on P.

**X.** If $X_K=D a b$, $a+b=eK$, $a\le b$, then $D e a=O(1)$, and $p=(4D e a-1)K-4D a^2$ forces $\alpha\mid q$, impossible. Otherwise use $X_K=D a c,\ pa+c=K b,\ (a,c)=1$ as before; then $e=(a+b)/c$ is integral and $4Dab=pe+1$. Put $t=q a-\alpha b$. Since $Cb=pt+qc$, $b\asymp a$ and $Dac\asymp p$, we have $D c|t|=O(1)$. If $t\ne0$, then $D,c,t$ are bounded, as is e because $e\mid4Dt^2+(q+\alpha)^2$ by $a\equiv-b\pmod e$. This bounds $a+b$ and p. At $t=0$, coprimality gives $(a,b,c)=(\alpha,q,C)$, impossible by $C\nmid\alpha+q$.

**C slot.** Now $4D a b=K+1,\ a+p b\equiv0\pmod K$, with $(a,b)=1$. Thus $\alpha a\equiv C b$. If unequal, one of a,b has size $\gg p$, so D and the other are bounded. Multiply by $4Db$ or $4Da$ to force $\alpha=4DC b^2$ or $C=4D\alpha a^2$, impossible by the gcd bounds. Equality needs $C>0$ and $(a,b)=(C/g,\alpha/g)$. Except for $\lambda$ at $i=0$, $a$ is prime to QR by (3), so $p\equiv1\bmod a$ by (1). Then $a\mid K+1$ forces $a\mid\alpha+q$, impossible. In the exception $4AT\nmid\lambda+1=2MAT$ since M is odd.

**Y.** As in [CROSS §4](../z121/CROSS.md), at $N<p\le2N$ there are only $O_P(N^{2/3+o(1)})$ possibilities even among integers. Use $Y_K=Dab,\ a+b=eK,\ b\le a$, $j=4D e b-p$ as in §3. Eliminating p gives
$$4Db(qb-\alpha e j)=j(C-\alpha j)-q.$$
The right side cannot vanish. That would give $j\mid q$, $C=\alpha j+q/j$. For $j\ge B$ this exceeds $|C|$; no smaller divisor is $3\bmod4$.

For $j\le N^{2/3}$ the divisor bound gives $N^{o(1)}$ choices of D,b per j, then e and p are determined. Otherwise $D e^2\ll p^2/(K j)\ll N^{1/3}$ by $4D e b\ll p$ and $Kj=1+4Db^2$. For each D,e put $G=\alpha D,\ l=G e^2-q$. Then
$$G(a-b)^2=l K^2+C K-\alpha.$$
Negative l is impossible; $l=0$ costs $O_P(\sqrt N)$ possibilities in total by enumerating the difference. For positive l put $U=2lK+C, V=a-b, J=C^2+4\alpha l$. Then $U^2-4GlV^2=J>0$. With $U\asymp lN$ the distinct fractions $V/U$ are separated by $\gg (lN)^{-2}$ and within $O(J/(lN)^2)$ of $1/\sqrt{4Gl}$. Equal fractions give equal U by the positive norm. Thus there are $O(1+J)=O_P(N^{1/3})$ possibilities per D,e, as required.

Fixed-AP PNT for (1) with the extra f prescription overwhelms this bound summed over the finite menu (2)–(3). Hence all three donors and all their indicated competitors can be tested at the very same primes. No estimate averaged over p is used to infer ES at an individual p.

## 5. Even the unrestricted minimum in h alone (CONDITIONAL)

Assume the fixed-system prime tuples conjecture for distinct, nonproportional admissible affine forms with positive leading coefficients: for m such forms jointly prime there are $\gg X/(\log X)^m$ arguments per sufficiently large dyadic interval. Mere infinitude in Dickson's conjecture is not enough for this proof.

**Strengthening.** In §1 one can simultaneously replace $E\le L$ by $h\le H$ in the sublevel assertion, with **no** restriction on $A,B$. Thus even if jumps among all low-residual trials in the joint space are free, precisely the same three trials minimize h and none can pay through §1's switches. In particular this time the interval also covers every target slot obtained by rounding the odd donor denominator divided by two, and nearby displacements while $h\le H$.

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
