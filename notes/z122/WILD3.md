# WILD3 — the cost of clearing a single dyadic denominator

## §0

```
Result: At every sufficiently large hard prime p, many anchors support both types of signed dyadic triples (rel. §3 inputs); at all but O(p^{19/24+o(1)}) prime anchors q≡3 mod 8 in (P,2P], P=p^{5/6}, clearing by a reduced nonresonant path with net odd costs ≤p^{1/20} requires ≥exp(c log²p) bits and a consecutive three-slot rotation of length ≥c log p.
Label: PROVED (escape theorem and §2 unconditional, elementary; §3 supply rel. Lean-checked Dedekind ERH (notes/z99/LIT_UPDATE.md §1, unrefereed), effective Chebotarev, GRH prime ideal theorem, Brun–Titchmarsh, PNT; least nonresidue choice via Ankeny rel. Lean-checked Dirichlet GRH (notes/z84/LIT_SCOUT.md §2, unrefereed)).
Scope: Includes all pure paths and net cost-bounded ℓ-unit paths from ℓ-tagged starts, with no step limit. A necessary excursion only, not an obstruction to ES, to arbitrary flips, or to the existence of even these paths. No proof of ES.
Review: cross-model Opus (50a3dc58f:data/z122/xreview/REVIEW_WILD3_OPUS.md, ACCEPT-WITH-FIXES on 826f00551; §§1–2,4–6 by hand, §3 structure and exponent bookkeeping only, not analytic inputs; independent finite checks incl. 3361; corrections below not re-reviewed).
Triage: BARRIER-SCOPED
STATUS delta: none
```

[Opus review](../../data/z122/xreview/REVIEW_WILD3_OPUS.md) R1–R6 applied. The optional §2 exponent reduction is not used; see the count there.

### The attempted construction

Keep $p$ fixed, prime $1\bmod 8$, and allow positive $X,Y,Z\in\mathbb Z[1/2]$ satisfying
\[
        1/X+1/Y+1/Z=4/p.                                      \tag{1}
\]
All three integral is the target. Instead of the canonical $p/2,p,p$ (wrong sign), or the one-odd $2/p$ donors of [z107 POTENTIAL §§1–3](../z107/POTENTIAL.md) (debt exactly one after halving), buy the missing sign **and** use every split of the actual anchor. Only one denominator need be nonintegral. There are infinitely many legal moves from each state: hold $X$ fixed, replace $Y/Z$ by $tY/Z$ preserving the sum and (1). For example take $t=2^k$ for any multiple $k$ of the order of 2 modulo the odd numerator of $4/p-1/X$ (modulus 1 imposes nothing). The hope was to vary these exponents without bound, even transferring odd factors along the way, and bring all three coordinates above the dyadic boundary.

Write $h(a/b)=\log_2\max(|a|,b)$ in lowest terms, $b>0$. Say a multiplier $t=2^k s$ with $s$ odd-over-odd has **odd cost** $h(s)$. Pure moves have cost zero. At a step fixing $Y$ after a step fixing $X$, put $L=4XY/(pZ)$ in the current state. Call the step **resonant** if
\[
        t^u=L^v,\qquad 1\le u\le8,\qquad 0\ne v\in 2\mathbb Z . \tag{2}
\]
Either orientation of the multiplier gives the same test. For a first step away from a supplied anchor $X$, use $X$ as preceding pivot. Count steps after combining consecutive changes at the same pivot into one and deleting identities. The cost and resonance tests are on these net multipliers; they do not bound how many times one can resplit a single pair. Coordinates can be tracked through permutations.

**Escape theorem.** Set $P=p^{5/6}$, $J=p^{1/16}$, $B=p^{1/20}$. For every sufficiently large $p$ as above, all but $O(p^{19/24+o(1)})$ of the primes $P<q\le 2P$, $q\equiv3\pmod 8$, have this property. Start from **any** dyadic triple at $X=(p+q)/4$. Allow even a free arbitrary resplit at $X$ before leaving. If the remaining reduced path reaches an integral triple, with odd costs $\le B$ and no resonance, then:

