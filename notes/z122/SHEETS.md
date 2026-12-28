# SHEETS — recycling a nonresidue on the two inventories and the static one

## §0

Result: Both least-lift rules can close at four negative primes without payment; releasing the static inventory supplies `≫p^.70/log p` private negative prime restarts R at each large hard prime (rel. Lean-checked Dirichlet GRH), via long lifts `d≍p^.96` whose entry step alone costs `≫p^1.26` in (2).
Label: PROVED (elementary §§1–4 except finite checks and the §4 divisor bound; §5 rel. Lean-checked Dirichlet GRH as reported in [LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed, Ankeny/Bach, Burgess, Elsholtz–Tao Prop. 1.7 and the divisor bound; the deduction here is not formalized). CERTIFIED (§2 traps and Schinzel input checks, author Python and Opus SymPy engines); EVIDENCE (§2 static restarts on the two examples); CONDITIONAL (§2 infinitude on Schinzel H; §5 near-sharp cost on the Hu bound).
Scope: Separate traps, not a trap for the union or with static restarts. §4 allows all three inventories and arbitrary lifts through `p³`. By counting alone, (3) gives `D(R)>p^.09` for all but `p^(.69+o(1))` markers of **any** family; (1) supplies reachability and privacy, not this cost bound. No claim of ES or eventual ES.
Review: Cross-model [Opus](../../data/z122/xreview/REVIEW_SHEETS_OPUS.md) at `9a9a46c66` on `7dd74e0dc`, ACCEPT-WITH-FIXES (F1–4 and F6 addressed). §§1–5 checked line by line, independent trap search and Schinzel certificate rebuild using the author's tail proposals, static stress in Appendix C. External inputs, GRH status, Hu and CARRY not re-audited; no check of prime specializations beyond the finite instances.
Triage: METHOD-CX / BARRIER-SCOPED
STATUS delta: none

|Screen|Check|
|---|---|
|F1 odd squares|No negative unit Jacobi symbol at a square. We use both a negative factor and the prime-field character; no assertion on scaling.|
|F2 numerator eight|The static calculation uses `(k+1)/4` and `2bd−(p−1)/4` at `k=8bd−p`, not the halved quantities. For example `p=241`, `k=7` gives `(p+k)/4=62`, whereas `(p+k)/8=31` has lost the two. No forced even multiplier; 131 outside the classes.|
|F3 composites|The prime `p` is a single slot in the terminal argument; prime character and distribution estimates too. No inference at 4545.|
|F4 restricted zeros|Any ordinary solution, with any of its denominators, counts against the lower bound. No assumption of ★, an exact gcd, or one type, including at 3361 or 2521.|

**Screening.** The input p is fixed throughout §§3–5. The moving class is the actual opposite-divisor test in §1. Neither a sign nor even a large, genuinely disjoint set of new primes gives that class. There is no small-menu coverage claim (compare [STEER](../z111/STEER.md)), coset-to-class inference, reflected transport, or use of an average to infer a point. The large-label cost bound is one-sided and allows the entire search to be empty. It is not a restriction to near-squares or a logic argument.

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
