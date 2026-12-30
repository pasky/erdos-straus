# INVERSE — crossing the two orientations of the residual five

## §0

Result: Reversing a residual split of `5p+1`, (3) gives a classical Elsholtz–Tao Type II / NF1 solution at `k=(54Q+1)/5`, shift `hp+V`, price `hV`, label `4hFV−1`. Its only link to the isolated debt-three minimum on the first side is credit divisible by 3 (automatic in §§2–3), not retention of any denominator. In §2 the payment is imposed by one congruence; in §3 actual divisors supply it for any fixed list of the indicated splits off a proportion `≪_{list,Q}(log X)^{−1/φ(k_Q)}` per Q, purely asymptotic. On both conditional prime populations there is no NF1 payment through the fixed price J and no WILD (5) payment at any negative `3 mod 4` label of `5p+1` at any price.

Extension (§§4–7): For retention of prime Q in the direct denominator with credit divisible by 3, the **necessary** ranges are linear in m for Type II (`Q≤(3m+7)/80`) and quadratic for Type I (`Q≤(m+19)²/380−16/19`, `m≥5000`). Both are vacuous under ISLAND condition (1); they start to restrict Q only at `Q≳3m/80`. Both admit equality. At Type I equality (12) with `B≥1000`, adding `3Q` to a direct denominator at unrestricted minimum three pays, changing both integral slots. This is a fixed polynomial Type I identity (13) on `p=P(B)/19`. Conditional on Schinzel H this edge has infinitely many examples on the all-one branch with only `5p+1` active through price five and no NF1 payment at its negative labels.

Label: §§1,4–6,8 and §12 rigidity PROVED elementary including reciprocity; [z132 ISLAND](../z132/ISLAND.md) §§1–3 for §1's old minimum and isolation, [z127 WILD](../z127/WILD.md) §§2–2.1 for comparisons. Examples §§4,6 CERTIFIED (author trial division, independent C/D checks below). §2 prime supply CONDITIONAL on qualitative Dickson; §3 CONDITIONAL on the Bateman–Horn-order lower bound for the fixed affine list, also using Dirichlet, CRT, reciprocity, Mertens in fixed progressions and the Selberg upper sieve. §§7,10 prime supply CONDITIONAL on Schinzel H, also CRT, Dirichlet and WILD. §9 PROVED rel. Dirichlet GRH (Lean-checked per [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2; unrefereed; deduction not formalized); §§11–12 distribution of moves PROVED rel. Burgess, Pólya–Vinogradov, Siegel and the divisor bound, ineffective. Section 12 (19) uses only §8 algebra and the divisor bound.

Scope: In §§2–3 each screen and list of split factors is fixed **before** the primes grow. Section 2 has `λ(p)=3` at a different label, not a five-slot failure; the direct `p+5` branch is untouched. The bounds §§4–5 require Q dividing the direct non-p denominator x (`0<4x−p<p`), not necessarily the credit. They do not address Q placed only in a p-slot or in a non-direct Type I denominator. Section 7, like FIVE, supplies a parametric family, not payments for unstructured residuals. Not a criterion proved for arbitrary residual inputs, not an exclusion of other ES payments or of longer HJ walks, not a prime-counting improvement for ES. No general B2 shortcut.