* some coordinate at some state of the path, possibly the start $T_0$ after any free resplit, has $h\ge \exp(c(\log p)^2)$;
* the pivot list contains $\ge c\log p$ consecutive letters cycling through the three coordinates in one order.

Here $c>0$ is an absolute constant. The bound is on **bit length**, not absolute size. For the starts (3)–(4) with $|j|<q$ at $T_0$, the excursion is forced **strictly after** the start, which has only $O(P)$ bits. There is no restriction to monotone paths.

Nonresonance is an **assumption**. For the §3 starts with $U,V>1$ it is automatic at the first changed pivot (§4), not guaranteed later by that argument. It is automatic throughout for cost-$\le B$ paths from a tagged $T_0$ whose multipliers are units at the tag prime $\ell$ (§1). The conclusions cover **all pure paths**: from tagged starts this is the unit case, and from untagged starts no pure path reaches an integral triple.

## 1. What needs paying at one anchor

For odd $X=(p+q)/4$ with $p\nmid X$, use positive integers $U,V,d$ and $\epsilon\in\{0,1\}$ with
\[
 X=dUV,\quad (U,V)=1,\quad
 C=(p^\epsilon U 2^j+V)/q\in\mathbb Z[1/2],\quad j\in\mathbb Z. \tag{3}
\]
Then the partners are
\[
               Y=pdUC,\qquad Z=p^{1-\epsilon}dVC2^{-j} .          \tag{4}
\]
This is exhaustive up to orientation. Indeed, for a pair of dyadic denominators with reciprocal sum $m/D$ in lowest terms, the ratio $2^j a/b$ with $a,b$ odd and coprime requires $ab\mid D$ and $2^ja+b\equiv0$ modulo the odd part of $m$, and these suffice. Substitute $Y=D(2^ja+b)/(mb)$, $Z=D(2^ja+b)/(m2^ja)$; the odd parts of $a,b$ have no cancellation against $2^ja+b$. Here $m=q,D=pX$; put the possible $p$ in $a$. For $j\ne0$, one denominator in (4) is odd integral and the other has exact dyadic debt $|j|$. At $j=0$ we have ordinary Type II for $\epsilon=0$ and Type I for $\epsilon=1$ (in this last case $p\nmid C$). Already at $j=0$, a second halving is impossible since $X$ is odd.

For $q$ prime $3\bmod8$ with 2 primitive and $\chi=(\cdot/p)$, every split has a unique allowed $j\bmod q-1$. Its parity is given by
\[
 (-1)^j=\left(\frac{-V/(p^\epsilon U)}q\right)
       =-\chi(q)^{1+\epsilon}\chi(d).                          \tag{5}
\]
Indeed $(a/q)=\chi(a)$ for every odd $a\mid X$ by reciprocity and $p\equiv-q\bmod a$; $\chi(X)=\chi(q)$. Thus **even** debt buys the negative sign $\chi(UV)=-1$ in II or $\chi(d)=-1$ in I. This is the actual sign required at zero, not just a count of many unsigned partners. For the latter sign when $j=0$ in I one can also use $V\equiv-pU\bmod q$. At any state (3),
\[
       XYZ/p=p^{1-\epsilon}d\,(X C)^2 2^{-j}.                  \tag{6}
\]
In particular at even debt the left side has odd valuation at some odd prime (use $p$ in II or a prime from $d$ in I).

