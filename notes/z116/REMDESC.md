# REMDESC — remainder descent in the compact chamber

## §0

Result: The least-nonresidue chamber can be isolated even among all nonincreasing partial completions retaining any one level, allowing transpose, both types and arbitrary squarefree coefficients.            Label: CERTIFIED (finite examples; §1 identities PROVED)
Scope: Partial-state remainder, not unrestricted height, other launches or ES. No existence theorem for a mark.
Review: RREMDESC (Claude Opus), live R1 independent replays of 193, 9769, 19441 and suggestion of unrestricted-slack obstruction at 193; census and text review pending.
Triage: METHOD-CX
STATUS delta: none

Use [z115 CRTWIND §§1–6,8–10](../z115/CRTWIND.md). Positive integers unless specified, prime $p\equiv1\pmod8$, mainly in $\mathfrak M$ (the six hard classes modulo 840). The levels in the following graph are **unprojected**. In particular it is not the graph of §6 there. Nor does [z112 RAW §§1–7](../z112/RAW.md) on unrestricted Type II labels imply connectivity here: compactness and partial payment restrict the lifts.

|Screen|Application|
|---|---|
|F1 odd squares|The canonical prime is a quadratic nonresidue; the unit space itself is empty at squares by CRTWIND §1. No mixed/scaled exclusion.|
|F2 numerator eight|The CRTWIND §2 K-switch uses $4=2^2$. Direct check at eight in `panel.txt`: $(p,x,k,G,w)=(131,135,5,17,2),(241,7,39,1,2)$ satisfy $xk=p+8Gw^2$, $8G\mid p+k,x+1$. The complementary $H=(p+k)/(8G)$ is respectively 1,35; $1+8Hz^2=0\pmod k$ has **no** roots (modulo 5,3 respectively). Allowing arbitrary incidences does not force any particular switch.|
|F3 composite zeros|The source and full-solution correspondence use primality. No claim for the 285 composites in `data/z58/screens/` or Type II at 4545.|
|F4 restricted zeros|All squarefree $G$, both types, neither $R$ nor even levels required. Includes 193,2521 and 3361, and multiple star zeros.|

## 1. An exact gate (PROVED)

Write $(P,c)=(p,1)$ for II, $(1,p)$ for I. A state consists of the type and $(t,G,u,v,e)$ with $G$ squarefree,
$$
t\equiv3\pmod4,\qquad u<v,\quad j=(u+v)/t\in\mathbb N,\quad 4G(uv+te)=P+ct,\qquad e\ge0.
$$
Sorting the two residues of $u,v$ gives the chamber $r,s$; indeed $uv\ge t-1$ so $t\le(p+4)/3$ in II, hence $P$ is a unit modulo $t$ in either case. The positive residues are complementary and unequal. Thus $e=d-ms-nr-mnt$ exactly (order the lifts by residue, not size). A chamber's $\Delta$ is the minimum over its states. Its marks are exactly its $e=0$ states, globally in bijection with unordered ES solutions by CRTWIND Proposition 3 (the proof only needs $1\bmod8$).

Allow a move whenever two states share **any** of the three integers
$$
t,\quad L_u,\quad L_v,\qquad L_w=(P+4Gw^2)/t=4G(jw+e)-c.
$$
The shared integer can be in any role on either side. Each new type and squarefree coefficient is allowed; so are all sign choices and lifts satisfying the state equations. The launch consists of **all** minimizers on the Type II $G=1$ source of CRTWIND Lemma 4, with $t=q$ the least prime $3\bmod4$ with $(q/p)=-1$ (existence and size there, rel. Dirichlet). For source remainder $E>0$, search all paths with constant $e=E$ until a strict drop to $e<E$. Depth counts individual moves, not a free reoptimization on arrival. If a visited state lies on a chamber with $\Delta<E$, the next move at its primary $t$ can realize it. A *closed* search has no such path of any length. This need not rule out using nonminimal lifts to define row incidence while charging only $\Delta$.

