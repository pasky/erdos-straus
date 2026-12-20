Result: A mixed-sign involution switching Type I and Type II crosses squareclasses and gives odd finite orbits at both 193 and 3361 with the same rule; the global odd count is missing.            Label: PROVED (elementary, §§1–3 examples by substitution)
Scope: A windmill on two kinds of lifted roots at a prime p ≡ 1 (24). All ES solutions occur as stops. No uniform selection of an odd orbit; no ES claim.
Review: none (live RCRTWIND)
Triage: NULL
STATUS delta: none

# CRTWIND — changing the type at the K turn

## 1. The certificate first

Take a prime $p\equiv1\pmod{24}$ and positive integral states
$$
e=(P,x,k,G,W),\quad P\in\{p,1\},\quad R=p/P,\quad xk=P+4G W^2,
\quad x,k\equiv3\pmod4,\quad p\nmid k,\quad (x,P)=1,
$$
$$
G\text{ squarefree},\qquad G\mid M=(p+k)/4\quad\Longleftrightarrow\quad G\mid C=(Rx+1)/4.
$$
Indeed $k C=M+R G W^2$, and $xk$ is coprime to $GW$: for $P=p$ use $(xk,p)=1$. Also $M,C$ are prime to $p$. Thus **exit** means
$$G W\mid M\quad\Longleftrightarrow\quad G W\mid C.$$
This extends `notes/z114/WINDMILL.md` §9.3 (the $P=p$ sheet). We do *not* require $p\nmid x$ on the $P=1$ sheet.

**Lemma 1 (PROVED; cf. `Z62_PARITYF.md` §1).** The exits encode every unordered ES solution exactly twice. For $P=p$ these are the two choices at **K**, the same $k$, in Type II. For $P=1$ these are the two choices at **X**, the same $x$, in Type I. There is no prime-power or height-of-companions test in the stopping criterion.

*Proof.* Write $D=GW^2$; $GW\mid M$ iff $D\mid M^2$. The denominators are
$$
 M,\quad y=p C,\quad z=(pM+P M^2/D)/k.
$$
Indeed $ky-pM=(p^2/P)D$ and $(ky-pM)(kz-pM)=p^2M^2$, equivalent to $4/p=1/M+1/y+1/z$. The first factor is a unit modulo $k$, so the second is $-pM\bmod k$, proving integrality. Conversely a solution has a $p$-free denominator $M$ and a $p$-divisible one $y$ (not all can be multiples of $p$); take $k=4M-p>0$. Then $p\mid ky-pM$, with valuation one if $p\mid z$ and two otherwise. Removing that power gives $D\mid M^2$ and uniquely $G,W$. From $ky-pM=(p^2/P)D$ we obtain $x=(P+4D)/k$, integral with the required congruence, and $C=y/p$. In particular $p\nmid x$ if $P=p$. There are exactly two choices because equal denominators are impossible (`Z62_PARITYF.md` Lemma 1.1). ∎

All exits have $\max e\le B=2p^2$: first choose $M$ least, so $M\le3p/4$. Then $x\le (p+4M^2)/3$, $k\le2p$, $G,W\le M$. For the other choice in Type II use the same bounds; in Type I retain $x$ and replace $k$ by $4z-p=(p^2+4M^2/D)/k\le 13p^2/12$, which again bounds $M,G,W$ as needed.

|Screen|Where the tests bite|
|---|---|
|F1 odd squares|The whole unit space vanishes on replacing $p$ by an odd square $n$ (with $k$ required a unit). For $P=n$, $x\equiv-1\bmod 4G$ gives $(G/x)=1$ by reciprocity and the supplement at 2; but $4GW^2\equiv-n\bmod x$ requires $(G/x)=-1$. For $P=1$, $nx\equiv-1\bmod4G$ gives $(G/x)=(G/n)=1$, again impossible. This does not exclude scaled solutions at squares.|
|F2 $8/131,8/241$|The type switch below uses the **square** 4. With 8 in its place it would require $8(WZ)^2\equiv j^2\bmod k$ with $j$ a unit. Genuine $P=p$ states $(p,x,k,G,W)=(131,135,5,17,2),(241,7,39,1,2)$ at 8 (labels $x\equiv-1,k\equiv-p\bmod8$) fail it modulo 5 and 3 respectively. No even-coefficient restriction.|
|F3 composite zeros|The valuation and two-choice proof uses primality. The unit-row moves alone do not force exits at any input, in particular not Type II at 4545. No conclusion for the 285 composites in `data/z58/screens/`.|
|F4 restricted zeros|Lemma 1 targets **both entire types**, not (★), López, $G=1$ or $\mathfrak G^*$. See `STATUS.md` §1F, `data/z58/screens/README.md`. The panel below includes 193, 2521, 3361 and four (★)-zeros.|

## 2. A ranked CRT turn

**Proposition 2 (PROVED).** There is a free K involution $T$ on these states, retaining $k$ and interchanging $P$ with $R$ and $G$ with
$$H=\operatorname{sf}(M/G),\qquad M=G H j^2.$$
Here $\operatorname{sf}$ takes the squarefree part, and $j$ is positive. In particular $H$ on leaving the $P=p$ sheet is a quadratic nonresidue at $p$ by the F1 computation on the $P=1$ sheet. The class $G$ can genuinely change.

