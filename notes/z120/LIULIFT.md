# z120 LIULIFT — simultaneous twists and the return problem

## §0

Result: At fixed p almost every auxiliary prime supplies both signs one divisibility short, almost every prime-square twist realizes the whole small eligible spectrum, and on the untwisted prime sample the least Type I gcd equals the least nonresidue outside a stretched-exponential exceptional set; no prescribed-p descent.  Label: PROVED rel. inputs in §§1–6; finite checks §7 CERTIFIED (one engine)
Scope: Primes p≡1 (4), no bound on p in terms of the auxiliary scale in A–B. For the very same small digits, actual untwisted completions at sparse levels can be independently switched on/off (C); even having both types at a common denominator of the twist need not give a single retainable integral slot (§5.2). Not exclusion of arbitrary descent, nor ES at every p.
Review: none
Triage: HEADLINE candidate (§6, if warranted after review); BARRIER-SCOPED (§5). No external priority claim.
STATUS delta: proposed §1A after review — Per H consecutive integers the least exact Type I gcd equals the least nonresidue at primes p≡1 (4) outside O_η(H exp(−(log H)^{1/2−η})) exceptions (every 0<η<1/2); for each fixed eligible g, absence costs O_g(H exp(−c_g(log H)^{2/3})). LIULIFT §6, rel. BV, BT, Siegel–Walfisz, PNT, Mertens. Cross-review owed.

| Screen | Here |
|---|---|
| F1 odd squares | The inert sign of the gcd is necessary; a square has no negative Jacobi sign on units. This does not exclude scaling. |
| F2 numerator eight | Inert even g=14 works on a twist at 241 (§7), but no even full gcd occurs at 241, since one could divide denominators by 2. At 131 the prime is outside our range. There is no 4-specific final payment theorem here. |
| F3 composites | The twist input is composite, with one prime to odd valuation. No Type II conclusion at 4545 or ★-zero composites. |
| F4 restricted primes | No assumption on ★, Type II or the least gcd at p (not even 3361). |

## 1. Direct checks