Extension (§8, PROVED elementary): At a **prescribed** split with Q prime, m squarefree, `U²<m, Q≥10⁵m U⁶`, all the inverse-five debts `y≤U`, `y≡±3 mod 10` attain unrestricted minima, except possibly one. Any Type I lift of debt ≤U at a level `1≤n≤6U²` off the listed `6y²` eliminates even that exception. For `Q≥10m²` all those y through `√m` work with no exception. Section 9 (PROVED rel. the smooth character estimate under Lean-checked Dirichlet GRH, [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed; deduction not formalized) obtains `≫U/log U` distinct starts making a strict move on such splits when `U≥log³m` and m grows; no prime-tuple assumption, no generated divisor assumption, no power-factor-drop claim. Section 10 gives a fixed-length chain into §6 CONDITIONAL on Schinzel H (also CRT, Dirichlet). Sections 11–12 remove GRH at `U≥m^(1/4+ε)`, `Q≥m^(2+ε)/U` with a subpower loss in multiplicity (ineffective by Siegel). In §12 at `Q≥1000m^(3/2)` there is **at most one** direct level with `Q|x` admitting a lift of debt ≤2, necessarily Type I, even without credit divisible by 3. This is vacuous for `Q≥81m²/14`; the payment range subject also to (10) opens only at `m≳1.44·10¹¹`.

Review: Six hostile cross-lab Opus ACCEPT-WITH-FIXES reports, with the following scopes. The later clarifications at `2705d7c06` and the review fixes here were not separately audited. Author lane: note only, no committed script or data. No full prime-tuple realization, verification of prime-tuple conjectures, external review or priority search.

* §§1–3 at `9c724ee52`: [A](../../data/z133/xreview/REVIEW_INVERSE_OPUS.md) `bb3ec0829`, [B](../../data/z133/xreview/REVIEW_INVERSE_OPUSB.md) `a1f272df0`, by hand including the ISLAND/WILD interfaces and conditional sieve. A replayed relaxed AP examples and locks, a three-factor CRT skeleton and a rate sample; B checked 1957 small splits and two fixed-Q samples. Not a reproof of the cited notes or effective sieve constants.
* §§4–7 at `3616e78e8`: [C](../../data/z133/xreview/REVIEW_INVERSE_OPUSC.md) `acbfbe6f0`, [D](../../data/z133/xreview/REVIEW_INVERSE_OPUSD.md) `628bbe453`, by hand including the bounds, edge lock, admissibility and NF1 screens. Both checked the numerical edges (C including trial division, D deterministic primality and exact fractions), old-minimum enumeration and local/irreducibility tests, not the §3 sieve. C also enumerated all qualifying outputs at the §6 example. The list in §7 has 15 forms (3 + 8 + 4), total degree 36; the reports' differing form counts are not used.
* §§8–10 at `e2d8fbce1`: [E](../../data/z133/xreview/REVIEW_INVERSE_OPUSE.md) `fb16bc460`, hand check including the §6 identity, GRH transfer and new CRT prescriptions; sample lock and move replays including composite m. Not a new audit of §7's table or of the explicit formula constants.
* §§11–12 at `4695a6894`: [F](../../data/z133/xreview/REVIEW_INVERSE_OPUSF.md) `f10d06d47`, hand check including the reused §8 identities, assuming the standard character estimates. Replayed root counts, small moves and level exclusions, plus planted exceptions outside the full residue hypotheses. No numerical test of the asymptotics or nonvacuous Type I uniqueness.

Triage: NULL (positive conditional partial transfer).

STATUS delta: none.

|Screen|Check|
|---|---|
|F1 odd squares|An odd factor `Q≡11 mod 20` of `5p+1` forces `(p/Q)=(−5/Q)=−1`, impossible at squares.|
|F2 numerator eight|The changed level and split use 4, not 8. `131` is outside the domain; at `241`, `(5p+1)/6=201` does not have the required all-one support.|
|F3 composite controls|The split identity is algebraic; p is prime in the locks and prime supply. In §§8–12 m may be squarefree composite and donor q may be composite. No assertion for denominators `105,4545`.|
|F4 restricted|No universal ★, Type A or single-field claim. `409` has the wrong residue mod 5, and `(5p+1)/6` at `2521,3361` is respectively `2101=11·191`, `2801` (prime by trial division); the extra credit test is not automatic. At `2521` neither split meets (9).|

**Interface (§1).** A fixed prime and one split first, then any qualifying divisors of the opposite credit; no averaging in this implication. Under (1) and (3), input and output have unrestricted minima at their respective levels. The middle reversed representation is a bookkeeping device, not a minimum. This evades [EIGHTH](../z132/EIGHTH.md) §1 and [HINGE](../z132/HINGE.md) §6 by releasing the second denominator and the old credit, not by solving the sharp retaining equation. B2 remains at the fixed-prime divisor test; it is controlled on the stated distribution family only. No near-square restriction on the algebra, no combining primes across levels, no thin-family-to-general inference. The polynomial condition (3) in [FIVE](../z132/FIVE.md) is not used.

## 1. The transfer at one prime

Take a prime `p≡1,121,361 mod 840` with

    5p+1=6 Q m,     Q,m≡11 mod 20,      all prime factors of Qm ≡1 mod 5.

This is the all-one branch of WILD §2. Use `y=3` and the notation of FIVE §1 in **both** orientations. On the first side take

    G₀=(Q+9)/20,   d₀=6m,   x₀=G₀d₀,   k₀=(54m+1)/5,    C₀=5x₀.

Thus the Type II lift at `k₀` has root `3d₀`, gcd `d₀`, credit `x₀`, debt 3 and quotient 5. Under

    9·10000 Q⁵ ≤ p                                                       (1)

it attains the unrestricted minimum and is isolated even among debt ≤3 triples sharing a rational denominator (ISLAND §1 with `U=y=3`; `3∤Q`). No ES payment retains either integral denominator. The third is not integral, since `3∤G₀`. For the opposite orientation put

    G=(m+9)/20,    x=6QG,       k=(54Q+1)/5=4x−p.                      (2)

This k is direct: `6Q(m−9)>2`. The other quotient-five lift at x also has displayed debt three; **we make no minimality assumption here**.

**Sufficient condition.** Suppose positive A,V satisfy

    AV | x,       k | A+V,        3 | x/V.                              (3)

Set `F=x/(AV)`, `h=(A+V)/k`. Then the Type II lift at k with coefficient F, root A, gcd A, uncredited factor V and credit `FA=x/V` pays:

    4/p = 1/x + 1/(pFAh) + 1/(pFVh).                                  (4)

Indeed `k|A+V` gives `k|p+4FA²` and direct subtraction gives (4). This is the classical Elsholtz–Tao Type II split at x: [TRYHARD §2 NF1](../z113/TRYHARD.md) in the shift coordinates of [FORCE §1](../z132/FORCE.md) at debt one, since `hp+V=A(4hFV−1)`. The label is `4hFV−1` at price `hV` before removing any common factor of h,V. In §§2–3 the credit condition is automatic: `3∤V` so `x/V` retains the 3 of `6Q`. The output has minimum one independently of the old vertex. Under (1) this is a strict whole-debt transfer from the first side, not a shared-slot move from it. From the other displayed representation the first slot x is unchanged but the second `5px` must be released (FIVE §1 at `y=3`); x already admits payment there, not a strict minimum drop there. The divisibility in (3) concerns the actual factors, not the group they generate.

Two ways to use (3):

* `A=6Q`, `V=V₀:=k−6Q=(24Q+1)/5`, **if `V₀|G`**. Then `h=1`, `F=G/V₀`. Here `p≡−6Q≡1/4 mod V₀` since `5V₀=24Q+1`; conversely that congruence forces `V₀|G` when `(V₀,30Q)=1`. Thus V₀ consists of positive-symbol factors, consistent with the negative Q. At `Q≡1 mod 25`, `5|V₀` conflicts with `p≡1 mod 5`; §2 avoids this case.
* `A=3a`, `V=b` where `ab|G`, `b/a≡−3 mod k`. Here `k≡2 mod 3`, `(G,k)=1` by primality and `k<p`; any factor set of G representing **all** unit classes by signed subproducts suffices. For example take `a=1`, b any prime divisor `≡−3 mod k`. Its sign is negative since `(b/p)=(−k/b)=(b/k)=(−3/k)=−1` for odd b. The shift is now `hp+b` of price `hb`, with `h=(3a+b)/k` not fixed. This is the flexible form used below.

## 2. Checking the small congruence payment against WILD

Fix `J≥5` and a modulus N. We construct a split as in §1 for infinitely many primes `p≡1 mod lcm(N,840)`, with `V₀|G`, subject to qualitative Dickson (simultaneous primes in every finite admissible list of nonproportional integral affine forms of positive slope). Both Q and m are prime. The **only** active primitive shift of price ≤J is `5p+1`; no [TRYHARD §2 NF1](../z113/TRYHARD.md) payment occurs at any such price, and none at either negative `3 mod 4` label Q or m at **any** price. These are comparison screens, not a ban on other ways to obtain the payment.

Enlarge N to be divisible by 840 and by every integer through `4J`. Let `S={(a,b):a,b≥1,(a,b)=1,ab≤J,(a,b)≠(5,1)}`. Choose a cutoff B larger than all primes of N, `20J`, 101, and `10+|S|`. Choose a fixed prime Q larger than B and `100J` such that

    Q≡3 mod 8,    Q≡11 mod 25,   Q≡1 mod ℓ for primes 3≤ℓ≤B, ℓ≠5.

These compatible classes give `Q≡11 mod 20`, and V₀ has no prime divisor ≤B: it is odd, `≡3 mod 5`, and `5V₀≡25 mod ℓ` at other odd small primes. Also `(V₀,Q)=1`. Prescribe p in the following progression:

* At all primes ≤B set p equal to 1 to high enough fixed precision to obtain the required class modulo N and keep `(ap+b)/(a+b)` a unit for every pair in S (include one digit beyond all denominator valuations). The quotient `(5p+1)/6` is a unit at each such prime, including 2 and 3 at enough precision. The form `(p+Q)/4` is a unit by the conditions on Q.
* At Q prescribe `5p+1≡0 mod Q` but not modulo `Q²`. All the shifted forms for S are units there since `0<|5b−a|<Q`. So are p and `(p+Q)/4`.
* At V₀ set `4p≡1 mod V₀`. For any prime divisor thereof, every `ap+b` for S is a unit by `a+4b≤5J`; the form `p+Q` reduces to `5/24` and `5p+1` to `9/4`, all units.

Use the list of integral forms on this progression

    p,   m=(5p+1)/(6Q),   (p+Q)/4,   (ap+b)/(a+b) for (a,b)∈S.        (5)

They have distinct rational roots as functions of p. They are units at the prescribed primes, and elsewhere each forbids at most one class, fewer in total than the prime. Dickson supplies arbitrarily large simultaneous primes. Now `(5p+1)/6≡1 mod 20` gives `m≡11 mod 20`; the local condition at V₀ gives (3). Indeed the payment itself holds for **every positive integer** `p≡−k mod 24QV₀`: put `G=(p+k)/(24Q)` and `F=G/V₀` in (4). This is a covering congruence. Dickson is used for the screened prime population, not for that identity.

For all pairs in S, the whole shift has positive symbol at p and so do the factors of `a+b` since every prime through `2J` is positive at p. The remaining factor being prime, it too has positive symbol. On `5p+1=6Qm`, Q and m have negative symbol, but every divisor is 1, 2 or 3 modulo 5. An NF1 hit at price ≤J would need `f|ap+b` with `f≡−1 mod 4ab` since `p≡1 mod 4ab`; at coprime a,b this forces `(p/f)=(−ab/f)=−1` by reciprocity, impossible on S or at `(5,1)` by its divisor classes. Nonprimitive pairs reduce to primitive ones since f is prime to the common factor. WILD §2 gives just the negative labels `Q,2Q,3Q,6Q` and their m-analogues, none of length ≤3. Its §2.1 excludes NF1 at every such label except possibly Q already under (1), which implies `m>400Q²`. At Q the only possible type is I, requiring

    p+Q=4D X Y,    Q|Xp+Y,   i.e. X≡5Y mod Q.

But `(p+Q)/4` is prime and is `−1/20 mod Q`. The only possible ratios X/Y modulo Q are `1,−1/20,−20`, none equal to 5 as `Q>101`. This finishes the screen. But the new label `q=4G−1=(m+4)/5`, with `p+V₀=6Qq`, is negative by the NF1 sign and gives a length-three HJ word `[[6Q,4F,V₀]]` for `p/q` directly: `p/q=6Q−1/(4F−1/V₀)`, since `q=4FV₀−1`. Thus the determinant in WILD (3) is one; we do not need its small-price hypothesis. Its price is `V₀=(24Q+1)/5>480J`. Length two would require a negative divisor of `p+1`, excluded here, so `λ(p)=3`. ∎

## 3. No payment congruence in the input

Fix N, J as above and an **odd** positive integer s. We choose s fixed primes `Q_i` and a fixed progression supporting the simultaneous affine prime list (6) below. Among the primes supplied by this list, **a relative-density-one subset** admits the §1 transfer simultaneously for **every** `Q=∏_{i∈I}Q_i` with `|I|` odd. There are `2^(s−1)` such transfers, between distinct old levels and distinct paid levels. No analogue of the V₀ progression condition, or primality of a factor of the opposite G, is imposed. The same WILD screens as in §2 hold at all these primes, at every negative `3 mod 4` label, namely all `Q∈𝒬` and all `m_Q` below. For each fixed Q the exceptional proportion is `≪_{list,Q}(log X)^{−1/φ(k_Q)}`, of purely asymptotic interest. The supply input here is **quantitative Dickson**, the Hardy–Littlewood/Bateman–Horn-order lower bound for linear forms: for any fixed admissible list of t nonproportional positive-slope integral affine forms the count of simultaneous primes in `(X,2X]` of the progression parameter is `≫ X/(log X)^t`, with constant allowed to depend on the list.

Increase B in §2 to exceed `10+|S|+2^s`. Use the same classes to choose the `Q_i`, also requiring each `Q_i>100J ∏_{j<i} Q_j` and `Q_i≡1 mod Q_j` at earlier primes. Put `Z=∏ Q_i`, `𝒬={∏_{i∈I} Q_i:|I| odd}`. At primes through B use the same p prescriptions as in §2; at **each** `Q_i` use its prescription there. Do not prescribe p at any other prime. Take the list

    p,  W=(5p+1)/(6Z),   (p+Q)/4 for Q∈𝒬,   (ap+b)/(a+b) for (a,b)∈S. (6)

At primes through B the new forms are units: in particular `Q≡3 mod 8` and `Q≡1 mod ℓ` at odd primes through B. At `Q_i` the forms `p+Q` do not vanish: if `Q_i∤Q`, Q reduces to a product of earlier primes (or 1), so `5Q−1` is nonzero there by size. Otherwise it is immediate. The remaining admissibility and distinctness checks are as before. Thus, writing t for the list length, we have `≫X/(log X)^t` simultaneous prime arguments. At large arguments `W≡11 mod 20` is larger than Z. Every Q in 𝒬 gives the split `m=m_Q=ZW/Q` of §1, and all negative labels `3 mod 4` are these Q and their complements m. Hence §2's screens apply: neither WILD §2.1's Type II exclusion nor its size bound requires a prime label. The ratio obstruction uses primality of `(p+Q)/4`, not of Q or m. We need only `Q≡1 mod 5`, not the original class mod 25 for each product. Formula (1) holds for all Q eventually. Both lists of levels are distinct by (2) and the analogous formula for `k₀`; the old levels exceed all the new ones eventually.

For this fixed Q put `k=k_Q` and `G=G_Q` as in (2). For any fixed residue class c of units modulo k, the list (6) can be sieved for absence of primes `r≡c mod k` in G. Indeed G is another integral affine form on the progression (increase the initial 2,5 precision if needed), proportional to `p+k`. It has a different rational root from the t forms: `k>J`, and `k` cannot equal any member of 𝒬, by `10Q<k<11Q` and the growth of the `Q_i` (distinct subset products differ by a factor `>100J`). Exclude finitely many primes including all bad slopes and common-root primes. For every other r, primality of (6) excludes t distinct classes at primes up to a sufficiently small fixed power of X. Excluding the further root of G whenever `r≡c mod k` therefore costs an additional log exponent `1/φ(k)` by the Selberg upper sieve:

    #{arguments with (6) prime but no such r|G} ≪ X/(log X)^(t+1/φ(k)).

Explicitly the local counts are `ρ(r)=t+1_{r≡c mod k}`, with `ρ(r)<r` outside the finite set; CRT gives `ρ(d)` possible classes at squarefree d and remainder `O(ρ(d))`. In the standard Selberg bound take divisor support `≤X^.1`, sieve primes `≤X^δ` with `δ>0` sufficiently small in terms of the list. The total remainders with weights `3^ω(d)` cost `X^(.2+o(1))`. The Selberg denominator is bounded below by a constant times `∏(1−ρ(r)/r)^{-1}` over the sieve primes: in this product measure the expected log divisor is `∑ρ(r)log r/r≤(t+1)(δ log X+O(1))`, and Markov allows the support cut. Mertens in fixed classes gives the stated exponent. Taking `c=−3` now supplies §1 with `a=1,b=r`; the finitely many Q allow a union bound. There was no selection of p after a good r, and no changing p between payments. ∎

The price here is `hr≥k−3>10Q`. The rate comes from dividing by the assumed lower bound: for each fixed Q the relative success is `1−O_{list,Q}((log X)^{−1/φ(k_Q)})`. Even ignoring implied constants the error factor is below half only at `log X>2^{φ(k_Q)}`. Here `φ(k_Q)≫Q/log log Q` and each Q exceeds the product of the odd primes ≤B except 5. For scale only, [review A §2](../../data/z133/xreview/REVIEW_INVERSE_OPUS.md) found the prime-r test in 0/400 unplanted residual samples near `4·10¹⁶` at the much smaller `Q=211`, `φ(k)=2184`, versus 168/400 for (3) (EVIDENCE, not the screened progression).

This argument only obtains actual divisors as a typical property **within the selected tuple**; it cannot force them at a given member. The loss `1/φ(k)` and the lower-bound constants give no growing-Q conclusion by substituting `Q=Q(p)`. Nor is the least-price comparison an exclusion of an unrelated payment. The population may not be identified with the entire inverse-five residual.

## 4. How large a factor can be kept? Type II

Keep the residual of §1 and now assume **Q prime**. We allow a fresh direct denominator x and a new lift of debt one at any direct level `K=4x−p`, `0<K<p`. Write `x=F A V`, with coefficient F, root and gcd A, credit FA and uncredited V. Ask only that

    Q|x,        3|FA.                                                 (7)

In particular `3Q|x`. This does **not** insist on keeping `A=6Q` as in [SKEW §4](SKEW.md) (comparison pin `de7a7cce0:notes/z133/SKEW.md`), which has the stronger necessary `m+9≥96Q+4`. Throughout §§4–6 use

    5K=1+nQ,   x=QD,   D=(6m+n)/20,   n≡54 mod 60,    54≤n<6m.       (8)

Indeed `5K−1=20x−6Qm>0`. From `K≡3 mod 4` and `Q≡11 mod 20` we get `n≡2 mod 4`, `n≡4 mod 5`; from `3|x` and `3∤Q` we get `3|D`, hence `3|n`. The upper bound follows from `K<p`. The input debt three can be displayed on either side of the split; only §6 requires a particular side and proves minimality.

**Type II bound.** Under (7), in Type II one necessarily has

    m ≥ (80Q−7)/3,      equivalently   p ≥ (160Q²−14Q−1)/5.            (9)

In fact `3|x` suffices in place of `3|FA`. The Type II lift condition is `K|A+V`, equivalently `K|p+4FA²` since `4x≡p mod K` and `(K,4FA)=1`. Here and in §5 primality of p gives `(K,x)=1`, since `0<K<p`. Write `A+V=hK`. If `Q|F`, then `D≥AV≥K−1`, giving strict inequality by (8). Otherwise by symmetry take `A=Qa`. We have

    i=(5V−h)/Q ∈ ℤ,      5a=nh−i.

For `i<0`, `h>Q`, so `D≥a>nQ/5`, enough. For `i=0`, `A=nQV` and `5p+1=nQ(20F V²−1)` give the forbidden divisor `n≡4 mod 5`. For `i>0`,

    ai=i(nh−i)/5 ≥ 4(n−4)/5.

To see this use concavity in i. The upper endpoint `nh−5` gives `nh−5` for the product. The lower endpoints for `h=1,2,3,≥4` are respectively `4,3,2,1` by `i≡−h mod 5`; all give the bound, with equality only at `h=1,i=4`. Now `6m=4F a(iQ+h)−n`. At `n>54` the displayed bound alone gives `6m>160Q−14`; at `n=54`, either `Fai≥41` (enough since `Q≥11`) or `F=1,h=1,i=4,a=10`. The latter gives equality.

Conversely at equality take `A=10Q`, `V=(4Q+1)/5`, `F=h=1` in the symmetric description. Then `3|V` since `3m=80Q−7`, and interchanging A,V pays with credit containing three. CERTIFIED example: `Q=97511`, `m=2600291`, `p=304268370841` are primes, `p≡1 mod 840` (trial division through each square root). The edge is precisely §1 (3) at reversed `k=(54Q+1)/5`, `x=6QG`, `G=(4Q+1)/3`, `h=1`, with `V=10Q` after swapping. It shows equality in the **output** bound; no old-minimum or WILD inactivity claim at this example.

The all-one hypothesis is used essentially to exclude `i=0`. For comparison [review C §3](../../data/z133/xreview/REVIEW_INVERSE_OPUSC.md) gives `p=545641`, `Q=131`, `m=3471=3·13·89` (outside both all-one support and the Mordell classes). Then `x=139908`, `K=13991`, `(F,A,V)=(2,69954,1)` give `A+V=5K`, `n=534|5p+1` despite `m<3491=(80Q−7)/3`. This illustrates the failure of the unrestricted Type II argument, not a counterexample within the stated classes.

## 5. Type I leaves a larger range

At `m≥5000`, every Type I lift of debt one satisfying (7) has

    Q ≤ (m+19)²/380−16/19.                                            (10)

In particular the same upper bound holds for either type by (9). In I write

    tK=4F A²+1,             t≡3 mod 4.

Here t is not the lift quotient, which is `(V+pA)/K`. Necessarily `F≥11`: the congruence gives `(−F/K)=1` and `(F/K)=−1`; for odd primes `r|F`, `(r/p)=(−K/r)=(r/K)` by reciprocity and `p≡−K mod r`, also `(2/p)=(2/K)` if F is even since then `p≡−K mod 8`. Thus `(F/p)=−1` and the small primes through 7 are positive in all the stated Mordell classes.

* If `Q|V`, `FA≤D`, giving `Q<(20 D²/11+5)/(3n)`.
* If `Q|A`, put `A=Qa`. We have `t=5+jQ`, `j>0` since t is positive, `Q≥11`, `t≡3 mod 4`. Thus `4F a² Q=n+jK`, so `l=(j+5n)/Q=20F a²−jn` is a positive integer and `4F a²+n²=l K`. As n is even, `4|l`. Consequently `Q<(20D²/11+5n²)/(4n)`.

Both bounds are strictly smaller than (10): `20D²/n=(6m+n)²/(20n)` decreases for `54≤n<6m`, so use its value at 54 and `5n/4<7.5m`. The resulting inequalities hold at `m≥5000` by expansion.

The remaining case is `F=Qf`, again `t=5+jQ`, `j>0`. Thus

    4f A²=n+jK,    j≡2 mod 4,    3|j,      f A V=D,
    Q=(20D²/(f V²)−5n−j)/(jn).                                      (11)

Here `3|j` uses `3|fA`, `3|n`, `3∤K`. If `n=54`, then `f V² j≥18`: immediate if `f≥3`, and otherwise `3|A` so `9|j`. Hence `Q<(6m+54)²/(20·54·18)`, strictly below (10). For `n≥114`, use `j≥6`, `f V²≥1` and the positivity of the numerator:

    Q ≤ [(36m²−120)/n+12m+n−100]/120.

The right side is strictly convex, and its maximum on `[114,6m]` for `m≥5000` is at 114, giving exactly (10). Equality requires `n=114, j=6, f=V=1`. ∎

## 6. Equality pays at displacement 3Q

Under the residual hypotheses, equality in (10) gives, with `B=(m+19)/10` an odd integer,

    Q=(5B²−16)/19,       m=10B−19,       p=(6Qm−1)/5.                 (12)

Assume `B≥1000`. Use the side with `d=6Q`, `G=(m+9)/20=(B−1)/2`, displayed debt three, full credit, old level `k=(54Q+1)/5`. The old and new direct denominators are

    x_old=3Q(B−1)   →   x=3QB,     K=(114Q+1)/5=6B²−19.

Now `F=Q,A=3B,V=1` give `4FA²+1=(5+6Q)K`. The Type I quotient `h=(1+pA)/K=5+6Q−3B` is positive. We obtain the genuine payment

    4/p=1/(3QB)+1/(3pQBh)+1/(Qh).                                    (13)

This holds identically as a polynomial construction on `p=P(B)/19` with P as in §7, independently of any old lift. The old credit and new credit have gcd `3Q` and 3 is paid. Neither old integral denominator is kept: `Qh>x` and the p-slot changes from `5p x_old` to `p x h`. Here `n=114=6·19` is not six times a square, so the change does not merely select a different debt in (2).

**Old minimum.** Reset h and t for the competing lifts. Put `D=3(B−1)`, `k=(54B²−169)/19`. A competing lift of debt `z=1,2` has `x_old=F A V=QD`, gcd A and root `A z`. If Type II, `k|V+A z²`, say `V+A z²=h k`. If `Q|F`, `V+A z²≤4D+1<k`. Otherwise `h≤(4x_old+1)/k<5B`, and modulo Q one has `h≡5V` if `Q|A`, or `h≡5A z²` if `Q|V`. These are equalities since the right sides are `≤20D<Q`. Thus `A z²=54Q V` or `V=54Q A z²`. Either forces `9|D` although `3∤B−1` since `3∤m`.

In I write `t k=4F A² z²+1`. The same three cases as in §5 give

    U L k=36 z²(B−1)²+C U,

where `(U,L,C)` equals `(F(V/Q)²,t,1)` for `Q|V`, `((F/Q)V²,j,−54)` for `Q|F`, or `(FV²,l,54²)` for `Q|A`, using `j,l` from §5 with `n=54` and inserting `z²` with the square. In particular U and L are positive integers. Since `k−54²>2.79 B²`, `UL≤52`. Clearing 19 gives

    |54UL−684z²| B² ≤ 5472B+2736+(169+19·54²)52.

But the absolute coefficient on the left is at least 18 for `z=1,2`, impossible at `B≥1000`. Thus the old unrestricted minimum is three. This uses no simultaneous prime hypothesis.

A CERTIFIED finite example of (12) is `B=19619`, `Q=101290831`, `m=196171`, `p=23844388329721≡1 mod 840`; the last three numbers are prime (trial division through their square roots). **Here `8803|p+1` pays elsewhere**. Section 7 deals separately with this concern.

## 7. WILD controls on the Type I edge

Subject to Schinzel H there are infinitely many instances of §6, with `p≡1 mod 840`, where only `5p+1` is active through price five and no negative label at that shift admits an NF1 payment. This is a different supply from §§2–3: both Q and m are growing; we cannot prescribe arbitrary N.

Put `P(B)=60B³−114B²−192B+361`, so `p=P(B)/19`. Ask that Q, m, p, all the eight shifts `(ap+b)/(a+b)` for S of §2 at `J=5`, and the four forms

    B,    R=(3B−5)/76,    T=(20B²−3B−69)/2,    Uₘ=(30B²−57B−1)/38      (14)

are prime. Indeed `(p+Q)/4=2RT`, `(p+m)/4=BUₘ`. For irreducibility the quadratics have nonsquare discriminants (`320`, `5529`, `3369` before scaling). For the nine cubics `aP+19b` in the order

    (1,0),(1,1),(1,2),(1,3),(1,4),(1,5),(2,1),(3,1),(4,1)

respective primes at which they remain cubic with no root (check the residue classes) are

    7,7,11,23,17,11,17,23,31.

All polynomials have positive leading coefficients, and none are proportional by the coefficients. To see admissibility, prescribe the following local values of B at every prime through 36, to sufficiently high fixed precision:

    prime    2  3  5  7 11 13 17 19 23 29 31
    B        3  2  3  5  7  8  2  8  3  1  1

Substitution gives unit values for the whole list at each place, including the displayed divisions (at 19, `5·8²−16=304` and `Q=16` locally; `3·8−5=19` and `30·8²−57·8−1=1463=19·77`). These also give `p≡1 mod 840` and `B≡3 mod 8`, so `m≡11 mod 20` and likewise Q. The prescription is only to sufficient precision, not an assertion that those central values are global integers. For example take precision exponent 10 at each listed prime; all coefficients in the progression parameter are then integral by expansion. The total degree is 36 and all further primes exceed 36 with all leading coefficients units. This proves admissibility, hence H supplies the primes.

Just as in §2 only `5p+1` is active through price five. No other shift of price ≤5 can give NF1: the progression gives `p≡9 mod 16`, but at price 4 an odd divisor `f≡−p mod 16` has `f≡3 mod 4`, hence `(−4/f)=−1`. At Q and m, WILD leaves only the Type I test `X≡5Y` with `XY|(p+Q)/4` or `XY|(p+m)/4`, at that respective modulus. Modulo m the factors B and Uₘ give `19/10,−1/38`. The nine ratios `B^e Uₘ^f` with exponents in `{−1,0,1}` reduce to `1,19/10,10/19,−1/38,−38,−1/20,−20,−361/5,−5/361`. For each such `u/v`, `0<|u−5v|<m` for large m. Modulo Q consider `2^e R^f T^g` with the same exponent range. The product RT equals `−1/40` modulo Q, and R is a nonconstant affine expression in B. For `f=g` one gets `2^e(−1/40)^g`, never 5. Otherwise equality would give a nonconstant power of R, exponent `±1,±2`, equal to a fixed nonzero rational modulo Q. In `ℚ[B]/(5B²−16)` neither R nor its square is rational (both have nonzero linear term after reduction), so clearing denominators gives a linear remainder `cB+d` with `c≠0`. It is nonzero and of size `<Q` for large B, impossible. This excludes every negative label as claimed. ∎

The fixed-input opening in §§4–6 is the `Q|F` branch of (11). It changes type while retaining Q as a factor, even though no Type II payment with this factor and credit can exist at these sizes. Reaching equality is restrictive: the sharp input itself is a polynomial locus. No argument here forces an arbitrary residual split onto this locus, or supplies the divisor in (3) at that split.

## 8. Simultaneous locks without a planted payment

Now let **any** split be given at the prescribed prime as in §1, with Q prime and m squarefree. We do not assume (1). Suppose for integer `U≥3` that

    U²<m,       Q≥10⁵ m U⁶.                                          (15)

For **all but at most one** of the integers `y≤U`, `y>0`, `y≡±3 mod 10`, the following full-credit lift has unrestricted minimum y:

    G_y=(m+y²)/20,   x_y=6Q G_y,   k_y=(1+6Q y²)/5,
    F=G_y,    root=6Q y,    gcd=6Q,    quotient 5.                     (16)

The formula is FIVE §1, and directness follows as in (2). The possible exception comes solely from Type I. In particular at the §6 split **with m squarefree** (as on the prime-m supply of §§7,10), for all sufficiently large B and every U satisfying (15) with `U≥5`, there is **no** exception, as the paid Type I level K has `n=114≤6U²` but `114/6=19` is not square. These assertions are about level minima, not graph isolation. No §6 example meeting (15) is exhibited, nor is the one-exception allowance shown sharp. Outside (15), [review E §2](../../data/z133/xreview/REVIEW_INVERSE_OPUSE.md) reports a Type I competitor at `m=491`, `Q=10711`, `y=7`.

**Type I rigidity.** In fact among **all** direct `K=4QD−p=(1+nQ)/5` with `1≤n≤6U²`, there is at most one n supporting any Type I lift of debt `z≤U`. No divisibility by 3 required. Use `D=(6m+n)/20<.6m`, and `x=QD=F A V` as in §§5–6. The Type I relation is `tK=4F A² z²+1`. As there, for positive integers W,L,

    W L K=4D² z²+C W,

where `(W,L,C)` equals `(F(V/Q)²,t,1)` for `Q|V`, `((F/Q)V²,j,−n)` for `Q|F`, or `(FV²,l,n²)` for `Q|A`. Here `t=5+jQ` in the last two cases and `l=(j+5n)/Q` in the last, as in §6. Put `J=n W L`. Since `C≤n²`, `WL(K−n²)≤4D²z²`. From `K−n²>nQ/6` we obtain

    J/z² ≤ 24D²/Q < 9m²/Q,
    Q J/z²=(6m+n)²/20+(5C−L)W/z².                                   (17)

The last summand has magnitude at most `6n² WL/z² ≤54n m²/Q`. Consequently `|Q J/z²−(9/5)m²|≤2mn`. For two competitors the rational values `J/z²` then differ by at most `24m U²/Q<1/U⁴`, forcing equality since distinct values are separated by at least `1/(z₁²z₂²)≥1/U⁴`. Comparing (17) again, the two squared terms divided by 20 differ by at most `648 U²m²/Q<.6m`, so n too must be identical. This second comparison uses the positive linear coefficient in n.

**Type II at (16).** Set `D=x_y/Q=6G_y`. Consider a competing `x_y=F A V` with `z<y`, so `V+A z²=h k_y`. If `Q|F`, the left side is at most `D(1+z²)<k_y`. Otherwise `h≤2x_y U²/k_y≤6m U²<Q`, and if `Q|A` we have `h≡5V mod Q`, whereas if `Q|V` we have `h≡5A z² mod Q`. The right sides are ≤`5D U²<Q`, forcing equality. The first gives `G_y z²=F y² V²`, the second `G_y=F y² A² z²`. Every prime of y occurs in `G_y` with exponent at most one (squarefree m, `y` coprime to 10). Hence the first forces `y|z`, and the second is impossible. This proves the theorem.

**Longer range when `Q≥10m²`.** Then all `y²<m` in (16) attain their unrestricted minima without (15). Indeed the Type II argument just uses `Q>6m y²`, and in Type I `n=6y²<6m` still gives `K−n²>nQ/6` for `m>18`; hence the first bound of (17) contradicts `J/z²≥n/z²≥6`. For `m≤18` the only allowed m is 11, and `n=54`, `Q≥1210` gives `K−n²>0` though not necessarily `>nQ/6`. In this case `D=6`, `z≤2` gives `4D² z²≤576<K−n²` already. ∎

## 9. Strict moves at the given split

Assume (15), or the last case of §8 with any `U²<m`. Let m grow, `U≥(log m)³`. Then at this **one** split there are `≫ U/log U` distinct y in (16) with a strict whole-debt move to another (16) of smaller minimum, relative to Dirichlet GRH as in §0. The number of distinct arrivals is `≫ U/log m`. Primality of Q and the squarefree residual support remain inputs; these conditions are not claimed for every active shift.

Take a prime `U/4<q<U/3`, `q≡1 mod 10`, `(−m/q)=1`. We have `≫U/log U` such primes. Indeed `(−m/q)=(q/m)` by reciprocity. The odd squarefree `m≡3 mod 4` is coprime to 10; the Jacobi character times any character mod 10 is nonprincipal. Use a fixed nonnegative smooth bump w of positive integral supported inside `(1/4,1/3)`. For each character ψ modulo 10 or 10m arising from the two projectors, the smooth GRH explicit formula gives `∑ Λ(n) ψ(n) w(n/U)=1_{ψ principal} U∫w+O_w(√U log(2mU))` (compare `de7a7cce0:notes/z133/SKEW.md` §3). Prime powers and the primes dividing m contribute `O(√U log U+log m)`. These are `o(U)` in this range. Thus the two projectors have a positive main term, giving the count.

Start at `y=3q`. For a representative `0<r<q` of a root of `−m mod q`, one of

    r, r+q, r+2q, q−r, 2q−r, 3q−r

is `±3 mod 10`. Indeed for `r mod 10` the first three cover `{3,7},{2,6},{1,5}` and the other three cover `{8,4},{9,5},{0,6}`. Choose any such z. Then `z<3q`, `q|G_z`, so **the next full credit `6QG_z` contains the preceding debt `3q`**. The first and second denominators both change (and the quotient stays five). One exceptional level from §8 costs at most one start and `O(log m/log U)` q as arrivals: at a fixed z all these q divide `m+z²<2m`. This is `o(U/log U)`; the same multiplicity bound gives the number of distinct arrivals. Thus the comparison is between actual unrestricted minima. There is no lower bound for the ratio beyond strictness.

Without GRH the six-residue step and its exception count apply to any supplied set of such q. If there is no exceptional y, even one q suffices. For example `q=3^(2a)` with `a≥1` works as a composite substitute when `m≡2 mod 3`, `3q≤U`: the unit square roots lift by Hensel, and for `q≡−1 mod 10` negating all residues in the table gives the same conclusion. This last assertion is not a prime-count estimate. None of these strict moves forces the terminal divisor.

## 10. Several moves into the Type I payment

Under the same Schinzel H input as §7, for any **fixed** j one may reach (13) by a chain of j strict whole-debt moves, keeping that section's WILD controls. Only the last move changes type. This is a separate programmed family, not a way to choose the next root on an arbitrary arrival.

Take `j≥1`, `y_j=3`. Choose primes `y_i≡3 mod 10` backwards for `i=j−1,…,1`, each sufficiently large compared with all later ones and the primes of §7. Require

    B ≡ (19−y_{i+1}²)/10 mod y_i.

This prescribes `m≡−y_{i+1}² mod y_i`. All §7 prime polynomials may be kept units: at the first new center `B=1` (successor 3) their values are nonzero rationals (`Q=−11/19`, `m=−9`, `p=115/19`, and the four in (14) are nonzero). At every later center B is negative with large magnitude, avoiding the finite set of roots of the same polynomials. Choose each new prime by Dirichlet beyond all prime divisors of the nonzero numerators and denominators there. Thus the §7 admissibility argument still applies and we obtain arbitrarily large prime inputs. Since `Q≍m²`, (15) holds eventually with `U=max(5,y₁)` fixed, and §8 gives every old minimum (16) on the list. Each new prescription supplies `y_i|G_{y_{i+1}}`. Finally `3|3QB` in (13). This proves the assertion. **The completion does not depend on the chain**, and the fixed-list supply does not iterate §9.

## 11. Composite donors avoid GRH in the longer range

Keep Q prime, m squarefree, `Q≥10m²`. The onset `m₀(ε)` is ineffective by Siegel; this proof supplies no computable threshold. At every such split with m sufficiently large, for fixed `0<ε<1/4` and

    m^(1/4+ε) ≤ U < √m,

the §9 construction gives at least `U m^{−o(1)}` distinct starts and at least `U m^{−o(1)}` distinct arrivals, without GRH. Here q need not be prime. This is a fixed-p result about strict drops, not their sizes or subsequent steps.

For odd q write `ρ(q)=#{r mod q:r²≡−m mod q}` and `χ=(·/m)`. By CRT, lifting at odd primes outside m and the squarefree hypothesis at the ramified primes, on odd q

    ρ(q) = ∑_{d²ab=q} μ(d) χ(b).

Indeed at a prime not dividing m the local series is `(1−X²)/((1−X)(1−χ(r)X))`, with `χ(r)=(−m/r)` by reciprocity; at ramified primes the local series is `1+X`. The letter r here denotes a prime in the local factor. For `T=U/3` or `U/4` this yields, with `η=η(ε)>0`,

    ∑_{q≤T, q≡±1 (10)} ρ(q)
      = (T/5) L(1,χ) ∏_{r|10, r prime}(1−χ(r)/r) ∏_{r∤10, r prime}(1−r^{-2})
        + O_ε(T m^−η).                                                (18)

For the proof use the projector `(1+χ₅(q))/2` on `(q,10)=1`, with `χ₅=(·/5)`. Terms with `d>m^(ε/16)` cost `O(T log m·m^(−ε/16))` by the divisor sum. For the other d coprime to 10 put `X=T/d²` and `Y=X/m^(ε/4)`, so `Y≥m^(1/4+ε/2)` for large m. Sum over `ab≤X`, `(ab,10)=1`, with weight `ψ(a)ψ(b)χ(b)`, `ψ=1` or `χ₅`. For `b≤Y` the a-sum is `(2/5)X/b+O(1)` in the untwisted case and `O(1)` otherwise. For `b>Y`, sum over `a≤X/Y` first, bounding the b-sum by `O_ε((X/a)m^−η₀)` for some `η₀>0` via Burgess at both endpoints. Indeed χ and `χχ₅` are primitive with squarefree conductors m and 5m, so Burgess applies with every positive integer r (take `r>1/(4δ)` at lengths `≥m^(1/4+δ)`, e.g. `δ=ε/3`). The exclusions at 2,5 use fixed dilations only. For the untwisted harmonic b-sum use Burgess on `[Y,m]` and Pólya–Vinogradov beyond m: the prefix bound is `O_ε(t m^−η₀)` on that interval and `O(√m log m)` thereafter. Partial summation thus extends the sum to infinity at power-saving cost, absorbing logarithms by reducing η. Summing over d and extending the absolutely convergent d-product proves (18).

Subtract the two estimates. Siegel's lower bound gives mass `≥U m^{−o(1)}`. Discard the q dividing m, of total weight `m^{o(1)}`. For the others a nonzero root exists whenever the weight is positive, and `ρ(q)≤2^ω(q)=m^{o(1)}` as an upper bound. The six alternatives of §9 apply at composite q too (`q≡−1 mod 10` by negating the residue table). All these starts and arrivals have their displayed minima by §8. For fixed arrival z every such q divides `m+z²≤2m`, so there are at most `m^{o(1)}` starts per arrival. ∎

## 12. All levels carrying Q

Here Q is prime, m squarefree as in §8. Take `Q≥200m`.

**Large debts on the inverse list.** Among **all** y in (16) with `y²<m`, the number failing to attain the unrestricted minimum is

    ≪ (m²/Q) m^{o(1)}.                                                (19)

In particular §11's conclusion still holds for `Q≥m^(2+ε)/U` in place of `Q≥10m²`, as m grows. This includes §6 when m is squarefree (e.g. §7's prime m), for `U` a fixed positive fraction of `√m` and small fixed ε; these are strict moves, not a way to enter (13) with the resulting debt.

