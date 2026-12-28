# z120 LIULIFT — simultaneous twists and the return problem

## §0

Result: At fixed p almost every auxiliary prime supplies both signs one divisibility short for eligible g≤(log Z)^(2−ε) (possibly none), almost every prime-square twist realizes the whole small eligible spectrum, and on the untwisted prime sample the least Type I gcd equals the least nonresidue outside a stretched-exponential exceptional set; no prescribed-p descent.  Label: PROVED rel. inputs in §§1–6; finite checks §7 CERTIFIED (author engine and independent Opus enumeration)
Scope: Primes p≡1 (4), no bound on p in terms of the auxiliary scale in A–B. For the very same small digits, actual untwisted completions at sparse levels can be independently switched on/off (C); even having both types at a common denominator of the twist need not give a single retainable integral slot (§5.2). Not exclusion of arbitrary descent, nor ES at every p.
Review: cross-model (Opus 5.5, scoped to the sections audited at `4e3cc6b04`: [LIULIFT](../../data/z120/xreview/REVIEW_LIULIFT_OPUS.md), [LIUD2](../../data/z120/xreview/REVIEW_LIUD2_OPUS.md), [LIUSWITCH](../../data/z120/xreview/REVIEW_LIUSWITCH_OPUS.md), [LIULATE](../../data/z120/xreview/REVIEW_LIULATE_OPUS.md)).

> **Erratum (z120, Dec 28):**
>
> * §§0,6: credit Liu II (Zenodo 25677214, Thm 6.2) for the qualitative almost-all equality at p≡1 (8), also in Kastoris Thm 1.1 (Zenodo 25584325); D concerns the quantitative **interval** bound at p≡1 (4), not priority for the equality or a replacement for Liu's multiplicity range.
> * In the linear branch use BV with maximal endpoint through 2Y on each dyad and partial summation for 1/ℓ−1/ℓ².
> * A concerns eligible g≤(log Z)^(2−ε), possibly an empty set. In §1 it is A≡1 mod 4g and χ_g(p)=−1, not size, that excludes A=p; the additional progression mod f₁ simply ensures f₂ differs from f₁. §7’s table and numerator-eight nulls also have an independent Opus enumeration; this does not extend to §11.
> * §§10–13: for the subpower losses in G use a diagonal sequence of fixed small ε→0 in the reduced-minimum discard, taking the threshold for each before decreasing ε (Siegel for every fixed exponent; ineffective). The intended hard primes in the campaign are the six Mordell classes; here the argument only needs p≡1 (8). Theorem I closes the unchanged-label case **for q the least nonresidue only**: the factor 2^(−π(q)) depends on leastness. The avoidance statement for G’s actual boxes has relative density one among primes 1 mod 8 (also in each hard class); see (27), with B=O(log log X) for those boxes, in addition to H's X^(.97+o(1)) and the large-q discard. Not every nonresidue or every window.
> * C’s static emptiness is **only at 3≤m≤T^F** on the indicated CRT subprogression. The m<p table does not restrict §5.2’s larger static levels. There Mk=1+4Gu² gives u≫√(P/G); with u≪P/(Gj) this gives j≪√(P/G). C,E,F use internal Lemma Q (Z68_PC2 §3.1); E.1 also uses §3.1 (6) and the first half of §3.2. In F the fourth bullet concerns solutions with a level ≤Y.
> * In §11 “no one-prime replacement” at t=23 applies **only at gcd q=11**. Replacements exist at 22,33,66; e.g. g=33,A=2 has 4gA²+1=23².

Triage: RECORD (§6, quantitative interval refinement of unrefereed Liu II; not a new method); BARRIER-SCOPED (§§5,8–9,12). No external priority claim.
STATUS delta: §1A quantitative interval refinement of Liu II Thm 6.2 and Kastoris Thm 1.1 — Per H consecutive integers the least exact Type I gcd equals the least nonresidue at primes p≡1 (4) outside O_η(H exp(−(log H)^{1/2−η})) exceptions (every 0<η<1/2); for each fixed eligible g, absence costs O_g(H exp(−c_g(log H)^{2/3})). LIULIFT §6, rel. BV, BT, Siegel–Walfisz, PNT, Mertens.

Second pass (after `58fd66e59`, §§8–11). Result: The entire single-prime replacement test can fail through $Z=\exp(c\sqrt q)$ at critical-order least nonresidue q, while two-prime replacements pay. On the same inputs **every** solution having any level $\le q^{2-\xi}$ must have a prime $>p^{q^{-2+\xi/3}}$ in its full gcd, even with both types available at level 3 and gcd q available later. Separately, every sufficiently large hard p admits (20) for every prescribed prime at scale $p^{.28}$, paying a growing divisor of the moving class and leaving boundedly many large split primes. Label: PROVED rel. inputs in E–G; §11 examples CERTIFIED (one engine). No full unthinned obstruction in A's smaller-gcd range or solution for general p. No additional STATUS delta proposed.

Third pass (after `1782216a9`, §12). Result: **No universal second-factor or complementary-factor return from G.** At all but $X^{.97+o(1)}$ primes in $(X,2X]$ no changed label of either type completes any such direct row (H), even before imposing the size and roughness of r. For q the least nonresidue, with G's r requirements even the union including unchanged labels misses a relative-density-one set of hard primes (I). Label: PROVED rel. §12 inputs; one exceptional positive instance CERTIFIED (one engine). No exclusion of paying on a different offset outside this family. No additional STATUS delta proposed.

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

Conversely suppose g is eligible. For given M choose different primes f₁,f₂≡−p mod 4g; use 1 mod f₁ too for the second. Both split and are 3 mod 4. Choose roots rᵢ of 4g rᵢ²=−1 at fᵢ with opposite Legendre signs (change one sign if necessary). Take a prime A≡rᵢ mod fᵢ and 1 mod 4g, also 1 modulo a power of 2 just exceeding max(M,f₁,f₂), so A is larger; χ_g(A)=1≠χ_g(p) also excludes A=p. By reciprocity (f₁f₂/A)=−1, so precisely one f=fᵢ gives p s²≡−f mod A soluble. Choose s in that root class avoiding the single bad lift mod A² and 1 mod lcm(4g,M,f). All these primes s are distinct from p and satisfy (1) at n=ps², with full gcd g. Linnik successively costs only a polynomial in 2gM. This rederives Theorem 6.1 without using any statistical assertions. For p=17,g=6 the only possible first denominators 6,12 at p give f=7,31, respectively, and fail (1) at A=1 and A=1,2, respectively. At s=13, (A,f,C,B)=(3,7,40,1237) works as in §6.6.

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
Independently prescribe hit/miss on each of the **two moving faces** at each m. There are infinitely many ES-soluble primes p in the progression realizing the prescriptions, with the static faces empty at all levels $3≤m≤T^F$. Hit means an integral completion; miss excludes every such completion. At a direct hit one can additionally require all of any supplied finite list of *prepared* Type I pairs $g,a$ with $4ga\mid p+m$, $((p+m)/(4ga),a)=1$, $(m,4ga)=1$ and $-g$ a unit square mod m, provided the first two conditions are fixed on the progression. Here realization means (1) at p with full gcd g and $A=aR$ for a fresh prime R. We ask that $g,a\le H$ in this clause.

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

Consequently the least full Type I gcd equals the least nonresidue $q(p)$ at primes $p\equiv1\pmod4$ with at most $O_\eta(H\exp(-U^{1/2-\eta}))$ exceptions per such interval, for $0<\eta<1/2$. Indeed take $\alpha=1/2$. To have $q(p)>\sqrt U$, the prime must be square modulo all odd primes through $\sqrt U$, by reciprocity. The product modulus is $\exp(O(\sqrt U))$ and the fraction of these classes among all classes is $\le2^{-\pi(\sqrt U)+1}$; Explicitly, the count is at most H times the product of (w−1)/(2w) over odd primes w≤√U, plus the product of these w. PNT suffices. Any smaller gcd is excluded by §1.

**Proof.** This is a growing-moment refinement of §4, using the transfer idea also in Liu II §§6.3,9.5. Take
$$
     L=U^{(1+\alpha)/3},\quad Z=e^L,\quad k=\lfloor U^{(2-\alpha)/3-\eta}\rfloor.
$$
Use §3 at a fixed $\epsilon$ so small that $U^\alpha\le L^{2-\epsilon}$ and $3\nu<\eta/2$, and fixed K as in §4. Discard possible sampled primes $\le 2Z$, and equality of p and s. These cost $O(Z)$ since the step is one; $L=o(U)$. In the twisted case the lower and upper conditional-mean bounds of §4 apply unchanged for the prime samples. In the untwisted case sample p over the interval, replace (7) by $\ell\parallel p+t$, and use weight $1/\ell-1/\ell^2$. The same bounds hold by (5) and §3.2, or by just the first-moment BV comparison there. The upper bound for **all** small residues is still BT. Thus the mean has lower threshold $m\gg L^{2-\nu}/(g\log L)$ at the intended prime inputs and uniform upper bound $M_*\ll L^{2+\nu}/g$.

**Linear mean (z120 review clarification).** Write Λ(n) for the sum of 1/ℓ−1/ℓ² over indices (a,d,r,ℓ) passing (4) at n and the root test, both signs combined. Conditional on the small digits, the successful alternatives at one ℓ are disjoint: ℓ∣n+t determines t<ℓ, hence its large prime factor r and d, and the root condition fixes a²<t. At p>2Z eligible for g, Λ(p)=(2 log 2+o(1))M(p)+O_B(L^(−B)) for every fixed B: apply §3.2 at j=1 with the same V_t-weighted Cauchy–Schwarz bound and maximal-endpoint BV, then partial summation on dyads. Each sign contributes (5)’s M times the reciprocal prime mass log 2+o(1) over (√Z,Z].

