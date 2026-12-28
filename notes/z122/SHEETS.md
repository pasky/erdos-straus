# SHEETS — recycling a nonresidue on the two inventories and the static one

## §0

Result: Both least-lift rules can close at four negative primes without payment; releasing the static inventory supplies `≫p^.70/log p` private negative prime restarts R at each large hard prime (rel. Lean-checked Dirichlet GRH), via long lifts `d≍p^.96` whose entry step alone costs `≫p^1.26` in (2).
Label: PROVED (elementary §§1–4 except finite checks and the §4 divisor bound; §5 rel. Lean-checked Dirichlet GRH as reported in [LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed, Ankeny/Bach, Burgess, Elsholtz–Tao Prop. 1.7 and the divisor bound; the deduction here is not formalized). CERTIFIED (§2 traps and Schinzel input checks, author Python and Opus SymPy engines); EVIDENCE (§2 static restarts on the two examples); CONDITIONAL (§2 infinitude on Schinzel H; §5 near-sharp cost on the Hu bound).
Scope: Separate traps, not a trap for the union or with static restarts. §4 allows all three inventories and arbitrary lifts through `p³`. By counting alone, (3) gives `D(R)>p^.09` for all but `p^(.69+o(1))` markers of **any** family; (1) supplies reachability and privacy, not this cost bound. No claim of ES or eventual ES.
Result (R2): Simultaneous reduction (6) bounds all four Pell entries by `O(1+|B|/S)` at a primary minimum; `|L_m|≤9` forces ★, as does `|B|≤|A|` (secondary defect no larger than primary). Label: PROVED (elementary §§6–8).
Scope (R2): Supplied signed unbalanced complementary pairs at primes `p≡1 mod 8`, not supply, the secondary-dominant branch in general, the small-primary-denominator alternative or ES. EVIDENCE: every `|B|≤|A|` example in the Opus replay had `E=K, W=H`, already paid by MINIMUM §8. The corollary's reach beyond that line is unwitnessed, not ruled out.
Review (R2): Cross-model [Opus C](../../data/z122/xreview/REVIEW_SHEETS_OPUSC.md) at `4c5648940` on `fdab88c5c..8325d6b1c`, ACCEPT-WITH-FIXES (1–3 addressed). Hand audit of §§6–8 and the interfaces cited in §6, not a re-audit of §§1–5 or the sibling notes. Independent finite-window replay over all eligible u: 12 primary-dominant pairs at primes `p≡1 mod 8` below 40,000; 2 at hard primes below 130,000; neither run witnessed strict dominance. The proof, not the replay, covers indices beyond the window.
Review (R1 only): Cross-model [Opus](../../data/z122/xreview/REVIEW_SHEETS_OPUS.md) at `9a9a46c66` on `7dd74e0dc`, ACCEPT-WITH-FIXES (F1–4 and F6 addressed). §§1–5 checked line by line, independent trap search and Schinzel certificate rebuild using the author's tail proposals, static stress in Appendix C. External inputs, GRH status, Hu and CARRY not re-audited; no check of prime specializations beyond the finite instances.
Triage: METHOD-CX / BARRIER-SCOPED (R1); NULL (R2, positive sub-branch only)
STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|No negative unit Jacobi symbol at a square. We use both a negative factor and the prime-field character; no assertion on scaling.|
|F2 numerator eight|The static calculation uses `(k+1)/4` and `2bd−(p−1)/4` at `k=8bd−p`, not the halved quantities. For example `p=241`, `k=7` gives `(p+k)/4=62`, whereas `(p+k)/8=31` has lost the two. No forced even multiplier; 131 outside the classes.|
|F3 composites|The prime `p` is a single slot in the terminal argument; prime character and distribution estimates too. No inference at 4545.|
|F4 restricted zeros|Any ordinary solution, with any of its denominators, counts against the lower bound. No assumption of ★, an exact gcd, or one type, including at 3361 or 2521.|

**Screening.** The input p is fixed throughout §§3–8. The moving class is the actual opposite-divisor test in §1. Neither a sign nor even a large, genuinely disjoint set of new primes gives that class. There is no small-menu coverage claim (compare [STEER](../z111/STEER.md)), coset-to-class inference, reflected transport, or use of an average to infer a point. The large-label cost bound is one-sided and allows the entire search to be empty. It is not a restriction to near-squares or a logic argument.

## 1. Actual launches

Take a prime `p` in a Mordell hard class, `χ=(·/p)`, `q` the least positive nonresidue, `P=(p−1)/4`. Thus `q≥11` is prime. For `k>0`, `k≡3 mod 4`, `p∤k`, write

    X_k=(p+k)/4,    S_k=(k+1)/4,    Y_k=(1+pk)/4.

A label pays if **any** of `X_k,pS_k,pY_k` is a denominator in an ordinary solution: equivalently, divisors of `pX_k,pS_k,Y_k`, respectively, are opposite modulo k ([ESCAPE](../z121/ESCAPE.md) §2; no upper bound on k needed). Indeed the residual is `k/N` with N the corresponding budget and `(k,N)=1`. In `(ku−N)(kv−N)=N²`, the two factors must be `−N mod k`; a divisor of `N²` divided by N is exactly a ratio of two divisors of N.

Here are two **separate** restart rules from a negative odd marker z, starting at q. On each sheet launch at the **least** label in the indicated progression such that z divides that sheet's inventory, X or Y. Recurse from *every odd negative divisor* of that inventory. In both tests check all three payments at each label and also at each reached marker `3 mod 4`, plus the labels 3 and 15. The other inventories at a label are tested for payment but not used to restart in these two rules.

* `g=2`: labels `k≡15 mod 24` (`k=3r`, `r≡5 mod 8`). On primes these are precisely the least restarts of [PIVOT](../z121/PIVOT.md) §6. Since `(z,6)=1` for the reached markers in our example, the period is `24z`. For a negative prime, the negative launch there uses `z` or `2z`, both available. In the general rule skip a nonexistent progression.
* `g=1`: drop the shift-three condition and the dyadic charge restriction, taking **all** `k≡3 mod 4`; period `4z`. This changes which lift is least. The two labels are `−p,−1/p mod 4z`, as in [CARRY](../z86/CARRY.md) §5.

## 2. Closed four-prime sets (finite and conditional)

Write `k,h` for the two labels from q, and form

    a=(p+k)/(4gq),   b=(ph+1)/(4gq),    c=(jp+q)/k,
    l=(jp+jk+q)/(qk),   B=4g d_b b−p,   C=4g d_c c−p.

The rows below give soluble primes with precisely the indicated closed sets and **no** payment in the test. The negative primes change at both sheets, with three of them growing linearly in p in the conditional families. This is not a failure of merely restarting from the same z.

|g|p|q|k,h|j|d_b,d_c|a,b,c|l,B,C|
|---|---:|---:|---|---:|---|---|---|
|2|10241401|17|351,303|880|2,1|75307,22817239,25676447|1510431,354834423,195170175|
|1|1236499489|29|75,99|64|1,1|10659479,1055288357,1055146231|36384355,2984653939,2984085435|

Indeed the full table of first labels and inventories is

|z|X label and inventory|Y label and inventory|
|---|---|---|
|q|`k: gqa`|`h: gqb`|
|a|`k: gqa`|`l: gac`|
|b|`B: g d_b b`|`h: gqb`|
|c|`C: g d_c c`|`l: gac`|

Use `4gac=pl+1`. The four markers are primes of sign minus (`χ(k)=+1` in both examples, and `p∤abc`). Hence even taking all odd negative divisors gives precisely these four markers. No smaller labels in the respective progressions work: every displayed label is strictly below the period at its marker. For solubility use the opposite divisors `1,62` in `X_7` and `173,701` in `X_19`, respectively.

**Replay** from the repository root:

```sh
(ulimit -v 680000; timeout 30 uv run --offline --no-project python -B scripts/z122_sheets.py)
```

The script verifies the two tables by substitution and trial division, and the full signed divisor tests at respectively 10 and 9 labels, including those larger than p. It does not extrapolate a numerical census.

**Allowing static restarts (EVIDENCE, [Opus Appendix C](../../data/z122/xreview/REVIEW_SHEETS_OPUS.md)).** Adding negative prime factors of `S_f` at each X- or Y-launch f, without changing the least-lift rules, breaks both finite traps. For g=2, `19|S_303` gives least X-label 207, with opposite divisors `13,53081181383` of `pX_207`; for g=1, `151|S_36384355` gives least X-label 251, with `3,6534899799365` opposite in `pX_251`. These exits concern only the two displayed primes, not the Schinzel families below.

**Infinitude (CONDITIONAL on Schinzel H for integer polynomials).** For each row let p vary as `p₀+Mt`, with `p₀` the displayed input, all of `g,q,k,h,j,d_b,d_c` fixed, and `M` as in the replay. Here are the details of the small polynomial certificate. At each tested label f and side `N=X_f,S_f,Y_f`, leave the constants unchanged, use `gac` for `Y_l`, and otherwise write

    N(p)=A R(p),   A=N(p₀)/R(p₀)

with the tail prime `R(p₀)` of `DATA` (three columns in the above order, `0` for constants and `None` for `Y_l`). For the separate hit at 7 or 19 with pair u,v as above, use

    M=24·840·(4gqk)·(4uv)·q!·(3·15·k·h)·∏A.

This keeps all label classes modulo 24, the least nonresidue by reciprocity, the 7 or 19 hit, and the marker signs by the displayed formulas (`k` has only prime factors below q). Every moving label is affine in p with nonzero constant term, hence prime to sufficiently large p. The first-label inequalities persist by the checked slopes. At fixed test labels both p and every tail are unchanged modulo the label, so no opposite pair occurs once the tails are prime.

Require p, a,b,c and all variable tails prime. After deduplication these are 25 or 22 integer polynomials in t, of total degree 30 or 26 respectively. The replay verifies primitivity, positive leading coefficients and nonsquare discriminant in degree two, and that **every** value at zero is prime larger than the total degree. Thus zero avoids every small prime; at a larger prime use the degree bound since no polynomial vanishes identically. Schinzel H applies.

At a moving label f each possible divisor is a fixed divisor of A times a subproduct of the variable factors, including p when applicable. For `Y_l` use the constant g and factors a,c. If f divides the sum of two such polynomials infinitely often it divides that sum over the rationals: divide by the linear polynomial f and clear denominators, leaving a fixed integer remainder. At the rational root of f the script checks that no two such values add to zero. This last finite test is essential: a miss at a single integer by itself does **not** preclude a rational identity. Thus all sufficiently large prime specializations give the asserted traps.

## 3. A third inventory forces fresh negative markers (PROVED)

Return to **any** hard p. Take `h=3s` at the first g=2 inverse launch from q, and `b=Y_h/(2q)`. Thus `15≤h<24q`, `χ(b)=−1`. For any positive integer `d≡q mod 3` with `L=8bd−p>0`, this is another launch at a label `15 mod 24` (omit multiples of p). It can use **any** negative prime factor of b. Now release S as a source of further markers:

    X_L=2bd,      S_L=2bd−P,      4q S_L=p(hd−q)+q+d,
    χ(S_L)=−χ(q+d).                                                (1)

The congruence at 3 follows from `8qb≡1 mod 3`. For every odd d with `q/h≤d<q` in the progression, `q+d` is even below `2q` and hence positive in character. Also use `q<d<2q` with `4|q+d` and the same progression, since `(q+d)/4<q`. Thus each of `q(1−1/h)/6+q/12+O(1)` labels supplies a negative prime factor of S. These are pairwise disjoint sets: any common negative prime would divide `2b(d−d′)`; none divides b since every prime divisor of P has positive sign, and the nonzero differences are even below `2q`. At most one row can reuse q. The elementary bound `q<√p+1` follows by dividing p by q if `q≥√p+1`: quotient and nonzero remainder would both have positive sign, a contradiction. So `2q<p` here. For the g=2 finite trap in §2 already `d=2` (its actual first X from b) yields the fresh negative prime 19 in `S_B`; (1) does not require odd d.

This expansion uses actual, changing factors. It cannot alone select the opposite class in S. The next two sections give a quantitative test even when the new primes are of power size.

## 4. A reverse path bound that survives arbitrary cycles (PROVED)

Release the least-lift rule altogether. Use the bipartite graph of **all** labels from §1 through `p³` and primes `m≠p` of **either** sign. An incidence means `m|X_k S_k Y_k`. A path

    m₀ → k₀ → m₁ → k₁ → ... → m_n → k_n

may change sheets and factors at every step. Stop if `k_n` pays on any face. For `H=1+log p` put

    W=1000 H²,      cost = ∏_{0≤i<n} W(1+k_i/m_{i+1}).                (2)

No cost at the final launch; the ratio charges how far **the old label** is from a first lift of **the new marker**. Let `D(m)` be the minimum cost of a path from m, infinity if none. With `f(p)` the number of ordered ordinary ES triples,

    ∑_{m} 1/D(m) ≤ 324 H f(p).                                       (3)

Indeed at most `9 f(p)` labels pay, since each denominator determines at most one label per face. Each label has at most `18 H` markers by counting distinct prime divisors of three integers below `p⁴`. From a current marker m in reverse, the predecessor labels at any one inventory occupy at most one class modulo m. Therefore the sum of `1/(1+k/m)` over them is at most `4H` by the harmonic sum; this holds also at 2. A full reverse step, including every choice of predecessor marker, has reciprocal cost sum at most `3·4H·18H/W<1/2`. Sum geometrically from the terminal labels, allowing repeats. This counts at least one path contributing the left side per successful start, proving (3).

For **all divisor** restarts one may use any p-unit marker `m>1` dividing one of the three inventories. Put `A=3 max_{j≤p⁴} τ(j)=p^o(1)`. The same proof gives `18 A f(p)` on the right with `W=24 H A`; a residue class modulo m still suffices. Decoding the label always tests actual divisors, even in the prime-marker version.

**A direct converse at high cost.** Suppose p has *some* solution. For every negative prime `R≤2p^.70`, `D(R)≤W(1+48R)` for large p. Indeed choose its least denominator `x≤3p/4`, `k=4x−p≤2p`. There is a negative prime `T|x`: at each odd prime `t|x` reciprocity gives `χ(t)=(−k/t)=(t/k)` (Jacobi), and at 2 dividing x use `k≡7 mod 8`. Also `(p/k)=(x/k)`. Thus if every prime of x were positive then opposite divisors of `px` modulo k would be impossible; here `p∤k` since `p∤x`. If `R=T`, use k directly. Otherwise choose a positive integer e with

    e≡−R mod 3,    2Re≡P mod T,    p/(8R)<e≤p/(8R)+6T,    p∤e.

There are two consecutive choices in the progression of step `3T`, since both negative primes exceed 7. At `k′=8Re−p≤48RT<p³`, a label `15 mod 24`, `R|X_{k′}` and `T|S_{k′}`. Use `R→k′→T→k`. This uses a terminal to design an expensive step, **not** to prove existence.

## 5. Private restarts at the prescribed prime

**Theorem.** For every sufficiently large hard p, from the first inverse launch at q in §3 there are `≫p^.70/log p` different primes `p^.70<R<2p^.70` of sign minus, each reached by (1) with `p^.96≤d≤2p^.96` and `χ(S_L)=−1`. Each R divides **none** of the other selected labels' three inventories, nor `X_L,Y_L` at its own label. All have `D(R)>p^.09` and therefore no chosen label L pays. These claims hold simultaneously for both marker conventions of §4 (with their respective W). The input on the primes R is Dirichlet GRH as in §0; the cost bound also uses Elsholtz–Tao Prop. 1.7. No effective onset asserted.

**Proof.** Dirichlet GRH gives `≫p^.70/log p` such negative primes in this interval by the standard twisted prime number theorem, error `O(p^.35 log² p)` in von Mangoldt weight. Remove those dividing b, costing `O(1)` since `b<3p`. For each remaining R choose d in the displayed interval with `d≡q mod 3`, `2bd≡P mod R`. The available consecutive progression indices have length `≫p^.26`. We may require `χ(q+d)=+1`: this is χ of a translate in the index times a fixed sign, so Burgess with parameter 50 gives a power saving (`.26>1/4+1/200`). Now `L>0` by `q<√p+1` and `h≥15`, and `L<p³`, `p∤L` since `d<p`. Also R cannot divide the other two inventories here, since `X_L=S_L+P`, `Y_L=pS_L−P`, and every prime dividing P is positive.

For each chosen L draw arrows from its R to the other selected primes dividing `X_L S_L Y_L`. This product is `O(p^6.88)`, hence the outdegree is at most 10 for large p. Every induced subgraph has average undirected degree at most 20, so greedy deletion gives an independent subset of at least a 21st of the candidates, which also makes the labels distinct. The disjointness is **within this chosen list**, not a denial that a prime can divide a different label at distance divisible by that prime. By (3) and its divisor version, at most `p^(.69+o(1))` markers in total can have `D≤p^.09`, using `f(p)≪p^{3/5+o(1)}`. Discard these. A direct payment at L would have cost one from R, a contradiction. ∎

**Entry and subsequent steps (PROVED rel. §5 inputs).** The displayed lifts are expensive even before starting at R. Indeed `q≪log²p` by Ankeny/Bach under Dirichlet GRH, so `b=(ph+1)/(8q)≫p/log²p` and `L≫p^1.96/log²p`. In either convention `W≫log²p` (for the divisor version use a power of two in A). Thus the step from a negative prime of b through L to R costs `W(1+L/R)≫p^1.26`. This is not a lower bound for all paths from q. From the selected R, for prime restarts with each departure label at most a constant times its next marker, a successful path needs `≫log p/log log p` steps already by `D(R)>p^.09`, since each factor in (2) is `O(log²p)`.

**Sharp scale (CONDITIONAL).** Under `f(p)≪_ε p^ε` for every ε (in particular, conditional on rational truncated Vojta and Hu's deduction as in [HU](../z108/HU.md) §4), one may require `D(R)>p^(.70−ε)` for each fixed ε>0 instead. Thus if p has ES the one-step upper cost is sharp up to subpower factors on these starts. Neither assumption is needed in the preceding lower bound.

**Gap and bridge (Assessment).** The forced new primes in (1) have a common arithmetic constraint invisible in a bare orbit size: at `R|S_L`, `p(hd−q)≡−(q+d) mod R`. One can request a particular next prime by CRT, but that does not make it the T in §4. A different approach could look specifically for the high-cost *many-to-one* reset: select the same T at many large L, test the full next inventories at T, and vary their lifts rather than making more private starts. The reverse bound says exactly where loss must be paid in such a search. Nothing forces a terminal among those inventories.

## 6. Round two: reduce the two Pell columns together

**Theorem (PROVED, elementary).** Take a prime `p≡1 mod 8` (in particular, any Mordell-hard prime) and any signed unbalanced complementary pair as in [MINIMUM §9](MINIMUM.md) at `3c564d073`. The reduced shift and its **entire** companion matrix satisfy (6) below. Either `|L_m|≤9` or `|B|≤|A|` forces ★, where A is the primary defect and B the secondary defect. The mod-8 hypothesis enters the exclusions `L=7` and `S=2, L=11` in §8. This is a fixed-p implication, not a count of the possible p. I use [RIGID §§8–9](RIGID.md) at `3d0b8e824` for the reduction setup and unit exit; the necessary facts are rederived below. No use of the other branches or supply arguments of either note.

|Screen|Round two|
|---|---|
|F1 odd squares|The supplied index has negative character, impossible at a square.|
|F2 numerator eight|The output may use a divisor `3 mod 4`, not necessarily `7 mod 8`, of `p+1`. No uniform eight decoder.|
|F3 composites|Prime-level inversion and ordinary p fixed; no assertion about composite zeros.|
|F4 restricted zeros|The exit here forces ★, so this subbranch cannot be supplied at the ★ zeros. It is not a universal supply claim.|

**Notation local to §§6–8.** Let `0<u<p/4`, `χ(u)=−1`, `w=p−u`, `S=⌈p/(4u)⌉≥2`, with the other ceiling 1. Put

    K=[−1/p]_{4u},   R=(pK+1)/(4u),   F=SK−R,   E=4Su−p,
    H=[−1/p]_{4w},   V=(pH+1)/(4w),   G=H−V,    W=4w−p,
    A=FW+GE−EW,      B=FH+GK−KH.

Take least positive residues. Thus R,V are positive inverses of `4u,4w` below p, so `R+V=p`. Using `pF=ER−S` and `pG=WV−1` gives `A=1−3S`; also `B=SKH−RH−VK`.

Write `t=2u−p`, `z=2R−p`, `j=(tz−1)/p`, an integer since `4uR≡1 mod p`. For all integer i form

    [P_i Z_i]   [2S−1   2S  ]^i [p z]
    [T_i J_i] = [2S−2   2S−1]   [t j].

Each matrix on the left has determinant −1; P,T,Z are odd, J even. With `Q(P,T)=(S−1)P²−S T²`,

    Q(P_i,T_i)−Q(Z_i,J_i)=B+2S−1=:C.                              (4)

Indeed the transfer preserves Q; initially expand using `K=p+t+z+j`, `H=p−t−z+j`, `pj=tz−1`.

At index i omit subscripts and set

    x=(P+T)/2,  y=(P−T)/2,  U=Z+J,  V*=Z−J,
    a=2x−U,     b=2y−V*,     c=2x+U, d=2y+V*,
    L=(ad+bc)/2,             X=ac,   Y=bd,        n=4S−2.

Here `xV*−yU=1`, so `ad−bc=4`. The quadruple begins with `c=K,b=H,a=4u−K,d=4w−H` all positive, and updates to `(na−b,a,nc−d,c)`. In particular `a,d` are congruent modulo 4 and `b,c` both opposite to them, so `L=bc+2≡3 mod 4`. Expanding (4) and using the recurrence gives

    L=4xy−UV*,   XY=L²−4,   X+Y=nL−4C,
    L_{i+1}=nX−L,            L_{i−1}=nY−L.                         (5)

## 7. A simultaneous minimum is a primary minimum

Choose **any** m minimizing `|L_i|` over all integer i. Then also `|P_m|` is minimal and

    |L_m| ≤ max(1, (2S−1)|C|/(S(S−1))),
    max(|P_m|,|T_m|,|Z_m|,|J_m|) ≤ ⌊(|L_m|+1)/2⌋.                  (6)

For the second bound, each absolute entry is at most `(|a|+|b|+|c|+|d|)/4`, and `|a|+|d|≤|L+2|+1`, `|b|+|c|≤|L−2|+1`; at `|L|=1` use integrality. This case already gives `|P_m|=1`, a minimum since every P is odd.

Otherwise `|L_i|≥3` throughout. Thus X,Y are **positive** throughout since `XY>0`, `Y_{i+1}=X_i` and the initial signs are positive. Take `L=L_m`. If `L<0`, (5) gives `n|L|<4|C|`; use `4/n=2/(2S−1)≤(2S−1)/(S(S−1))`. For `L>0`, optimality and (5) give `X,Y≥2L/n`. As `XY=L²−4`,

    X+Y ≤ (n/2+2/n)L

by maximizing `X+(L²−4)/X` over the allowed interval. Subtracting from `nL` proves (6).

**Why the indices agree.** At every index `|U|≤2|x|−1`, `|V*|≤2|y|−1` by positivity. Thus L has the sign of xy and `|L|≥2(|x|+|y|)−1`. For positive L at m the identity `yX=xL+U` implies

    (|y|−(2S−1)|x|)L ≤ (2S−1)|U|.

A positive coefficient on the left would give both `L≥2(|x|+(2S−1)|x|+1)−1>4S|x|` and `L≤(2S−1)|U|<4S|x|`, a contradiction. Equality of `|y|` and `(2S−1)|x|` contradicts opposite parity. The symmetric argument uses `xY=yL−V*`. Hence the ratio of the two absolute coordinates lies strictly between `1/(2S−1)` and `2S−1`. It follows that both neighbors `P_{m+1}=4Sx−P` and `P_{m−1}=4Sy−P` exceed `|P|` in magnitude. For `L<0` the same conclusion is immediate since xy is negative. The recurrence `P_{i+1}=nP_i−P_{i−1}` now forces strictly increasing magnitude outwards on each side. In particular `m≥1` since `0<P_1=E<p`.

## 8. The primary-dominant branch pays

First recall the unit argument. For a minimum of `|P|` equal to 1 take the **first** such index m. Until m, P is positive and decreasing: after a sign change the recurrence forces strictly increasing magnitudes, and the negative indices grow away from `P_0`. The same positivity up to m holds in §7's strict case. Since `y_{i+1}=x_i` and `4Sx_i=P_i+P_{i+1}`, the preceding x's are positive. Also `P_i≡(−1)^i mod 4` and consecutive x,y are coprime by the determinant. At positive P through m,

    (x_i | P_i)=−(−1)^{i(i+1)/2}                                 (7)

in Jacobi notation. Indeed the sign starts negative; the character with positive numerator `x_i` is even and periodic modulo `4x_i`, so replacing `P_i` by the next positive P preserves its sign. Replacing `x_i` by `x_{i+1}≡−x_i mod P_{i+1}` multiplies it by `(−1)^{i+1}`.

If `P_m=1`, (7) gives `m≡2 mod 4`. If `P_m=−1`, m is odd and `P_{m−1}≡1 mod 4x_{m−1}` gives `m≡3 mod 4` by (7). In the first case `P_{m/2}≡3 mod 4` divides `p+1`; in the second, `f_{r+1}+f_r≡3 mod 4`, `r=(m−1)/2`, divides `p+1`. Here `f_0=0,f_1=1,f_{i+1}=n f_i−f_{i−1}`. Indeed with `D_i=f_{i+1}−(2S−1)f_i` the matrix power has diagonal `D_i` and off-diagonals `2S f_i,(2S−2) f_i`. Evaluating from the middle gives `p+P_{2r}=2D_r P_r` and `p−P_{2r+1}=(f_{r+1}+f_r)(P_r−P_{r+1})`; `f_i≡i mod 4`. In either case `p+1=(4h−1)v` gives denominators `hv,phv,ph` directly.

**Small joint end.** In fact `|L_m|≤9` always pays. The possibilities are `−9,−5,−1,3,7`. The values `−1,3` give `|P_m|=1` by (6) and oddness. For `−5`, equality `|P_m|=3` in the sum bound would require all four letters to have the same sign, impossible. For `−9`, `ad=−7,bc=−11` with `a,c` of one sign and `b,d` of the other. The multiples of four possible for `|a+c|` are 8 and 12; then `|b+d|` is the other, giving `|P_m|=1`.

At `L=7`, x,y have the same sign so are positive (both neighboring P's have the same sign as P by §7, and `P_{m−1}>0`). Now `ad=9,bc=5` and `4|a+c,b+d` force `a=d=3`, so `{x,y}={1,2}`. Thus `P_m=3, T_m=±1`, and m is odd. At `T_m=1` the symbol in (7) is `(2|3)=−1`, so `m≡3 mod 4`; at `T_m=−1` it is positive and `m≡1 mod 4`. In both cases `mT_m≡−1 mod 4`, impossible since

    p=D_m P_m−2S f_m T_m ≡ 3(2S−1)+2S ≡ 5 mod 8.

Here `D_i≡1` for even i and `2S−1` for odd i modulo 8, by the recurrence and the square of an odd integer modulo 8.

Finally if `|B|≤|A|=3S−1`, (6) gives `|L_m|≤(2S−1)(5S−2)/(S(S−1))`, less than 11 for `S≥3`. At `S=2` this is 12, leaving only `L=11`: then `ad=13,bc=9` similarly force `b=c=3`, `P_m=5` and m even, so `p≡5 mod 8` again. This proves the theorem. The remaining unbalanced branch must have **strictly** larger secondary defect and `|L_m|≥11`. No global minimizer or payment on that branch has been forced.

**Mod-8 control.** The unit conclusion fails if one assumes only `p≡1 mod 4`: at `p=13, u=2` we have `S=2`, `A=−5`, `B=3`, and `P_0,P_1,P_2=13,3,5`. The recurrence gives a unique absolute minimum at index 1, where `L_1=7`, so §7 gives `min |L_i|=7` but `min |P_i|=3`. This is a falsifier for the reduction to a unit, not for ES.