**Why unrestricted dyadic flips are different.** Every flip multiplies $XYZ/p$ by $t$ times a rational square. An odd valuation tag at $\ell$ persists for $\ell$-unit multipliers. Each $L$ in (2) differs from $XYZ/p$ by a square, so the tag makes resonance impossible. Pure flips preserve the odd squareclass, including when there was no tag. But any ordinary solution has a tag: apply (3) at its least denominator $X\in(p/4,3p/4]$, now allowing $X$ even and $q=4X-p$ composite. In the **integer** pair formula absorb any powers of two into the coprime $a,b$, so (3)–(4) hold at $j=0$ with $U,V,d$ not necessarily odd. Reciprocity with Jacobi symbols still gives $(a/q)=\chi(a)$ for $a\mid X$ (if $2\mid X$ then $q\equiv7\bmod8$). Thus $\epsilon=1$ forces $\chi(d)=-1$ as before; in II use $p$. This also proves the pure-path clause for untagged starts, vacuously. Compare [z84 EGYPT_DESCENT §§1–2](../z84/EGYPT_DESCENT.md) for ordinary signs and two-term splits; no novelty claimed for those.

## 2. Making the initial gap hold for *all* splits

Declare bad any $q$ admitting (3) with $|j|\le J$. For $d\le p^{1/3}$ choose the smaller of $U,V$, at most $\sqrt{p/d}$. If it is $U$ then
\[
        q\mid 4d p^\epsilon U^2 2^j+p;
\]
if it is $V$ then $q\mid p^{1+\epsilon}2^j+4d V^2$. Both follow by multiplication from (3); negative powers are cleared. This gives $O(p^{2/3})$ choices before $j$ and the constant number of flags. For $d>p^{1/3}$ instead take **both** $U,V$: $UV\le p^{2/3}$, giving $O(p^{2/3}\log p)$ choices, and use the numerator in (3) itself. Each nonzero integer so obtained has $O(\log p+J)$ bits. Hence even counting all its prime factors gives at most $p^{2/3+2/16+o(1)}=p^{19/24+o(1)}$ bad primes. Counting only prime factors above $P$ saves a logarithm, not a power: there are $O(J)$ exponents $j$, **each** costing up to $O(1+J/\log P)$ such factors per choice. No sign hypothesis here. This estimate is at one $p$, not an average over denominators of ES.

## 3. Supply at every hard prime

**Relative to the prime inputs below.** Take $p$ sufficiently large in a Mordell hard class. Let $d=1$ or $d$ be **any** prime in $[11,(\log p)^3]$ with $\chi(d)=-1$; in particular one can take the least nonresidue by Ankeny under [Dirichlet GRH](../z84/LIT_SCOUT.md). Beyond $p\equiv1\bmod8$, the hard classes are used here only to ensure that this least nonresidue is at least 11. For each such choice there are $\gg P/(d^2\log P)$ nonbad $q$ with 2 primitive, $q\equiv3\bmod8$,
\[
      \chi(q)=-\chi(d),\qquad 15d\mid X,\qquad (d,X/d)=1 .      \tag{7}
\]
At **every** coprime split $UV=X/d$ they give even-debt II starts; if $d>1$ they simultaneously give even-debt I starts at the *same* anchor and split, by (5). Use the representative $|j|<q$ for $O(P)$ bits. Neither type has zero debt here. The starts are not first obtained by moving out from an ES solution.

Here are the uniformity details. Use Dedekind ERH as in [z99 LIT_UPDATE §1](../z99/LIT_UPDATE.md) (reported Lean checks; unrefereed), Lagarias–Odlyzko effective Chebotarev, the GRH prime ideal theorem, Brun–Titchmarsh and PNT. This is the Hooley argument as in [z111 MIRROR §16](../z111/MIRROR.md), but with small varying auxiliary modulus. Prescribe one reduced class modulo $M=120d^2$ by $q\equiv3\bmod8$, $q\equiv-p\bmod15$ and, for $d>1$, $q\equiv-p+d\bmod d^2$. Together with the sign at $p$ the density is $1/(2\varphi(M))$ in $\mathbb Q(\zeta_M,\sqrt p)$; the fields are disjoint by ramification. The 2-test already holds. For odd primes $r\le(\log P)^{10}$ discard splitting completely in $K_r=\mathbb Q(\zeta_r,2^{1/r})$. The fraction of the allowed Frobenius elements discarded by this individual condition is at most $1/r$ if $r\mid M$, and $1/(r(r-1))$ otherwise. Indeed the action on $\zeta_r$ is prescribed or independently uniform (also $r\ne p$), and over the resulting abelian field the radical has degree $r$: the real root generates a nonnormal extension of prime degree over $\mathbb Q$. These losses sum to at most $1/3+1/5+1/11+1/6<1$, using the telescoping tail from 7. The Chebotarev errors summed here are $O(\sqrt P(\log P)^{O(1)})$: degree and log discriminant of each compositum are polylogarithmic in $P$ by the cyclotomic, quadratic and binomial discriminants in the tower, and $\log p\asymp\log P$. This leaves a constant fraction of the progression's main term.