**Exhaustion.** The source minimum can be found by taking every smaller factor candidate $u<\sqrt{(p+q)/4}$ in either root class, then the largest possible $v\equiv-u\pmod q$. At a label $z$ and proposed cost $e'$ use both types. For a primary coincidence $t'=z$ take every squarefree $G'\mid(P+cz)/4$, and factor
$$
 u'v'=(P+cz)/(4G')-ze',\qquad z\mid u'+v'.
$$
For a secondary coincidence $L'_w=z$ take every squarefree $G'\mid(z+c)/4$, and factor
$$
 wj'=(z+c)/(4G')-e',\qquad t'=(P+4G'w^2)/z,\qquad w'=j't'-w.
$$
Use positive products and retain integral positive results; the state equations follow by substitution, $t'\equiv3\bmod4$ automatically. In the second test $w$ may be the larger lift. Both are **searches**, not mechanisms forcing the required divisor (B2).

The obstruction is not just that one chosen representative may get stuck. For example in II at $G=1,u=2,e=1$ we have
$$
 p+16=t(8j+3).
$$
When $t\equiv3\pmod8$ and $t\ge11$, transposing to $t'=8j+3$ and $j'=(t-3)/8$ gives a neutral state whenever $j't'>4$. It preserves $u$ and just swaps the two factors. At 9769 **only** this exchange survives; at 19441 not even a second neutral state exists. This contrasts also with [z87 SIBLINGS](../z87/SIBLINGS.md) and [z88 OVERLAP §§4–6](../z88/OVERLAP.md), which trap different ranks, and [z114 SELLING §§5–6](../z114/SELLING.md), which measures lattice price and index, not this remainder.

## 2. Finite outcomes

**CERTIFIED (two implementations for the three displayed closures; RREMDESC independent).** The following lists are complete, all II, $G=1$, $e=1$, triples $(t,u,v)$. The first entry in each is the source.

|$p$|plateau|all levels|
|---|---|---|
|193|$(11,2,20),(19,2,17)$|11,19,71,163|
|9769|$(19,2,1214),(515,2,1028)$|19,515,8227,310787|
|19441|$(43,17,284)$|43,479,7955|

At **193**, even removing the cost constraint adds only $(11,2,9)$ at $e=3$ and the label 47. For this stronger test at a primary $z$ enumerate roots of $4G'w^2\equiv-P\pmod z$ and all lifts in the resulting chambers. At a secondary $z$ enumerate the same roots up through $w\le(z+c)/(4G')$, form $t'=(P+4G'w^2)/z$ and keep $w(t'-(w\bmod t'))\le(P+ct')/(4G')$ (the smallest complementary lift suffices). This gives exactly the rows meeting $z$; a row's incident secondary labels arise from either residual progression up to the same complementary-lift bound. The two rows at 193 have $(r,s,d)=(2,9,3),(2,17,1)$, both barren. Thus **no** potential works on this compact graph from that source for every $p\equiv1\bmod24$. The smaller primes 73,97 already pay at $q=7$ with $G=1,2$ respectively. 193 is **outside** $\mathfrak M$; the unrestricted-slack test *does* reach marks at 9769 and 19441. The example is not an ES counterexample: $G=5,t=7,u=2,v=5$ pays at 193.

**Panel (`panel.txt`, exact SymPy integer searches).** Among the fourteen requested inputs, 241,409,577,9601,21841,102001 pay at launch. 2521,3361,5569,28921,51913,712321 admit one-move strict drops, not necessarily to zero. At 3361 one mark is I $(11,13,9,79,0)$; another is I $(11,79,9,13,0)$, lifting $r=2,s=9,d=9$ by $(m,n)=(1,0)$. At 2017 two moves are necessary and sufficient: II $(19,1,2,245,1)$ via 107 to I $(107,5,4,2671,1)$ via 3 to II $(3,5,1,101,0)$. Only 193 stays closed in this panel.

**Census (exact C++ search, one full engine, partial independent coverage above).** Of 179468 primes in $\mathfrak M$ up to $10^8$, 118827 pay at launch. The least depths to a strict drop are 1,2,3,4,5 at respectively 50821,1195,207,4,1 inputs. The first requiring depth three is 85369. The remaining **8413** are closed; the first is **9769**. This concerns all source minimizers, **not** every possible start in every chamber. `gate.txt` breaks down depths by $E$ (−1 means closed), reports the number of distinct levels in closed components, and hashes the increasing list of closed primes by $h\leftarrow(1000003h+p)\bmod1000000007$ from zero.

**Integer bounds (PROVED).** In II, $4Guv=p+(1-4Ge)t\le p+t$ bounds the lifts by $p$ and gives $L_v\le(p+(p+t)^2/4)/t<2p^2$. In I put $k=L_u$. Since $4Gu^2<4Guv=(p-4Ge)t+1$, $k\le p$, so $4Gju=k+p-4Ge\le2p$. Hence
$$
 ktj^2=(1+4Gu^2)j^2\le 2p^2,\qquad L_u L_v=(p-4Ge)^2+4Gj^2\le 2p^2.
$$
Also $v<jt\le2p^2$. For large primary $z=t$ in I the engine avoids a large factorization. Loop over $j,k$ using $kzj^2\le2p^2$. Then
$$
 (k+p)u^2=(kz-1)(ju+e),\qquad 0\le u-\frac{(kz-1)j}{k+p}\le e/j.
$$
Recover $G=(kz-1)/(4u^2)$ and check the equations. Every factored argument is at most $p^2$; the program uses trial division with a prime shortcut (strong probable prime tests to the first twelve prime bases suffice here by Sorenson–Webster). Signed 64-bit suffices for $2p^2$ and $4u^2$ in this last loop ($u\le2p+e$); products of larger factors and secondary divisibility use signed 128-bit, e.g. $4G'w^2\le4p^4$ before division. Sieve through the input limit, below 1 GB.

```sh
ulimit -v 900000; set -o pipefail
# R is a scratch directory
timeout 60 uv run --offline --no-project python -B scripts/z116_remdesc_gate.py panel | diff -u data/z116/remdesc/panel.txt -
timeout 60 g++ -std=c++20 -O3 -Wall -Wextra -Wshadow scripts/z116_remdesc_gate.cpp -o "$R/gate"
timeout 1350 "$R/gate" 100000000 | diff -u data/z116/remdesc/gate.txt -
```