Use [Lijia Liu II](https://doi.org/10.5281/zenodo.25677214) §§2,6 in the Dec 27 snapshot (`25677214.md`), unrefereed. Throughout, $p\equiv1\pmod4$ is prime. **Eligible** means $p\nmid g$ and $(-g/p)=-1$; $\chi_g$ denotes the primitive quadratic character of $\mathbb Q(\sqrt{-g})$. Residue symbols with possibly composite odd denominators are Jacobi symbols. A clean Type I triple at odd $n>1$ has two denominators coprime to n and the third divisible by n; clean Type II reverses these counts. For Type I, writing g for the full gcd gives

    (gAC, gBC, ngAB),   4gABC=n(A+B)+C,   (gABC,n)=1,

with A,B,C pairwise coprime. In fact remove g and the factor n on the multiple. The three resulting integers have gcd 1. In the cleared equation each divides the product of the other two, so each prime power occurs to matching valuation on exactly two. This yields the displayed labels. Put f=4gAC−n, h=(4gAB−1)/n (integral since n divides C(4gAB−1)). Then fB=nA+C, hC=A+B, fh=4gA²+1. Conversely take positive g,A,f with

    f | 4gA²+1,  C=(n+f)/(4gA) integral,  (A,C)=1,  (4gAf,n)=1.     (1)

Then B=(nA+C)/f is integral on multiplying by 4gA modulo f, and coprimality follows at once. If f<n, the first denominator is strictly smallest. For n=p or ps², s a different odd prime, necessarily (−g/p)=−1: χ=χ_g has conductor dividing 4g, and χ(f)=1=χ(−n)=−χ(p), since every prime of f splits by $f\mid 4gA^2+1$ and $f\equiv-n\pmod{4g}$. This is precisely the embedding criterion by Albert–Brauer–Hasse–Noether (neither p nor infinity splits), not an integral sufficiency statement at p.

**Quaternion check.** Liu's symbol argument is consistent with the elementary sign. For the triple $(x,y,z)$ take slots $U=-z/x,V=-z/y$, invariant as a quaternion class under permutation by symmetry and $(U,-U)=1$ in Hilbert-symbol notation. Away from n, put z at maximal valuation. At odd places the two slots are units or one is a nonunit and the other a square unit by $U+V=1-4z/n$. At 2 not all denominators can be odd by the cleared equation, so $U+V=1\bmod8$; one slot, say U, is even and $V/(1-U)$ is a square (use the Steinberg relation). At s the original order gives both valuations even. The real symbol is negative, so by reciprocity and classification one gets $B_{p,\infty}$. In the original order the cross terms of $(i/B+j/A+Cij/(nAB))^2$ vanish by anticommutation, giving $-n/(BC)-n/(AC)-1/(AB)=-4g$ as claimed. This checks rational realization of the **field**, not a prescribed integral embedding into a fixed order.

Conversely suppose g is eligible. For given M choose different primes f₁,f₂≡−p mod 4g; use 1 mod f₁ too for the second. Both split and are 3 mod 4. Choose roots rᵢ of 4g rᵢ²=−1 at fᵢ with opposite Legendre signs (change one sign if necessary). Take a prime A≡rᵢ mod fᵢ and 1 mod 4g, also 1 modulo a power of 2 just exceeding max(M,f₁,f₂), so A is larger and not p. By reciprocity (f₁f₂/A)=−1, so precisely one f=fᵢ gives p s²≡−f mod A soluble. Choose s in that root class avoiding the single bad lift mod A² and 1 mod lcm(4g,M,f). All these primes s are distinct from p and satisfy (1) at n=ps², with full gcd g. Linnik successively costs only a polynomial in 2gM. This rederives Theorem 6.1 without using any statistical assertions. For p=17,g=6 the only possible first denominators 6,12 at p give f=7,31, respectively, and fail (1) at A=1 and A=1,2, respectively. At s=13, (A,f,C,B)=(3,7,40,1237) works as in §6.6.

## 2. Pointwise at p, before twisting

**Theorem A (PROVED rel. Bombieri–Vinogradov, Brun–Titchmarsh, Siegel–Walfisz, PNT, Mertens; ineffective).** Fix $0<\epsilon<1$, $D>0$, $L=\log Z$. For all sufficiently large $Z$, **every** prime $p\equiv1\pmod4$, and all but $O_{D,\epsilon}(Y/L^D)$ primes $\ell\in(Y,2Y]$, $\sqrt Z\le Y\le Z$, the following holds simultaneously for both signs $\sigma=\pm1$ and all $1\le g\le L^{2-\epsilon}$ with $\chi_g(p)=(-g/p)=-1$. We can omit $\ell=p$. There are $\gg_{D,\epsilon}L^{2-\epsilon/3}/g$ distinct $t<\ell$, each with a squarefree $a>1$, such that

$$
  x=(p+t)/4=gac,\quad (a,c)=1,\quad (2gpt,a)=1,\qquad
  th=4g a^2\ell^2+1,\qquad (\ell/t)=\sigma.                    \tag{2}
$$

Here $t\equiv3\pmod4$ is prime to $2gp$; $t$ and $a$ are bounded below by fixed positive powers of $Z$. In particular these are not obtained by testing a bounded list. All implied constants and the threshold for Z are **independent of p**. The hypothesis on $g$ can be empty, e.g. if p is locally square through the gcd cutoff.

**Return.** The exact cost of this launch with $A=a\ell,f=t$ is *one prime*: $\ell\mid p+t$ gives a genuine Type I solution; $\ell\parallel p+t$ makes g its full gcd (a higher valuation can be absorbed as a square into g). Indeed use (1), dropping $(A,C)=1$ if only existence is required. Equivalently, at the untwisted input put $e=g(a\ell)^2$ and use

$$
  \frac4p=\frac1x+\frac1{p(x+pe)/t}+\frac1{(px+gc^2/\ell^2)/t}. \tag{3}
$$

The second denominator is integral and the third, multiplied by $\ell^2$, is integral since $4e\equiv-1$ and $4x\equiv p\pmod t$. Without the last prime, the third denominator has reduced denominator exactly $\ell^2$ while $\ell$ divides **neither** integral denominator. This is not cap one; the pivot group in [z82 CAP_TO_ES §1](../z82/CAP_TO_ES.md) does not even lower the joint debt there. When $Z=p^{\delta}$ for fixed small $\delta>0$ these are short offsets, not remote approximations, for the g's in range.

**Lift while preserving what is already paid.** For $\sigma=(p/\ell)$, quadratic reciprocity gives $(-pt/\ell)=1$. Choose a prime s in a root class $ps^2\equiv-t\pmod\ell$ avoiding the bad lift modulo $\ell^2$, and $s\equiv1\pmod{4g a^2}$. Require $s>2Z$ by also imposing 1 modulo a power of 2. By Linnik $s\le Z^{C_0}$ for an absolute $C_0$; $s\ne p$ by $\chi_g$. Now (1) holds at $ps^2$ with the very same $g,A,t,h$ and full gcd g. This is stronger local agreement than is required in §1. The opposite sign gives equally many candidates for which **no** such twist works with that $A,t$. This need to balance both signs, with the input digit at $\ell$ arbitrary, is why an average over untwisted primes (Liu II §6.3) does not suffice.

## 3. Proof of A: a private prime and the cost of overlaps

Use $n_0$ in place of p in the small divisibility tests, taking either $n_0=p$ or $n_0=ps^2$ for a prime $s>2Z$ coprime to p, and g eligible. Then $\chi_g(n_0)=-1$. The primes of $t$ constructed below cannot divide $n_0$: they are split and below s in the second case. For the upper intensity bounds alone $n_0$ can be arbitrary.

Take a sufficiently large fixed even $K$ (in terms of $D,\epsilon$), and set
$$
 u=1/(100K),\quad b=u/(100K),\quad \nu=\epsilon/10,\quad W=\exp(L^\nu).
$$
Use these indices:

* $Z^{b/2}<a\le Z^b$, squarefree, prime to $2g$;
* $t=dr$, $d\le Z^{b/4}$ squarefree, $d\equiv1\pmod4$, $(a,d)=1$, each prime factor $w$ of d above W with $\chi_g(w)=1$;
* r prime in $(Z^u,Z^{2u}]$, $r\equiv3\pmod4$, $\chi_g(r)=1$.

Keep the small tests
$$
  4ga\mid n_0+t,\qquad ((n_0+t)/(4ga),a)=1.                    \tag{4}
$$
They depend only on $n_0\bmod 4ga^2$. For such an index the event at $\ell$ consists of
$$
 4g a^2\ell^2=-1\pmod t,\qquad (\ell/t)=\sigma.
$$
It contains exactly $2^{\omega(d)}$ unit classes mod t: switch the root at r to change just the sign. At a given $\ell$ there is **at most one event per r**, even including both signs. Indeed $a^2<r$ gives $a$ uniquely, then (4) fixes d modulo a and $d<a$. This also proves distinctness of the offsets at fixed g. Write
$$
 M=\sum_{a,d,r\text{ retained}}\frac{2^{\omega(d)}}{\varphi(dr)}.
$$
This is the mean for one sign, before the final test $\ell\mid n_0+t$. We show
$$
    \frac{L^{2-\nu}}{g\log L}\ll_K M\ll_K \frac{L^{2+\nu}}g.        \tag{5}
$$
Here and below constants may depend also on $\epsilon$. Only the lower bound uses the indicated input restrictions.

### 3.1. Mean

Given a,d, (4) is empty unless $(n_0,4ga)=1$. Under the lower-bound hypotheses, once that holds, inclusion–exclusion gives classes
$$
 r\equiv -n_0/d\pmod{4ga c'},\qquad c'\mid a,\qquad\text{weight }\mu(c').
$$
The signs and $3\bmod4$ of r are automatic from $d\equiv1\bmod4$ and $\chi_g(-n_0/d)=1$. For fixed d the moduli are distinct: $a$ squarefree recovers a from $ac'$. They are $\le Z^{3b}$. By Bombieri–Vinogradov (BV) and partial summation, the total discrepancy over these moduli in the $1/(r-1)$ sums from $(\log 2)/\varphi(4gac')$ is $O_B(L^{-B})$ for every fixed B, uniformly in the chosen classes. Indeed $3b<u/2$ with room for all log powers; the difference from $1/r$ is harmless. Summing over d with weight $2^{\omega(d)}/\varphi(d)$ costs a log power. Since $\sum_{c'\mid a}\mu(c')/\varphi(4gac')=1/(a\varphi(4g))$, we obtain
$$
 M=\frac{\log 2}{\varphi(4g)}\sum_d\frac{2^{\omega(d)}}{\varphi(d)}
       \sum_{a:(a,2gpd)=1}\frac1a+O_B(L^{-B}),                    \tag{6}
$$
with the ranges and squarefreeness above. For an upper bound at arbitrary small digits use Brun–Titchmarsh (BT) modulo $4ga$ alone, discarding the exact-coprimality test and the r sign; $\sum_a1/\varphi(a)\ll L$ by the divisor expansion of $a/\varphi(a)$.

The d-weight in (6), before the inner a sum, sums to $\asymp L^{1-\nu}$. For the upper bound take the Euler product over $W<w\le Z^{b/4}$ with $\chi_g(w)=1$ of $1+2/(w-1)$. By Siegel–Walfisz and partial summation its log is $(1-\nu)\log L+O_K(1)$: the conductor $\le4g$ is at most a fixed power of $\log W$. For the lower bound use the same product through $U=Z^{b/100}$, with the same estimate. At least half the weight has $d\equiv1\pmod4$, by expanding the nonnegative product with every factor $2/(w-1)$ multiplied by $(-1/w)$. The weighted mean of $\log d$ is at most $2\log U+O(1)$ by Mertens, so deleting $d>Z^{b/4}$ removes less than a quarter. Finally the inner sum over a in (6) is $\gg_K L/\log L$. Drop p from the coprimality modulus N if $p>Z^b$. Then $N\le Z^{2b}$, and the count through x of squarefree integers coprime to N is
$$
 x\frac{\varphi(N)}N\prod_{w\nmid N}(1-w^{-2})+O(\sqrt x\,\tau(N)),
$$
by the squarefree divisor expansion (w prime). The divisor bound and Mertens suffice throughout the interval. This proves (5).

### 3.2. Comparing factorial moments

Let $J_\sigma(\ell)$ count the events. Compare with a sum of independent Bernoulli variables indexed by r whose success probabilities are the corresponding r-subsums of M. These are probabilities by disjointness at fixed r, first on the common unit CRT group. For every $1\le j\le K$ the j-th falling factorial moments of the two counts differ by $O_B(L^{-B})$ for every fixed B, the first averaged over primes $Y<\ell\le2Y$. Here are both error checks.

**Primes to the unit model.** Expand over j-tuples of events with distinct r. All joint moduli $Q=[t_1,\ldots,t_j]$ divide products $\le Z^{3uK}$. For the maximal unit-class discrepancy $E(Q)$ of the prime *probability* from $1/\varphi(Q)$, BV gives $\sum E(Q)\ll_B L^{-B}$ and BT gives $E(Q)\ll1/\varphi(Q)$ in this range. At Q the number of terms counting root classes is at most
$$
 B_Q=\tau(Q)^{O_K(1)}\sum_{t\mid Q,\ t>Z^u}V_t^K,
 \qquad V_t=\#\{a\le Z^b:a\mid n_0+t\}.
$$
Indeed $t_i$ determines $d_i,r_i$ uniquely, each contributes at most $V_{t_i}$ choices and there are at most $2^{\omega(Q)}$ joint roots. We have $\sum B_Q^2/\varphi(Q)\ll L^{O_K(1)}$: on interchanging sums and writing $Q=tv$, submultiplicativity of $\tau$ and $Q/\varphi(Q)\le\tau(Q)$ leave only log powers and a sum of $\tau(t)^{O_K(1)}V_t^{2K}/t$. On dyads $T\ge Z^u$,
$$
 \sum_{T<t\le2T} V_t^{4K}
 \le T\prod_{w\le Z^b}\left(1+\sum_{e\ge1}(e+1)^{4K}w^{-e}\right)+Z^{4Kb}
 \ll_K T L^{O_K(1)} .
$$
This counts one residue class modulo the lcm of each tuple of divisors, even for arbitrarily large $n_0$. Cauchy–Schwarz and ordinary fixed divisor moments give the stated log bound. Cauchy–Schwarz again on $\sum E(Q) B_Q$ proves the comparison.

**Unit model to independent r.** When all $d_i$ are pairwise coprime the events in a tuple are independent. If a prime $w>W$ divides both $d_i,d_j$ for two positions, compatibility in the unit model forces $a_i\equiv\pm a_j\pmod w$ by the root conditions. Given the d's, put $D_*=[d_i:i]$. The joint probability is at most
$$
 \frac{\tau(D_*)}{\varphi(D_*)}\prod_i\frac{2}{r_i-1}.
$$
For each a the r sum costs $O(1/\varphi(4ga))$ by (4) and BT. Each a sum thus costs at most a log power, but at the constrained position there is an extra $O(1/w)$ factor, since $w\le Z^{b/4}$ and a starts above $Z^{b/2}$ (sum reciprocals in two classes and use $a/\varphi(a)\ll\log L$). For the independent model the same saving comes instead from $\prod_i\varphi(d_i)\ge\varphi(D_*)\varphi(w)$, with numerator bounded by $\tau(D_*)^K$. Choose one common w and pair deterministically for each tuple of d's. There are at most $\tau(D_*)^K$ such tuples per $D_*$ and
$$
 \sum_{D_*\le Z^{Kb/4}}\frac{\tau(D_*)^{O_K(1)}}{\varphi(D_*)}\ll L^{O_K(1)}.
$$
Thus the entire overlap error is $O(L^{O_K(1)}/W)$. The congruence on the *small paid factors* matters: counting only the lcm would not save $1/W$.

The independent centered K-th moment is $O_K((1+M)^{K/2})$, by expanding (no singleton survives, each repeated r costs at most its probability). The factorial comparison gives the same bound at prime $\ell$, since M is polylogarithmic. By (5), $M\gg L^{\epsilon-\nu}/\log L$. Markov at $M/2$, summing over at most $2L^2$ choices of sign and g, proves A on choosing K sufficiently large. This also shows that both counts lie between $M/2$ and $3M/2$ outside the indicated exceptions. No uniformity in K is needed.

## 4. A single prime-square multiplier for the whole small spectrum

**Theorem B (PROVED rel. the same inputs, also fixed-AP PNT for the progression corollary).** For fixed $0<\epsilon<1$, $D>0$, $\theta>0$ and all sufficiently large S, uniformly in **every** prime $p\equiv1\pmod4$, apart from $O_{D,\epsilon,\theta}(S/(\log S)^D)$ primes $s\in(S,2S]$, $s\ne p$, every eligible $g\le(\log S)^{2-\epsilon}$ occurs as the full gcd of clean Type I solutions at $ps^2$, at $\gg_{D,\epsilon,\theta}(\log S)^{2-\epsilon/3}/g$ distinct smallest-denominator offsets $t<S^\theta$. Ineligible g are impossible for $g$ in that range by §1. In particular for any fixed reduced progression of s the assertion has relative density one. Unlike A's last paragraph, the different gcds now have the **same s**; unlike that paragraph, only small tests on $ps^2$, not on p, are preserved. For a finite list through G this gives one common prime $s\le\exp(O_\eta(G^{1/2+\eta}))$ for every $\eta>0$ (take $\epsilon$ small), independent of the size of p. No optimality assertion.

**Proof.** Set $Z=S^\delta$, $L=\log Z$, for a sufficiently small fixed $\delta>0$. Use §3 at $\epsilon' = 3\epsilon/4$ in place of $\epsilon$, with $D'=5$ and the corresponding K. Thus $g\le L^{2-\epsilon'}$ for all relevant g eventually. In this section $\nu=\epsilon'/10$. Take primes $\ell\ne p$ on the union of full dyads starting at $\sqrt Z$ up to Z. Use (4) with $n_0=ps^2$, the root test without the sign prescription, and require
$$
                  \ell\parallel ps^2+t.                          \tag{7}
$$
At a prime s in the interval this gives (1) with $A=a\ell$, automatically coprime to p and s. In fact (4) precludes $p\mid a$ as p is inert, whereas all primes of t are split. Also $t<ps^2$ and $t<S^\theta$ on taking $\delta$ small. The coprimality in (4) and exact valuation (7) are both used.

In the finite CRT model let s be uniform modulo the lcm of all the small moduli $4ga^2$ and the squares of all retained $\ell$. Given its small residues the count N of successful indices for one g is a sum of independent Bernoulli variables indexed by $\ell$: $t<\ell$ is fixed by (7), then $a^2<t$ by size and the root congruence fixes it. Its conditional mean $\Lambda$ sums, over indices with (4) and the root test, the weights
$$
 (1+(-pt/\ell))(1/\ell-1/\ell^2),
$$
by the simple roots modulo $\ell$. For all choices of small residues $\Lambda\ll L^{2+\nu}/g$ by BT in the root classes on the full band and the upper bound (5). For any small residues coming from a prime s in our interval, **deterministically**
$$
                  \Lambda\gg L^{2-\nu}/(g\log L).
$$
Indeed use §3 separately on each dyad with this fixed $n_0$, keeping the sign $(p/\ell)$ since $(-t/\ell)=(\ell/t)$. Both signs were estimated before selecting which one to use. The good primes have reciprocal mass $\gg1$ in total by PNT. This lower estimate uses neither a size bound on the conductor of $(p/\cdot)$ nor any estimate for prime values of a polynomial in s. Uniformity here means an estimate for each fixed input; there is no assertion of a single good set of $\ell$ for all inputs.

For fixed k, the model $2k$-th moment of $N-\Lambda$ is $\ll_k(1+L^{2+\nu}/g)^k$ as above. Over the actual integer interval for s the same bound holds with an additive $O_k(Z^{C_k}/S)$: expand using (4) times the centered last indicator for each index. There are $Z^{O_k(1)}$ terms, each bounded with period $Z^{O_k(1)}$ dividing the model period, so truncate the **individual** periods. This is the elementary transfer used in Liu II §6.3.3, not independence on prime inputs. At half the lower threshold Markov gives an exceptional fraction
$$
 \ll_k (g L^{-2+3\nu}(\log L)^2)^k+O_k(Z^{C_k}/S).
$$
Choose k sufficiently large for D and summation over g, then shrink $\delta$ to make the last term $O(S^{-1/2})$. The bound for integers controls absolute exceptions among primes.

Two indices at the same t must have different $\ell$. At fixed t, even omitting (4), their total conditional intensity is $\ll Z^b\tau(t)/\varphi(t)\ll Z^{-u+b+o(1)}$ by BT. Thus the model expected number of colliding pairs is power-small by the uniform upper bound for $\Lambda$, and the same period transfer applies to the pair sum, shrinking $\delta$ again if necessary. Outside the claimed exceptional set no collision occurs, and the lower threshold implies the stated count. This proves B.

**Source stress test (Assessment).** Liu's untwisted §6.3 uses $\ell\parallel p+t$ with CRT weight $1/\ell-1/\ell^2$ after conditioning on (4); its transfer is over a moving input, not a lower bound at this p. The square orbit changes that weight, even to zero on half the signs. The private-r calculation is our substitute, not an appeal to the untwisted statistical theorem. The polynomial-index splitting argument of Liu II §9.2 assumes $\Delta(0)\ne0$ and a fixed polynomial; $pT^2$ has zero discriminant and here p can be arbitrarily large. Neither a separable-polynomial bound nor solvability merely by scaling from s would give B.

## 5. Untwisting while changing gcd, parametrization and type

For an integral return, a *level* at p here means the reduced numerator m of $4/p-1/X$ at **any one** of the three denominators X. For $m<p$, $m\equiv3\pmod4$, the possible $(X,B)$ with reduced remainder $m/B$ are

| face | X | B |
|---|---|---|
| direct | $(p+m)/4$ | $p(p+m)/4$ |
| static | $p(m+1)/4$ | $p(m+1)/4$ |
| inverse | $p(pm+1)/4$ | $(pm+1)/4$ |

Indeed separate $p\nmid X$, $X=pU$ with $p\nmid4U-1$, and $X=pU$ with $p\mid4U-1$. Neither ordering nor a fixed gcd is required. Completion on a face is equivalent to $-1$ modulo m being a ratio of two divisors of B: $(my-B)(mz-B)=B^2$, and the positive divisors of $B^2$ divided by B give exactly the signed digit box $[-v_w(B),v_w(B)]$ at each prime w. This covers both types, including new labels of arbitrary size.

### 5.1. A sparse switch for actual prime inputs

**Theorem C (PROVED rel. [z68 PC2 §3.1 Lemma Q](../../Z68_PC2.md), BV, BT, Dirichlet, Mertens and the divisor bound).** Fix a sufficiently large prime q, $0<\beta<1/5$, $F\ge1$. For every sufficiently large T there is one reduced progression of primes $p\equiv1\pmod{840}$, of least nonresidue q, fixing digits at *all* primes through $H=4\lceil T^F\rceil^2$. After seeing these digits, choose **any** list of at most $T^\beta$ distinct levels
$$
                T\le m\le T^F,\qquad m\equiv3\pmod4.
$$
Independently prescribe hit/miss on each of the **two moving faces** at each m. There are infinitely many ES-soluble primes p in the progression realizing the prescriptions, with the static faces all empty. Hit means an integral completion; miss excludes every such completion. At a direct hit one can additionally require all of any supplied finite list of *prepared* Type I pairs $g,a$ with $4ga\mid p+m$, $((p+m)/(4ga),a)=1$, $(m,4ga)=1$ and $-g$ a unit square mod m, provided the first two conditions are fixed on the progression. Here realization means (1) at p with full gcd g and $A=aR$ for a fresh prime R. We ask that $g,a\le H$ in this clause.

The order of quantifiers is crucial. The final prime can depend on the list and the hit/miss pattern. This is **not** a procedure given a prime to change its other digits, nor an avoidance result for every level of a prefix. It includes arbitrary large *unforced* levels and does not have the size relation $m\asymp q$ of [z116 REMDESC §22](../z116/REMDESC.md). We use the small-digit argument of [z86 PAYMENT §4](../z86/PAYMENT.md) at root 1, then adapt REMDESC §§22.2–3 with a variable sieve scale and the full modulus m in the switch. Details follow to make the uniform losses explicit.

**Initial digits.** Require $p=1$ to sufficiently high precision at each prime through H except q, where take a random q-adic nonsquare unit. Thus for $3\le m\le T^F$, $m\equiv3\pmod4$, at every such prime other than q the valuations of $K=(p+m)/4$ and $K'=(pm+1)/4$ are those of $A_0=(m+1)/4$. Every prime factor of $A_0$ is Jacobi-positive modulo m by reciprocity and the supplement at 2. At first allow the primes above H in K or $K'$ just **one common digit** $0,\pm1$ on their product, but use all actual small prime powers and the p-axis on the first two faces. We can make even this test miss everywhere, including at the static face. Here are the costs, independent of the cutoff:

* If $q^a\parallel m$, the moving tails are $p,1$ mod m, respectively. A hit would require $p^i X/Y=-1\pmod m$ with $XYW_1=A_0$ and $1\le|i|\le2$ by the sign. Thus $Z_1=(X+Y)q^a/m$ is integral and $4XYZ_1W_1=q^a X+q^a Y+Z_1$. Each solution fixes m and costs at most two classes mod $q^a$ per i.
* Otherwise $p=1\bmod m$, excluding any static hit. If q does not divide the moving side its tail modulo m is the q-part of $A_0$, so no common-digit hit. If $q^a$ exactly divides the side, $q\nmid A_0$ and its tail is $q^{-a}\bmod m$. A hit requires $q^j X/Y=-1\pmod m$ with $XYW_1=A_0$, $|j|\le2a$. Thus $4XYZ_1W_1=\alpha X+\alpha'Y+Z_1$ with $\alpha=q^{\max(j,0)}$, $\alpha'=q^{\max(-j,0)}$, $Z_1=(\alpha X+\alpha'Y)/m$. Each solution fixes m, hence one class $p=-m$ or $-1/m\bmod q^a$ per moving face.

Lemma Q bounds the number of positive solutions of the latter four-variable equation by $O_\eta((\alpha\alpha')^{2/5+\eta})$ for all positive coefficients, including the first case $\alpha=\alpha'=q^a$. Taking $\eta=1/40$ and adding the costs gives $O(\sum_{a\ge1}(a+1)q^{-3a/20})=o_{q\to\infty}(1)$. Also exclude moving valuations at q with $q^a>T^{3F}$: this costs $O(T^{-2F})$ over the whole list of possible levels. Thus the small part of each side is $O(T^{4F})$; all its digit choices together cost $T^{o(1)}$ by the divisor bound. Fix enough precision to preserve these facts, the required p residues modulo m, and unit tails at all primes through H. We may prescribe arbitrary extra **precision** in this step by extending the chosen digits. This defines the progression before the list is chosen; its support consists precisely of the primes through H.

**Hit prescriptions.** At any selected moving hit plant a fresh prime $R>H$, $R=-1\pmod m$ dividing the corresponding side, by Dirichlet and one CRT condition on p. For prescribed pairs at direct hits also use a different fresh prime R in a root class $4g a^2 R^2=-1\pmod m$ per pair and impose $R\parallel p+m$. Then (1) works. Plant a direct hit at 3 as well to ensure ES. These are unit prescriptions. The moving forms have distinct roots $-m,-1/m$ off H, since their nonzero determinants are supported through H. So every planted prime is a unit on the sides required to miss and no initial digit changes. Write $p\equiv b_0\pmod{W_0}$ for the enlarged progression, with all planted primes included. In particular for the miss sides the common-digit test still fails if their tails above H are squarefree.

**Simultaneous sieve for the miss sides.** Let $J=\lfloor T^\beta\rfloor$, let $d\le2J$ be the number of miss sides, and send $P\to\infty$ after all these choices, looking at $P<p\le2P$. Take a fixed small $\lambda>0$ with $\beta(5+4\lambda)<1$ and put
$$
 z=P^{1/J^{1+\lambda}},\quad b_1=J^{-\lambda/2},\quad
 V=\prod_{H<w\le z,\,w\nmid W_0}(1-d/(w-1)),\quad N=\frac{PV}{\varphi(W_0)\log P},
$$
with products over primes. Each miss tail is the moving side divided by its fixed small part. Sieve them simultaneously free of primes through z. We need

1. $\gg N$ primes remain;
2. if $u_1\le P^{1-b_1/2}$ consists of primes $>z$ and divides a specified tail, at most $O(J^{1+\lambda} N/u_1)$ remain subject to that extra condition.

These comparisons have absolute constants, with sufficiently large T then P (no uniform onset in $W_0$). For 1 use primes and d excluded unit classes per sieving prime; for 2 impose the extra class mod $u_1$ and count integers excluding those classes and 0, with local mass $(d+1)/w$. The sieve estimates can be obtained directly by splitting into blocks $(z^{2^{-i-1}},z^{2^{-i}}]$, $i\ge0$, restricted to the sieving primes. Each block has total mass $\le C(d+1)$ by Mertens, each local mass $<1/2$. Bonferroni truncate above through $2h_i$ and below through $2h_i+1$, $h_i=\lceil C'(d+1+i)\rceil$. With a large absolute $C'$ their difference costs $\le 2^{-i-10}$ of block survival in the independent model (bound by the corresponding power of total mass divided by the factorial, and survival below by the exponential of minus twice total mass). Multiply the upper polynomials for the upper estimate; for the lower subtract the sum replacing one block at a time by the difference, by telescoping. This gives bounds within 1% in that model. All resulting squarefree moduli are $\le z^{O(d+1)}\le P^{O(J^{-\lambda})}$; coefficients on each modulus have size at most one by the block parities.

For 1, BV at moduli $W_0 v\le P^{1/3}$ replaces primes with the model terms, with total error $o(N)$: weights $d^{\omega(v)}$ are absorbed by Cauchy, the trivial $O_{W_0}(P/\varphi(v))$ discrepancy bound and the log-power harmonic divisor moments at fixed d, since $V\asymp_{W_0,d}(\log z)^{-d}$. For 2, the integer progression errors sum to $P^{O(J^{-\lambda})+o(1)}$ by the divisor bound, negligible against $P/u_1\ge P^{b_1/2}$ with the fixed logarithmic losses. The main term is bounded by a constant times
$$
 \frac{P}{W_0 u_1}V\prod_{w\le z,\,w\nmid W_0}(1-1/w)
 \ll J^{1+\lambda}N/u_1,
$$
since $1-(d+1)/w=(1-1/w)(1-d/(w-1))$ and every prime of $W_0$ is eventually below z. This proves both estimates.

**Using every actual prime.** Nonsquarefree tails cost $o(N)$ by summing $O(P/w^2+1)$ over $z<w\ll_T\sqrt P$. Discard tails with no factor above $P^{b_1}$. On one such tail, the elementary sum over ordered k-tuples of distinct prime factors of the products of their logs is $\gg_k(\log P)^k$ for fixed k and large T, since the total log is $(1+o(1))\log P$ and each removed term costs at most $b_1\log P$. Their products qualify in 2. By 2 and Mertens the loss per tail is $O_k(J^{1+\lambda} b_1^k N)$, negligible even summed if $k\lambda/2>2+\lambda$.

Write each remaining tail as $u_1 L_*$ with $L_*$ its largest prime; now $u_1$ qualifies in 2. A hit must use a different digit at some $w\mid u_1$ than at $L_*$. Replace $L_*$ modulo m by the known residue of the whole tail divided by $u_1$. For each choice of small word, input digit, these two digits and all other factors and digits of $u_1$, w is restricted by a power $\pm1$ or $\pm2$ modulo m. This costs $\le2^{\omega(m)}$ unit classes even for nonsquarefree m. Thus by BT and partial summation, the marked prime has reciprocal mass
$$
 \ll 2^{\omega(m)}\frac{1+\log J}{\varphi(m)}\le T^{-1+o(1)}
$$
on $(z,P]$. Here $u_1\le P$ and we do not need $L_*\le P$. The other primes with their digits cost at most $\prod_{z<w\le P}(1+3/w)\ll J^{3(1+\lambda)}$. Applying 2, the total loss over all tails is
$$
               \ll N J^{5+4\lambda} T^{-1+o(1)}=o_{T\to\infty}(N).
$$
The $T^{o(1)}$ includes the small words and is uniform since F is fixed. This proves C without simultaneous primality hypotheses. The optimization to $\beta<1/5$ concerns the *list size*, not a prefix or the size of p.

### 5.2. Applying the switch even to two types on the same twist

The fields and signs alone do not account for the following separation. We retain all the prepared tests in A, insist on clean **both-type solutions at the same smallest denominator of the twist**, then allow arbitrary new labels and either type at p.

**Corollary (PROVED rel. A, C, Linnik and quadratic ideal factorization).** Fix A's constants and take $Y=Z$ there. For each sufficiently large Z one can realize the following at infinitely many soluble primes $p\equiv1\pmod{840}$, with any one sufficiently large fixed prime q as least nonresidue.

1. For **every** index $(g,a,t,\ell)$ in A's construction with the soluble sign, supply one prime $Z^{100}<s\le Z^{C_1}$ as below ($C_1$ absolute). No ES solution at p retains **even one** of the three integral denominators left by dividing the two supplied triples by $s^2$. No restriction on the rest of the output. This holds for the whole supplied collection, not every possible s. All A's last divisibilities at p fail, including outside this collection within the indicated construction.
2. Separately, after the initial digits in C, select up to $\lfloor Z^{u/10}/3\rfloor$ of these indices and twists in any way. At infinitely many primes realizing those digits, there is no ES solution at p with **any level from either of those twisted triples** for any selection member, even in a different role, and still no retention as in 1 for the selection. Alternatively the two moving faces at all the *distinct* $t,h,s^2h$ of this selection can be prescribed independently. A direct hit at t can retain the original $g,a$ by changing the last prime, i.e. genuinely changing the factorization while returning to p. This is post-selection before the final choice of p, not post-selection from the complete factorizations at p.

**Proof.** Set $A=a\ell$, and reuse b for $4gA^2$ in this subsection. Use the progression in C, with $\beta=1/10$ and $T=Z^{100}$ in 1, $T=Z^u$ in 2. Choose F large enough once and for all to include all small data and $s^2h$ below $T^F$. At primes through H other than q take precision sufficient for all tests here, in particular $p=1\bmod\ell^2$. Every eligible g through the cutoff has odd q-adic valuation, by reciprocity and the supplements. Thus $q\nmid t$; also $p=1\bmod t$. There are $\gg_q L^{2-\epsilon}$ eligible g, since exactly one q factor suffices. All A's lists and signs can be computed before choosing p (apply A to any sufficiently large prime in the progression). For all of them $t+1<\ell$, so $\ell\nmid p+t$.

Use §2's CRT construction at the soluble sign with $s\equiv1\bmod t$ as well, raising the auxiliary power of 2 to ensure $s>Z^{100}$. Linnik gives the claimed absolute $C_1$. The conditions only use the initial digits. Put $n=ps^2$, $x=(n+t)/4=gAC$ (here C denotes the label in (1)), $h=(b+1)/t$. Then $n=1\bmod t$, so at x both Type I of (1) and Type II
$$
     (x,\ n(x+gA^2)/t,\ n(x+gC^2)/t)
$$
are clean solutions, by substitution and $4gA^2=-1\bmod t$. In particular $C=-A\bmod t$. The levels of I at n are
$$
                 t,\qquad h,\qquad (n^2+4gC^2)/t,
$$
and of II are
$$
         t,\qquad M=(s^2p+b)/t,\qquad M'=(n+4gC^2)/t.
$$
These follow by clearing and reducing (the II secondary levels are units at n). Dividing denominators by $s^2$ leaves exactly one integral slot in I, $pgAB=p(ps^2h+1)/4$, and two in II, $p(M+1)/4,p(M'+1)/4$. Their levels at p are $s^2h,M,M'$ respectively. In particular **preserving the p-multiple in I changes the level**. The others are nonintegral by cleanness.

Both last large levels $(n^2+4gC^2)/t,M'$ exceed $2p^2$, since $M'>n^2/(bt)$ and $s^4>2bt$. No ES level at p is that large. Indeed in I with $A\le B$ the first unit denominator is $\le3p/4$, $h=(A+B)/C\le 1+(p+1)A/C<2p^2$ by $B\le pA+C$, and $C\le 2AB/h=(p+1/h)/(2g)$ bounds the two unit levels by their product $p^2+4gC^2$ divided by 3. In II write the usual positive data
$$
 4Guv=p+R,\quad u+v=jR,\qquad (Guv,pGju,pGjv),
$$
with $R\equiv3\pmod4$. In fact reduce the ratio of the two multiples to $u:v$; the remainder $R/(pX)$ at the unit X gives $uv\mid X$, $R\mid u+v$, since $(R,X)=1$; then $X=Guv$. Here $X\le3p/4$, $j\le2uv/3$, so the levels $R,4Gju-1,4Gjv-1$ are all $<2p^2$.

For the bounded labels $s^2h$ in 1 or $t,h,s^2h$ in 2 use C; all are $3\bmod4$ and at least T in the respective applications. In 1 even the crude count of indices $\le Z^4$ fits. We can demand all misses including on the other moving face. In 2 the alternative prepared hits at t are exactly C's additional clause, using $-g$ square modulo t. It remains to exclude the *affine* label M, for which C does not apply. This step is essential for the II switch.

**Affine check.** Fix the data while $P<p\le2P$ goes to infinity. Put $a_0=s^2>b+t$; also $b>t$ and $b\nmid a_0+t$, the latter because $\ell^2\mid b$ but $\ell\parallel ps^2+t$ and $p=1\bmod\ell^2$. The following elimination specializes the affine tests of [z116 REMDESC §12](../z116/REMDESC.md) at cost zero. Implied constants in this paragraph may depend on all the fixed data.

* M cannot be II primary R by size ($M>2p$). As a Type II secondary, $M=4Gju-1$, $Mv=pj+u$ imply $M(tj-a_0v)=bj-a_0u$. Vanishing on the right would give $a_0R=b+t$, impossible. Otherwise $M\le bj+a_0u$ bounds G and $\min(j,u)$ by constants. But $M$ divides both $4a_0Gu^2-b$ and $a_0-4Gb j^2$ by the same congruence. Whichever has bounded size must vanish; the former cannot since $a_0>b$, the latter since $a_0$ is odd.
* Write the I data as $4Guv=pR+1$, $u+v=jR$, with secondary levels $k=4Gju-p,l=4Gjv-p$. Then $kR=1+4Gu^2$ and $kl=p^2+4Gj^2$. If $k=M$, put $V=(b^2+4Ga_0^2 j^2)/M\in\mathbb N$. Since $4Ga_0ju=(a_0+t)M-b$, multiplication gives
$$
   M[RV-(a_0+t)^2]=Rb^2+V-2b(a_0+t).
$$
Both $R,V$ are bounded: $4Gu^2,4Ga_0^2j^2$ are each $\gg M$ by integrality, with product $O(M^2)$. So both sides vanish, forcing $Rb=a_0+t$, impossible.
* If $R=M$, take $u<v$. Then $u\ll P/(Gj)$ since $v\ge jM/2$, and $1\le k\ll P/(Gj^2)$ by $Mk=1+4Gu^2$ (absorb $1/M$). Now
$$
      M(a_0 k j-tu)=(a_0 k-b)u+a_0 j>0.
$$
As $j\ll\sqrt P$, this requires $G^2j^3\ll P$, giving $O(\sqrt P)$ pairs. For each such pair $D_0=a_0G j^2-t>0$ and
$$
   (2D_0 M+b)^2-4D_0a_0G(v-u)^2=b^2+4a_0D_0.
$$
There are $P^{o(1)}$ possibilities per pair. For a square coefficient factor the difference of squares. Otherwise in the full quadratic ring of integers the principal ideal of the corresponding element divides the nonzero right side, of polynomial size, with divisor-bound many possibilities. In one ideal generators differ by units, both embeddings bounded above and below by powers of P, so only $O(\log P)$ choices by the absolute unit gap from the integral trace and norm $\pm1$.

Thus only $O(P^{1/2+o(1)})$ further primes need removal per M. There are finitely many M-formulas before P grows; the lower supply in C is $P^{1-o(1)}$. This completes the corollary. No exclusion of new levels obtained from arbitrary divisors of the large moving labels is intended.

## 6. Paying the last prime on average, including the adaptive least gcd

**Theorem D (PROVED rel. §3 inputs, ineffective).** Let $0<\alpha<2$, $0<\eta<(2-\alpha)/3$, and $U=\log H$. In **any H consecutive positive integers**, outside
$$
            O_{\alpha,\eta}(H\exp(-U^{(2-\alpha)/3-\eta}))         \tag{8}
$$
prime inputs $p\equiv1\pmod4$, every eligible $g\le U^\alpha$ is realized as an exact Type I gcd **at p**, with a smallest-denominator offset $t\le\exp(U^{(1+\alpha)/3})$. Separately, for *any fixed* $p\equiv1\pmod4$, apart from the same bound on prime s in such an interval, the same statement holds at $ps^2$, with eligibility still tested at p. The exception counts are absolute, not relative to the primes present. For any one fixed g in the untwisted case the bound improves to $O_g(H\exp(-c_g U^{2/3}))$ with $t\le\exp(U^{1/3})$.

Consequently the least full Type I gcd equals the least nonresidue $q(p)$ at primes $p\equiv1\pmod4$ with at most $O_\eta(H\exp(-U^{1/2-\eta}))$ exceptions per such interval, for $0<\eta<1/2$. Indeed take $\alpha=1/2$. To have $q(p)>\sqrt U$, the prime must be square modulo all odd primes through $\sqrt U$, by reciprocity. The product modulus is $\exp(O(\sqrt U))$ and the fraction of these classes among all classes is $\le2^{-\pi(\sqrt U)+1}$; PNT and the period bound suffice. Any smaller gcd is excluded by §1.

**Proof.** This is a growing-moment refinement of §4, using the transfer idea also in Liu II §§6.3,9.5. Take
$$
     L=U^{(1+\alpha)/3},\quad Z=e^L,\quad k=\lfloor U^{(2-\alpha)/3-\eta}\rfloor.
$$
Use §3 at a fixed $\epsilon$ so small that $U^\alpha\le L^{2-\epsilon}$ and $3\nu<\eta/2$, and fixed K as in §4. Discard possible sampled primes $\le 2Z$, and equality of p and s. These cost $O(Z)$ since the step is one; $L=o(U)$. In the twisted case the lower and upper conditional-mean bounds of §4 apply unchanged for the prime samples. In the untwisted case sample p over the interval, replace (7) by $\ell\parallel p+t$, and use weight $1/\ell-1/\ell^2$. The same bounds hold by (5) and §3.2, or by just the first-moment BV comparison there. The upper bound for **all** small residues is still BT. Thus the mean has lower threshold $m\gg L^{2-\nu}/(g\log L)$ at the intended prime inputs and uniform upper bound $M_*\ll L^{2+\nu}/g$.

Conditionally on the small digits the centered $2k$-th moment is at most $[C(kM_*+k^2)]^k$ with C absolute: the centered exponential moment at $|v|\le1$ is at most $\exp(C'v^2 M_*)$ by the Bernoulli formula; integrate the resulting two-sided bound $2\exp(-c\min(y^2/M_*,y))$. Transfer to the **integer** interval now costs $Z^{O(k)}/H=H^{-1+o(1)}$ additively, since each factor is a sum of $Z^{O(1)}$ bounded terms of periods $Z^{O(1)}$ and $kL=o(U)$. Markov at m applies to every prime zero of the count, since the centering is the *actual* small-digit mean there. As $kM_*/m^2\ll U^{-\eta}L^{3\nu}(\log L)^2$ and $k/m=o(1)$ with power saving, the resulting fraction is $\le e^{-2k}+H^{-1+o(1)}$, absorbing the union over g in (8). No collision estimate is needed for positivity.

For fixed g and linear sampling only, take $L=U^{1/3}$ and replace W in §3 by a sufficiently large constant depending on g. In (6) the a sum is $\gg_g L\varphi(d)/d$ at prime inputs. The modified d sum with $2^{\omega(d)}/d$ instead of $2^{\omega(d)}/\varphi(d)$ is $\gg_g L$ by the same Euler product and parity truncation using fixed-AP Mertens. Thus $m\gg_g L^2$, and BT gives $M_*\ll_g L^2$. Only the *first* moment over $\ell$ is used for the lower bound (BV in §3.2; no shared-d error), so no W-saving is needed. Take $k=\lfloor c L^2\rfloor$ with c small enough for both transfer and Markov. This proves the fixed-g assertion.

**Comparison (Assessment).** Liu II §6.3 claims arbitrary log savings along with larger multiplicity, at larger offsets. Here (8) trades that multiplicity for a stretched exponential. At fixed eligible prime $g$ and on the adaptive $I_{q(p)}$ line compare [z84 GEOM_LATTICE §13, Prop. 9](../z84/GEOM_LATTICE.md), an outline only, not a proof of (8); its parameter g also permits full gcd g times a square. No improvement to the campaign's all-ES exceptional exponent $3/4$ is asserted. An interval estimate cannot be specialized to its first index to force the untwisted payment.

## 7. Exact small controls and remaining question

**CERTIFIED (one standard-library Python engine, no independent replay).**

```sh
. ~/.bashrc
(ulimit -v 900000; timeout 30 uv run --offline --no-project python -B scripts/z120_liulift.py)
```

The script verifies the launches, (3), the twisted triples and their levels by exact arithmetic; independently of the lift parametrization it enumerates all untwisted triples by trying the least $p/M<x\le3p/M$ and the smaller factor of $(px)^2$ in the two-term completion, for numerator $M=4$ and the two 8 controls. In the table $a=3$ except $a=5$ at 17; $t$ is prime (toy $d=1$). The last column intersects the set of all untwisted levels with those of the displayed twists. None of the already integral slots survives in these examples. They test the algebra, not the asymptotic ranges of A–D.

|p|g|t|ℓ|s|twisted types supplied|# ordinary triples|exact g in ordinary I?|common levels|
|---:|---:|---:|---:|---:|---|---:|---|---|
|17|6|103|7753|353631001|I + II|4|no|103|
|241|14|599|21377|72073|I|8|no|none|
|409|7|11|23|7057|I|15|yes|11|
|2521|11|383|6529|5146494013|I + II|9|yes|none|
|2689|13|3083|6011|167077|I|23|no|none|
|3361|11|71|193|16852177|I + II|15|no|none|
|9769|19|4139|21727|727777|I|44|yes|none|
|19441|43|167|26111|351397|I|42|no|167|

**Positive change of type, not a universal rule.** At 19441 the return at $t=167$ is $(4902,738758,2507889)$ of Type II (direct substitution), even though exact $g=43$ in I fails. Conversely 2521 has that row's exact g at p but **neither type on the same twist** supplies a level retained by any ordinary solution. The 9769 and 19441 tests use the base primes of the compact traps of [REMDESC §2](../z116/REMDESC.md), not their particular starting states. No 8 solution occurs at 131 or 241 in this enumeration.

**Where an integral return is still live (Assessment).** In the range of A keep the entire list $\mathcal T_g(\ell)$ of (2) with the soluble sign. For the actual last step we need one $t=-p\bmod\ell$ in such a list, not a root for $-pt$ and not many marks on different twists. A potentially useful refinement is to *replace* $\ell$ in a prepared row by any actual prime $R\mid c$ with $R=\pm\ell\bmod t$ (or mixed root signs); this really returns by (1), even at a new gcd on repeated factors. Section 5.2 shows that thinning to a sparse post-selected list of levels using only the initial digits can lose even all such replacements. The next test is a **joint** lower bound across the unthinned lists for these divisors of $c=(p+t)/(4ga)$, keeping the large primes of c individually, not one opaque cofactor. This is still a tied-modulus problem (FRONTIER B2/B4), not solved by BV over the auxiliary primes. Even the list supply in A does not guarantee an eligible g through its cutoff when $Z$ is polynomial in p and the least nonresidue is large. B and D explicitly average different inputs (B6), and no estimate at a prescribed prime is inferred from them. No claim for ES in general.
