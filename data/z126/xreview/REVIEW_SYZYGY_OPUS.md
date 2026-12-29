# Hostile cross-model review: z126 SYZYGY (`notes/z126/SYZYGY.md`, `scripts/z126_syzygy.py` at `134c727ee`)

Reviewer: Claude Opus (Pi side agent z126-rsyzygy). Author: Astra. This is an internal review, not an external referee report.
Object: `git show 134c727ee:notes/z126/SYZYGY.md`, together with `git diff c284767f2..134c727ee` (the note plus one script; no data files).

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in the isolation theorem (§§3–9), the §2 joint rigidity,
the §10 escape or the §1 illustrations. All the fixes are about presentation and scope. One of them (F2) makes explicit a hypothesis
that the §2 proof uses without stating it, and §2 fails without it. Nothing here is a CLAIMED proof of ES, and nothing needs an alert.
Triage: **BARRIER-SCOPED**, as proposed. STATUS delta: none (agreed). Candidate for one FRONTIER §6 line; §2 (3) could become a
§7 tool line.

## 1. Coverage (what was and was not checked)

Checked by hand, line by line:
* §1: the definitions, table (1), (1a), and the converse/reduction argument for (1), including $(hx+y,xy)=1$ and $d=(N/xy)(hx+y)/m$.
* §2: $0<A,B<k$; the identities for $L,J$; $4\alpha\beta=S(kL+1)$; $p=L+4J$; the gcd chain behind (2); $(\alpha,\beta,J)\mid S$.
  Also the $J<0$ and $J=0$ arguments, (3), and the bound $\alpha\beta\ll D^3L^3$. The last one is right: expand $F^2\alpha\beta=(X_1+DL)(X_2+DL)$ and
  use $X_1+X_2\le X_1X_2+1$, $F\ge1$, $S\le D$; then $p\ll D^5$. Finally the 11-example and the Burgess and GRH corollaries.
* §3: every congruence. That covers $k,b$ integral, $b$ odd, $k\equiv3\bmod 8$, $k\equiv0\bmod3$, $kE=8au+1$, $kL=16ab-1$, $k=u+2b$, the ceilings,
  $A=2a,B=2b$, (5), and both signs via reciprocity ($\chi_p(a)=(-36/a)=-1$, $\chi_p(\mu)=(\mu/E)=(-2/E)=1$).
* §4: the parameter bookkeeping (see §2 below). The argument structure was checked, not the cited theorems.
* §5: the derivation of (6), by full digit enumeration. The only solutions with $h\ge1$ and all digits in $\{-1,0,1\}$ are
  $(e,m,n,j)=(1,1,-1,0)$ and $(-1,0,1,1)$, both with $h=2$. The spurious $h=8,32,128$ candidates need $e=\pm2,\pm3$, which are not allowed.
  Also checked: the non-constant $b$-digit deletion count and the $b$-squarefree and banned-prime losses.
* §6: units at $ub$, at $3,5,7$ and at $f$; oddness of all four parts of (7); $\star$ from $f$; the dimension-4 sieve count (8).
  The digit-elimination counts, for both net $p$-exponent $\neq0$ and $=0$ (the marked-prime harmonic sum). The $pC_m$ static-side argument.
  The $pX_E$ test: $s\equiv-2ap\bmod E$ and $a\equiv-36/5\bmod E$ force $e'=0$, and the only admissible case is $h=2$, $y/x=s/(pa)$, which is row 1.
  I checked $vE=s+2ap$ by hand and numerically.
* §7: (9) with all three orientations; every nonzero-dividend sign and size case in both orders; the equality cases at $X_W$, $C_W$ and $C=uT$.
  These include $(b,C_W)=1$ via $L-1$, $(l,u)\mid|2-j|$, and the $j=2$ recovery of row 2. Also the $Y_W$ bounds $g^2n^3\ll PZ^{11}$, $Q\neq0$ and
  the nonzero right side of (10).