*Construction.* Take the two-root block of $[W]=\{\pm W\}\bmod k$ obtained by optionally changing the sign at the full power of the largest prime divisor of $k$ (as in z114 §9.4). This is one root pair for prime powers and two otherwise. Transfer to the block of
$$[Z]=[j/(2W)]\pmod k.$$
Indeed $4G W^2\equiv-P$, $4G H j^2\equiv p$, hence $4H Z^2\equiv-R\pmod k$. This is an involutive bijection on blocks: $\operatorname{sf}(M/H)=G$ with the same $j$, and the sign flip commutes with inversion. **Match by rank** within the blocks, ordered by least positive representative of the pair. Thus one may have to take *mixed* signs of $2WZ\equiv\pm j$. Of the two resulting residues take the one in the same half of $(0,k)$ as $W\bmod k$.

Take the same ordinal in that positive progression as $W$ had in its own, **after** deleting inadmissible lifts from both. Here simply omit multiples of $p$ on the $P=p$ sheet. Each list is infinite since $p\nmid k$. Recover the other label $x'$ by the state equation. This proves involutivity, and the change of sheet makes $T$ free. ∎

The raw X involution $S$ retains $P,x,G$. Change the largest-prime-power sign modulo $x$; use the **same** half at $P=p$, the **opposite** half at $P=1$. Again preserve ordinal after deletion. For $P=p$ exclude $p\mid W$; for $P=1$ exclude $p\mid k$. In the latter case the replacement $W\mapsto W+h x$ changes $k$ to $k+8GWh+4Gxh^2$, excluding at most two classes of $h\bmod p$ (if $p\mid x$, then $p\nmid W$). Thus the lists are infinite, $S$ squares to the identity and its fixed points are exactly the $P=p$ states with prime-power $x$. These are in odd X rows of z114 Proposition 7 by $(p/x)=-1$; **not** necessarily fixed by that proposition's divisor complement.

**A finite closure (PROVED, not forcing).** Keep the states $\max e\le B$ for which either $e$ is an exit or $\max T e\le B$. Use $S$ when the partner belongs and fix $e$ otherwise. On K use $T$ but split any pair containing an exit into fixed points; a fixed state carries its own exit if present and otherwise the exit $Te$. This gives two involutions and no noncertificate K fixed point. Each exit occurs directly. The box adds **boundary X fixed points**, not known to be even. In fact the total parity is just that of the number of exits with $\max T e>B$, since every other raw K pair is kept entire or discarded entire. Keeping *every* raw K pair meeting the box instead gives automatic **evenness**. An odd orbit inside is a different question from the parity of the full space.

## 3. Complete small windmills

**PROVED by substitution.** Here are orbits in order K,X,K,…; entries $(P,x,k,G,W)$ with the indicated prime denoted by $p$. The first point is X-fixed, the last K-fixed, no box clipping along either orbit.

* $p=193$: $(p,47,119,6,15)\to(1,7,119,13,4)\to(1,7,67,13,3)\to(p,39,67,5,11)\to(p,39,7,5,2)$. The final X turn uses mixed signs at 39. The exit gives $(50,1930,4825)$. The starting squareclass 6 supports **neither** type of exit here (finite enumeration below); $x=47$ exceeds $\sqrt p$.
* $p=3361$: $(p,43,115,11,6)\to(1,11,115,79,2)\to(1,11,2327,79,9)$. The K turn has $j=1$ and $2WZ=24$, $-1$ modulo 5 and $+1$ modulo 23. The exit gives $(1422,2054,31065723)$. The start has $G=C=11$ and $x<\sqrt p$; the old squareclass-preserving walk cannot reach either Type II solution.
* **Even barren orbit**, $p=409$: $(p,11,47,3,3)\to(1,207,47,38,8)\to(1,207,8407,38,107)\to(p,2087,8407,58,275)$. Both ends are X-fixed, no K fixed point. Again $G=C$ at the start. Thus even a start that was also fixed by the z114 Proposition 7 complement need not work.

**EVIDENCE (one implementation).** `scripts/z115_crtwind_switch.py` enumerates solutions via the least $M$ in Lemma 1, checks the two distinct exits and the K fixed points, and checks triples in rational arithmetic. It tests sources at prime-power $x$ with $(x/p)=-1$, $G$ any squarefree divisor of $(x+1)/4$, $W$ the smaller positive root; such roots exist by reciprocity at the underlying prime and lifting. `BK,BX` record attempts to leave the box by the named *raw stopped* turn (not claims about infinite paths); `X` a natural second X endpoint; `E,D` a stop on the state or its K partner respectively. For the ranked rule the script checks the finite involutions at every point of the reported odd paths. On all ten panel primes some source with $G>1,x\le p$ succeeds, often in one state; the choices were found by **search**, not predicted. Initial output also screens 16 variants up to height $10^8$ and $x_{\rm start}\le\sqrt p$: use mixed or coherent signs always on K, either half there, at $P=1$ on X optionally complement $G$ to $\operatorname{sf}(C/G)$ with $2WZ\equiv\pm\sqrt{C/(GH)}$ with mixed signs, and either half. None of those tests finds a stop at 193 in those bounds.

```sh
ulimit -v 900000; set -o pipefail
timeout 60 uv run --offline --no-project python -B scripts/z115_crtwind_switch.py | diff -u data/z115/crtwind/switch.txt -
```