First rule out a cheaper Type II lift at (16). Repeat §8 with `z<y`, `n=6y²`. We have `k_y>nQ/5`, `D<.6m`, so `Q|F` is still impossible, `h≤2x_y y²/k_y<m`, and `Q|A` still forces `h=5V` as before. If `V=Qv`, write `5A z²=h+iQ` so `5v+i=nh`. Since `iQ=5A z²−h>−Q` by `h<m<Q`, we have `i≥0`; zero is the same forbidden equality as in §8. If positive, both i and v are `≤5D y²/Q` (use `A v≤D` and `A≥Q/(5z²)` for v). Thus `5v+i<6y²`, impossible.

For Type I at (16), `Q>30n` still suffices for (17); thus `W L<9m² z²/(Qn)<2m²/Q`. Reduce `W L k_y=4D² z²+C W` modulo D. Since `n=20D−6m` and `k_y=4QD−p`,

    D | W (L p+C′),       C′=1,6m,36m²

in the three respective cases. This is **nonzero** and independent of y for fixed W,L and case. If any exceptions occur then `Q<2m²` so it is polynomially bounded in m. In particular already `Q≥max(200m,2m²)` leaves no exceptions. Factoring it determines D up to `m^{o(1)}` choices, each determining y. Counting the pairs W,L proves (19). To extend §11 discard the exceptional starts and at most `m^{o(1)}` starts per exceptional arrival; the total `≪U m^{−ε+o(1)}` is negligible. ∎