From that cutoff to $\sqrt P/\log^{14}P$ use the unrestricted split-prime count $\ll P/(r(r-1)\log P)+\sqrt P\log^2 P$ from the prime ideal theorem in $K_r$, dividing by the degree (the log discriminant per degree is $O(\log r)$). The sum is $O(P/\log^{11}P)$. Up to $\sqrt P\log^{10}P$ next use Brun–Titchmarsh with **both** the class mod $M$ and $1\bmod r$; $r\nmid M$, and $Mr<P^{.6}$ eventually. The sum costs $O(P\log\log P/(\varphi(M)\log^2 P))$ by partial summation over the primes in that band. Above it, $q$ divides $2^i-1$ for some $1\le i\le 2\sqrt P/\log^{10}P$, costing $O(P/\log^{20}P)$ by the log of the product. This proves (7) after §2, since $d^2\le(\log p)^6$.

## 4. A price law for two different successive pivots

Let $M_X=4X/p-1$, etc. A direct consequence of (1) is
\[
        M_X M_Y=1+L,\qquad L=4XY/(pZ).                          \tag{8}
\]
For a next change at $Y$ of multiplier $t$, the odd numerator of $4/p-1/Y$ divides $1-t$ in the unit sense, by the pair formula of §1 applied twice. Since $4/p-1/Y=4M_Y/[p(1+M_Y)]$, this loses at most a factor $p$ from the odd numerator of $M_Y$. By (8) there is therefore an odd modulus $m$ with
\[
     -L\equiv t\equiv1\pmod m,\qquad
     \log_2 m\ge |v_2(L)|-h(M_X)-\log_2 p .                    \tag{9}
\]
Indeed the odd numerator of $1+L$ has at least $|v_2(L)|$ bits on a logarithmic scale when $v_2(L)\ne0$: it is $2^a u+v$ or $u+2^a v$ for positive coprime odds $u,v$, $a=|v_2(L)|$. Dividing by $M_X$ loses at most its numerator; then take the surviving divisor, allowing the loss $p$. For $a=0$ the lower bound is trivial.

Write $h_o(L)=h(2^{-v_2(L)} L)$. Suppose $a=|v_2(L)|\ge100(1+B+h_o(L)+h(M_X)+\log_2 p)$. If $t\ne1$, $h_o(t)\le B$, then either (2) holds or
\[
        |v_2(t)|\gg a^2/(1+h_o(L)).                             \tag{10}
\]
In fact put $n=v_2(t),\ b=v_2(L)$. By pigeonholing multiples mod $a$ choose $1\le u\le8$ and integral $v$ with $|un-vb|\le a/8$. The rational $t^u(-L)^{-v}$ is 1 mod $m$ and has height at most
\[
        a/8+8B+(8|n|/a+1)h_o(L).
\]
If $|n|<a^2/[128(1+h_o(L))]$ this is less than $\log_2 m-1$ by (9), forcing equality over $\mathbb Q$. Positivity makes $v$ even, and $v=0$ would force $t=1$.