* §8: the omit-$p$ case, the $Gy\ge m/2$ case, (11), $nk-4jFau\ne0$, $D\ll auH^3$, the discriminant and its vanishing only at $j=2$, $n=E$,
  and the squarefree recovery $D=\mu$, $y=s$, $x=v$ (row 1). The rule "$us,v<p/2$ admit only $j=1$". The $puv$, $j\ge2$ case.
* §9.1–9.3: every unit test at $u$, $b$ and $f$; the elimination with the positive multiple of size $O(H\max U^4)$ and its loss
  $H(H/E)^{1/4}$; at $W$ and $m_2$ the zero-dividend cases ($b\mid j-1$, $u\mid j-2$, $u\mid 2E+j$) and the mod-4 obstructions $lj\equiv2\bmod 4$;
  at $m_1$ the $e=1$ case ($kE$ not a square) and the $e=2$ case ($2n=jE$ forces $j=2$); the $D''$ leading-coefficient contradiction.
* §10: (12), the cost-$(2E-4)$ path 2 → $2E-4$ → 2 → 1, and the use of $f$ at the end.
* §11: the refit algebra ($k'=(p+L+E'+W')/(4S)$, $4u'v'=pk'+1$, $J$ unchanged, $\alpha'=(E'+L)/4$).

Checked symbolically (sympy; the scratch is in a `mktemp -d` directory and not committed):
* both identities of (10) under $4gxy=pm+1$, $c_1x+c_2y=nm$, $m=(lp+1)/u$;
* both §9.2 identities;
* the §8 discriminant $=16au\,n\,[EFj+n((2-j)^2au-j)]$, which is nonzero for $j\neq2$;
* the §9.3 ($e=2$) discriminant $=16au\,n\,(jE-2n)$.

All of these give 0 or the stated form.

Checked numerically (each run under `ulimit -v ≤ 3 GB`, in one process, in under 4 minutes):
1. **§2 on every negative opposite pair.**
   * With $p\equiv1\pmod{24}$, $p<40000$ (2,388,042 pairs with $u\le v$, 1,026,455 of them with $J<0$) there are **no** violations of:
     $0<A,B<k$; the $L$/$J$/$\alpha\beta$ identities; $r,r'$ from (2) equal to the actual reduced numerators; $J\neq0$; $J<0\Rightarrow S\le3,\ 2D>p$;
     $z\in\mathbb Z$, $zL<4D$; both factors of (3) positive and (3) exact; $p=L+4z\alpha\beta/D$. The largest $p/D^5$ is 73, at $p=73$ ($D=1$).
   * With $p\equiv1\pmod4$ only ($p<6000$), $J=0$ **does** occur: 28 pairs, e.g. $p=37,u=8$ ($v=22,k=19,s=2,t=1,A=16=us$) and $p=181,u=35$. See F2.
   * 11-example: $p=152041$ gives $s=1,t=3,A=1$ and both signs $-1$.
2. **§3 construction instance** with $a=107$ ($\equiv3\bmod8$, $\equiv2\bmod105$). This gives $E=571$, $L=285$, and the least prime $\mu>E^2$ in the class
   with $b$ prime: $\mu=361411$, $b=9650813$, $k=57972603$. Then $f=$ the next prime $\equiv3\bmod4$ above $4k$, and $p=529129604642022052975088161\equiv1\bmod840$.
   Every algebraic claim of §§3, 6 and 10 holds:
   * (4), (5), $A=2a$, $B=2b$, the ceilings, both signs, $\chi_p(\mu)=+1$;
   * the five levels, with $m_1,m_2$ exactly as in §9, and $vE=s+2ap$;
   * the part-structure of (7), the units at $ub$, at $3,5,7$ and at $f$, $(b,C_W)=1$ and $\star$;
   * the §10 rows.

   Here $H=\lfloor a^{1/10}\rfloor=1$, so this tests only the algebra, not isolation.