Conditionally on the small digits the centered $2k$-th moment is at most $[C(kM_*+k^2)]^k$ with C absolute: the centered exponential moment at $|v|\le1$ is at most $\exp(C'v^2 M_*)$ by the Bernoulli formula; integrate the resulting two-sided bound $2\exp(-c\min(y^2/M_*,y))$. Transfer to the **integer** interval now costs $Z^{O(k)}/H=H^{-1+o(1)}$ additively, since each factor is a sum of $Z^{O(1)}$ bounded terms of periods $Z^{O(1)}$ and $kL=o(U)$. Markov at m applies to every prime zero of the count, since the centering is the *actual* small-digit mean there. As $kM_*/m^2\ll U^{-\eta}L^{3\nu}(\log L)^2$ and $k/m=o(1)$ with power saving, the resulting fraction is $\le e^{-2k}+H^{-1+o(1)}$, absorbing the union over g in (8). No collision estimate is needed for positivity.

For fixed g and linear sampling only, take $L=U^{1/3}$ and replace W in §3 by a sufficiently large constant depending on g. In (6) the a sum is $\gg_g L\varphi(d)/d$ at prime inputs. The modified d sum with $2^{\omega(d)}/d$ instead of $2^{\omega(d)}/\varphi(d)$ is $\gg_g L$ by the same Euler product and parity truncation using fixed-AP Mertens. Thus $m\gg_g L^2$, and BT gives $M_*\ll_g L^2$. Only the *first* moment over $\ell$ is used for the lower bound (BV in §3.2; no shared-d error), so no W-saving is needed. Take $k=\lfloor c L^2\rfloor$ with c small enough for both transfer and Markov. This proves the fixed-g assertion. In detail there are ≤Z² indices (a,d,r,ℓ), each centered term bounded by one with period dividing 4ga²ℓ²≤Z³. The 2k-fold expansion therefore costs ≤2Z^(10k)/H additively. Impose c<1/20 in addition to the g-dependent Markov constraint.

**Comparison (Assessment).** The qualitative equality at p≡1 (8) was stated by [Kastoris v3, Thm 1.1](https://doi.org/10.5281/zenodo.25584325) and Liu II Thm 6.2 (both unrefereed). Our refinement concerns the rate and uniformity over intervals. D applies Liu II §9.5’s growing-moment interval transfer to exact-gcd marks of the kind in §6.3. Liu already obtains stretched exponentials in H-intervals (§§9.1,9.5: 3/4 for existence, 2/3 for common offsets in the stated cases), not with these exact gcds. Here the increment is uniformity up to g≤(log H)^α with exponent (2−α)/3−η, optimized at α=1/2 for the least gcd. Compared with Liu §6.3 this improves the exceptional rate for dyadic consecutive intervals, not the method. It does not recover the progression result for steps up to √X, the multiplicity or asymptotic there, or the γ≥2 conclusions of Thm 6.2. Far out, the log H range can be smaller than the log p range. At fixed eligible prime $g$ and on the adaptive $I_{q(p)}$ line compare [z84 GEOM_LATTICE §13, Prop. 9](../z84/GEOM_LATTICE.md), an outline only, not a proof of (8); its parameter g also permits full gcd g times a square. No improvement to the campaign's all-ES exceptional exponent $3/4$ is asserted. An interval estimate cannot be specialized to its first index to force the untwisted payment.

## 7. Exact small controls and remaining question

**CERTIFIED (one standard-library Python engine, independent Opus enumeration for §7).**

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

## 8. Second pass: all prime replacements on the unthinned bank

The question at the end of §7 has a **negative answer in a large least-nonresidue regime**, even with many prepared offsets for the same auxiliary prime and with both types on a common twist. The result below is at the critical *order* $q\asymp(\log Z)^2$, not inside A's $q\le(\log Z)^{2-\epsilon}$. The change in the quantifier over levels from C is essential. No union bound on the number of auxiliary primes will be used.

**Theorem E (PROVED rel. C's small-digit inputs, Pólya–Vinogradov, Shiu, BV, BT, Siegel–Walfisz, PNT, Mertens, Linnik).** Fix positive integers J and k. There is a constant $c>0$ depending only on J such that, for a positive proportion of primes q in every sufficiently large dyadic interval, with
$$
                  Z=\exp(c\sqrt q),\qquad H=4\lceil Z\rceil^2,
$$
there are infinitely many soluble primes $p\equiv1\pmod{840}$, $p>H$, of least nonresidue q with the following properties. The eligible gcds through $Jq$ are exactly $g=q,2q,\ldots,Jq$.

1. **Abundant launches.** For $\gg_{J,k} Z/\log Z$ primes $Z<\ell\le2Z$, *simultaneously for every one* of these g and each sign $\sigma$, (2) holds at at least k distinct offsets t. One may require $Z^u<t<Z^{3u}$ and $Z^{b/2}<a\le Z^b$ for fixed positive $b<u/2$ depending on J,k. The offsets can all be taken distinct across the gcds and signs for that $\ell$. The $+$ sign is soluble, with $p=1\bmod t$; both types work at a common x on the twist as in §5.2. One may further exhibit a **single** prime $s\le Z^{O_{J,k}(1)}$ supplying at least k such double launches per g simultaneously, now using different $\ell$'s.
2. **No prime replacement, anywhere.** For **every** $3\le t\le Z$, $t\equiv3\pmod4$, and every eligible $g\le Jq$, put $x=(p+t)/4$. There is no
$$
    A\mid x/g,\qquad t\mid4gA^2+1,\qquad
    A=aR,\quad P^+(a)\le H,\quad R=1\text{ or any prime},       \tag{9}
$$
where $g\mid x$ is required and $P^+(1)=1$. This tests *all* actual prime factors, of unbounded size, with **all** mixed root signs. There is no squarefreeness, primitivity or size restriction on the smooth part a. In particular every replacement proposed in §7 fails on **every** row of this bank, not just at k selected launches or at one selected $\ell$.
3. One can require the part of x supported above H to be squarefree at every such t with $q\mid x$. Thus if the direct level t has any genuine Type I solution of exact gcd $g\le Jq$, **each** of A and C in (1) needs at least two distinct primes above H. The same restriction holds on the two ratio labels $u,v$ in Type II at that level for those eligible gcds. Indeed $q\mid x$ forces $q\nmid t$ and $p=1\bmod t$ on our progression. Then $4gAC=p+t$ interchanges the two roots in (9), in the sense that if A satisfies the root congruence so does C; and $4guv=p+t$, $t\mid u+v$ gives the same congruence for both u and v. Here the Type II ratio is in lowest terms, so its G is the full gcd: $(uv,j)=1$ follows from $u+v=jt$.

This is not a bound for unrestricted gcd or for solutions using more large factors. Even in this range it is not an ES failure: a direct 3 hit will be imposed separately. Sections 8.1–8.4 prove E. The mechanism controlling the **largest possible** replacement is in §8.2.

### 8.1. A small total mass test, with no sparsity in the number of levels

Use the initial progression of §5.1 up to Z (i.e. its initial-digit calculation, independent of list size), with the q-adic digit still to be selected. For $t\equiv3\pmod4$, $3\le t\le Z$, write
$$
 x_t=(p+t)/4=D_t B_t,
$$
where $D_t$ is the part through H. We work with a set of these t not containing 3. Fix a reduced progression $p=p_0\bmod W_0$ recording all initial digits. Increase precision so that $4D_t t\mid W_0$, every prime of $W_0$ divides $W_0/(4D_t)$, and each $B_t$ is a unit at all those primes. This is possible since $(t,x_t)=1$ for large p and the small valuations are fixed. One may include in $W_0$ the additional planted prime for a hit at 3 as in C; it is a unit on every tested side. In particular $C_t=B_t\bmod t$ is fixed. Assign arbitrary sets $\Omega_t\subset(\mathbb Z/t)^*$ and put
$$
 \kappa_t=|\Omega_t|/\varphi(t),\qquad \kappa=\sum_t\kappa_t.
$$

**Sieve lemma.** There is an **absolute** $c_*>0$ such that for sufficiently large Z if $\kappa\le c_*$ then infinitely many primes of this progression have, simultaneously for every assigned t, squarefree $B_t$ with **no prime factor in $\Omega_t$**. Here and below a prime factor is tested by its class modulo its own t. No assumption of independence between the moving integers is made. We may include sides with empty sets to request squarefreeness only.

Take $P<p\le2P$, sending P to infinity *after* fixing everything else. For primes $w\nmid W_0$ put $I_t(w)=1_{w\bmod t\in\Omega_t}$, $d(w)=\sum_t I_t(w)$. All such w exceed H. At w the bad classes of p are $-t$ with $I_t(w)=1$, distinct and nonzero. Put
$$
 V(y)=\prod_{w\le y}(1-d(w)/(w-1)),\quad
 V_t(y)=\prod_{w\le y}(1-I_t(w)/(w-1)),\quad
 D(y)=\prod_{w\le y}(1-1/w),
$$
products here omitting the primes of $W_0$. With $\kappa\le1/4$, for any $U>1$,
$$
             \sum_{U<w\le U^2}\frac{d(w)}{w-1}\ll \kappa.        \tag{10}
$$
Indeed sum each class by BT and partial summation, starting above $\max(H,U)$ so $\log(w/t)\ge (\log w)/2$. The term $d(w)$ can be large at individual primes; its **block mass** is bounded absolutely.

Sieve through $z=P^\delta$ for a sufficiently small absolute $\delta>0$. As in §5.1 the blocks $(z^{2^{-i-1}},z^{2^{-i}}]$ admit upper/lower truncations at $2h_i,2h_i+1$ now with $h_i=\lceil C(1+i)\rceil$ for absolute C. Indeed (10) replaces the dimension-dependent bound there and $d(w)/(w-1)<1/2$. This gives at least an absolute constant times
$$
                     N=\frac{P}{\varphi(W_0)\log P}V(z)
$$
primes with no bad factor through z. To be explicit: the squarefree moduli are at most $z^{O(1)}$, the progression times each is below $P^{1/3}$, and the BV error with multiplicity at most $Z^{\omega(v)}$ per squarefree v is $o(N)$ by the Cauchy argument of §5.1 for **fixed** Z. The discrepancy savings may depend on Z. Fixed-AP Mertens gives $V(z)\asymp_{Z,W_0,\Omega}(\log z)^{-\kappa}$; only absorption of the error uses this comparison, never a main-term ratio with uncontrolled constants.

We can discard nonsquarefree tails at cost $\ll N Z/H+o(N)$. For clarity, for a specified side and $H<w\le P^{1/10}$, $w\nmid W_0$, force $w^2\mid p+t$. Count integers in this extra class, using the upper blocks through z and sieving out 0 for primality of p as well. Omit w in the sieve. The product for other primes is $D(z)V(z)$ up to an absolute factor, by $1-(1+d(l))/l=(1-1/l)(1-d(l)/(l-1))$. Mertens gives $D(z)\asymp W_0/(\varphi(W_0)\log z)$ with absolute comparison eventually. Thus the bound is $O(N/w^2)$ including the progression errors $P^{O(\delta)+o(1)}$ on taking $\delta$ small. The larger w through $O(\sqrt P)$ cost $o(N)$ by counting integers. Sum over the at most Z sides. It remains to exclude bad primes **above z**.

### 8.2. Switching onto the complementary integer without losing the sifted factor

Fix a side t and write $B_t=bR$ for a target prime $R>z$. Then
$$
 p=4D_t b R-t,\quad b\le P^{1-\delta},\quad
 R\equiv ((p_0+t)/(4D_t))\,b^{-1}\pmod{W_0/(4D_t)},\quad
 b\bmod t\in C_t\Omega_t^{-1}.
$$
Here b is prime to $W_0$ and has no prime factor $w\le z$ with $I_t(w)=1$. The last congruence costs $\kappa_t$ even if R is so large that one cannot sieve p after fixing R. The danger is losing the survival factor $V_t$ by this switch.

For fixed b, sieve the integers R in the indicated progression for both R and p prime, retaining the other bad-factor tests through $y=P^\gamma$, with $0<\gamma\ll\delta$ fixed absolutely. At $w\nmid W_0 b$ through y the local number of excluded classes is
$$
                         2+d(w)-I_t(w).
$$
The test for t itself would be the **same root** as $R=0$. At $w\mid b$ it suffices to omit w. Block mass is still bounded absolutely by (10) and Mertens. Thus the count is
$$
 \ll \frac{P}{W_0 b}\,D(y)^2\frac{V(y)}{V_t(y)}\,F(b),\qquad
              F(b)=\prod_{w\mid b}(1+C Z/w).                   \tag{11}
$$
Here C is an absolute constant. The Euler factor comparison away from b has relative error $1+O(Z^2/w^2)$ with bounded product because $H\ge4 Z^2$. The integer progression errors $P^{O(\gamma)+o(1)}$ are absorbed since $P/b\ge P^\delta$. All these main-term upper constants are absolute. Also $V(y)/V(z)\ll1$ by (10) over a bounded number of blocks.

For any unit class v modulo t we have, summing only b prime to $W_0$ with no t-bad prime through y,
$$
       \sum_{b\le P,\ b\equiv v\ (t)}\frac{F(b)}b
                 \ll \frac{V_t(y)}{\varphi(t)D(y)} .            \tag{12}
$$
Here is a short proof to track the constants. Use $\sigma=1+1/\log P$ and majorize by $\mathrm e$ times the entire harmonic series at exponent $\sigma$ in that class. Split by characters modulo t. For the principal term the Euler product is $\ll V_t(y)/D(y)$: through y delete the forbidden factors, using $\sum_{w>H} Z/w^2\ll1$ for F and $\prod_{I_t(w)=1,w\le y}(1-1/w)\asymp V_t(y)$; above y use $\sum_{w>y}w^{-\sigma}\ll_\gamma1$ by partial summation. Each nonprincipal term has modulus $o(1)$ times the principal term as P tends to infinity for fixed data. Indeed the log loss through y is at least
$$
 \sum_{w\le y,\ I_t(w)=0}\frac{1-\Re\chi(w)}w-O(1)
 \ge (1-2\kappa_t+o(1))\log\log y
$$
by fixed-AP Mertens and character orthogonality; replacing $w^{-\sigma}$ by $1/w$ costs $O(1)$ by Mertens. Primes of $W_0$ remain omitted. Factors above y cannot increase the ratio. This proves (12) with an absolute constant for sufficiently large P, including the case $b=1$.

Summing (11) in the allowed b-classes via (12) restores the missing $V_t(y)$ exactly at the scale needed. Using Mertens for $D(y)$, the cost is $O(\kappa_t N)$, with an absolute constant. Over all t it is $O(\kappa N)$. Choose $c_*$ small enough and then Z large enough to absorb the squarefree loss. This proves the sieve lemma. In particular the proof has not treated the actual cofactor as a single prime or restricted R to initial segments.

### 8.3. All the target classes fit at the critical order

**Choice of q.** We need primes q at which for each $1\le j\le J$ the (possibly imprimitive) character $\psi_j(m)=(-jq/m)$ on odd m, zero on even m, satisfies
$$
                        L(1,\psi_j)\asymp_J 1.                   \tag{13}
$$
Here are details, adapting the harmonic-tail method of [z80 R_BELOW_619 §5](../z80/R_BELOW_619.md) and Liu II §6.5 to this finite simultaneous list on prime discriminant factors. Take $Q<q\le2Q$ prime, $Y=(\log Q)^4$, $N_1=Q^{2/3}$. The tail after $N_1$ is $o(1)$ uniformly by Pólya–Vinogradov (PV) and partial summation, since the conductor is $O_J(Q)$ and the extra excluded primes divide $2j$. The second moment of the sum on $Y<m\le N_1$, averaged over **all integers** $Q<q\le2Q$, is
$$
 \ll \frac{1+\log Y}{Y}+Q^{-1/3+o(1)}.
$$
Indeed for odd $m,n$ with $mn$ nonsquare the Jacobi character of q modulo $mn$ is nonprincipal. PV gives $O((mn)^{1/2+o(1)})$ on the unnormalized q-sum (the imprimitive loss is at most a divisor factor). For square products use $m=hu^2,n=hv^2$ with h squarefree and sum $h^{-2}(\sum_{u>\sqrt{Y/h}}u^{-2})^2$. Restriction of this nonnegative moment to primes costs $O(\log Q)$.

Approximate the sum through Y by the Euler product on the odd primes up to a sufficiently large **fixed** B. For fixed B its smooth tail beyond Y tends uniformly to zero by absolute convergence. The remaining terms have a prime factor $>B$. Their second moment, now on prime q, is $O((1+\log B)/B)+o(1)$ by the same square calculation and Siegel–Walfisz on nonsquare products $\le Y^2$. The finite product is between $\gg1/\log B$ and $\ll\log B$ by Mertens. Chebyshev and a union bound, taking B sufficiently large in terms of J, give (13) on at least half the primes eventually.

It follows that for each of these q and $X\ge\exp((\log q)^3)$,
$$
                  \sum_{w\le X}\frac{\psi_j(w)}w=O_J(1).        \tag{14}
$$
Indeed switch to the log Euler product at $1+1/\log X$ with $O(1)$ error by Mertens and the prime tail bound as in (12). The L-value there differs from (13) by $o(1)$: truncate the series at $q^2$ by PV and use $O((\log q)^2/\log X)$ on the initial sum.

**Cost of the entire family.** Require the same digits as in §5.1, with q exceptional; for now average its digit over the nonsquare units with uniform higher lifts. The possible eligible g are exactly $jq$ for $1\le j\le J$ once $q>J$. Only $q\mid x_t$ can matter, costing $O(1/q)$ in this law per t. In this case $q\nmid A_0=(t+1)/4$ since $p\not\equiv1\pmod q$, and
$$
 D_t=q^{e_t}A_0,\qquad e_t=v_q(x_t).
$$
Take $\Omega_t$ to be the union for all $g=jq\mid D_t$, $a\mid D_t/g$ of the roots of $4ga^2R^2=-1\pmod t$. Take the empty set if $q\nmid x_t$. Put $\rho_g(t)$ equal to the number of roots of $4gR^2=-1\bmod t$ for odd t, zero on even t. This multiplicative function has value $1+\psi_j(w)$ at powers of $w\nmid2g$ and zero at positive powers of the excluded primes. Since $\mathbb E e_t\ll1/q$, even charging multiplicities,
$$
 \mathbb E\kappa\ll\frac1q\sum_{j\le J}\sum_{3\le t\le Z,\ t\equiv3\ (4)}
        \frac{\tau((t+1)/4)\rho_{jq}(t)}{\varphi(t)}
             \ll_J \frac{(\log Z)^2+(\log q)^{O(1)}}q.          \tag{15}
$$
In fact the number of a for one g is at most $e_t\tau(A_0)$ if $e_t\ge1$. For the last bound, through $2\exp((\log q)^3)$ use $\rho_g\le\tau$, $t/\varphi(t)\le\tau(t)$, Cauchy and fixed divisor moments. On larger dyads $X<t\le2X$ majorize $\tau(A_0)$ by twice its count of divisors $a\le\sqrt X$, so $t=-1\bmod 4a$. Apply Shiu's theorem (long interval, reduced progression of modulus $4a\le X^{2/3}$) to $F_g(t)=\rho_g(t)t/\varphi(t)$. Its values at prime powers are $\le3$, and $F_g(n)\le3^{\omega(n)}\ll_\epsilon n^\epsilon$ uniformly. By (14), $\sum_{w\le2X} F_g(w)/w\le\log\log X+O_J(1)$. Thus the sum of $F_g$ in the progression costs $O_J(X/\varphi(4a))$. Sum over a and dyads to get (15).

Choose $c>0$ small enough in terms of J that the right side is below $c_*/4$ for large q. Then some q-adic choice has $\kappa\le c_*$, also avoiding $q\mid p+3$ and all the common-digit obstructions in §5.1 (the latter cost $o_{q\to\infty}(1)$ independently of the cutoff). Record finite precision as in §8.1. On $q\mid x_t$ apply the sieve lemma after planting the direct 3 hit. For any proposed (9) with $R>H$, R divides $B_t$ and is in $\Omega_t$, impossible. If A is entirely small, then $4gA^2=-1\bmod t$ makes $pg A^2/x_t=-1\bmod t$, a legal direct word with common tail digit $-1$: $gA\mid x_t$ and the remaining factor is $x_t/(gA)$. This too is impossible. This proves E.2–3 with all valuations accounted for.

### 8.4. The launch bank is genuinely populated, simultaneously in g

Use §3 at scale Z with fixed even $K\ge4Jk$, its u,b and $Y=Z$ for the prime band. **Change** W to a sufficiently large constant, and additionally require a prime to every prime through J. Use $n_0=p$; all these tests see only the fixed digits. Primes of d are $>W$ and split for the relevant g. The first-moment computation (6) is unchanged with these extra restrictions, for $g=jq=O_{J,c}((\log Z)^2)$ (the BV ranges are still strict). For one sign at g it gives
$$
            (\log W)^{-2}\ll_{J,K,c} M_g\ll_{J,K,c}1.            \tag{16}
$$
For the lower bound the harmonic a sum costs from below $\gg_{J,K} (\log Z)\varphi(d)/d$ as in §6, since $q$ is prime. Use the product of $1+2/w$ over split primes $W<w\le Z^{b/100}$. By (14) and Mertens it is $\gg_{J,K}(\log Z)/(\log W)^2$ (deleting w through W costs at most $O((\log W)^2)$). Use the parity projection and log-tail deletion of §3.1. For the upper bound the full product with $2/(w-1)$ through $Z^{b/4}$ is $O_{J,K}(\log Z)$ by (14). These estimates are uniform as q tends to infinity after W.

For each pair $i=(g,\sigma)$ let $N_i(\ell)$ count the events of §3. No two distinct events, even across g, can hold at the same r: now $g a^2<r$ and the value of $g a^2$ determines g by its primes through J together with q, then determines a, and d follows as before. Set $X_*=\prod_i (N_i)_k$ with falling factorials. We prove
$$
      \mathbb E_{\ell} X_*\gg_{J,k,c}1,\qquad
      \mathbb E_{\ell} X_*^2\ll_{J,k,c}1                          \tag{17}
$$
for the uniform prime on $(Z,2Z]$. For every tuple of length at most K, summed over its indices, we can pass to the unit model with arbitrary log saving by the first half of §3.2. The same proof applies with the different g's: each position uses the same $V_t$, and a bounded number of choices of g. We do **not** discard the shared-d terms by the $1/W$ estimate of §3.2, which there carried log losses.

For the first moment retain just tuples with different r's and pairwise coprime d's. On these the probabilities multiply. In the independent product of the $M_g$'s, the loss from a repeated r is $o(1)$ since each r-subsummand is $O(Z^{-u+5b/4+o(1)})$. That from a common prime $w>W$ of two d's is $O_{J,K,c}(1/w^2)$ per w: the mass with $w\mid d$ at one position is $O_{J,K,c}(1/w)$ by BT on r, $\sum_a1/\varphi(a)\ll\log Z$ and the upper Euler product of (16) with w required. Sum and take W large enough that $O_{J,K,c}(1/W)$ is smaller than half the lower product given by (16). This proves the first assertion.

For the upper bound expand into tuples of at most K distinct events, combining coincidences. Only different r's remain. Given their $d_i$ (now i indexes positions), put $D_*=[d_i:i]$ and $U_i=(d_i,[d_j:j<i])$, using 1 for the empty lcm. Compatibility imposes at most $2^{\omega(U_i)}$ unit classes on $a_i\bmod U_i$ given previous a's: at a common w one needs $g_i a_i^2=g_j a_j^2\bmod w$. Charge the joint unit probability by
$$
          \frac{2^{\omega(D_*)}}{\varphi(D_*)}\prod_i\frac{2}{r_i-1}.
$$
For each position the r sum costs $O_K(1/(q\varphi(a_i)))$ by BT. The remaining a sum per allowed class is $O_K((\log Z)/U_i)$ **without** an extra log-log loss. Indeed on a dyad $A<a\le2A$, sum $a/\varphi(a)=\sum_{f\mid a}\mu^2(f)/\varphi(f)$ in the reduced class, costing $O(A/U_i+\log(2A))=O(A/U_i)$ since $U_i\le Z^{b/4}$. Sum the positions in reverse order. Thus for l positions it suffices to bound
$$
  \left(C_K\frac{\log Z}{q}\right)^l
  \sum_{(d_i)}\frac{2^{\omega(D_*)}}{\varphi(D_*)}
                        \prod_i\frac{2^{\omega(U_i)}}{U_i}.
$$
Allow all subsets of the positions at each prime through $Z^{b/4}$ consistent with splitting. A singleton i costs $2/(w-1)$ at a split prime for $g_i$. Subsets of size at least two together cost $O_K(w^{-2})$ by the extra $U_i$ factors. The product is $O_{J,K}((\log Z)^l)$ by (14), giving the second half of (17) since $(\log Z)^2/q=c^2$. Cauchy–Schwarz proves the required positive proportion. No limiting independence between signs is claimed.

One may instead retain literally the growing d-roughness cutoff $W=\exp((\log Z)^\nu)$ of §3 for any fixed $0<\nu<1$. Then there are still $\gg_{J,k,c,\nu} Z/(\log Z)^{1+2Jk\nu}$ simultaneous k-fold auxiliary primes, not necessarily positive relative density. Indeed Siegel–Walfisz as in §3 gives the d Euler product $\asymp (\log Z)^{1-\nu}$ also with weight $2^{\omega(d)}/d$, so $M_g\asymp (\log Z)^{-\nu}$. The pair exclusions in the first moment are power-small in Z or $O(1/W)$, so $\mathbb E X_*\gg (\log Z)^{-2Jk\nu}$. In the second-moment bound the singleton Euler product now gives $O((\log Z)^{(1-\nu)l})$, and every surviving term has $l\ge 2Jk$. Thus $\mathbb E X_*^2\ll (\log Z)^{-2Jk\nu}$, proving the assertion. This change only restricts the supplied launches; (9) is still excluded on the entire unthinned interval.

Finally $p=1\bmod\ell^2$ and $p=1\bmod t$ in these launches. To get one s for k positive-sign rows per g, choose distinct $\ell$'s, also avoiding previously used offsets: a fixed t uses $O(Z^{b-u+o(1)}Z)$ possible $\ell$ by the root count and $a\le Z^b$. All $4ga^2,t$ are supported below Z. Require $s=1$ modulo all of them and independently impose the simple root and the exact lift as in §2 at each chosen $\ell$. Add a power of 2 for $s>2Z$. The total modulus is $Z^{O_{J,k}(1)}$, so Linnik supplies the claimed prime. The two clean types at x follow as in §5.2. This completes E.

### 8.5. Two primes can pay even when every single prime fails

**Corollary (PROVED rel. E and Dirichlet).** On alternative primes in the **same initial progression**, all the one-prime failures in E persist, yet every prepared row (2) in E.1 with the soluble sign can be paid at p by replacing its auxiliary $\ell$ by a product of **two** primes above H. The full gcd g is retained, and so is the Type II solution at that denominator, meaning the other type is also available there. No assertion about which of these primes one starts with.

For each row, independently choose two new distinct primes $R,S>H$ with $RS=\ell\bmod t$, neither individual residue in $\Omega_t$. This works since $2|\Omega_t|<\varphi(t)$: avoid $\Omega_t\cup\ell/\Omega_t$ for R. Use Dirichlet, keeping all primes fresh across the finite bank. Impose $R,S\parallel p+t$ separately by CRT. These primes cannot divide another tested side. Then (1) holds at p with $A=aRS$, since (4) retains its exact small valuations; the dual type uses $p=1\bmod t$. For applying the sieve lemma only, absorb **all** the planted primes of each side into its fixed $D_t$, enlarging $W_0$ accordingly. This changes neither the forbidden sets, which still use the original H-smooth parts, nor the small digits. The sieve proof only needs fixed $D_t$ with the stated precision and unit properties; the large-prime switch is unchanged. Squarefreeness above H includes the planted primes by exact valuation. The earlier common-digit obstruction to a completely small A uses the product of **all** primes above H, including planted ones, and is unchanged. Thus the obstruction in E really concerns selection of the moving factor(s), not intrinsic insolubility of those rows.

## 9. Composite replacements: a second, shorter but unrestricted barrier

**Theorem F (PROVED rel. C's small-digit inputs, BV, BT, Mertens, PNT, classical large sieve, Dirichlet and Linnik; joint assertion also rel. E).** Fix $0<\xi<1/8$ and let
$$
         X=q^{3/2-\xi},\qquad Y=q^{2-\xi}.
$$
For each sufficiently large prime q there are infinitely many soluble primes $p\equiv1\pmod{840}$ of least nonresidue q with the following properties. Put
$$
        \mathcal R=\{m\equiv3\pmod4:\ q\mid m(p+m)(pm+1)\}.
$$

* No positive integral solution has **any level** $m\le X$ in $\mathcal R$, on any face or at any gcd. In particular this excludes all forced levels in this range, namely those with $(p/m)=-1$, since $p=1\bmod m$ if $q\nmid m$.
* If **any level** of an integral solution is $\le Y$, its full gcd has a prime factor exceeding $p^{q^{-2+\xi/3}}$, with **no** restriction to $\mathcal R$. On $\mathcal R$ one can replace this by $p^{q^{-1+\xi/3}}$. Thus at fixed q the alternative to leaving the entire level range is a power-size prime in the gcd. This is not a bound for unrestricted least denominators: a solution with that large gcd is not excluded, nor is the first unforced additive window shut in general.
* On a positive proportion of q these statements hold **at the primes of E**, even retaining §8.5's two-prime returns for the bank of E.1. Thus the least full Type I gcd is q, but every solution attaining it must leave the entire level range through Y. In each of two disjoint bands $m\asymp q^{3/2-2\xi}$ and $m\asymp q^{2-2\xi}$ this construction can include $\gg_\xi q^{1/2-2\xi}/\log q$ and $\gg_\xi q^{1-2\xi}/\log q$ respectively of **prime offsets** with $g=q$, $a=3$ prepared as in (2), and clean launches of both types at a common denominator of a prime-square twist with $s\le q^{O(1)}$. In the first band *both* types fail at p at that level regardless of changing the gcd; in the second no arbitrary composite replacement in that prepared Type I test can work with gcd q. In fact (9) with $g=q$ there fails even for completely unrestricted $A\mid x/q$: a common factor $(A,C)>1$ cannot provide an escape here, as explained below.

* These gcd bounds are nonvacuous even at the first possible denominator. Simultaneously, every positive $m\equiv3\pmod4$ through $\xi\log q/(8\log\log q)$ is a direct hit of **both** types, with the same full prime gcd $w\le p^{q^{-2+\xi}}$ for the two solutions at that m. In particular at $m=3$ we have two actual solutions but **every** completion requires a prime $>p^{q^{-2+\xi/3}}$ in its full gcd.

The improvement over a direct application of C is to remove a **whole digit group**, not just one large prime; the remaining divisor test costs the alphabet size minus one. For the gcd restriction no zero digit occurs on the large tail, saving a further power. Compare [z116 REMDESC §22](../z116/REMDESC.md): its cap programming is stronger in other respects and is not asserted here. F uses no Dickson hypothesis.

### 9.1. Initial digits and sieve levels

Use the §5.1 initial profile through $H=4\lceil Z\rceil^2$ with $Z$ as in E for the joint assertion, or e.g. $Z=\exp(\sqrt q)$ otherwise. Condition at q also against any $m\in\mathcal R$ below $q^{1-\xi/8}$ and against valuation $\ge4$ of either moving side at q through Y. These extra exclusions cost $O(q^{-\xi/8}+Y/q^4)$ in nonsquare-unit probability. Hence, for $m\le Y$, the fixed part through H is $\le q^{O(1)}$, the number of its digit words is $q^{o(1)}$, and
$$
                 \sum_{m\in\mathcal R,\ m\le Y}1/m
                      \ll q^{-1+\xi/8}+ (\log q)/q.            \tag{18}
$$
Indeed there are just three progressions modulo q. Do **not** plant any hit by CRT through Y, not even at 3; we force actual large factors for the early hits in §9.3. In the joint assertion carry out §8.5's planting on the bank in §8.4 before the remaining sieve. These levels $t>Z^u$ all exceed Y for large q, and their fresh primes are units on both moving sides through Y by the determinant bound. Their fixed parts are absorbed only on the planted sides. This preserves even the ordinary exact-gcd q hits later, for which (1) is exact since the small coprimality test (4) is retained.

On both moving faces use the following three disjoint lists, with exponents $e_i$ in the last column:

|i|levels|number of sides $d_i$|$e_i$|
|---|---|---|---|
|1|$m\in\mathcal R$, $m\le X$|$O(q^{1/2-\xi})$|$1/2-\xi/2$|
|2|$m\in\mathcal R$, $X<m\le Y$|$O(q^{1-\xi})$|$1-\xi/2$|
|3|$m\notin\mathcal R$, $m\le Y$|$O(q^{2-\xi})$|$2-\xi/2$|

Again fix q and all digits before $P\to\infty$, $P<p\le2P$. Require every tail in list i to be free of prime factors through $z_i=P^{q^{-e_i}}$. For the joint assertion apply the sieve of §§8.1–2 **only to its remaining direct sides with $t>Y$**; below Y the conclusion will follow without that sieve. For F alone take that remaining family empty. Write z as in §8.1, and define $V_*(v)$ like $V(v)$ with the new excluded-class counts
$$
       d_*(w)=d(w)+\sum_{i:w\le z_i}d_i.
$$
The added roots are distinct from each other and from the original roots off H (including direct against inverse), since all nonzero determinants are supported through H. Use $N_*=P V_*(z)/(\varphi(W_0)\log P)$.

**Sieve verification.** The conclusions of §§8.1–2 still give $\gg N_*$ primes, with all tested tails squarefree. Also if $u_1\le P^{3/4}$, all its prime factors above $z_i$, imposing $u_1$ on a specified list-i tail leaves at most
$$
                              O(N_*/u_1)                         \tag{19}
$$
primes. Here are the details to check compatibility of the estimates.

Split the blocks anew in each segment between $z,z_1,z_2,z_3,1$ (or starting at y of §8.2 in place of z). At the top segment (10) still applies. In the segment beginning at $z_i$ and going down, take $h_j=\lceil C(1+d_1+\cdots+d_i+j)\rceil$ for its successive blocks j, by the Mertens bound on the new local mass. With large absolute C the combined truncations still cost less than 1% in the model. The extra log-level divided by $\log P$ is
$$
                O\left(\sum_i(1+d_1+\cdots+d_i)q^{-e_i}\right)
                        =O(q^{-\xi/2}).
$$
Take q sufficiently large after fixing $\delta,\gamma$ of §§8.1–2. BV and all integer remainder estimates still fit, since the total exponent can be taken below $1/8$ for z and $\delta/2$ for y. The weights on moduli still cost only fixed log powers as P grows. The lower model product is $V_*(z)$, and $V_*(y)/V_*(z)$ is unchanged since $y>z_1$. For the large-prime switch on a remaining direct side the new sieving roots are distinct from $R=0$ at $w\nmid W_0 b$; replace $d,V$ by $d_*,V_*$ in (11), leaving $I_t,V_t$ unchanged. The correction at primes of b still costs $1+O(Z/w)$ since there are $O(Z)$ roots in total. Thus (12) gives exactly the same relative bound. The squarefree discard is the same, with $O(Z)$ sides of size $O_Z(P)$, using invertible slopes off H.

For (19) count integers in the progression of modulus $W_0 u_1$, using the **upper** blocks through z and the primality exclusion 0 throughout. Omit primes of $u_1$ from the sieve. The relative Euler cost is at most $\prod_{w\mid u_1}(1+C Z/w)=1+o(1)$ as $P\to\infty$ at fixed data since $w>z_3$ and there are at most $q^{e_3}$ such primes. The remaining main product is bounded by a constant times $D(z)V_*(z)$; $\delta$ is absolute, so Mertens gives (19), with integer errors absorbed using $P/u_1\ge P^{1/4}$. It matters here that the primality sieve for p runs to z, **not just to $z_i$**.

### 9.2. Removing the heaviest group

On list 1 exclude every hit. On list 2 exclude any hit admitting digits from **any two** of $\{-1,0,1\}$ on the primes of the large tail; the small part and p-axis have their full freedom. Let $b_i=3,2$ respectively denote the maximum number of allowed digits here. Common-digit hits already fail. Group the primes of the squarefree tail by assigned digit. Remove the group with largest **product** by substituting the known residue of the entire tail (fixed by the progression). There remains a nonempty squarefree divisor $u_1$ of the tail of size $\le O_q(P^{1-1/b_i})\le P^{3/4}$ with at most $b_i-1$ choices per prime, all new exponents nonzero and of absolute value 1 or 2. This estimate uses that the original tail is $O_q(P)$, since $m\le Y$. It does not impose a largest-prime hypothesis.

Mark one remaining prime w. Given all other primes, digits and the small word, w is in at most $2^{\omega(m)}$ classes modulo m. Sum (19) over these possibilities: by BT the marked reciprocal cost on $(z_i,P]$ is $\ll 2^{\omega(m)}(1+\log q)/\varphi(m)$, and the unmarked primes cost
$$
             \prod_{z_i<w\le P}(1+(b_i-1)/w)\ll q^{e_i(b_i-1)}
$$
by Mertens. Thus by (18) the total loss in either list is
$$
       \ll N_* q^{-1+\xi/8+e_i(b_i-1)+o(1)}=o_{q\to\infty}(N_*).
$$
The static face is empty throughout. This proves the first assertion of F.

For the gcd conclusion on list 2, at a direct hit write $x=Guv$ with u,v the two coprime labels (A,C in I). The signed word uses $u/v$ in II or $pu/v$ in I. On the inverse face in I the word is $A/B$ with $(pm+1)/4=GAB$, $m\mid A+B$. On the squarefree tail every prime therefore has digit $\pm1$ unless it divides G. In fact **all three digits must occur**, so G has a prime $>z_2$. Likewise in any raw (9) test with small g, $p g A^2/x$ uses just $\pm1$ there regardless of common small factors of A and $x/(gA)$. This proves the pending assertion about E below Y. On list 3, if G were H-smooth, a Type I solution would require $q\mid G$ by §1, contradicting nonresonance on either moving face. In II primary use $p=1\bmod m$ to convert to I at the same gcd: $4Gu^2=-p=-1\bmod m$, $x=Guv$, so (1) holds with $A=u,C=v$. Thus G must have a prime above H and hence above $z_3$ on the tested side. Since $p\le2P$ the asserted slightly smaller powers of p follow. This is an unrestricted test of the actual large factors, not a test of their common class.

### 9.3. Forcing actual hits in the same construction

All stated early m belong to list 3. Require a prime
$$
          z_3<w\le P^{q^{-2+\xi}},\quad w\mid (p+m)/4,
             \qquad 4w=-1\pmod m.
$$
To upper-bound its absence impose at these w in the specified class the one additional exclusion $p=-m\bmod w$; the root is new since we are **above** $z_3$. The interval is below $z_2$ for large q. Use the same upper blocks, sieving integers for p primality through z as in (19), without the extra modulus. One more root causes no difficulty for the block bounds; the Euler product relative to the old one is at most $\exp(-\sum_w 1/w)$ on these primes. By fixed-AP Mertens as P tends to infinity last, the sum is $(\xi/2)\log q/\varphi(m)+o(1)$. The loss is $O(N_*/(\log q)^4)$ per m, so all requests can be imposed. Write $x=(p+m)/4=wU$. Then $p=1\bmod m$ gives $U=-1\bmod m$. Take $g=w,A=1,C=U$ in I and $G=w,u=1,v=U$ in II; both have full gcd w. In particular solubility in the joint assertion of E and F is automatic without a fixed prime dividing $p+3$.

### 9.4. Nonvacuity in both power bands

Take q prime in $(Q,2Q]$. Use the bands $(B,2B]$ at $B=Q^{3/2-2\xi}$ and $Q^{2-2\xi}$; for Q large these are inside lists 1 and 2 respectively when the residue is $-p\bmod q$. For almost all choices of prime q **and** of the unit digit there, $\gg B/(q\log B)$ primes t in either band satisfy
$$
                    t=11\bmod36,\qquad t=-p\bmod q.
$$
Indeed take the indicator of the primes in that band and fixed progression. By character orthogonality the sum over q and unit classes of the squared deviations from the within-q mean is $\ll (B+Q^2)B/(Q\log B)$ by the classical multiplicative large sieve (all the nonprincipal characters are primitive). The mean is $\asymp B/(q\log B)$ by fixed-AP PNT. Since $B/Q$ grows as a power, the exceptional fraction is $o(1)$ by Chebyshev. Thus for almost all q only $o(q)$ digits are lost, and one can still intersect (13), the q-adic choices of §8.3, and the extra exclusions above. This averaging establishes abundance **at the constructed inputs**, not an average substitute for the forbidden factor tests.

Take $g=q,a=3$. The class mod 36 gives (4), since $p=1\bmod36$ and $q\mid p+t$. Also $\chi_q(t)=1$ since $t=-p\bmod4q$. Pick a prime $\ell>q^3$ in the positive-sign root class of $4q a^2\ell^2=-1\bmod t$, using a power of 2 to force size. By Linnik $\ell\le q^{O(1)}<H$. Our digits give $p=1$ modulo t and $\ell^2$. Apply §2 also requiring $s=1\bmod t$, forcing $s>\ell$; Linnik again costs only $q^{O(1)}$. The paired lift follows as in §5.2. This proves F.

## 10. Back at every prescribed p: an actual large prime and a paid part of the target

The negative results above do not preclude **supply at a substantially larger scale**. Here p is arbitrary throughout, not a prime chosen after the tests. In §§10–13 it suffices for a **hard prime** that $p\equiv1\pmod8$, so q is odd. The following forces the same prime into the actual moving cofactor and the desired root class on a growing part of the modulus. Even the elementary size test for divisibility by the whole modulus is passed.

**Theorem G (PROVED rel. Burgess–Vinogradov, binary form reduction and genus theory, Siegel's class number lower bound, Weil–Estermann, the lower fundamental lemma and Mertens; ineffective; for the twist also Linnik).** Let p be any sufficiently large hard prime, q its least nonresidue. Take **any** prime $\ell\in[p^{.28},2p^{.28}]$. Independently take any odd $p^{.03}\le d\le p^{.12}$, $d\equiv1\pmod4$, and prescribe any root $4q z^2=-1\bmod d$. Such d always exist. There is an integer $p^{.14}<a\le2p^{.14}$, $(a,2q\ell)=1$, with $A=a\ell\equiv z\bmod d$, such that, writing $Q=qA$ and $Y=Q^{1.51}$, at least $Q^{.51-o(1)}$ different r give
$$
 \begin{gathered}
 t=dr,\qquad t\equiv3\pmod4,\qquad (p+t)/4=q A C,\quad (A,C)=1,\\
 d\mid 4q A^2+1,\qquad Yp^{-o(1)}\le r\le Y,\qquad (r,d)=1,\\
 r\text{ squarefree, all its prime factors above }p^{c_0}
       \text{ and split in }\mathbb Q(\sqrt{-q})                     \tag{20}
 \end{gathered}
$$
for an absolute $c_0>0$. Thus $\ell\parallel (p+t)/(4qa)$ is an **actual prime** and $4q a^2\ell^2=-1$ modulo d, not just a prime in a candidate list. Moreover
$$
           t<p^{.985},\qquad t/(4qA^2+1)<p^{-.007}                \tag{21}
$$
for large p. The remaining test for (1) with these exact labels is $r\mid 4q A^2+1$, on a bounded number of split primes. In particular the specified $\ell$ divides the actual $p+t$ exactly once, not merely a model value. The count in (20) is **not** a count of payments there. For one of these rows the same $q,A,t$ can also be used with a further prime factor on A to give a clean exact-gcd lift as in §2, preserving the root already paid mod d.

**Comparison (Assessment).** [REMDESC §17](../z116/REMDESC.md) supplies a prescribed paid factor in a compact I state. Its bound for the split level when requesting a factor A is $A^2 q^{3/2}(Aq)^{o(1)}$ on balanced forms, with an additional height hypothesis for compactness. Here the split representative for a unit class modulo $4qA$ costs $(qA)^{1.51}$, allowing $A\asymp p^{.42}$ and the simultaneous prescription on d. There is **no claim of compactness** of a state at the resulting larger $tA$. This is separate from [z104 COMPLEMENT §§10–12](../z104/COMPLEMENT.md), which pay part of a determinant in a different parametrization.

### 10.1. Supply and the form boxes

By Burgess–Vinogradov $q\le p^{.152}$ eventually. Recall the following balance facts from the class argument of REMDESC §17. Write $F(v)=v^{\mathsf T} M v$ for a primitive positive form of discriminant $-4q$; M is integral symmetric with determinant q. There are $q^{1/2-o(1)}$ distinct proper classes with reduced matrix of both eigenvalues $q^{1/2+o(1)}$ representing the required unit $-p/d$ modulo $4q$. For bounded q this notation means at least one, with fixed constants. Indeed $(-q/\cdot)$ is 1 on the required class, since d is split and $(-q/p)=-1$. If $q=3\bmod4$ all classes work. If $q=1\bmod4$, choose the genus with odd represented units 3 modulo 4 (since $d=1\bmod4$). To check this, for an odd diagonal entry m prime to q, complete the square modulo 4, getting $m,q/m$ as diagonal entries; modulo q the nonzero values have sign $(m/q)$, and $(-q/m)=1$. This gives both local conditions by reciprocity. Such an entry exists on the reduced forms for large q, or one can use a primitively represented odd unit after a change of basis. In the $1\bmod4$ case the two genera have equal size. The class number including the conductor 2 case is $q^{1/2+o(1)}$ by the class number formula, Siegel and the standard upper bound. At each minimum $B\ll\sqrt q$ there are only $q^{o(1)}$ reduced forms by counting roots of $b^2=-q\bmod B$; discard minima below $q^{1/2-\epsilon}$ for arbitrarily small fixed $\epsilon$. The reduced-form inequalities give the eigenvalue bounds. This argument also supplies balanced classes representing 1 modulo 4 by using the other genus when needed.

For availability of d, take a balanced form representing 1 modulo 4 and a primitive vector of bounded coordinates giving that residue (one coordinate odd, chosen as $\pm1$). The value $d_0$ is $q^{1/2+o(1)}$, so for large q it exceeds 1 and is prime to q. At each prime of $d_0$ the determinant gives that $-q$ is a unit square, by completing the vector to a unimodular basis. At bounded q use $4q+1$ instead. The first power of $d_0$ reaching $p^{.03}$ is $\le p^{.107+o(1)}$; the roots lift.

In the prescribed progression $a=z/\ell\bmod d$ there are $\gg p^{.14}/d$ candidates. Choose a avoiding primes through $p^{c_1}$ for an absolute small $c_1>0$. Indeed on the progression indices there is at most one forbidden class at each prime (none on the support of d); the lower fundamental lemma at level $p^{.009}$ gives $\gg p^{.14}/(d\log p)$ survivors since the level errors cost $p^{.009+o(1)}$, and $c_1$ can be made sufficiently small. A divisor q above this cutoff costs $O(p^{.14}/(dq)+1)$ unless already impossible. This version does not require a squarefree a; the analysis below allows arbitrary powers in A. **Squarefree variant:** one may instead prescribe $p^{.16}\le\ell\le2p^{.16}$ and choose $p^{.26}<a\le2p^{.26}$, now even squarefree. Indeed remove multiples of $\ell$ as for q, and summing the progression counts for $w^2\mid a$, $w>p^{c_1}$ prime, costs $O(p^{.26-c_1}/d+p^{.13})$ since $d\le p^{.12}$. Both variants give $p^{.42}<A\le4p^{.42}$ and all its prime factors above $p^{c_1}$.

Write $v_0=-p/d\bmod 4Q$, a unit. In each of the chosen classes start with a vector representing $v_0\bmod4q$. Translate it by the lattice $4\operatorname{adj}(M)\mathbb Z^2$, which preserves this congruence since $M\operatorname{adj}(M)=q I$. Choose a representative w with $w=4\operatorname{adj}(M)\theta$ for a real vector $\theta\in[0,1)^2$. Put
$$
 F_*(u)=F(w+4\operatorname{adj}(M)u),\qquad
 L=\left\lfloor\sqrt{Y/(1000q\|M\|)}\right\rfloor,
       \qquad u\in (L,2L]^2\cap\mathbb Z^2,
$$
where the norm is the larger eigenvalue. In dimension two the adjugate has the same two eigenvalues, interchanged. Thus $F_*(u)=16q (u+\theta)^{\mathsf T}\operatorname{adj}(M)(u+\theta)$ lies between $Yp^{-o(1)}$ and Y, and
$$
                  L=A^{3/4}Q^{.005}p^{o(1)}<A.
$$
We must still represent $v_0\bmod A$ and remove inert factors. A single class would lose a factor $\sqrt q$ when sieving out large square divisors; the use of *many* classes below is important.

### 10.2. Kloosterman count and the two square cutoffs

Modulo the odd A the affine vector map defining $F_*$ is invertible. Let $\mathcal V$ be the set $F_*=v_0\bmod A$. Its size is $A\prod_{l\mid A}(1-(-q/l)/l)$ over primes l, by the elementary count on a nonsingular binary form at a unit and nonsingular lifting. Its unnormalized Fourier transform satisfies
$$
           |\widehat{1_{\mathcal V}}(h)|\ll A^{1/2+o(1)}(A,h_1,h_2)^{1/2}.
$$
Indeed transfer the frequencies by the invertible affine map, use CRT and diagonalize with unit diagonal entries at each odd prime power $l^j$. Insert the additive orthogonality variable for the equation. For variables of valuation $i<j$, the two quadratic sums vanish unless $l^i$ divides both frequencies; after lowering the modulus to $l^{j-i}$ and completing squares, their two quadratic characters in the unit variable cancel. Including the normalization this leaves $l^i$ times a Kloosterman sum at modulus $l^{j-i}$ with one unit argument $-v_0$, up to unit phases. Weil–Estermann gives $O(l^{(j+i)/2})$; the zero variable only occurs for zero frequency locally. Multiply the estimates.

For squarefree $k\le p^{.001}$, $(k,2Q)=1$, the number of box points on $\mathcal V$ with $k\mid F_*$ is
$$
 \mathcal M\prod_{l\mid k}\sigma(l)+O(k^{1+o(1)}A^{1/2+o(1)}),\qquad
 \mathcal M=\frac{L^2 |\mathcal V|}{A^2},\qquad
 \sigma(l)=\begin{cases}(2l-1)/l^2&(-q/l)=1,\\1/l^2&(-q/l)=-1.\end{cases}     \tag{22}
$$
Here use the $k^2\prod\sigma(l)\le k2^{\omega(k)}$ allowed pairs modulo k, by the split lines or anisotropic zero, and count separately on their two progressions. In index coordinates their sides are $L/k+O(1)$ and the map modulo A is again invertible. The zero-mode floor error per pair is $O(1)$ since $L<A$. For nonzero frequency pairs the sum of absolute normalized interval coefficients over pairs divisible by $e\mid A$ is $O(\log^2(2A)/e)$, by the geometric series on a nonzero coordinate and the trivial zero-frequency bound on the other. Sum with weight $\sqrt e$ to justify the error in (22).

Use the lower fundamental lemma to exclude prime factors of $F_*$ through $p^{c_0}$ for sufficiently small absolute $c_0<c_1$. The excluded primes of $2Q$ are already impossible. The local bounds $\sigma(l)\le 2/l$ give dimension at most two with absolute constants by Mertens. Level $p^{.001}$ is ample: even allowing fixed divisor-power weights, the summed errors are $\ll A^{1/2}p^{.002+o(1)}$, while $\mathcal M=A^{1/2}Q^{.01}p^{o(1)}\ge A^{1/2}p^{.0042-o(1)}$. This gives $\gg \mathcal M/(\log p)^2$ vectors per class.

Sum over the classes. The multiplicity at any value r is $p^{o(1)}$ **across all classes together**. For a primitive representation extend the vector to an oriented basis and shear the second vector. The Gram matrix then has first diagonal r, inner product b determined up to translation by r, and second diagonal $(b^2+q)/r$. There are at most $2^{\omega(r)}$ choices of b modulo r since $(r,2q)=1$, and the finite proper automorphism group of a positive binary lattice has size at most six. For an imprimitive representation sum this bound over the square divisors of r. Hence the number of different r so far is at least
$$
       q^{1/2} A^{1/2} Q^{.01} p^{-o(1)}=(Y/Q)p^{-o(1)}.
$$
Discard r divisible by any prime of d: each is $>p^{c_0}$ if it occurs, and $r=v_0\bmod4Q$ gives cost $O(Y/(Qp^{c_0})+1)$ per prime. Likewise discard failures of $(A,C)=1$ by excluding one higher class modulo $4Q l$ for each prime $l\mid A$; each such l exceeds $p^{c_1}$.

For $l^2\mid r$ with $p^{c_0}<l\le Y^{1/3}$, the AP cost summed over l is $O(Y/(Qp^{c_0})+Y^{1/3})$. Above the cutoff write $r=n l^2$ with $n\le Y^{1/3}$, and for each n use $l^2=v_0/n\bmod4Q$. There are $Q^{o(1)}$ classes and $l\le\sqrt{Y/n}$, giving a total $O(Q^{o(1)}(Y^{1/3}+Y^{2/3}/Q))$. This is power smaller than $Y/Q$ precisely because the exponent 1.51 is above $3/2$. For a remaining squarefree value no prime factor can be inert: that would force both coordinates of the representing vector divisible by the prime. This proves (20), including $t=3\bmod4$ from $4Q\mid p+t$. For (21), use
$$
    .12+1.51(.152+.42)=.98372,\qquad
    .12+.51\cdot .152-.49\cdot .42=-.00828,
$$
with the bounded factors from A absorbed. The first is a height check, not an incidence estimate.

### 10.3. Rejoining the lift and testing the gap

Take two of these r's coprime to one another; the same AP bound as for the primes of d allows this after fixing the first. Both are $3\bmod4$ since $d=1\bmod4$. Choose one prime $\lambda>p$, $\lambda=1\bmod 4q A^2d$, solving $4q A^2\lambda^2=-1$ modulo both r's with opposite Jacobi signs (change one global root sign). CRT and Linnik give $\lambda\le p^{O(1)}$ by also using a dyadic class to force size. For one of $t=dr$, $(-pt/\lambda)=1$ regardless of the character of p at $\lambda$. As in §2 choose a prime $s>\lambda$, $s\le p^{O(1)}$, $s=1\bmod 4qA^2t$, $\lambda\parallel ps^2+t$. Then (1) at $ps^2$ has full gcd q with label $A\lambda$, retaining the initial payment (including the entire factor $A$ in the actual untwisted x). No GRH or averaging over p is used.

**Self-attack.** The many r cannot be used as if each tried an independent unrestricted divisor. Once A is fixed only $p^{o(1)}$ of them could even divide $4q A^2+1$. There is an additional *fixed-p* bound. At success write $h=(4qA^2+1)/t$. The size bounds in (20) give
$$
       h\le p^{-.03+o(1)} A^{.49}q^{-.51}\le p^{.176},\qquad
       4qA\mid ph+1.
$$
Thus across **all** the constructed d, classes, a's and moving factors, fewer than $p^{.177}$ choices of the prescribed $\ell\asymp p^{.28}$ can return **with that same A**: count the prime divisors of $ph+1$ for each h. This separates apparent power-size opportunity from full payment even at one p. It does not exclude one exceptional $\ell$, or a second replacement by a genuine factor of C. In particular (20) is *not* an iteration lowering a cost to zero.

## 11. Second-pass checks, scope and the surviving lead

**A–D author recheck, not independent review.** Rechecked the small-modulus precision, the two distinct averages and the costs of collisions. In A the shared-r exclusion uses *both* $a^2<r$ and $d<a$; a shared d-prime at different r's cannot be charged twice as independent in the unit model. The necessary extra congruence on the a's is used again in §8.4 with constant cutoff. In B, condition on small digits only: a last prime has just one candidate t **after** fixing its new square digit, not before. The weight is zero or $2(1/\ell-1/\ell^2)$, whereas the linear version in D has weight $1/\ell-1/\ell^2$. The upper model bound in both cases drops small tests only *after* restricting r to the progression modulo $4ga$; a lower bound is needed only at the specified prime samples. In D the two growth checks are $kL=o(\log H)$ and $kM_*/m^2=o(1)$ (fixed-g endpoint: both corresponding constants must be sufficiently small). In C the constants used for loss against the main product must stay absolute even though the permitted lower threshold on P depends on the entire prescription. The stronger digit-group switch (19) has rechecked this with a separate absolute primality cutoff. In §5.2 the saved p-multiple in I tests $s^2h$, not h. I found no reason to downgrade A–D on this pass.

**Finite check (CERTIFIED, same command as §7, one engine).** At $p=12907316211316801$, $q=11$, $t=23$, $a=3$, $\ell=233$, $s=4872781$, a paired lift at $ps^2$ returns with $A=3\cdot2143\cdot2203$ and $C=2\cdot3109\cdot3331$ at p, with both types and full gcd 11. At gcd 11 no one-prime replacement is possible even with the whole $4t^2$-smooth part: the four displayed primes exceed $4t^2$ and the small divisors of $x/q$ are $1,2,3,6$. This checks the arithmetic phenomenon in §8.5, not the asymptotic construction or all other t. The same p has two examples of partial payment in §10 with $d=9$, $A=199\cdot33013$, $r=732740594371,732451532543$. Here r itself is a split prime in each case, yet both **full direct** tests fail (64 and 384 distinct divisor residues of $px$, respectively, disjoint from their negatives). The script proves primality of p by exact order $p-1$ of 11 with the complete factorization of $p-1$ and uses trial division on the smaller primes. No inference of optimal exponents or onsets.

**Screens and limits.** F1–F4 of §0 still apply: E–F construct ordinary soluble primes using one nonsquare digit, not solutions at unit squares. G uses an odd prime nonresidue and the square coefficient four; no extra even-gcd condition is forced for eight. No positivity at a composite zero, ★ or a fixed Type II line is inferred. C, E and F vary p to disprove uniform return rules; their final exclusions test the actual large factors. G never averages over p. In E the least nonresidue is large *compared with the auxiliary scale*, not proved large compared with $\log p$: p can be arbitrarily far beyond the initial CRT modulus. F's cutoff is not a bound on the least denominator of ES, even on these inputs.

**Why E stops, and what is open.** In A's range the total mass in the prime-target sieve cannot simply be made small by a better initial digit. At any one eligible g, union the residue classes for all its retained rows from (4). For fixed t the different a's have disjoint roots because $a^2<t$ and $g$ is fixed. Their mass summed over t, even counting just one sign, is exactly M of (5), which tends to infinity. Thus (10) with small total mass is not a way to exclude the full bank in A's original $g\le(\log Z)^{2-\epsilon}$ regime. Nor does growing mass force a hit at any specified p. The unthinned question **there** remains open in this pass.

**Next test from the second pass (now answered negatively as a forcing rule in §12).** At a prescribed prime allow a **second** actual prime in the construction (20). After choosing $A=a\ell$ and $C=(p+dr)/(4q A)$, seek $R\mid C$ with $R^2=1\bmod d$ and $4q A^2R^2=-1\bmod r$. This suffices even without exact gcd; it has to be tested before freezing r. The obstruction for the same A at the end of §10 no longer bounds h uniformly then. Two factors genuinely change what can be done in §8.5, but simply knowing that all primes of r split, or choosing R in the right classes *outside* the factorization of C, still does not perform that step. This is B2, not a proof of ES.

## 12. Third pass: the second actual factor, **before** choosing r

The proposed forcing in §11 is false. In fact for a density-one set of hard primes **not one** of the offsets of G admits either type of completion at that x, even if all the parameters, including r and the assignment of factors, are selected jointly. There are two different reasons. First, changing a partially successful label to any different one is severely restricted, even for offsets and factorizations not constructed by G. Second, G's particular simultaneous prime, size and roughness requirements obstruct the unchanged label too. These are exclusions of a construction, not exceptions to ES.

### 12.1. A partial-versus-full rigidity bound

For $X<p\le2X$ prime, $x=(p+t)/4$ integral, $0<t\le 2p$, put
$$
 \mathcal U(x)=\{4b:b\mid x^2\}\ \cup\ \{v/w:(v,w)=1,\ vw\mid x\}.            \tag{23}
$$
These are **rational numbers**, not residue classes. By the direct-face factorization in §5, completion at x is equivalent to $U=-1\bmod t$ for some $U\in\mathcal U(x)$. Indeed $(ty-px)(tz-px)=(px)^2$, $(t,px)=1$, and the factor $p^2 b$ gives the first test by $p=4x\bmod t$; a factor $pb$ with $b\mid x^2$ gives the second with $v/w=b/x$. The types are I and II respectively. For rational V write $N(V)$ for the numerator of $1+V$ in lowest terms.

**Theorem H (PROVED, elementary including Mertens).** For $D\ge2$, the number of $(p,x,U,V)$ with $U,V\in\mathcal U(x)$, satisfying
$$
          t\mid N(U),\qquad (t,N(V))\ge D,\qquad U\notin\{V,V^{-1}\}
$$
is $\ll X(\log(2X))^{C_*}D^{-1/10}$ for an absolute $C_*$. In particular, off $O_K(X/(\log X)^K)$ primes **every** direct completion at **every** such x excludes even a partial match exceeding $(\log X)^{B(K)}$ at any genuinely different label. Equality as rational numbers up to inversion is essential.

For $V=4qA^2$ with $x=qAC$, $A\ge X^{.42}$ and $D=X^{.03}$, the number of exceptional primes is at most $X^{.97+o(1)}$, even unioning over all positive q, A and C satisfying these conditions. No roughness, splitting, least-nonresidue or prescribed-prime hypothesis is needed here.

**Proof.** Adapt [Liu I](https://doi.org/10.5281/zenodo.25677126) §9.3 (`25677126.md`, unrefereed). The distinction is that the shared modulus d can now be a *proper divisor* of t: after eliminating a coordinate one must still count possible t, and the remaining coordinates need not be polynomially bounded in d. For the power-scale application the ordinary divisor bound suffices; below we also justify the logarithmic threshold.

Represent $x=\prod n_{ij}$ by at most nine positive integers, writing $U=c_1\prod n_{ij}^i$, $V=c_2\prod n_{ij}^j$. A first-kind row of (23) uses $c=4$, exponents $0,1,2$; a second-kind row uses $c=1$, exponents $-1,0,1$. Assign the copies of each prime independently to the two rows' exponents, then group copies by the exponent pair. Work in dyadic boxes of product of lower endpoints $\le2X$. Set $d=(t,N(V))$. All coordinates are units modulo the odd d, and $U=V=-1\bmod d$.

Select a coordinate $n=n_{ij}$ of largest dyadic length Y among the active coordinates ($(i,j)\ne(0,0)$). At least one is active unless both rows are constant, a bounded-D case treated by the same unrestricted moment below. We have $Y\gg D^{1/9}$ since $N(V)\ge D$, and the sum of the positive exponents in a first-kind row is 9; in a second-kind row the numerator and denominator each use at most three coordinates. Write $(i,j)=b(i_0,j_0)$ with b positive and the latter pair primitive. Cancel formal powers to obtain
$$
 U^{j_0}V^{-i_0}=E/F,\qquad d\mid \Delta=E-(-1)^{j_0-i_0}F.              \tag{24}
$$
Here E,F are positive integer monomials with bounded coefficients and exponents, **independent of n**. If $\Delta=0$, positivity forces both primitive exponents odd and hence both of absolute value 1; this is precisely an excluded rational equality. With other coordinates fixed there are therefore at most $\tau(|\Delta|)$ possibilities for d. The nonzero exponent of n in one of the original equations restricts it to at most $2^{\omega(d)}$ classes modulo d (odd prime powers, exponents of absolute value 1 or 2). The number of n is at most
$$
          O\big((Y/D+1)\tau(|\Delta|)^2\big).                  \tag{25}
$$
Given all coordinates, t must divide the positive sum of the two monomials giving $1+U$ over a common denominator; t then fixes p.

For the special V in the statement, assign the copies in A exponent 2 in V, those in q exponent 1, all others 0, even when supports overlap. Instead select the largest of the **three** coordinates with $j=2$; then $Y\gg X^{.14}$. Both divisor costs are $X^{o(1)}$, so (25) saves $X^{.03-o(1)}$ on each box. This proves the claimed special bound.

Here is the logarithmic version of the divisor estimate. Over any of our boxes, any fixed moment of the divisor count of a nonzero sum or difference of two fixed-degree monomials of bounded positive integer coefficients has average at most $(\log(2X))^{O(1)}$ up to a constant; omit zeros. We need only disjoint variable supports, after cancelling formal powers. If not constant, hold out the largest participating coordinate $n\asymp Y'$; the absolute value has the form $|a n^i\pm b|\ll (2Y')^{O(1)}$. Extract $(a,b)$ first: its divisor cost is bounded by that of a, a monomial in other coordinates, with all fixed moments logarithmic by ordinary divisor moments. For the remaining coprime coefficients and $Y'\ge2$, bound the k-th divisor moment at any nonzero value m by
$$
           \tau(m)^k\ll\sum_{e\mid m,\ e\le Y'} \tau(e)^{C_k}.
$$
Indeed strip the boundedly many prime factors $>Y'$ and group the smaller ones greedily into products $\le Y'$; adjacent groups have product $>Y'$, so there are boundedly many groups. Use the group of largest divisor count. The density of roots of the primitive binomial mod $l^j$ is $\ll_i l^{-\lceil j/i\rceil}$. If l divides the leading coefficient there is no root; if $l^j\mid b$ use $n^i=0$; otherwise $v_l(b)=is<j$ is necessary and after taking out $l^s$ from n the unit equation has boundedly many roots mod $l^{j-is}$ (also at 2). Thus averaging over n costs at most an Euler product of $1+O_{i,k}(1/l)$ through $Y'$ by full residue blocks for $e\le Y'$. This proves the moment estimate including the extracted content, uniformly; bounded $Y'$ is immediate.

Apply the moment estimate first to (25) on the other coordinates. The fraction of tuples surviving is $\ll D^{-1/9}(\log(2X))^{O(1)}$. Use Hölder with the unrestricted tenth moment of the last divisor cost for t, saving $D^{-1/10}$ on the volume. There are only logarithmically many boxes in each of the nine coordinates. This proves H. In particular no data on the distribution of divisors of $p+t$ at a given p are assumed.

### 12.2. Consequence for R and its complement

On (20), $V=4qA^2$ belongs to (23) and $d\mid N(V)$. If $C=RS$ then at $U=4q(AR)^2$ the two descriptions of full payment are equivalent:
$$
             t\mid4q(AR)^2+1 \quad\Longleftrightarrow\quad t\mid p^2+4qS^2.         \tag{26}
$$
Multiply by the unit $4qS^2$ and use $4qARS=p+t$. Modulo d the left test reduces to $R^2=1$. The simultaneous divisibility $d\mid R^2-1,\ 4qA^2+1$ for $R>1$ already illustrates (24). For **any** $R>1$ the new U is distinct from V and its inverse. Neither V nor its inverse can be a Type II ratio: that would require $4qA^2\mid x$, impossible since $A>1$ and $(A,C)=1$. Thus, except on $\le X^{.97+o(1)}$ primes, the **only** possible completion on **any** G row is the original Type I test at V. This is simultaneous before choosing r, even changing gcd, allowing repeated prime factors, taking $R=C$, or searching via S. It does not result from counting how many opportunities remain with one choice of $\ell$.

**Exception check (CERTIFIED, §7 command, one engine).** There are genuine off-diagonal exceptions at finite inputs. At
$$
 p=8151280647513361,\quad q=11,\quad d=9,\quad a=199,\quad \ell=33353,
 \quad R=17,\quad S=1642610,\quad r=413417433311
$$
we have the displayed scales of G, even $Y/2<r<Y$ with r a split prime. The original payment fails mod r but both sides of (26) hold and (1) gives full gcd q. The replay verifies the prime-order certificate, exact size inequalities and the triple. This is a finite instance, not an assertion about the asymptotic onset of G or H.

### 12.3. Closing the unchanged-label loophole for G at the least nonresidue

**Theorem I (PROVED rel. H, BT, PNT, Mertens and the fixed-dimensional upper sieve).** Write $L=\log X$, $0\le B\le .005L$, and fix $c_0>0$. Among hard primes $X<p\le2X$, the number with **even one** direct completion at any x of the following form is
$$
                        \ll_{c_0} X(1+B)/L^2.                    \tag{27}
$$
Use the least nonresidue q, $A=a\ell$, $Q=qA$, $Y=Q^{1.51}$, the sizes of a and the prime $\ell$ from G (either variant), and require only
$$
 x=qAC=(p+t)/4,\qquad (A,C)=1,\qquad 0<t\le2p,\qquad t=dr,\qquad
 d\ge p^{.03},\quad d\mid 4qA^2+1,\quad Ye^{-B}\le r\le Y,\quad P^-(r)>p^{c_0}.
$$
Here $P^-$ denotes least prime factor. There is **no** restriction to the particular a chosen by the lower sieve in G. The bound also drops the upper limit on d and the splitting and squarefreeness conditions on r. For $B=o(L)$, which covers any uniform $Yp^{-o(1)}$ lower bound in G, (27) is $o(X/L)$. In the actual boxes of §10.1 one may even take $B=O(\log L)$ after the large-q discard below: the smallest eigenvalue of a reduced M is $\gg 1$ and the largest $\ll q$, so $F_*(u)\gg Y/q$. By fixed-AP PNT the obstruction applies in particular to a relative-density-one set of primes $1\bmod840$, **at which G still holds**.

**Proof.** By §12.2 we need only count $t\mid 4qA^2+1$. The key change of variable is to fix the **complement of r in this last integer**, not the factor C in x. Put
$$
             m=(4qA^2+1)/r,\qquad d\mid m.                       \tag{28}
$$
For each m we will count the prescribed prime and sieve for roughness of r, before choosing d or the input p. Using just $\tau(4qA^2+1)=X^{o(1)}$ instead would lose the conclusion.

Discard $q>.002L$ at cost $\ll X/L^3$: p must be square modulo every odd prime through $.002L$, by reciprocity, and their product is $<X^{.005}$ by PNT. Count integers in full periods. Similarly let $P_q$ be the product of odd primes below q. For each fixed $q,A,t$, $p=-t\bmod 4qA$, and p is a square modulo each prime of $P_q$ not dividing A. These are unit conditions or there is no such prime, as $4qA P_q<X^{.45}$ for large X. BT on the resulting reduced classes gives the upper bound
$$
 \ll \frac{X}{qX^{.42}L}\ 2^{-\pi(q)} W_q(A),\qquad
 W_q(n)=\frac{n}{\varphi(n)}2^{\omega((n,P_q))}.                 \tag{29}
$$
Here $\pi(q)$ is the prime counting function; omission of 2 and q costs an absolute factor. In particular (29) uses no independence assumption on least nonresidues conditional on the factorization.

Let $\rho(m)$ count roots of $4qz^2=-1\bmod m$, and put $S_q=\sum_{w\le X}\rho(w)/w$ over primes. Thus $\rho(w^i)=\rho(w)\le2$ for $i\ge1$, vanishing at $2,q$. We use
$$
                e^{S_q}\ll L\log(2q).                         \tag{30}
$$
Indeed $\rho(w)=1+\chi_q(w)$ away from $2,q$. At $\sigma=1+1/L$ compare the truncated prime sum of $\chi_q(w)/w$ with $\log L(\sigma,\chi_q)$ up to $O(1)$ by Mertens, partial summation for the tail and absolute convergence of the higher terms. The L-value is $\ll\log(2q)$ by summing to $4q$ and using periodic cancellation beyond. No uniform lower bound for it is needed.

From (28), m lies in
$$
        c X^{.2058}q^{-.51}\le m\le C e^B X^{.2058}q^{-.51}
$$
with absolute positive constants. In particular $X^{.20}<m<X^{.211}$ eventually, on $O(1+B)$ dyads. Write $F(n)=\prod_{w\mid n}(1+K/w)$ with K an absolute large constant, and use $C_1$ for variable absolute exponents. For fixed m the sum of $W_q(A)$ over the possible pairs $(a,\ell)$ satisfying (28) with rough r is
$$
 \ll_{c_0} \frac{X^{.42}}{m L}\rho(m) F(m) e^{-S_q}(\log(2q))^{C_1}.           \tag{31}
$$
Here are details, including the case where the prescribed prime is the shorter variable.

* For $\ell\asymp X^{.28}$ fix $a\asymp X^{.14}$. If $(a,m)>1$ no row exists. Otherwise $\ell$ lies in one of $\rho(m)$ classes modulo m, of length in progression indices $\gg X^{.069}$. Sieve the indices at primes $5\le w\le X^\delta$ not dividing $2qam$, for sufficiently small $0<\delta<c_0$ depending only on $c_0$. Exclude $\ell=0$ and $4q(a\ell)^2+1=0\bmod w$, altogether $1+\rho(w)$ distinct classes. The latter exclusion follows from roughness of r **only off m**. The upper bound per class is
$$
         \ll_{c_0} \frac{X^{.28}}{mL} e^{-S_q}F(am).
$$
Indeed use the upper sieve of dimension at most three at level $X^{.01}$ (or the upper blocks of §8.1), with summed rounding errors $X^{.01+o(1)}$ absorbed. The product bound follows by Mertens; replacing $X^\delta$ by X costs $O_\delta(1)$ in the log since $\rho(w)\le2$. Now $W_q(A)\ll W_q(a)$, and $\sum_{a\ll X^{.14}}W_q(a)F(a)\ll X^{.14}(\log(2q))^{C_1}$. Expand the nonnegative squarefree divisor weights: at w the nonconstant coefficient is $O(1)$ below q and $O(1/w)$ above. This proves (31).
* For $\ell\asymp X^{.16}$ fix that prime and sieve a of size $X^{.26}$. To include $W_q(a)$ first expand it as $\sum_{b\mid a}c(b)$ with the same coefficient bounds, supported on squarefree b. Terms with $b>X^{.015}$ contribute $o(1)$ to the weight **pointwise**, since $P_q<X^{.005}$, hence $b/(b,P_q)>X^{.01}$ and $\tau(a)=X^{o(1)}$. Absorb these in the term $b=1$. For the rest require $b\mid a$ and one of the $\rho(m)$ allowed classes mod m; necessarily $(b,m)=(\ell,m)=1$. The length of the progression is $\gg X^{.034}$. Sieve as before, now removing only $\rho(w)$ classes for $w\nmid 2q\ell mb$, at cost $\ll_{c_0} X^{.26}e^{-S_q}F(mb)/(mb)$ per progression. Use $\sum_{b\le X^{.015}} c(b)F(b)/b\ll (\log(2q))^{C_1}$ by the same expansion. Counting the fixed primes costs $O(X^{.16}/L)$ and $W_q(A)\ll W_q(a)$. This proves (31) also in this variant.

For fixed $m,A$ there are at most $\tau(m)$ choices of d and thus t. On each m-dyad,
$$
             \sum_{M<m\le2M}\frac{\tau(m)\rho(m)F(m)}m
                 \ll L^{-1}e^{2S_q}.                          \tag{32}
$$
Indeed for the nonnegative multiplicative weight f in the numerator, $f(w^j)\ll j+1$. Sum $f(m)\log m$ up to $2M$ by extracting exact prime powers, using $\sum_{w^j\le T} f(w^j)\log(w^j)\ll T$ by Chebyshev and the elementary higher-power bound. The result is $\ll M\sum_{n\le2M} f(n)/n\ll M e^{2S_q}$ by the Euler product. Divide by $M\log M$ on the dyad.

Multiplying (29), (31), (32) leaves $e^{S_q}$, **not** $e^{2S_q}$; use (30) and sum $2^{-\pi(q)}(\log(2q))^{C_1+1}/q$ over q, which converges. Summing the dyads gives (27). No result of G about the number of supplied rows is needed in this upper bound. This completes the exclusion.

## 13. Dependency and audit map (author's priorities, not independent review)

The algebraic spine is (1) and the three faces of §5, not a statistical claim in Liu. The rational quaternion identification, the seven numerical comparisons beyond the 17 example, and the optional assertions about twists in G are **not** dependencies of the untwisted results. Liu I–II supply comparisons and proof ideas; the lifting and counting steps used here are derived in the note. For review I would start with **D's linear branch** (proposed STATUS change), **E §§8.1–3 plus F §9.1** (uniform constants after several sieves), and **G §§10.1–2** (pointwise supply). The following are the specific failure tests, not just a list of theorem names.

| Result | Required inputs / direction of dependence | Audit first |
|---|---|---|
| A | (1); §§3.1–2, BV and BT for the r and auxiliary-prime sums, SW/Mertens for d, PNT. Linnik only for supplying s. | Uniformity in an unbounded prescribed p: count $V_t$ by lcm **before** BV weighting. At a shared r prove disjointness; at a shared d-prime require the extra congruence on the a's. Recheck which sign gives a root at the twist, especially $p=\ell$ omitted. |
| B | A's **two-sign** estimate at $n_0=ps^2$, not a prime-sample asymptotic for $n_0$; CRT and fixed moments in s. | The lower bound for $\Lambda$ is only at the sampled prime digits. Check $\ell^2$ precision in (7), the conditional collision bound, and the order “choose moment, then shrink $\delta$”. |
| C | [Lemma Q](../../Z68_PC2.md) at $(q^a,q^a)$ as well as $(1,q^j)$, reciprocity, Dirichlet, BV/BT, block sieve, Mertens. Independent of B. §5.2 additionally uses A, Linnik and quadratic ideal counting. | In §5.1 charge common-tail words **before** opening factors; check the absolute ratio in sieve estimate 2 and the exponent $5+4\lambda$. For §5.2 separately audit the level $s^2h$ and the three affine M cases, including vanishing determinants and the nonsquare Pell multiplicity. |
| D | Linear branch: (1), (5)–(6) and only the prime-to-unit **first** moment of §3.2; the elementary centering/period argument of §4. Square branch additionally needs both signs as in B, not B's final exceptional count. Adaptive q uses PNT/CRT. No C, E–I. | Expand the growing moment with bounded individual periods, not the common one; check $kL$, $kM_*/m^2$ and $k/m$. Fixed-g endpoint uses constant W **only on the linear branch**. Check (4) and the exact last-prime valuation for *full* gcd, not just g times a square. Squarefreeness of a is used separately in (6). |
| E | C's initial digits and block proof, not its sparse-list conclusion; BV/BT, PV/SW and Shiu in (13)–(15), fixed-AP Mertens in (12). §8.4 modifies A's moments; Linnik and Dirichlet for planting. | In (11) the t-root merges with $R=0$; (12) must restore $V_t$ with an **absolute** comparison. Check fixed-data versus absolute constants, the prime-q restriction in (13), and the reverse-order a sum for constant W in (17). For §8.5 absorb both new primes in the fixed part only for sieving, not when defining the forbidden set. |
| F | C's initial digits, BV/BT, Mertens and the block argument of §§8.1–2 with empty remaining family suffice for the basic exclusions. Joint assertion uses E including (12); band abundance uses PNT, multiplicative large sieve and Linnik. | Verify (19) after the simultaneous extra sieves: primality through z, not $z_i$, and largest **group product** removed. Check the three-digit implication for a prime of the full gcd on each face. Check that §8.5 planting occurs only above Y and is a unit on all earlier moving sides. |
| G | (1); Burgess–Vinogradov, class number bounds and genus theory for discriminant $-4q$ including conductor 2, reduction, Weil–Estermann, lower fundamental lemma and Mertens. No A–F statistical input. | Check available unit genus and count of balanced classes, affine-lattice index, prime-power frequencies in (22) and the $.0042$ versus $.002$ margin. Count multiplicity across **all** classes before excluding large square divisors. Only §10.3's optional twist uses Linnik. |
| H–I | (23), elimination adapted from Liu I §9.3, divisor moments; BT, Mertens, PNT and fixed-dimensional upper sieve. Only the nonvacuity statement uses G. | In H allow partial d unrelated in size to t and exclude rational equality/inversion. In I check $d\mid m$, sieve only off m, the two lengths after fixing m, and the opposite signs on $S_q$ in (31)–(32). |

**Final scope / surviving test (Assessment).** H–I pass F1–F4 as upper exclusions for (23) on primes, not assertions about solubility on squares, numerator eight, composites or restricted prime zeros. They kill the same-x repair suggested in §11, **not** a change to an unrelated level. In particular there is no contradiction with D: its successful offsets are not required to have G's structure. The unthinned bank inside A's smaller-gcd range remains the more credible next test here. Retain the linear divisibility $ga\mid x$ and try a fresh actual $R\mid x/(ga)$ with $4ga^2R^2=-1\bmod t$ outright, without demanding a large partial match at a different *available* label. In A the old $4g(a\ell)^2$ need not be available in (23), so H does not rule this out. E excludes single-prime replacements at critical order only; for larger least nonresidues the full problem still needs a mechanism outside these tested scales. No argument here forces the last tied divisibility at a prescribed prime. ES remains open.