**The short-index exception is concrete.** In the §3 starts take $U,V>1$ (possible by $15\mid X/d$). Even with arbitrary odd cost the *first* changed pivot away from $X$ cannot be resonant. For pivot $Y$, $L=4d p^{\epsilon-1}U^2 2^j$; for pivot $Z$ it is $4d p^{-1-\epsilon} V^2 2^{-j}$. In II both have valuation $-1$ at $p$. In I both have valuation $1$ at $d$, since §3 takes $d$ prime with $v_d(X)=1$ and hence $d\nmid UV$. At this prime $\ell$, (2) gives $u v_\ell(t)=\pm v$, so $u\mid v$. Positivity now gives $t=L^r$ with $r=v/u$ a nonzero integer; (9) makes $r$ even, since $m>2$. At any prime $l\mid U$ the original $X/Z$ has valuation $v_l(U)$ since $C$ is an $l$-unit. Any replacement must have absolute valuation at most $v_l(U)$, by the pair formula at $Y$ (the residual has denominator valuation $v_l(Y)=v_l(U)$). Multiplication by $L^{\pm r}$ violates this. At $Z$ use $l\mid V$ and $X/Y$ instead. This argument need not persist through a change of the odd parts.

## 5. Iteration with no a priori length bound

Start the list with pivot $X$ at index 0 and state $T_0$ of (3)–(4) after any free resplit. At index $i\ge1$ pivot at a different slot from the preceding one with multiplier $t_i$, ending at $T_i$. Put
\[
  K_0=|j|,\quad K_i=|v_2(t_i)|,\quad
  H_i=1+B+\log_2 p+\sum_{W\in T_i} h(W),\quad H_{-1}=1+B+\log_2 p,
  \qquad r_i=K_i/H_{i-1} .
\]
Implicit constants here are absolute. We have $H_i\ll H_{i-1}+K_i$ including at 0. For a change keeping $X$, sending $Y/Z$ to $tY/Z$, the new denominators are $Y(Z+tY)/(Y+Z)$ and $Z(Z+tY)/(t(Y+Z))$, proving the estimate by rational height arithmetic. Also $H_i\gg K_i$ when $r_i$ is large, by taking the height of the quotient of the new and old ratios (at 0 use the debt itself).

Fix a sufficiently large absolute threshold $R_0$ for the large-ratio estimates, including $H_i\ge c_0 K_i$ for some absolute $c_0>0$ when $r_i\ge R_0$. Suppose $r_i\ge R_0$ and another pivot is taken. In (8) use the slots of pivots $i,i+1$ at $T_i$. The factor $M_X$ of pivot $i$ has height $O(H_{i-1})$. The new $L$ is the old $L$ times $t_i^{\pm1}$, so $a=K_i+O(H_{i-1})$, $h_o(L)\ll H_{i-1}$; at 0 use the explicit two formulas at the end of §4. Hence (10) gives, in the nonresonant case,
\[
        K_{i+1}\gg K_i^2/H_{i-1},\qquad r_{i+1}\ge c_1 r_i .     \tag{11}
\]
If pivot $i+1$ equals pivot $i-1$ (a **bounce**, $i\ge1$), the same unordered pair defines $L$ through **both** preceding moves; only $t_i^{\pm1},t_{i-1}^{\pm1}$ are charged to its odd part. The estimate $a=K_i+O(H_{i-1})$ is unchanged. Only $h_o(L)$ improves, to $O(H_{i-2})$ (at $i=1$ use the launch formulas), giving
\[
        r_{i+1}\ge c_2 r_i r_{i-1} .                             \tag{12}
\]
Here $c_1,c_2>0$ are absolute, and (12) also assumes $r_{i-1}\ge R_0$ so that $H_{i-1}\ge c_0 K_{i-1}$.