3. **§1 replay.** The committed script (`ulimit -v 500000`) passes in 0.1 s. Independently, my own neighbourhood engine (sympy `factorint`, its own
   split enumeration and (1a) candidates, and a check that each candidate's level really is $m$) gives:
   * 7681 at cap 2: three cost-2 neighbours, as stated;
   * 180289 at cap 9: **no** neighbours;
   * 180289 at cap 10: exactly one, of cost 10.

   So "10 is the exact least escape ceiling" is confirmed by two engines.
4. **Toys** (not the theorem). I relaxed the construction: small $\mu$, $p\equiv1\bmod8$, no $f$, no sieved tails. With $a\in\{19,43,59,83\}$ and
   $p\sim10^{10}$–$10^{13}$, there are often paid (cost-1) neighbours already at cap 1. This is consistent with the note's "no practical onset". The
   rough-tail sieving of §6 is doing real work, and toys at feasible sizes cannot test isolation.

**Not checked:**
* the cited analytic theorems themselves: the statement of Montgomery's zero-density estimate, BV with smooth weights and a divisor weight,
  the fundamental lemma constants, and the z79 twist-pruning reference;
* the real-quadratic norm counting beyond its standard shape;
* any numerical isolation test of an actual §3–6 prime with $H\ge2$. This is infeasible: it needs $a\ge2^{10}$, $\mu>E^2$, and factorisations of about 80-digit
  inventories;
* the cited notes (other than WILD2 §7, used for definitions);
* priority.

## 2. Parameter audit (§4 choices)

Take $\eta<10^{-3}$, $\lambda=\eta/10$, $\delta=\lambda/10^5$, $\theta\le\delta/1000$, $M=P^\theta$, $a\asymp M^\lambda$, $\mu\asymp M$ and $H=\lfloor a^{1/10}\rfloor$.
Every inequality the proof needs holds, with room:
* **Banned primes.** The count is $\ll(Q^2U)^{3\delta}\log^{10}=M^{138\delta+o(1)}\ll M^{\lambda/10}$.
* **Progression error.** $P^{1-\delta}M^{30}\le P^{1-0.97\delta}\ll PM^{-20}$, which needs $\delta\ge50\theta$ (true).
* **Conductor.** $840Vd\le M^7$ ($V\asymp M^{5+5\lambda}$), which is below $M^8$.
* **§5 losses.** $M^{1-\eta}$, $\sqrt{aM}$, $M^{1-\eta+\lambda/10}$ and $H(aM)^{2/3+o(1)}$ are each $\ll M^{1-\lambda-o(1)}$.
* **Sizes.** $H^5\ll E$, $L^2,E^2<M^\eta$ and $E^2H<\mu$.
* **§6/§9 losses.** $H M^{-\eta}$, $H/E\approx M^{-0.9\lambda}$ and $H(H/E)^{1/4}\approx a^{-1/8}$ are power savings, so they beat $\log^5P$ and $M^{o(1)}$.
* **§7.** $Z^{30}=P^{90\theta}<P^{0.01}$.
* **Moduli.** $840Vv_0m<P$.
* **Final count.** $c=\theta\lambda/12$ gives $p^c\le H$. The count $P^{1-6\theta-o(1)}\ge P^{1-\epsilon}$ holds since $6\theta\le0.6\epsilon$.

## 3. Required fixes (by location)

* **F1 (§0 Result).** The sentence is overloaded and partly undefined ("complementary numerator", "least-lift" without a pointer). Split it.
  First the theorem: for each $\epsilon$, $\ge P^{1-\epsilon}$ primes $p\equiv1\bmod840$ with $\star$ have a pair of cost-2 owner rows (5), and that pair is a
  whole component of the cost-$\le p^{c(\epsilon)}$ row graph under shared-denominator and shared-level adjacency. Then §10's upper bound $2E-4$ on the escape ceiling.
  Then §2 as a separate lemma.
* **F2 (§2, $J=0$ case; also "Fix a hard prime").** The proof uses $\chi_p(s)=1$ for $s\le3$, i.e. $\chi_p(2)=\chi_p(3)=1$. That holds for
  $p\equiv1\pmod{24}$, but the text only says "hard prime". It is false in general: for $p=37,u=8$ (and 27 more pairs below 6000 with $p\equiv5\bmod8$),
  $J=0$ occurs. State the hypothesis $p\equiv1\pmod{24}$ (or "hard ⇒ 1 mod 24") explicitly at the rigidity claim. My replay confirms the claim
  under that hypothesis.
* **F3 (§4/§5/§6, sieve levels).** §4 fixes $\eta$ for "level $U^{1/8}$, cutoff $U^\eta$". §5 uses level $M^{1/8}$ with $U=M$. §6 sieves $p\in(P,2P]$ at level
  $M=P^\theta$ with cutoff $M^\eta$, so $s=1/\eta$, which is a different $U$-scaling. Both are fine, but state the level and cutoff for each application.
* **F4 (§6).** "$(m,V)=1$": at $m=k$ one has $3\mid k$ and $3\mid840$, so the CRT modulus is $\operatorname{lcm}(840V v_0,m)$ (a factor of at most 3).
  Note this; it is harmless.
* **F5 (§0 Label/Review).** The §1 numbers are exact finite computations, so the label should be CERTIFIED (one engine, now independently replayed here),
  not EVIDENCE. Update the Review line to this file.
* **F6 (notation, §§5–9).** Several letters change meaning:
  * the digit letter $m$ on $\mu$ (§5, and $m_0$ in §6) collides with the level $m$;
  * $D,F,z$ mean different things in §2 and in §§6–9;
  * $B$ is both the BV log saving and $kt-u$;
  * $M$ and $M_0$.

  Rename them, or add one sentence of scoping per section. Also, in §4 the banned count carries an extra $\log$ factor (primes per conductor), which is absorbed. Say so.

Optional:
* add the §9.1 remark that $D,D''$ are deliberately *not* sieved, since the argument is for arbitrary integers $x,y,d$;
* cite where "hard" is defined;
* give the $a=107$ instance as an algebraic replay in the script.

## 4. Debate and assessment of scope

* **Genuine content.** The point is not that some pair is expensive (WILD2 already has that). It is that the **whole** row graph at cost $\le p^c$ is
  exhausted: all five denominators, all five levels, every numerator up to $H$, and refactorisations at the moving levels $W,m_1,m_2$. The real
  burden is the moving-level arguments (§§7–9: nonzero dividends, the Pell/norm counts and the leading-coefficient contradictions), and they hold.
  The "digit" elimination is a clean way to reduce growing-dimensional divisor tests to two-variable congruences with harmonic losses.
* **Scope is honest.** It is a trap for **constructed** starts, not for a global minimiser of $rr'$ or $st$. The trap is power-small: the window is
  $(a^{1/10},\,2E-4]$ with $E\asymp P^{\theta\lambda}$, so a method that allows bounded-power uphill moves escapes, and §10 says so. It says nothing
  about ES, either way. The F-screens are adequate. F2 (C-even) is right that all paid slots are odd.
* **Weakest links.**
  1. The analytic input of §4 is a pruned zero-density substitute for uniform PNT in moduli $P^{5\theta}$. It is correct in outline, but rests on
     z79's precise statement, which I did not re-read.
  2. §6's "boundedly many prime factors" depends on the constant $1/(\theta\eta)$ being fixed. That is fine, but it makes the $(\log P)^{O(1)}$ factors
     huge-exponent; they are still beaten by the power savings.

  Neither is a gap.
* **Is it worth a FRONTIER line?** Yes, one line in §6, merged with the WILD2/MINIMUM owner-descent entries. "Bounded-cost owner-graph descent
  cannot be pointwise: ≥ $P^{1-\epsilon}$ ★ primes have an isolated cost-2 opposite-owner pair through cost $p^{c}$ (SYZYGY)". The §2 rigidity (3),
  with its finite list for bounded joint prices, is a reusable tool for any minimiser argument; consider a §7 pointer.