**Uniqueness for small debts.** Suppose `Q≥1000m^(3/2)`. At **any** direct `K=4x−p`, `Q|x`, write `x=QD`, `n=20D−6m`, so `0<n<6m` and `n≡14 mod 20` (not necessarily divisible by 3). There is at most one K admitting **any** lift of debt ≤2, and all such lifts must be Type I. In particular if a payment satisfying (7) exists outside `n=54`, then the old direct level in (16) at `y=3` has unrestricted minimum three and can transfer to it. This supplies a minimum, not a payment. For payments under (7), the overlap `1000m^(3/2)≤Q≤(m+19)²/380−16/19` opens only at `m≳1.44·10¹¹`. At `Q≥81m²/14` the uniqueness statement is vacuous: the strict first bound of (17) would give `14≤n<81m²/Q` for any Type I competitor of debt ≤3.

In Type II at `z≤2` write `V+A z²=hK` as before; `h≤5x/K≤25D<Q`. If `Q|F` this fails by `5D<K`. If `Q|A`, `h≡5V mod Q` is exact; if `Q|V`, `h≡5A z² mod Q` is exact. Hence `A z²=nQ V` or `V=nQ A z²`. Either implies `n|z²(5p+1)` using `5p+1=20F A V−nQ`. But `n/2` is odd and `2 mod 5`, whereas odd divisors of `z²(5p+1)` are 1 or 3 mod 5 for `z≤2`.

In Type I even `z≤3` gives at most one K. Indeed (17) and its error bound hold since `Q>30n`, so `n≤J≤81m²/Q`. Two rational values `J/z²` differ by at most `324m³/Q²<1/81`; they must coincide. The second comparison in §8 bounds the difference of the squared terms divided by 20 by `54(n+n′)m²/Q≤8748m⁴/Q²<.6m`, forcing `n=n′` as claimed. ∎