Choose $D\ge\max(2,1/c_1,1/c_2)$ fixed so that on large ratios $w_i=\log_D r_i$ satisfies $w_{i+1}\ge w_i-1$ and at bounces $w_{i+1}\ge w_i+w_{i-1}-1$. Start with $w_0\gg\log p$ by §2, so $w_0/2\ge\log_D R_0$ for large $p$. An integral terminal has $H_i=O(H_{-1})$: sort its denominators $x\le y\le z$, then $x\le3p/4$, $y\le2px$, $z\le pxy$ by positive integral remainders. So no state with $r_i\ge D^{w_0/2}$ can be terminal, since $H_i\gg K_i\ge r_i H_{-1}$. In particular the first $n=\lfloor w_0/3\rfloor$ steps must occur with $r_i\ge D^{w_0/2}$. Multiplying $H_i\ge c_0 r_i H_{i-1}$ for $1\le i\le n$ gives
\[
        H_n\ge(c_0 D^{w_0/2})^n H_{-1}\ge\exp(c'(\log p)^2)
\]
for an absolute $c'>0$, using $H_0\ge H_{-1}$. Subtracting $H_{-1}$ and taking the largest of the three coordinate heights proves the bit claim.

There must eventually be a first fall below $w_0/2$. In the preceding $\lfloor w_0/4\rfloor$ transitions **including** that fall there can be no bounce: such a transition would leave $w\ge w_0-1$, too high to fall in the remaining time. Distinct consecutive pivots without bounces cycle through all three slots. This proves the theorem, including for paths with arbitrarily many bounces earlier.

## 6. First step with *unrestricted* multipliers

Take (3) with $j>J$, so $C$ is odd, $Y$ integral and $Z$ has debt $j$. For any resplit keeping either $Y$ or $Z$, other than the unchanged pair up to order, the new ratio of the two changed denominators has
\[
                    |k|\ge j/2-O(\log p),\qquad k=v_2(\text{new ratio}).      \tag{13}
\]
There is no nonresonance or cost hypothesis. In particular at the integral $Y$ the new pair has at least that much debt: the residual $4/p-1/Y$ is odd-over-odd, so if the two valuations differ, the larger is zero.

Indeed let the residual be $m/D$ in lowest terms, discarding powers of 2 from $m,D$ for the odd tests below. By (9) and the formulas at the end of §4, $m\ge 2^{j-O(\log p)}$. Also $D\le2^{j+O(\log p)}$ by (4). In the orientation putting $X$ on top, the old ratio has odd numerator at most $p$ and odd denominator $b_0\ge 2^{j-O(\log p)}$: these ratios are $2^j U/(p^{1-\epsilon}C)$ at $Y$ and $V/(pC)$ at $Z$, already reduced in their odd parts. Write the new ratio as $2^k a/b$ with coprime odds $a\le b$ by choosing the order. This is harmless since both orientations $\rho,\rho^{-1}$ are $-1\bmod m$ and give the same $|k|$. Thus $ab\mid D$ and $2^k a+b=0\bmod m$.

Suppose $|k|<j/2-C_0\log p$ with a sufficiently large absolute $C_0$. Write $k_+=\max(k,0)$ and $k_-=\max(-k,0)$. Then $2^{k_+}a\le2^{k_+}\sqrt D<m/2$, forcing $2^{k_-}b\ge m/2$. Thus $a\le D/b\le p^{O(1)}2^{k_-}$, and $b_0/b=(D/b)/(D/b_0)$ with $D/b_0\le p^{O(1)}$ integral. At $Y$ consider $tL$, and at $Z$ consider $t$, where $t$ is the ratio multiplier. In both cases the number considered is
\[
        2^k\,a\,(D/b)\, F,\qquad h(F)=O(\log p):
\]
at $Y$ it is the new ratio times $4Y/p$, so $F=4Y/(pD)=4p^{\epsilon}dU/(D/b_0)$ by (4); at $Z$ it is the new ratio divided by $V/b_0$, so $F=1/(V(D/b_0))$. Consequently its height is at most $2|k|+O(\log p)$, bounding numerator and denominator separately. But modulo the large divisor $m'$ from (9) it is $-1$ at $Y$ or $1$ at $Z$. Since $\log_2 m'\ge j-O(\log p)$, this forces equality over the rationals. The first is impossible by positivity, the second is the unchanged pair.

## 7. Gap and bridge

A power of two can buy the full sign at polynomial bit cost in both types. The obstacle is clearing that power. At an odd anchor the final demand is $j=0$ in (3), not its parity, and a different last anchor still requires the tied divisor. Nothing above asserts that all anchors have the escape property or that huge excursions cannot come back. In particular **do not** use the supply at nonbad $q$ to infer anything about where the actual integral answers occur: §2 deliberately selects windows with no answer there.

**Specific bridge for another lane.** Try a change of the odd split at the first new pivot, not another two-power order estimate. In (3) with $j>0$, set $m$ equal to the odd reduced numerator of $4/p-1/Y$ and $D$ its reduced denominator. The old $X/Z$ has odd ratio $U/(p^{1-\epsilon}C)$. The free large factor is $C=(p^\epsilon U2^j+V)/q$, coprime to $UV$. At $Y$ the ratio $2^k a/b$ is attainable exactly for coprime odds $ab\mid D$, $2^k a+b=0\bmod m$. Look for **a proper piece of $C$ of bit length comparable to $j$** on a changed side, using the whole progression $j\bmod q-1$ to prescribe its divisibility. Target first $|k|\le3j/4$, not an integral exit: §6 blocks a fixed factor below $1/2$. Equation (9) shows why prescribing small pieces alone with small net odd cost cannot do this at the two-mark starts of §4. Even a successful reduction would require a renewed supply at subsequent pivots; this is a proposed test, not a sufficient hypothesis or a proof.

| Screen | Outcome |
|---|---|
| F1 odd squares | The negative unit Jacobi symbol required by (5) at even debt is absent. This does not preclude mixed or scaled triples. |
| F2 C-even / 8 | The anchor is odd because $q=3\bmod8$. Even debt is not an all-even integral triple; even zero debt there would not allow halving again. No claim for $8/131,8/241$ or the C-even line. |
| F3 composites | The pair orientation uses a single prime $p$, and the sign prescription uses the quadratic field of $p$. No inference at 4545, 105, or the composite zeros. |
| F4 restricted zeros | Neither supply nor escape gives an integral point, even when (★) exists. For a small exact check at 3361 take $q=11$, $X=U=843$, $V=d=1$, $\epsilon=0$, $j=8$, $C=19619$. This positive signed start cannot reach an ordinary point by *any* pure path: see below. No use of success on the 14 (★)-zero primes or of a count at them. |

For the 3361 check, pure flips also preserve $\min(v_l(X),v_l(Y),v_l(Z))$ at each odd $l\ne p$. If the partners have distinct valuations, their ratio valuation and the valuation of their reciprocal sum fix both. If equal, their common valuation must be at least that of the pivot, since the total reciprocal sum is an $l$-unit. At the displayed start the odd gcd away from $p$ is 1, and $XYZ/p$ has odd $p$-valuation. For an ordinary terminal the formula types I and II here mean even and odd $v_p(XYZ/p)$ respectively, by (6) at the least denominator. The odd case has $\epsilon=0$ and so is among the conventional Type II triples ($p$ divides exactly two denominators) in [FRONTIER §4.14](../../FRONTIER.md). The [independent Opus replay §1](../../data/z122/xreview/REVIEW_WILD3_OPUS.md) enumerated 15 ordinary solutions at 3361, exactly two of odd parity: $(841,974690,28266010)$ and $(850,84025,571370)$, of odd gcds 29 and 5 respectively. Their odd squarefree kernels of $XYZ/p$ are $29\cdot3361$ and $5\cdot3361$, not the starting kernel $3361$, so the squareclass invariant alone suffices. This excludes pure paths from this start, not moves with odd factors.
