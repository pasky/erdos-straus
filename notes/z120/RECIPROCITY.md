# Reciprocity at the Hardy exit

## 0. Result

Result: A half-score forces both Hardy gates on the negative half; growing-degree polynomial minorants can have the wrong sum, and even the divisor-discounted K₄ test (19) fails in every hard class via a fifth, rational shift.
Label: PROVED (§§1–2 relative to LADIC §6 and WINDSEMI §§5,7,18; §§3–6,8–11 additionally relative to the prime and counting inputs specified there; §§13–14 relative to fixed-AP PNT, Bombieri–Vinogradov and Mertens, additionally (3) for the faster version of §13; §15 projective lemma relative to the same word algebra); CONDITIONAL on Dickson (§7); EVIDENCE (§§12,15).
Scope: Exact decoder and scoped obstruction to picking a paying index, not an obstruction to ES or a proof of existence. The failures are at **soluble primes**; no external priority claim.
Review: cross-model (Opus 5.5, scoped to the sections audited at `4e3cc6b04`: [RECIPROCITY](../../data/z120/xreview/REVIEW_RECIPROCITY_OPUS.md)).

> **Erratum (z120, Dec 28):**
>
> * §0: the all-six-class assertion is for (19), not every preceding minorant obstruction; use each theorem's stated progression (in particular B,C,E on 1 mod 840).
> * §13.2, t free: one of u,w is ≫a. Either v≫√a, or both u,w≫√a by the two product inequalities. Choose the ≫a and a distinct ≫√a digit, then sum the third harmonically; it fixes the other two residues, costing O(Z³a^(−3/2)) overall.
> * In §13.4 the log exponents independent of L come from Markov for τ(N), the (25) Euler product above Z^100 and §13.3’s τ averages. The broader charging interpretation is Assessment.
> * In §14 use (29) as the soft-root upper sieve for the indicated distinct forms by independent activation and the fixed-dimensional fundamental lemma (cf. z116 REMDESC §22.2). The margin 7(1−1/√2)−2≈.05025 absorbs the remaining (log Z)^O(1) factors.

Triage: BARRIER-SCOPED
STATUS delta: none

**Reading order.** A (§2) eliminates the two integer gates from the fixed-p inequality. The first pass's main obstruction is D (§9), which puts misses with both signs right strictly *inside* any finite list of open inverse boxes. To check D read A, (3)–(5) and §8; no prime-selection sieve beyond (3) and Linnik is needed for C or D. B (§§3–6) is a separate sequence: in addition to the sign of the least nonresidue we prescribe its actual Hardy word while suppressing all very large threshold readings. The arithmetic reason for the distinction is that the two readings can trade size. E (§10) covers arbitrary **fixed** mixed polynomials by choosing which construction to use, not by assuming the same sequence has all properties. F (§11) still defeats univariate polynomial weights after cutting all the way to K₄. These moment results refer to the displayed weights on G of §3 (or signed extensions nonpositive on the other misses), not all possible uses of reciprocity.

**Second pass:** start with (4)–(5), (19) and §13. Theorem G **refutes** (19) by putting exponentially many different shifts on one rational shift. §14 is independent of that construction and rules out compensating by enough divisor discount, even after including both missing shifts. For (19) itself either proof suffices; §14 alone gives `≫X/log⁵ X` failures per class in every sufficiently large dyadic interval. §15 gives the remaining *actual* six-fibre tests.

`W` = `notes/z116/WINDSEMI.md`, `L` = `notes/z115/LADIC.md`. Isaacson = arXiv:2612.36235v2, Theorem A, Corollary B/Table 1 and Theorem C (unrefereed). Below I derive the specific kernels needed, without assuming the preprint.

| Screen | Where it enters |
|---|---|
| F1 odd squares | W (5) makes the gate H=−1 impossible at unit indices. No implication about scaled solutions. |
| F2 8/131, 8/241 | 131 is outside the 1 mod 8 hypothesis. The 4 in the inverse map and W §18's decode do not supply the extra even multiplier for 8 at 241. |
| F3 composites | The inverse labels and the variable changes in the spectral sum use a field. In particular at 4545 the I peak at 41 does not pay II (W §18). |
| F4 restricted | W §18 allows both types. The replay has peaks on the 14 (★) zeros, the three López Type A misses and 3361; the obstruction primes themselves have an explicit peak. |

## 1. Two cusps, one sign problem

Fix a prime p≡1 (8). For 1≤y<p set x=(4y)⁻¹ in the same interval, a=2y in the field, j=J_y(p), k=J_x(p), H=H_p(y)=H_p(x), and

    b(a)=1−j−y/p,   b(1/a)=1−k−x/p,   C(a)=H−1.

Write P(r)=((r/p)), f(r)=(−1)^r on least positive representatives, f(0)=0. Thus f=2P−4P(·/2) including zero. With c(r)=cot(πr/p), t(r)=tan(πr/p), c(0)=0, the sawtooth and cotangent forms are

    b(a)=Σ_r f(r)P(ar)     = (1/(2p)) Σ_r c(r)t(ar),
    C(a)=(1/2)Σ_r f(r)f(ar) = (1/(2p)) Σ_r t(r)t(ar).

Indeed the first sawtooth equation is L (8), the second W §§5,7,11. For the cotangent versions the additive transforms with negative exponential of P and f away from zero are i c/2 and i t respectively (geometric series, or c(z)−2c(2z)=t(z)); both have mean zero. Apply Parseval. In particular C(a)=b(a)−2b(a/2), and C is invariant under inversion. These signs matter: neither b nor C has a nonzero first moment twisted by the even character χ=(·/p), by negation. Isaacson's class-number example (Corollaries 5.7–8) uses an **odd** character.

For any multiplicative ψ (including 1 or χ) the mixed second moment is exactly

    Σ_a ψ(a)b(a)b(1/a)
      = (1/(4p²)) Σ ψ(r/(2u)) c(u)c(v) cot(πr/(2p)) cot(πs/(2p)),

where a runs over units, u,v are nonzero centered representatives, r,s run over odd integers of absolute value <p with rs≡4uv mod p. Indeed choose r≡2au, s≡2v/a; each tangent is **minus** the corresponding cotangent. There is no diagonal rs=4uv: the discrepancy is an odd multiple of p. In particular simply retaining a positive rational diagonal cannot work, even before imposing the H gate.

One gets Σ_a |b(a)b(1/a)| ≪ p^{1+o(1)}. Bound each cotangent by O(p) over the absolute index. For dyadic |uv|∼U, |rs|∼V, max(U,V)≫p. With signs fixed there are O(UV/p) possible pairs of products by counting in a residue class on the larger side, each with p^{o(1)} splittings by the divisor bound. Summing proves the claim. Likewise Σ_a |b(a)|≪p log²p by the single kernel. The cross bound therefore holds for Σ_y |jk| too. This is not small enough to handle W §18 and says nothing about the sign of a contribution after the gate.

## 2. Remove both Hardy gates (PROVED relative to W)

Put

    E_y=4y(1−b(1/a))−p−1/p,        R_y=j(E_y+2y−j)/(y+1)².

This is W §18's E and R. No relation to the (★) count R(p). The following step is useful for expanding a global inequality: **no level-set indicator of a Hardy sum is needed**.

**Theorem A.** At any y of negative character, `R_y≥1/2` **by itself** implies `H=−1`, `j>0`. In particular it pays ES, and at every such negative label `R_y=1` or `R_y<3/4`. The peak decodes to precisely W §18's two `(1,y)` lines. The denominator p is fixed, prime 1 mod 8. This does not assert attainment.

**Proof.** Write A,B for W's doubled lower and negative upper shears. As in W §§5,7,18 let the core of `[[p,−2x],[2y,(1−4xy)/p]]` after stripping exterior B powers have n alternating nonzero exponents `−z₁,…,−z_n`, starting and ending at A; write D for the core. The first column fixes this core, as the remaining ambiguity on the right is a B power. For arbitrary H the readings are

    Σ σ_i=1−2H,   σ_i=sgn z_i,   j=H+Σ_odd z_i,    l=H+Σ_even z_i,
    E_y=4yl−tr D.                                                      (1)

Indeed Ω is the sum of exponent signs of the core by W §18 (the argument does not use H=−1); α is H−j and β is H−k. Multiplying the displayed matrix on the right by B^k makes its trace −E_y and the sum of the two exterior B exponents l. This gives (1). From here in the proof we impose the negative character. We have n odd and `Σ σ_i≡3 mod 8` by W (5), since H≡−1 mod 4. In particular n≥3. Below K of a list is the absolute negative continuant of its doubled digits, K(empty)=1. Then K(z)=2y, |tr D|<4y, by W §18.

Here are coefficient details to handle the **wrong** signs in the proposed exit. Put `X_i=|z_i|−1` and `Δ=Σ_i (−1)^{i−1}σ_i`. At zero excess

    j₀=(1+Δ)/2,     l₀=1−j₀.

The coefficients of y are nonnegative by the determinant expansion in W §18. Recall its bounds: in a complementary interval of length h the unit K is at least `h+1+2Σ r(h−r)`, summing over internal sign changes after r. In y the linear coefficient at i is the product of the two complementary K's, hence at least `i(n−i+1)`. It is at least this **plus 4S** for n≥5, where S counts all switches internal to the two complementary intervals. Indeed a switch in length h≥3 contributes at least 4; at h=2 the other interval has length ≥2. Mixed coefficients for a pair of distinct excesses are at least `2(n−1)`. An alternating sign sum on any interval has absolute value at most its number of switches plus the parity of its length (cut into constant runs and use parity).

* **j<0.** The n=3 case cannot occur here since its digits are all positive. It suffices that `y≥(4−8l)(−j)` by (1) and the trace bound. Suppose the product is positive. Discard excesses on positive z in the right side, increasing both factors. The constant term `4Δ (−j₀)` is nonpositive. At a retained odd slot the linear coefficient is 4Δ, at an even slot −4(1+Δ). These are ≤4S: in the first case Δ≤−1+S (two even complements), in the second Δ≥1−(S+2). The only quadratic terms are mixed with coefficient 8, proving the bound. The case j=0 is immediate.
* **j>0, mixed signs, n≥9.** It suffices that `y≥(8l+12)j`. Again assume the right side positive and keep only excesses on positive z. The constant `(20−8j₀)j₀≤12` is beaten by the constant of y, at least `(3n−1)/2`. At an odd slot the coefficient is `16−4Δ≤12+4S`; at an even slot `4+4Δ≤8+4S`. These follow by the same alternating bounds, now with positive current sign. The linear comparison thus holds except possibly at endpoints for n=9,11. There the other interval contains a switch (otherwise the sign sum would be 2−n, not 3 mod 8). Its first switch adds at least `2(n−2)` instead of just 4, covering the shortfall. Mixed coefficients suffice as before.
* **j>0, n≤7.** At sign sum 3 use W §18 directly. The only other possibility is −5, requiring a positive digit to have j>0. So n=7, with just one positive digit T and it must be in an odd position. Then `j≤T, l≤0`. Both diagonals of D are positive if T is interior; at an endpoint only the diagonal omitting T is negative, of magnitude at most `2y/(2T)` since the next sign is opposite. These signs follow by the continuant recurrence: the diagonal omitting one end has sign the negative of that end's sign when the lower left is positive. Thus `2j(E_y+2y−j)≤(4T+2)y<y²` since `y≥7T` by the constant and linear bounds.
* **j>0, all signs equal, n≥9.** All negative would give j≤0. For all positive, `n≡3 mod 8`, `j₀=1,l₀=0`. The comparison `y≥(8l+12)j` holds coefficientwise for n≥27. For n=19 its constant is short by 2, recovered by any nonzero excess. For n=11 its constant is short by 6; if the endpoints are unchanged any interior excess suffices (linear gain ≥12). If an endpoint changes, its end digit is ≥4 after doubling, so the diagonal omitting that end has magnitude <2y/3 by the recurrence. Hence |tr D|<3y, and now `y≥(8l+10)j` suffices. Here the constant is short by 4 and each endpoint unit of excess gains 1, each interior one at least 12. For only endpoint excesses i,h with `1≤i+h≤3`, use `y=6+11(i+h)+20ih`, `tr D=−22−20(i+h)`, `j=1+i+h,l=0` directly: the minimum of `(y+1)²−2j(E_y+2y−j)` is 28. Finally the all-unit cases at 11 and 19 have top left −n, `y=(n+1)/2` even, so `p≡−n≡5 mod 8`, excluded.

This proves automatic gating; W §18 gives all remaining conclusions. ∎

Thus the full test is a **quadratic polynomial in two Dedekind differences** with explicit coefficients depending on y, and the negative projector `(1−χ(y))/2`; there is no need to Fourier-expand `1[H=−1]`. For instance, any nonnegative weights on the negative labels giving `Σ w_y(2R_y−1)>0` would suffice. The mixed kernel of §1 is only one part of such a sum. Even the inequality for `w_y=R_y²` is false at 193 (see replay below).

## 3. Which positive sum rules cannot work?

**Theorem B (PROVED relative to the inputs below).** Fix `0<κ<1/3`. On an infinite sequence of primes `p≡1 (840)` put

    G={1≤y<p : H=−1, j,k>0, R_y,R_x>0},
    P={1≤y<p : χ(y)=−1, max(R_y,R_x)≥1/2}.

Then ∅≠P⊂G. For the same primes, let `D_p=exp((log p)^κ)`. We have:

1. Every y∈P has `max(j,k)≤p/D_p`. Yet G contains an inverse pair with `max(j,k)≫p` and **both scores bounded below by a positive constant**. In fact one index is the *least* nonresidue q, fixed along the sequence. One can take arbitrarily large such q, not every q. The constants for this pair can depend on q.
2. For all nonnegative integers A,B,C,D with `A≠B` and `A+B+C+D≤(log p)^κ`, simultaneously,

       Σ_{y∈P} w_y ≤ D_p^(-1) Σ_{y∈G} w_y,    w_y=j^A k^B R_y^C R_x^D.          (2)

   Even `Σ_{y∈G} w_y (2 max(R_y,R_x)−1)` is **strictly negative**. This persists for any nonzero nonnegative mixture of these weights. The last assertion needs one **strict** miss of large weight, not just the mass ratio. Replacing max by the single R_y also fails. For any fixed nonnegative *real* exponents with A≠B the same conclusions hold (see §6).

Hence even on the doubly positive part with the exact winding gate, a one-sided argument trying to force half by these asymmetric powers gives the wrong inequality on some primes. This is not about arbitrary moment methods: in particular the balanced powers A=B, sign-changing combinations, and weights targeting position in the inverse interval are **not** excluded. P refers to threshold successes, not to all other ways a word could pay. The actual successful set is nonempty in the construction. No failure of ES is asserted.

The proof uses W §18, elementary continued fractions, and three local-to-prime inputs already in the repository. I specify the imports to distinguish them from the new ingredients. `BLIND`, `STEER` mean `notes/z111/{BLIND,STEER}.md`, `Y79` means `notes/z79/WILD_ES.md`.

* BLIND §§2–3: the smooth moment bound and the **potential** argument for general unit residue classes excluding squares, with all fixed moments of their multiplicities logarithmically bounded (Mertens). We will need to pin a much *thinner* class set at one prime than the statement of BLIND allows.
* STEER §§2–3: the projection envelope and late-load estimate. Y79 §9.2: local lemma, digit energy and ordered minorant. Below I also construct a majorant to control the intermediate periods **on the same exceptional primes**.
* Y79 §8 and STEER §4: Landau–Page clean scales, zero-free region, smooth explicit formula, log-free density (7) of STEER, fixed-AP PNT. Specifically along unbounded U, with `X=U^a` for a sufficiently large **constant** a, a nonnegative smooth bump g supported in (1,2), integral I>0, gives

       Σ_{d≤U} Σ_{ψ mod d primitive} |Σ_{p prime} log p · g(p/X) ψ(p) − [d=1] IX| < IX/5.   (3)

  Thus a linear combination of unit cells modulo integers ≤U, considered on the units of their lcm with Haar probability, has prime-log weighted sum differing from IX times its mean by at most IX/5 times its absolute first moment. Indeed every Fourier coefficient has at most that magnitude, only conductors ≤U occur, there is no duplication of primitive inducers, and primes sampled exceed U. In particular every reduced class modulo d≤U contains `≫ X/(φ(d) log X)` primes of this interval. This is a prime-selection input, **not** an estimate of a Hardy lower tail at a prescribed prime. All of these internal inputs, including the formulation of the density theorem in STEER, are used as stated, not independently reviewed here.

### 3.1. Four ways a large reading becomes a short period

For y∈P use W (29) and Theorem A, reversing the word if necessary. In the frame of y,

    p=K₄(t,u,v,w)=(4tu−1)(4vw−1)−4tw,
    y=4uvw−u−w,   x=4tuv−t−v,    j=u+w−1,   k=t+v−1,                 (4)

with all four digits positive and **some digit ≤3**. Indeed x is the inverse partner by direct multiplication and lies below p since `p=4wx−4tu+1` and `x≥2tu` (here `t+v≤2tuv`). The reversed word gives the other j formula. In particular (4) follows also if only x passes. Both scores are positive: in W (29) one has `4v√(u(u−1)w(w−1))≤4v(u−1/2)(w−1/2)<y+1`, and likewise on reversal. Thus P⊂G. Also

    4tuvw≤p≤16tuvw,      jk≤4tuvw≤p.                                   (5)

Free any digit with one of the **remaining three** ≤3; list the single progression for p of difference m, its coefficient in (4). Keep unit classes only. For a largest digit z, this is always allowed (including ties), and `m≤16tuvw/z≤4p/z`. Even if all digits are small this only affects bounded p. The progressions exclude all unit squares: if one admitted a square unit, its root would supply arbitrarily large odd square values of (4), impossible by `notes/z115/MINWIND.md` §2 (the negative Jacobi symbol of the four even HJ digits, rel. `DEDEKIND_ES.md` Cor. 4.1). Equivalently one can use W (5) at such a square, since the four-run negative word in (4) gives H=−1.

Count with multiplicity N_m, including the choice of free position. We have

    Σ_{m≤T} N_m/m ≪ log²(2T),    Σ_{m≤T} N_m^d/m ≪_d log^{O_d(1)}(2T)       (6)

for each fixed positive integer d. In fact m/4 is either `4uvw−u−w` or `t(4vw−1)` up to renaming. It is comparable to the product of those three digits; summing the reciprocals with one bounded digit proves the first assertion. In the first expression, fixing u or w gives a divisor of `m/4+u` or `m/4+w`, and fixing v gives factors of `v m+1`. In the second, fixing t gives divisors of `m/(4t)+1` if integral; fixing v or w gives divisors of m. Use ordinary divisor moments under harmonic weight on the finitely many linear arguments (enlarge to all integers, noting comparability). These arguments do not require a mean estimate for unrestricted K₄ multiplicity.

### 3.2. A long word with the right sign, positive at both ends

For some δ>0 there exist arbitrarily large primes q with **at least** `q^δ` distinct unit classes of p mod q having the following property at every sufficiently large prime `p≡1 (8)` in the class. The label y=q belongs to G, `k∼p/(4q)`, both scores have strictly positive limits, and `R_q<1/2`. The classes themselves consist of nonsquares mod q by W (5) and reciprocity. This is a supply of potential false leads, not an exit.

To prove it take an even integer r tending to infinity. In the core of §2 set `n=2r+1`, first digit `z₁=T` a large positive variable, and the 2r remaining digits of magnitudes 1 or 2. Among the r even slots take `r/2+1` positive signs; among the r remaining odd slots take `r/2` positive. Total sign sum is 3. Require `Σ_even z_i≥2`. With product weights `∏_{i≥2}(2|z_i|+1)^{-1}` this last inequality retains at least half the mass for each sign pattern, by pairing each negative even slot with a positive one, using symmetry and leaving two positive. The sum of the retained weights is therefore

    ≫ r^{−1} (16/15)^{2r},

by the two central binomial estimates and `1/3+1/5=8/15`.

Let d be the absolute continuant of the tail with doubled entries. The lower left of the word D is `2(dT+b)` with |b|<d, top left −d (the signs follow from dominance, or `#negative=r−1`); hence d odd and `(d,b)=1` by determinant one. Also `d≤∏_{i≥2}(2|z_i|+1)`. Take `r` the largest even integer ≤`log U/(4 log 5)` at the clean scales (3), so `d≤U^{1/2}`. Each tail gives `≫X/(d log X)` primes `q=dT+b` in `(X,2X)`, always with `T≫X/U^{1/2}`. At any one q all the prescriptions `p≡−d mod q` are distinct: they specify −d mod 4q as well on p≡1 mod 4, since −d is 1 mod 4. The first column `(−d,2q)` determines a unique word starting and ending at A up to exterior B ambiguity, which is trivial here by freeness in Γ(2) (W §18, `notes/z114/EISEN.md` §5). Thus pigeonholing the pairs, even over all integers in the interval, proves the asserted power supply since a in (3) is fixed.

For this label `H=−1`, `j=T+O(r)`, `l≥1`, `E_q>0` by (1), so `R_q>0` using `j≤q−1` from the defining sum. The core length gives `R_q<1/2`. Put `h=(4qx−1)/p`, so `h≡−D₂₂ mod 4q`. The last digit has magnitude ≤2 so `2q/5≤|D₂₂|<2q` by the continuant recurrence. Thus `h≥2q/5`, and as p grows `x/p→h/(4q)≥1/10`, with h fixed (`1≤h<4q`). We have `k∼p/(4q)` by the E identity, and

    E_x+2x−k=(4j+2)x+h−p−k

is positive of order p, since j is large. This proves the assertion. In particular both readings and **both** score factors, not just a character, have the right signs.

## 4. Pinning the thin set without activating a short period

Here the pin q from §3.2 is chosen sufficiently large and **then fixed**. Write S_q for its class set. We need an infinite path of unit digits avoiding the §3.1 progressions, whose finite projections have bounded distortions. BLIND’s headline branching estimate alone would allow an adversary to exclude all of S_q. Instead start its potential immediately **after** q.

Take independent square units at all primes <q (condition on 1 mod 840, costing only a constant), and a uniform unit at q conditional on S_q. All events with largest prime <q are contradicted. For those with largest prime q the expected number true is at most

    O(q^{1−δ}) Σ_{P⁺(m)=q} N_m 4^{ω(m)} /φ(m) = o(1).                   (7)

Indeed in smooth harmonic measure up to prime q the d-th moment of N_m is polylogarithmic in q for each fixed d by BLIND §2 and (6) (truncate at `log m=log³q`, use Rankin and Cauchy in the rest). The same holds for `4^{ω(m)} m/φ(m)` by Euler products. The harmonic mass with largest prime exactly q is `≪log q/q` by Mertens. Hölder gives the sum without the prefactor `≪ q^{−1+δ/2}`. This works even for arbitrarily deep q digits.

Use the potential of BLIND §3 with all costs D_l=8 (or its original costs) on ordered pairs of atoms ending at a common prime l>q. Under square choices through q its expected value is at most `q^{−1+o(1)}`. The proof there pays at most `4/φ(b^a)` per compatible old prescription on a prime power, which is an upper bound also for unrestricted Haar at q. Conditioning at q thus leaves expected value `≪ q^{1−δ} q^{−1+o(1)}=o(1)`. With probability at least 1/2 no tested event is true and the potential is ≤1. Condition on this, then follow BLIND §3 by drawing uniformly on the retained sets at each later prime, of measure ≥3/4. This yields a random complete path without any forbidden progression. Any compatible prescription of one class modulo m has probability at most

    C_q 8^{ω(m)}/φ(m),                                                  (8)

by successive conditioning. This is a joint bound, including intersections via lcm. The full path is an auxiliary random profinite unit, not an integer or a prime.

## 5. Control of intermediate periods on a thin prime set

Fix a small ε>0 with `κ(3+3ε)<1`. For a prime `f≡3 mod 4` tending to infinity write

    L=log f,    M=exp(L^{2+2ε}),   Y=L^K,   β=1+1/log L,   η=(3/4)log β,

where K is a sufficiently large constant. Use the §3.1 atoms with `m<f` as forbidden. For `f≤m≤M` use the **same list** with multiplicity as probes, whose total number true will be called T. The prime f will be fixed to `p≡−1 mod f`, forcing an actual peak. We will take only a few digits of the path of §4 on primes ≤Y and use independent Haar on the remaining digits. There is a choice giving all the following, where Q is the fixed modulus before adjoining f, containing 840 and q. With P₀ denoting the resulting conditional Haar probabilities, including the f prescription, put `x(E)=β^{s(E)}P₀(E)` where s counts the primes still requiring digits:

    log Q + S ≪ L^{2+ε},       S=Σ_forbidden x(E),
    Σ_forbidden E still requiring b x(E) ≤ η     for every prime b,
    Σ_probes x(E) ≤ f^{1/4}.                                            (9)

Here are the budgeting details to justify the extra probes. Start with 840 and the first digits through q; this costs O_q(1). Fix another digit on any prime `b≤Y` exceeding the forbidden load η until no such prime remains, always using the drawn path. A wholly fixed forbidden atom is contradicted. For a class E mod m, ignoring f for now, STEER §3's envelope is

    Z_E=β^{ω(m)} φ(m)^{−1} ∏_{b^a∥m, b≤Y} Σ_{i=0}^a φ(b^i) [path agrees mod b^i].

It bounds the adjusted probability for **every** projection to initial digits. By (8) the expected sum over forbidden atoms of `Z_E (1+log m_Y)` is `≪ L^{2+ε/2}`, where `m_Y` is the part supported through Y. Indeed relative to `N_m/m` the extra factors are at most a constant times

    β^{ω(m)} (m/φ(m)) (1+log m_Y) ∏_{b^a∥m, b≤Y}(1+8a).

Their fixed positive harmonic moments are `≤L^{1+o(1)}` by STEER (4) (constant distortion case, or Euler products with `1+log m_Y≤(1+log Y)τ(m_Y)`). Interpolate with (6) as in Y79 §9.1: split N into powers `1−t,t` and use Hölder exponents `1/(1−t),2/t,2/t`, then take t sufficiently small. A step at b costs log b which is at most `η^{-1} log b` times its current load, each atom chargeable for at most `log m_Y` in total log weights. Thus the first line of (9) holds with high probability upon allowing the ε slack.

For primes >Y, STEER §3 (5) gives expected sum of squared envelope loads `≪ L^{C₀}/Y`, C₀ independent of K, by (6),(8). Explicitly on two moduli m,n pay only the overlap of their Y-parts, by bounding the agreement probability in the envelopes with (8) at the lcm. The resulting product of harmonic weights, including at most divisor powers and constant-to-ω factors, has the extra factor `gcd(m_Y,n_Y)`. At a common prime b>Y bound that gcd by `Σ_{d|m/b,n/b}φ(d)`, then use Cauchy on multiples of db as in Y79 §9.1 after (5). This gives the stated bound after summing, since the fixed second moments with extra divisor powers remain polylogarithmic. Choose K>C₀+5.

A probe’s envelope needs at most one extra factor `f^{[f|m]}` to allow the fixed **first** f digit. In the expected sum through M the harmonic moments of N times all other weights above are `L^{O(1)}` for each fixed exponent by (6) and ordinary divisor moments. On multiples of f the harmonic mass is `≪(1+log M)/f`. Hence by Hölder with exponent 8 the expected total with the extra factor is `≪ f^{1/8} L^{O(1)}`. This proves (9) simultaneously by Markov, including the probes whose moduli involve new primes or new high digits. No independence of the adaptively fixed residues was presumed.

**A two-sided transfer.** On this fibre let F be the indicator of avoiding all forbidden atoms and δ₀ its Haar mean. By Y79 §9.2, `δ₀≥exp(−4S/3)`, and `E[FT]≤δ₀ f^{1/4}` by the cylinder bound and (9). It is important here **not** to multiply a lower minorant by T to upper-bound a bad set.

Order the N forbidden atoms (N≤f² for large f), with indicators I_i and `G_i=∏_{h<i}(1−I_h)`. On each live `I_i=1` take the digit truncation `u_i` of G_i of Y79 §9.2 at `τ=C L log M` for a sufficiently large constant C, extended off that atom ignoring its fixed digits (use zero for contradicted atoms). Thus

    E[I_i(G_i−u_i)²] ≤ 2^{−τ/(2L)}.

The ordered minorant `B=1−Σ_i I_i(1−Σ_{h<i} I_h u_h)²` there is ≤F with mean ≥0.99δ₀ and absolute mean ≤1.03 times its mean. For the other direction take

    V=1−Σ_i I_i u_i,           V² ≥ F.

Indeed V=1 on avoidance. Since `1−Σ_i I_i G_i=F`, we have `E(V−F)²≤ N² 2^{−τ/(2L)}`. With `0≤T≤M²` by (6), and C sufficiently large, this implies

    E[V² T] ≤ 2 E[FT]+2 M² N² 2^{−τ/(2L)} ≤ 3δ₀ f^{1/4}.

Both B and `V² T` times the fibre indicator are linear combinations of unit cells modulo integers at most `Q f · M f³ exp(2τ)`, by the absolute-level property of the truncation in Y79 (two truncations, at most three forbidden atoms and one probe). Its logarithm is `O(L^{3+2ε})`.

Choose f by fixed-progression PNT with `log f∼(log U)^{1/(3+3ε)}` along the clean scales (3), taking a fresh larger U after q is fixed. With X as there these cell moduli are ≤U. The lower transfer of B gives weighted prime mass `≫ Xδ₀/φ(Qf)` avoiding all forbidden atoms on the fibre. The upper transfer of `V² T` gives `≪ Xδ₀ f^{1/4}/φ(Qf)` for their weighted total T. Consequently even retaining just those having `T≤f^{1/2}` leaves `≫ X exp(−O(L^{2+ε}))/log X` actual primes.

Additionally, we may require that the total number of K₄ words for the chosen p be `≤exp(L^{2+3ε/2})`. Indeed by (5) the count of words **over all integers** up to 2X is `O(X log³ X)` by a product count; the indicated loss beats the population deficit. This is the only use of such an aggregate upper bound. These estimates apply on a sequence of selected prime inputs, not to an arbitrary prime.

## 6. Proof of the imbalance assertion

For the primes of §5, q is the least nonresidue by reciprocity and the square prefix. By §3.2, y=q and its partner x have H=−1, j,k>0, `k∼p/(4q)` and both scores bounded below. For all sufficiently large p their scores are both bounded **away** from 1/2 on the low side. For the q orientation this is immediate from the fixed core. For x the limiting value is

    ((4j+2)h−4q−1)/h²,          h=(4qx−1)/p.

This cannot equal 1/2 since h is odd. It cannot exceed 1/2 either, since then (4) and the large reading would force a forbidden atom, as follows.

For every y∈P, let z be the largest of the four digits in (4), breaking ties by position. Its free-position period satisfies `f≤m≤4p/z` for all large p: if m<f the progression is a unit class since p>f, so it was forbidden. Thus `max(j,k)≤8p/m`. This proves the claimed upper bound since `(log p)^κ=o(L)`. Also P is nonempty: `p≡−1 mod f` and `p≡1 (8)` give `p+1=(8t−2)f` with t positive, since `f≡3 mod 4`. Put `u=w=1`, `v=(f+1)/2`. Equation (4) gives this p, `y=2f`, a peak by W §18. These primes therefore have **actual** successes as well as false leads.

Let `b=max(A,B)`, `d=|A−B|>0`, `s=A+B+C+D`. Each y∈P contributes at most `8^d p^b m^{−d}` by (5) and the scores ≤1. For `m≤M` there are at most T such y: each indexed atom and the value p recover the missing digit uniquely and then y by (4). These are unit atoms since `M<p`. Above M use the total word bound of §5. Hence

    Σ_{y∈P} w_y ≤ 8^d p^b ( f^{1/2−d} + exp(L^{2+3ε/2}) M^{−d} ).

In G use just the orientation of the q pair placing exponent b on its larger reading. Its weight is at least `c_q^s p^b` for a constant `0<c_q<1`, and its deficit `1−2 max(R_y,R_x)` is bounded below. Since `d≥1` and `s=o(L)` in the integer assertion, this proves (2) and the strict negative inequality. All other terms off P have nonpositive signed contributions. For any **fixed** real exponents and d>0, one can replace `1/2` in the **probe count exponent** by `min(1/2,d/2)`: use a sufficiently large fixed Hölder exponent in the last step of (9), replace `1/4` throughout the probe argument by half this new exponent, and apply the same proof. Alternatively take a diagonal subsequence imposing successively smaller positive probe exponents; no change to κ is needed. ∎

## 7. The largest balanced product (CONDITIONAL on Dickson)

Under Dickson's conjecture for admissible lists of linear polynomials there is also a sequence with the **same fixed** q as in §3.2 and

    P nonempty,     max_{y∈P} jk/p → 0,     liminf max_{y∈G} jk/p > 0.      (10)

This is not the sequence of Theorem B. In particular with `s=⌈log p⌉`, even weighting G by `(jk)^s` gives a strictly negative sum against `2 max(R_y,R_x)−1` along (10): compare the q pair's constant deficit with ≤p terms whose bases are smaller by a factor tending to zero. This argument does **not** exclude fixed balanced moments.

**Proof.** Fix an arbitrarily large integer b≥3. A threshold success with `min(u,w), min(t,v)≤b` in (4) fixes two digits from a finite list, at least one of the two ≤3. For each such choice there is a two-factor identity; up to reversal these are exactly

    t,u fixed:  p+c   = 4w(cv−t),                c=4tu−1,
    u,v fixed:  cp+1  = 4(ct−v)(cw−u),          c=4uv−1,
    t,w fixed:  p+4tw = (4tu−1)(4vw−1).

Let F_i be the distinct linear polynomials on the left. Include in a finite prime set S all primes ≤the number of polynomials plus two, all primes dividing any fixed digit, 2 or any coefficient or constant of a listed F_i, all primes through q and those dividing 840. Choose a §4 path on which none of these F_i vanishes exactly at any S-coordinate (probability one by (8)). Fix `g_i` equal to the S-part of F_i on this path. Pin p to sufficient depth on S to keep those valuations.

If `F_i(p)=g_i` times a prime outside S, one of the two variable factors on the right divides g_i. That fixes a third digit among finitely many choices, leaving a §3.1 progression. **No new primes are needed to pin its failure.** Indeed the remaining coefficient m in the first case is either `4wc` or `4(cv−t)`, in the second `4(ct−v)` or `4(cw−u)`, and in the last 4 times a fixed digit times the opposite factor. In each possibility its prime support is in S. Increase just the S-depths to fix all such periods. The path avoids the unit progressions, and the nonunit ones cannot hold for primes outside S.

Finally require `p≡−1` at a fresh prime `f≡3 mod 4` larger than all the displayed constants and coefficients. This gives a peak by §6; none of `F_i(−1)` vanishes mod f. On the combined progression the forms p and `F_i(p)/g_i` are integral linear polynomials of positive leading coefficient, pairwise nonproportional. At primes dividing its step they are all units (choose S-depths strictly beyond the valuations), and elsewhere their total number of roots is smaller than the prime, since the leading coefficients before division have no further prime support. Thus Dickson applies. This excludes every indicated two-small-digit success, and `jk/p≤1/(min(u,w) min(t,v))` by (4)–(5). Let b grow, choosing p sufficiently large each time; the fixed path class set at q is finite with uniform positive minima over it, or one may keep one path avoiding the countably many exact roots for all b. This proves (10). ∎

## 8. Balanced moments and variable polynomial selectors (PROVED)

**A different prime construction.** The previous maximal-product test used Dickson. For the actual *sum rule*, this section does not: it creates a great many false leads and controls the entire successful sum, allowing **p-dependent coefficients** in two score variables. It uses only Theorem A, the word algebra (4)–(5), (3), Bertrand and Linnik’s least-prime theorem in progressions. In particular §§3.2–7 are not inputs here.

**Theorem C.** Write `D₀={y∈G : max(R_y,R_x)≤1/3}`. Fix any of the following degree regimes, and a fixed H₀≥0:

* polynomials F in **both** scores of degree at most `(log p)^γ` in each, `0<γ<1/5`;
* polynomials F in just R_y of degree at most `(log p)^γ`, `0<γ<1/2`.

On an infinite sequence of primes `p≡1 (840)` with P nonempty, **simultaneously** for every nonzero real polynomial F of the stated degrees and every `0≤h₀≤H₀`,

    Σ_{y∈P} W_y < exp(−√log p) Σ_{y∈D₀} W_y,    W_y=(jk/p)^{h₀} |F(R_y,R_x)|.      (11)

The right sum is strictly positive. The univariate statement works also with x by symmetry. In particular, even on G, weighting `2 max(R_y,R_x)−1` by any such W or a nonnegative mixture cannot universally give a positive sum. **Signed minorants:** a nonzero polynomial F of this degree nonpositive termwise on misses cannot have positive sum even after the indicated balanced weighting. For `h₀=0` this still holds if summed over *all* negative labels provided the extra terms too are nonpositive. This is a restriction on pointwise minorants, **not** a veto on global cancellations with positive terms on some misses.

### 8.1. Parameters and prime progression

Take (3), write `Z=log X` and `r=⌈2 Z^γ⌉`. In the bivariate case choose `2γ<ρ<(1−γ)/2`, in the univariate case `γ<ρ<1/2`. We will use many divisors on the same shift `p+d`, `log d∼Z^ρ`. The following grid of tails makes interpolation possible.

Take b among the first `r+1` odd positive integers (only 1 for the univariate case). For each take `2r+1` distinct positive odd a with

    C=a(4b−1)+1 = twice an odd prime,

all these primes distinct, `a,C≤r^{O(1)}`. To see this choose the prime C/2 in the class of `2⁻¹ mod 4b−1`. Use also a prime modulus between `100r²` and `200r²` by Bertrand and specify a nonzero residue different from all previously chosen primes and all positive integers ≤10r. Linnik gives the claimed polynomial bound and the parity of a is automatic.

The simultaneous congruences `s≡b mod C` are compatible since the shared modulus is 2. Choose s in this progression with `d=4s−1∼exp(Z^ρ)`; in fact `Λ=∏ C` has `log Λ=o(Z^ρ)` by the choice of ρ. Then s is odd, d is 3 mod 8, `(C,d)=1` since `d≡4b−1 mod C` and `C≡1 mod 4b−1`. Write `B=(s−b)/C` for each pair.

Choose one prime `λ_C≡2d−C mod d²` per pair, and `J=⌊c Z^{1−ρ}⌋` primes `l_i≡1+i d mod d²` for `1≤i≤J`, for sufficiently small absolute c. These are distinct reduced classes, all primes exceed d, and they may be chosen ≤`d^{O(1)}` by Linnik. Moreover `λ_C≥d²`, since `2d−C` is even and >2. Put `Q=∏λ_C ∏l_i`. Then `840·11·Q≤U` and `Q<X^{1/10}` for c sufficiently small by (3), since the cost of the λ's is `o(Z)` in both regimes. Require

    p≡−d (Q),       p≡1 (840),      p≡−1 (11).                           (12)

These give `≫X/(Q log X)` primes in `(X,2X)` by (3). The last congruence gives a peak by §6 (f=11).

### 8.2. The false leads, with signs

Take for each pair a,b **all** `2^J` labels `y=λ_C ∏_{i∈I} l_i`. These blocks are disjoint. Thus `d²≤y≤Q`, `y=dT−C` for a positive integer `T≥d`, and `4y|p+d`. Use in (1) the five digits

    z=(T,B,−a,b,1).

For clarity, the last three powers multiply to `[[1−4b,2b],[−2C,1+4ab]]`. After inserting the first two, the core matrix has top row `(−d,L)` and bottom row `(2y,−h)`, where

    L=2b+2B(1+4ab),       h=2TL−(1+4ab).

Left multiplication by `B_shear^{−(p+d)/(4y)}` gives the required first column, so this is really the core. Since `0<h<2y` by dominance and sign (or the displayed formulas), `x=(ph+1)/(4y)` is its positive inverse partner. Thus `H=−1`, `j=T−a`, `l=B+b−1` in (1), and uniformly over the blocks,

    jk/p ∼ 1/(4d),       R_y=1/C+O(r^{O(1)}/d),
    d R_x=4C/(1+4ab)+O(r^{O(1)}/d)=4(4b−1)/(4b−1/C)+O(r^{O(1)}/d).        (13)

Indeed `h/y=(1+4ab)/C+O(r^{O(1)}/d)` is bounded between fixed positive constants, `j/y=1/d+O(r^{O(1)}/d²)`, `E_y=4yl+d+h`. Hence `k=p/(4y)+O(d)` and `E_x+2x−k=(4j+2)x+h−p−k`. These prove (13), using `d^A Q=o(p)` for any fixed A. Both scores are strictly positive; they are ≤1/3 since C≥4. Thus **every one** of these labels lies in D₀. It matters that the shift in (12) is negative: with positive shift the large j can have the wrong sign.

### 8.3. Exclude the resonances before counting

It would be wrong just to charge all K₄ progressions at their ordinary densities after (12). For instance any divisor `Y|N=(p+d)/4` with `Y≡−1 mod d` could spend the very large supply of divisors in the same way as our false leads.

Discard the primes in (12) having

    some Y|N,      Y≡−w mod d,      w|s.                                 (14)

This costs `o(X/(Q log X))`. In fact take `G₁=(Y,Q)`. Then `Y/G₁` divides `N/Q`, and `G₁≡±D mod d` where D is a subproduct of the C's, hence `D≤Λ=d^{o(1)}`. When the sign is negative D is even. Each target for `Y/G₁` therefore has least positive representative `≫d/Λ`: in the positive case `D·(Y/G₁)+w≥d`, with `w≤s`; in the negative case `D·(Y/G₁)−w` cannot be zero since w is odd. There are `d^{o(1)}` targets (subsets of the λ's times `τ(s)`). Their total reciprocal sum up to 2X is `≪d^{−1+o(1)} log X`. Count **all** integers `N/Q≪ X/Q` divisible by one of those numbers. This proves the claimed loss without an end-of-progression error or assumptions on the factorization of N/Q.

### 8.4. Upper bound for all the threshold hits on the remaining primes

There is a remaining prime with `|P|≤d^{O(1)}`. To see this count all words (4) with some digit ≤3. Free the largest digit; by (5) and the bounded digit it is `≫X^{1/3}`, so its coefficient `m≪X^{2/3}`. The remaining three digits include a bounded one denoted c₀. For those three fixed, put `g=(m,Q)`. If the p congruence is compatible modulo g, the integer count in the interval is `O(Xg/(mQ))` since `mQ<X` for large X. Sum over g|Q. We detail the uniform gain even for **partial** overlap; it is needed against the `2^J` scale.

Up to reversal only two cases occur. In both, m is comparable to the product of the two unfixed remaining digits (the third is c₀). Apart from `O(d²)` words per p specified below, compatibility fixes both digits modulo g in at most `2^{ω(g)}` ways, and forces **both** to be `≫√g/d` with **at least one** `≫g/d`.

* **t free:** `m=4(4uvw−u−w)`. We have `4vw≡d+1, w≡du mod g`. All primes in Q are larger than d and do not divide `d+1` (even and >2). The equation `4vw=d+1` would give `N=t(du−w)`, forbidden by (14); `w=du` would give `N=(4tu−1)(duv−s)`, again forbidden. Fixing u or v or w at c₀ gives unique classes for the other two. If u is fixed, use the nonzero multiples `w−dc₀, 4dc₀v−d−1` of g to get the bounds (the latter cannot vanish). For v fixed use `4c₀w−d−1, 4dc₀u−d−1`, and for w fixed use `4c₀v−d−1, du−c₀`. Here and below a nonzero multiple of size `O(d(n+1))` forces a positive n to be `≫g/d`.
* **u free:** `m=4t(4vw−1)`. Allocate each prime of g to a factor, writing `g=AB` with `A|t`, `B|4vw−1`. Also `4w(v+t)≡d+1 mod g`. If t is fixed then A=1 and `4c₀w≡d, dv≡c₀ mod g`, neither an equality (d odd and large). If w is fixed, then

      t≡0, 4c₀v≡d+1 (A);        4c₀t≡d, 4c₀v≡1 (B).

  If v is fixed then

      t≡0, 4c₀w≡d+1 (A);        t≡dc₀, 4c₀w≡1 (B).

  Each digit thus has a unique class and size `≫max(A,B)/d`: exact `4vw=d+1` has already been excluded, and `t=dc₀` in the last case may be discarded as follows. In that case `t=dv` and `N=(4vw−1)(tu−s)` by (4), so `tu−s≡−s mod d` gives (14). To force one larger digit use respectively the multiples `4c₀(v+t)−d−1` and `t+c₀(4c₀w−d−1)` of g. If zero they bound both digits by `O(d)` by positivity; all such exceptions together give `O(d²)` words per p since the free position is then determined.

The reciprocal sum for one residue modulo g and integers ≥L₀ up to 2X is `O(1/L₀+log X/g)`. Assign the larger lower bound in both possible orders. The total weighted cost (including the factor g from overlap) for nonexceptions is

    ≪ d² log² X Σ_{g|Q} 2^{ω(g)}/√g ≪ d² log² X,

since all primes dividing Q are >d and `ω(Q)≪log X`. Multiplying by X/Q and using the remaining population gives `|P|≪d² log³ X` for some p, as claimed. This is an upper bound **after** conditioning on the whole false-lead construction, not an ordinary all-prime estimate.

### 8.5. Interpolation and conclusion

Normalize `sup_{[0,1]²}|F|=1`. For the bivariate claim put `P₁(z,v)=F(z,v/d)` and let S be its supremum in absolute value on `[0,1]×[0,4]`. Then `S≥(O(d))^{−r} exp(−O(r log r))` by ordinary one-variable interpolation in v to `[0,d]`. In the univariate case take `S=1`. We claim some entire block of (13) has `|F|≥S exp(−O(r log r))`.

First use the *ideal* points `z=1/C`, `v=v_b(z)=4(4b−1)/(4b−z)`. For each b, multiply `P₁(z,v_b(z))` by `(4b−z)^r` to get degree ≤2r. The `2r+1` abscissae are separated by `r^{−O(1)}` since C is a distinct polynomially bounded integer. Interpolation controls this polynomial on `[0,1/2]` by its nodal maximum times `exp(O(r log r))` (each Lagrange denominator is a product of 2r gaps). The factor inserted costs at most this much again. For each such z the `r+1` ordinates for different b are spaced by `≫r^{−2}` since `v_b(z)=4−4(1−z)/(4b−z)`. Interpolate in v to `[0,4]`, then in z from `[0,1/2]` to `[0,1]` at equally spaced nodes. This proves the claim at one ideal point. For one variable use just the first set of abscissae. The first derivatives of P₁ on this box are bounded by `S exp(O(r log r))` by differentiating the equispaced Lagrange formulas. Therefore **all** points in that block retain the lower bound by (13) and `r log r=o(log d)`. All the ordinates stay in the box: `(1+4ab)/C` stays away from zero and `4−v_b(z)≫1/r`.

The right sum in (11) before the exponential discount is thus at least

    2^J (5d)^{−H₀} S exp(−O(r log r)).

On P the left sum is `≤|P|≤d^{O(1)}` by (5). In both regimes `log d, r log r, √log p=o(J)`; in the bivariate regime also `r log d=o(J)`. This proves (11). ∎

## 9. Move the obstruction off the boundary (PROVED)

The §8 labels all have y/p tending to zero. A natural repair is to take moments only inside a rectangle in the two inverse coordinates, or apply a polynomial positional weight to kill the edges. This can be tested by **changing which two runs vary**. We can put a grid of large multiplicities strictly inside *any* prescribed open box in the range of the successes.

**Theorem D (same inputs as C).** Fix a finite collection of nonempty open rectangles inside `(0,1/2)²`. In (11) restrict **both** sums to `(y/p,x/p)` in any one of these rectangles, and take

    W_y=(jk/p)^{h₀} |F(R_y,R_x) P₀(y/p,x/p)|.

Here F and P₀ are any two nonzero polynomials, again with arbitrary real coefficients allowed to depend on p. For `0<γ<1/5` take degree ≤`(log p)^γ` in each variable in **both** polynomials. If `F=1` one may take `0<γ<1/4`. The same prime sequence works for all the rectangles at once, with P nonempty *globally*. This includes arbitrary fixed partitions by finitely many vertical and horizontal cuts (for rational cuts p sufficiently large no label is on a cut, and a fixed irrational cut never contains a label coordinate). By (4) every threshold success lies in this open half-square. We allow a product, **not** an arbitrary polynomial mixing the four variables, and do not rule out shrinking position cuts or nonpolynomial tests.

**Proof.** Write `Z,r,J` as in §8.1. Use `2γ<ρ<(1−γ)/2`, or `2γ<ρ<1/2` for F=1. Use A and B exclusively for W's doubled shears below. We give details of the signs because inserting the wrong prefix here would produce large values outside G.

### 9.1. The two fixed ends

In each rectangle choose words in W's Γ(2) lifts

    U=[[a,2b],[c,e]],     V=[[−n,f],[c′,e′]],
    z=e/(4b),             w=f/(2n)

with b,e,n,f positive and `(z,w)` in the rectangle. U starts and ends with B, V starts with B and ends with A. For U one may choose b a large power of two and e≡1 mod 4 in the desired interval for the ratio. Complete the second column to a matrix of the indicated lifts by choosing `ae≡1 mod 4b`. Strip trailing A powers. For V choose an odd prime n≡3 mod 4 large and f even in the desired interval, complete the top row by `−ne′≡1 mod 2f` and strip initial A powers. By dominance in the nearest-even Euclidean algorithm (`notes/z114/EISEN.md` §5) the first letter of U and last letter of V are as asserted: the top coordinate of the second column exceeds the absolute bottom, and the absolute first entry of the top row exceeds the second.

Let τ sum the signs of **negated** exponents, omitting the initial B of U only. Then `τ(U)≡0, τ(V)≡2 mod 4`. Indeed for either a product of m complete AB pairs (after omitting the first B), or m BA pairs, the bottom-right, respectively top-left sign is `(−1)^m` times the product of exponent signs by dominance; here those signs of entries are + and −. Adjust to `τ(U)+τ(V)=2` by appending to U a word `(A^{εN}B^ε)(A^ε B^ε)^{2k−1}` if needed, with ε=±1 and k positive, changing the sign sum by `−4εk`. This preserves the required signs and interval for sufficiently large N: the appended second column has positive lower entry growing linearly in N and fixed top (the first row is unchanged from the corresponding power with N=1; its second entry is nonzero). Thus its image approaches the original direction. All these seed choices are fixed.

Make `2r+1` first directions per rectangle by appending to this U the word `A^m B^{−1}` with m in a growing interval of length `2r+1`, say `r≤m≤3r`. This changes no sign sum. Its second column `(2,4m+1)` gives distinct z tending to the seed. Reuse a,b,c,e for the resulting entries. For *each* such first direction choose `2r+1` second ones by **prepending** `B^{−j′}A^k` to the seed V. We require the new top left −n′ to satisfy

    n′ prime,     n′≡−1/a mod 4b,      n′> all first-direction b's,

with the primes n′ distinct throughout the construction. Write `h=k n−c′/2` using the seed. Choose k sufficiently large that the new second direction stays strictly in the interval for all positive j′, since the ratio tends uniformly to the seed as k grows. Take `gcd(h,b)=1` by avoiding at most one class for k at each prime dividing b (`gcd(n,c′/2)=1`), with k polynomially bounded in r by CRT. Then `n′=n+4h j′` can be achieved by Linnik: the class n mod 4h is reduced and the two congruences agree mod 4. Use one extra prime modulus larger than all the b's, h and the number of choices by a sufficiently large polynomial factor, avoiding all earlier selected primes and all small residues through the largest seed n and b's, as in §8.1. The selected prime and the positive j′ are polynomially bounded in r. The sign sum is unchanged. Within each row the resulting w's are distinct, since the new top row is primitive with distinct negative first entries. All positions are in fixed compact subintervals of the desired open intervals, and each set of different z's, or of w's in one row, has gaps `≥r^{−O(1)}`. Reuse V for a resulting second word; its bottom left is `−2h`.

### 9.2. A common shift and critical products

Choose `D=4L∼exp(Z^ρ)` with L divisible by all `b²` and

    L≡ b h mod n′

for each pair. The primes n′ are distinct and larger than all b, and the CRT cost in logarithms is `O(r² log r)=o(log D)`. Thus `G₁=L/b` is integral and `A^l V`, with `l=(G₁−h)/n′>0`, has left column `(−n′,−2G₁)`. The primes n′ are coprime to D.

Take a prime `λ≡D³+n′ mod D⁴` per pair and J additional primes `l_i≡1+iD mod D²` as in §8.1 but using `2≤i≤J+1`, all by Linnik, so that each λ exceeds D³. The primes are distinct and all >D+1. Let Q be their product. Require

    p≡−D mod Q,       p≡1 mod lcm(840,4b for all b),        p≡−1 mod f₀,

where `f₀≡3 mod 4` is a prime larger than all b and 840 of size polynomial in r by fixed-AP PNT. The modulus besides Q is `D^{o(1)}`. As before c in J is taken sufficiently small so the full modulus is ≤U and `Q<X^{1/10}`. There are `≫X/(Q D^{o(1)} log X)` primes, each with a peak by §6.

For each pair put `d=λ∏_{i∈I} l_i` using all subsets. Then

    v=(d−n′)/(4G₁),    u=(a+(p+D)/d)/(4b)

are large positive integers: `d≡n′ mod D` and `1/d≡−a mod 4b`. The word

    U A^{−u} B^{−v} A^l V

has top left `(a−4bu)(−d)−4bG₁=p`. Write the lower left and top right as `2y,−2x`. Uniformly (O-constants may depend on the fixed rectangles),

    y/p=z+O(r^{O(1)}/D),   x/p=w+O(r^{O(1)}/D),
    4Djk/p=1+O(r^{O(1)}/D),
    D R_y=1/z+O(r^{O(1)}/D),   D R_x=1/w+O(r^{O(1)}/D).              (15)

Indeed the lower left is `−d(c−2ue)−2eG₁`, giving `2y=(ep+d)/(2b)` by determinant one. With F′ the upper right of V, the ratio of the right to left entries on the bottom row of `A^l V` is `−F′/n′+O(r^{O(1)}/D)` by multiplication. The top right of the whole word is `(a−4bu)(F′+2v(A^l V)₂₂)+2b(A^l V)₂₂`. Divide by p and use `d>D³` to get x/p. Thus x,y really are positive representatives related by inverse. The core sign sum is `τ(U)+1+1−1+τ(V)=3`, giving H=−1. By W §§5,7, `j=u+O(Dr^{O(1)})` and `k=v+O(r^{O(1)})` from the exponent sums. As `u≫p/(bQ)` and `v≫D²`, this proves the product estimate. Substitution in the scores gives the last line: in `R_y` the main term is `4jk/y` with additive error `O(j/p)` since y is comparable to p, and conversely. In particular these are all D₀ labels. Within a block for one pair, different d give different y by the exact formula. Only the size of one block is needed.

### 9.3. Success count and interpolation

The §8.3–4 count holds for this even shift with the following changes. Exclude divisors Y of `p+D` congruent to `−1 mod D/c₀` for `c₀|D`, `1≤c₀≤3`. Each subproduct of the programmed primes has residue modulo D represented by a **positive** integer ≤`∏ n′=D^{o(1)}`. Thus the reduced targets have size `≥D^{1−o(1)}` and their number is `D^{o(1)}`; the same reciprocal-sum bound removes a negligible fraction. In §8.4 replace d by D. Equality `4vw=D+1` is impossible, while `w=Du` and `t=Dv` give respectively

    p+D=(4tu−1)(4Duv−D−1),       p+D=(4vw−1)(4Duv−D−1).

These are excluded. The newly possible equality `4tw=D` in the u-free case with t or w fixed at c₀ gives `p+D=(4tu−1)(4vw−1)`, hence a forbidden `−1 mod D/c₀` factor. All other nonzero-multiple bounds used in §8.4 are unchanged. We obtain some prime with `|P|≤D^{O(1)}`. This single bound is global, not an average over the rectangle choices.

For each rectangle separately normalize both polynomials to sup 1 on `[0,1]²`. Recall that all the seed subintervals are strictly inside `(0,1/2)`, so reciprocation preserves polynomial spacing. Use `F₁(u,v)=F(u/D,v/D)` on a fixed box `[0,C_*]²` containing the ideal `(1/z,1/w)` and all their perturbations. Its supremum S is at least `D^{−2r} exp(−O(r log r))` by interpolation, or 1 for the positional case. There is a row where the one-variable suprema of **both** P₀ and F₁, at first argument z and 1/z respectively, are at least their full suprema times `exp(−O(r log r))`. Indeed for either polynomial at most r rows can fail such a comparison: interpolate in its first argument from any r+1 bad rows, using the polynomially separated grid as in §8.5. In that row repeat the argument for the second arguments w and 1/w. The chosen pair then works on its entire block by (15) and the derivative bound of §8.5. The gain `2^J` again beats all losses, including `O(r log D)` in the logarithm when F is nonconstant. This proves the claimed localized (11). ∎

## 10. Joint position/score polynomials (PROVED relative to B and C–D's inputs)

**Theorem E.** Here coefficients are **fixed**, but one may mix all four variables. Given any nonzero real polynomial F in four variables and fixed h≥0, there are arbitrarily large primes `p≡1 (840)` with P nonempty at which

    Σ_{y∈G} (jk/p)^h |F(z,w,R_y,R_x)| (2 max(R_y,R_x)−1) < 0,
    z=y/p,    w=x/p.                                                        (16)

Indeed the absolute weight on P is little-oh of the weight on D₀ along a sequence depending on F. As in C, this also excludes a **signed polynomial minorant**: omit the max factor and absolute value, and suppose F is nonpositive termwise on misses. Its weighted sum cannot always be positive. These statements are for all G, not arbitrary further cuts; the polynomial may not be changed after seeing p.

This qualification addresses a cancellation in D: the two poles there almost satisfy `zR_y=wR_x`. A polynomial that subtracts them would be nearly invisible on D's interpolation grid. Denote the four formal variables by z,w,R,S and put `Δ=zR−wS`.

* **If `F(0,w,R,S)` is nonzero**, use C's shift, with just a single fixed pair of positive odd a,b instead of a polynomial grid. Conditions `C=a(4b−1)+1` even, `s≡b mod C` suffice: no primality of C/2 is needed in a single block. Choose the pair so the lowest S-coefficient of this restriction does not vanish at `w=(1+4ab)/(4C), R=1/C`. Indeed these pairs are Zariski dense: `4w=(4b−R)/(4b−1)`, and for each b infinitely many distinct R occur, on distinct lines as b varies. Equations (13) give these limits, `S∼1/(dw)` and z smaller than any fixed power of 1/d. Consequently `|F|≫_F d^{−O_F(1)}` throughout the block. The `2^J` gain beats the success count in §8.4. The other boundary `w=0` is identical by swapping orientations.
* **If F does not vanish on Δ=0**, take the first nonzero coefficient in H of `F(z,w,H/z,H/w)` and choose an open rectangle compactly inside the half-square where its magnitude is bounded below. Use D with this rectangle. Keep only the subsets of at least J/3 primes, which still give at least `2^{J−1}` labels in a block. There `d≥D^{J/3}` in §9.2, and `(j+k)/p` is smaller than every fixed power of 1/D. Directly from the scores at these interior positions,

      zR_y = 4jk/p + O((j+k)/p),      wR_x = 4jk/p + O((j+k)/p).

  Thus replacing the last two arguments by H/z,H/w for `H=4jk/p∼1/D` loses less than any fixed inverse power, including when a lower degree in F cancels on the surface. Again `|F|≫_F D^{−O_F(1)}` and the §9 population suffices.
* Otherwise `zwΔ|F` by polynomial division (Δ is irreducible, linear in S with coprime coefficients in the other variables). On P, using (4)–(5),

      |zwΔ| ≪ (j+k)/p.                                                     (17)

  Indeed `zR_y=4jk/p+O(jk/(py)+j/p+j/y)` by the score formula since `j≤y` and `x<p`; multiply the error by z, using `k≤p`. Do likewise at w. Hence §§5–6 give total weight on P tending to zero: each weight is `O_F(1/m)` with m the free-largest-digit period there. The q pair of §3.2 itself can be killed by the boundary factors, so we need one new, interior miss with limiting F nonzero. We construct it next, changing the pin in B.

**Interior pin outside an arbitrary fixed zero set.** Use a fixed power of two b≥2 and words

    B^{−b} A^{−u} B^{−T} W₀,     W₀=[[a,f],[−2g,e]].

Take W₀ starting and ending at A of length `2r+1`, r even as in §3.2. The negated exponents have magnitudes 1 or 2, signs summing to 1, last sign positive. Then `g>0`, `2g/5≤e<2g`, `|a|<2g`, `a≡1 mod 4` by dominance. Make g odd by choosing the first magnitude: changing it by one changes g by an odd integer, the complementary even-length continuant. As in §3.2 these tails have `Σ 1/g ≫ r^{−1} (16/15)^{2r}`: there are `binom(2r,r)` sign patterns and the forced magnitude costs at most a constant factor. The bottom row determines W₀ by freeness since the first letter is A. In particular there are boundedly many with any bounded g.

Choose T so that `q=4gT−a` is prime `≡−1 mod 4b` in `(X,2X)` of (3). There are `≫_b X/(g log X)` such choices by (3), since `(b,g)=1`, `g≤U^{1/2}` and the combined modulus is 4bg. Relative to the resulting large **fixed** q, take p tending to infinity with

    p=(4bu−1)q−4bg,      i.e. p≡1 mod 4b, p≡−4bg mod q.

The first column has `y=(p+q)/(4b)` and the inverse coordinate satisfies `x/p→w₀=(qe+1)/(4gq)` since `2g(f+2Te)=1+qe`. Thus `z→z₀=1/(4b)`, with both limits strictly in the half-square (for large q, e<2g). The core sign sum is 3. Directly `j/p→μ=1/(4bq)` and `k=T+O_b(r)` is fixed as p varies, by W §§5,7. In particular `χ(q)=χ(y)=−1` by the sign law (4b is a square modulo p). The limiting scores are

    R₀=μ((4k+2)z₀+4z₀w₀−1−μ)/z₀²,         S₀=4kμ/w₀.

These are in `(0,1/3)` uniformly for sufficiently large auxiliary scale, since w₀≥1/10, `g≥(2r+2)/2`, `T≫X/U^{1/2}` and `μ k∼1/(16bg)`. Thus this is a D₀ pair with strictly positive limiting balanced product.

Choose b so F at `z=z₀` is not the zero polynomial. Substituting these limits into F gives a nonzero polynomial in `w₀,μ,k` after clearing denominators: `z₀ R₀−w₀ S₀=μ(2z₀+4z₀w₀−1−μ)/z₀` recovers μ up to a quadratic choice and then k is rationally recovered. Thus the rational change is dominant. As a Laurent polynomial in q, after inserting `μ=1/(4bq)`, `k=q/(4g)+constant` (constant depending on the tail), `w₀=e/(4g)+1/(4gq)`, its candidate leading coefficient is a **nonzero polynomial** in `e/(4g),1/(4g)`: take the terms with largest `degree_k−degree_μ` on the monomials, noting that at fixed difference the k-degree fixes the μ-degree. Discard tails where this coefficient vanishes. Except for finitely many g this costs `O_F(1)` values of e per g, hence `O_F(log U)` harmonic weight by bottom-row uniqueness. The remaining tails still have a power gain. Each loses only boundedly many q to zeros of the Laurent polynomial.

At each q all retained prescriptions mod q are distinct: they distinguish g since `g≤U^{1/2}`; at fixed q,g the top left a is fixed by `q=4gT−a` and `|a|<2g`. A first column fixes W₀ because it ends at A. Pigeonholing as in §3.2 gives a class set of size `≥q^δ` for some δ>0 where all limiting F values are nonzero. These are nonsquare classes by the sign law and reciprocity. Now run §§4–6 with this set instead, also conditioning on `p≡1 mod 4b` in the initial square prefix and retaining those digits. This changes only fixed constants. The large q and its finite class set remain fixed in this second transfer. Thus the miss has weight bounded below, while (17) suppresses **all** the successes. This proves the last case and (16). ∎

## 11. Trying a reciprocal-height weight instead (PROVED, C's inputs)

A different idea, not a polynomial in the four variables, is to weight the **two rounding errors** at once. For any label put

    h=(4xy−1)/p,  t=⌈p/(4y)⌉,  w=⌈p/(4x)⌉,
    u=hw−y,  v=ht−x,   m=(4uv−1)/h.

Here h≡3 mod 4, h≥3; `w=⌈y/h⌉, t=⌈x/h⌉` and `0<u,v<h` by coprimality. Thus m is a positive integer 1 mod 4, and

    (4ty−p)(4wx−p)=pm+4tw.                                             (18)

The first value m=1 is exactly (4)'s K₄, by substituting `h=4uv−1`. Conversely in (4), t,w equal these ceilings by `y≥2vw, x≥2tu`. This is the even side of W §20: necessary for a threshold hit, **not sufficient**.

**Theorem F.** The univariate conclusion of C (any `γ<1/2`) holds on a new prime sequence even if D₀ on the right of (11) is restricted to **m=1**. Thus even a perfect support filter for K₄, or arbitrary nonnegative p-dependent damping on m with positive weight at 1, does not rescue the signed sum test with those weights. In particular, on the indicated primes with an actual peak, for any nonzero polynomial in one score of that degree nonpositive on all misses *among K₄*, the sum over K₄ is negative, also allowing the balanced factor of C. No conclusion that these words cannot pay by other decoders.

**Proof.** This time all the false leads are genuine K₄ words. Use §9's even shift with `γ<ρ<1/2`, retaining `Z,r,J`. Take `r+1` distinct primes t between 5 and `r^{O(1)}`. Choose `D=4L∼exp(Z^ρ)` with L divisible by their squared product; write `w_t=L/t`, so every w_t is a multiple of t. Prescribe primes

    λ_t≡D³+4w_t−1 mod D⁴,       l_i≡1+iD mod D²    (2≤i≤J+1).

These are distinct classes modulo D except for the l's (separated modulo D²), all reduced: `4w_t−1` is prime to `4tw_t=D` since t divides w_t. Take the primes by Linnik. Put Q equal to their product and use §9.2's progression with the t's in place of the b's. As in that proof we have `Q<X^{1/10}` and the full modulus ≤U with c sufficiently small. For each t put `w=w_t`; for any subset of the l's put

    d=λ_t ∏_{i∈I} l_i,       v=(d+1)/(4w),      u=(1+(p+D)/d)/(4t).

Indeed `d≡4w−1 mod D` and `p≡1 mod 4t`, so u,v are positive integers. Since `p+D=(4tu−1)(4vw−1)`, this is (4). In particular H=−1, `y=(p+d)/(4t)` is a distinct label for each choice within its block, and by W (29) and reversal

    R_y∼1/w,     R_x=1/t+O(1/D),      jk/p∼1/(4D).

For example `u≫p/(tQ), v≫D²`, so in (29) the relative correction to `(1−1/u)(1−1/w)` in `1−R_y` is `O(1/v)`, and on reversal the correction is `O(1/u)`. Thus all labels lie in D₀. Every K₄ label is in G by §3.1's positivity argument, which did not need a small digit.

The critical check is that **programming these divisors does not program the small-digit hits**. In §9.3 we need to exclude `Y|p+D` with `Y≡−1 mod D/c₀` for `c₀|D`, `1≤c₀≤3`. For `G₁=gcd(Y,Q)` its residue is now the product of some `4w_t−1`. This product is ±1 modulo `D/∏t`. Thus `Y/G₁` is ±1 modulo `D/(c₀∏t)` (integral since all t are primes ≥5). It cannot be 1 as an integer: it would require `G₁≡−1 mod D/c₀`. That is impossible for an even number of factors by reduction modulo the smaller modulus. For an odd number the product is

    −1 + Σ_{selected t} D/t     mod D

by expansion. Its excess cannot be divisible by `D/c₀`, since multiplying the sum of `c₀/t` by the selected prime product and reducing at any selected t rules out integrality. So the reduced target size is `≥D^{1−o(1)}` and the number of targets `D^{o(1)}`. As in §9.3 we obtain some prime with `|P|≤D^{O(1)}`.

Interpolate at the `r+1` values `1/t`, polynomially separated, to get an entire block with `|F(R_x)|≥exp(−O(r log r))` after normalization on `[0,1]`, by the derivative estimate of §8.5. If the polynomial is in R_y take the inverse labels instead. The same `2^J` comparison proves (11). ∎

## 12. First pass: replay, gap and proposed test

**What is still open.** I cannot force one half-score at a prescribed prime. The variable character reciprocity laws do not by themselves give the sign of a suitable global sum. §§8–11 make a more concrete distinction: a large family of real, signed, two-cusp readings can be concentrated on *one shifted product*, even at m=1 in (18), without comparably many threshold successes. The obstructions do not bound how many of the remaining words pay by a different test, e.g. the divisibility tests of `MINWIND` §2.

**First-pass proposal (refuted in §13).** Rather than a sharper polynomial, normalize each word by how many splittings could share the same product. On (4) put `M=max(R_y,R_x)` and

    A=τ(tw)τ(p+4tw)+τ(uv)τ(xy)+τ(tu)τ(wx)+τ(vw)τ(ty).

Here τ is the positive divisor count. Test the sign of

    Σ_{K₄ words of p} M²(2M−1)/A.                                      (19)

Strict positivity suffices by Theorem A. The sum of **absolute** contributions sharing any one of the four specified shifts, in its given position, is at most one. For `tw` split tw and `p+4tw` in §7's identity, which recovers u,v; for `uv` split uv and `xy=((4uv−1)p+1)/4`, recovering t,w; for `tu` split tu and `wx=(p+4tu−1)/4`, recovering w,v; reverse for `vw`. These are injections, and `0<M≤1`. Thus the exponential family in F at one tw cannot dominate by its multiplicity in this estimate. This bound alone is **two-sided** and supplies no positivity. This left open whether the aggregate negative part across **different** shifts could be bounded relative to actual positive weights. The location of B2 is still exact: for fixed tw, the split of `p+4tw` has to be in the two classes `−1 mod 4t, −1 mod 4w`. No uniform estimate at this scale was found.

**EVIDENCE (single engine, exact integers/rationals).** `scripts/z120_reciprocity.py`, `data/z120/RECIPROCITY/checks.txt`:

* For all unit classes compatible with 1 mod 8 through y=240 (one level per class mod 4y, chosen >y), compare the free-word calculation of H,j,k with literal floors. 17,544 classes; 5,923 negative outside the original gate; largest R on those `37/81` at `(p,y,H,j)=(241,17,−5,2)`. At 193 the **full negative** signed moment `Σ R²(2R−1)` lies in `(−7,−6)`. Peaks on the F4 panel as in §0, F1–3 controls in the log. At 241 the peak y=21 pays 4 only, no argument for 8.
* The small instance of §8 with d=35 has four labels in D₀ at prime `269915613241`, which also has a peak at 22. This tests the construction of the block, not a count of the successes at that prime. Additional exact checks on the two resonant identities, 28 interior examples of (15), the unbalanced mixed difference at three pins, and the m=1 subproduct exclusion with four chosen primes. The latter word tests allow composite levels; they are not prime distribution checks.
* (19) and its variant omitting M² were positive on the panel of 19 primes in the log and all 395 primes `1 mod 840` below `10⁶`. The latter minima are respectively in `(0.01539,0.01540)` at 973561 and `(0.01002,0.01003)` at 972721. Enumeration: orient `tu≤vw` so `tu≤√(p/4)` by (5); enumerate `w|(p+4tu−1)/4` and solve for v, then include reversals. Checked against a direct scan of (18) at tested primes <12000. This does **not** check (19) at all hard primes or the asymptotic arguments. It may be a small-number effect.

```sh
. ~/.bashrc
set -o pipefail
ulimit -v 600000
timeout 150 uv run --offline --no-project python -B scripts/z120_reciprocity.py | diff -u data/z120/RECIPROCITY/checks.txt -
```

## 13. A fifth shift defeats (19) (second pass)

**The missing relations.** Write `c=4tu−1, d=4vw−1, h=4uv−1`, so `x=cv−t, y=du−w`. Besides §12's four shifted products we have

    vp+t = d x,                  up+w = c y.                             (20)

For fixed coprime T,V and `t/v=T/V`, write `t=gT, v=gV`. Then

    Vp+T = (4gVw−1)(4gTVu−T−V),     g | N=(p−1)/4.                     (21)

The divisibility follows from `N=4tuvw−tu−tw−vw`. Thus one factorization with g specified determines the whole word. In this direction, **all four products of digits in §12 can move at once**. This is not just the large multiplicity already seen at fixed tw in F.

Use the ordered list of keys `tw,uv,tu,vw,t/v,w/u`. For i=4,6 write `Bᵢ` for the **sum of the actual sizes** of the first i fibres of a word: for each key count all ordered K₄ words of the same p with that key equal in that position, including the word itself. Let

    A₆ = A + τ(N) [ τ((vp+t)/gcd(t,v)) + τ((up+w)/gcd(w,u)) ].

Thus `B₄≤A`, `B₆≤A₆` by §12, (21) and reversal. The cap per specified fibre is one with the corresponding reciprocal weight. A degree is counted separately at each key, not deduplicated across keys.

**Theorem G (PROVED relative to the inputs below; no Dickson).** Fix any of the six classes `1,121,169,289,361,529 mod 840`, a constant `0<b≤1`, and an integer `K≥4/b`. Credit *every* word in

    E = {min(t,u,v,w)≤K or at least one of t,u,v,w divides N}.

This is deliberately generous. By W (29) `R_y≤(u+w−1)/(uw)` (also at digits 1), and similarly on reversal. So E contains every `M≥b/2` and in particular the hits at b. The digit-divides-N part is the whole elementary K₄ test of `notes/z120/INVERSE.md` §1.1 at `0fe80f33b` (including all min-digit ≤3 words at `p≡1 (24)`), equivalently the four sufficient divisibilities of `MINWIND` §2. There is **no claim** that all small digits up to K pay, or that words outside E cannot pay by other means.

For each indicated denominator D and **fixed** exponent θ there is an infinite sequence of primes in the chosen class, with an actual peak, such that for some `ε>0`

    Σ_E D^(−θ)  =  o( Σ_{outside E, M≥ε} D^(−θ) ),                      (22)

with the right sum positive. In fact for each fixed choice there are `≫X/(log X)^O(1)` such primes in `(X,2X)` for all sufficiently large X, with a uniform little-oh there (see §§13.4,14). The ranges are:

| denominator | θ | proof |
|---|---|---|
| A | `0≤θ<2` | §13 alone, in particular (19) |
| B₄ | `0≤θ<∞` | §13 alone |
| A₆ or B₆ | `0≤θ<1` | §13 alone |
| A or A₆ | `1≤θ<∞` | §14 alone |

Hence for A, A₆, B₄ **no fixed nonnegative power** works. Indeed `Σ M^r (M−b)/D^θ < 0` for every fixed `r≥0` eventually on the relevant sequence, since the credited terms are bounded above by their weights and on the right of (22) the deficit is at least `ε^r b/2`. This also excludes any matching or cross-shift charging inequality with bounded loss comparing these masses. It is not a single sequence asserted against all p-dependent choices. In particular at `b=1/2` this refutes (19), not the Hardy exit. Lowering b to `57/121` as suggested by the long-core cutoff in `RARETAIL` §4 at `5db332284` still fails **on K₄**; its supply outside this support is a different question.

### 13.1. A prime progression with one exceptional ratio

Use (3), `Z=log X`; below, “polylog” means `Z^{O(1)}` with constants allowed to depend on fixed choices. Choose fixed primes `max(11,K)<V<T<2V` and put `s=T/V`. In particular `1<s<2`. A word is called resonant if `t=sv` or `w=su`. Choose small fixed η>0, `Y=X^η`, and

    J=⌊c₁ Z/log Z⌋,     R=∏_{1≤i≤J} l_i,    Q=λ R,

where the `l_i` are distinct primes `≡1 mod 4TV` in `[Z^100,2Z^100]` by fixed-AP PNT. The prime λ in `(Y,2Y)` satisfies `λ≡−1 mod 4V, λ≡1 mod T`. Choose η then c₁ small enough that `R≤Y^(1/4)`, `Q<X^(1/10)` and the modulus in the next display is ≤U. Require p in the chosen class and

    p≡−1 mod 11TV,          Vp+T≡0 mod Q.                                (23)

These are compatible unit conditions. For **each** allowed λ, (3) gives `≫X/(QZ)` primes in `(X,2X)`. Each has the §6 peak at `y=22`. For any `e|R` put

    n=(Vp+T)/Q,    d=λe,    q=R/e,    x=qn,
    t=T,    v=V,    w=(d+1)/(4V),    u=(x+T+V)/(4TV).                     (24)

Indeed `dx=Vp+T`, so `x≡−T mod 4V` and `x≡−V mod T`. Thus the digits are integral and (20) read backwards gives (4). These words are distinct at **each** of the first four keys as e varies (w strictly increases and u strictly decreases). Uniformly `u,w→∞`, so `R_y→0` and

    R_x → 1−(1−1/T)(1−1/V) > 0

by W (29). We use subsets of size `⌊J/2⌋`, numbering `2^{J+o(J)}`. Two points need proof: that crediting E does not capture a comparable supply, and that the discount has not suppressed the block.

### 13.2. Controlling all other ratios

**Claim.** Over (23), even counting all integer levels in the interval, the total number of nonresonant words is `≪(X/Q)·polylog`. This section uses only `p≡−s mod Q`. The rational shift is important: zeroes of several of the congruence differences below would invalidate the estimate at integral shifts.

Free the largest digit; by (5) its coefficient m is `≪ X^(3/4)` and comparable to the product of the other three. Put `a=gcd(m,Q)`. If compatible there are `O(Xa/(mQ))` possibilities for this digit since `mQ<X`. For fixed `a|Q` we bound the harmonic sum over the other three digits (weight the reciprocal of their product) satisfying compatibility by

    ≪ 2^ω(a) · polylog / a^(1+1/20).                                    (25)

It suffices since `∏_{l|Q}(1+2/l^(1/20))≪1`. Only large a need checking. All fractions in congruences below have denominators prime to Q. A nonzero rational with denominator dividing V, zero modulo a, has absolute value ≥`a/V`. In a specified residue class modulo a the harmonic cost for a digit ≥L is `O(1/L+Z/a)` up to `2X`.

* **t free**, `m=4y`. Then `4vw≡s+1, w≡su mod a`. Any one digit determines the other two residues (all are units). Since `w≠su`, one of w,u is `≫a`. Also `4vw−s−1, 4suv−s−1` are both positive multiples of a in the stated rational sense. Thus a second digit is `≫√a`. Sum the remaining digit harmonically, and use the two residue bounds; this more than proves (25).
* **u free**, `m=4td`. Write `a=AB`, allocating primes to `A|t, B|d`. Then

      t≡0, 4vw≡s+1 (A);            4vw≡1, 4tw≡s, t≡sv (B).

  Either v or w determines both other residues mod a. Given t, both v,w are determined mod B. Both vw and tw are prescribed mod a and `4w(v+t)−s−1` is positive and zero mod a, so the larger product is `≫a`.

  For the larger product j in its prescribed residue r use

      Σ_{j≡r(a), c₂a≤j≤2X} τ(j)/j ≪ polylog · a^(−1+1/40)

  for fixed `c₂>0`. Up to `a²` use the elementary divisor bound `τ(j)≪a^(1/40)`. On dyadic intervals `[H,2H]` above this, the small divisor sum bounds the unweighted count with multiplicity by `O(H τ(a) log(2H)/a + √H)` (sum `gcd(k,a)/k` up to `√(2H)`), giving the claim. Each splitting prescribes the remaining digit mod a, using w. If that digit is `≥a^(1/10)`, its extra harmonic cost proves (25).

  If instead `j=tw, v<a^(1/10)`, fix v. Both t,w are `≫√a/v`: for t use `A|t` and the nonzero rational `t−sv≡0 mod B` (if B dominates A then `v<a^(1/10)` is negligible compared with B); for w use both nonzero differences in the vw conditions. One is `≫a/v²` since `t+v(4vw−s−1)` is positive and zero mod a. Hence the cost for t,w is `≪polylog · v³/a^(3/2)`. If `j=vw, t<a^(1/10)`, then `B≥a^(9/10)`. Now `v≫B` by `t−sv≠0` and `w≫B/t` by `4tw−s>0`; both in prescribed classes mod B. These two cases again prove (25) on summing the small digit. There are at most `2^ω(a)` allocations.

Reversal covers both remaining free positions. This proves the claim; allowing `2X` as an upper limit for any pair product uses (5).

**Resonant words in E.** At `t/v=s`, g in (21) divides N. Neither t nor v divides N by (23), and both exceed K. For a credited word, either u or w is ≤K or divides N. Specifying g and this digit fixes the other digit, so at most `2τ(N)(K+τ(N))` such words occur. Reverse for the other ratio. Moreover, even for **uncredited** words, in any one of the first four fibres fixing g determines both remaining digits. So if `τ(N)` and the nonresonant population are polylog then `|E|` and **every** `B₄` are polylog. This is how the fifth shift evades even a discount by actual four-fibre sizes.

### 13.3. Paying for the divisor counts

We can choose λ and then p so that the last two conditions hold and a positive fraction of the middle-sized subsets in (24) have

    τ(w), τ(u), τ(c), τ(y), τ(n) ≤ polylog.                              (26)

Here are the averaging details. For each e the average of `τ(λe+1)` over the allowed primes λ is `O(Z²)`: enlarge to all integers in the interval and sum small divisors `≤√(2Ye+1)≪Y^(5/8)`, each giving at most `Y/k+1` possibilities for divisor k, then use fixed-AP PNT. Also `gcd(Q,Vd−T)=1` for all but an `o(1)` fraction of λ, uniformly per e: primes of d cannot intervene, and for each of the other `l_i` just one class of λ is bad. The loss is `O(Z Σ_i(1/l_i+1/Y))=o(1)`. By Markov choose one λ retaining at least half the subsets with this coprimality and `τ(w)≤Z⁴`.

For fixed retained e the other forms are

    4TVu=qn+T+V,    Vc=qn+T,    4TVy=Qn+Vd−T,    4VN=Qn−T−V.

Their coefficients in n are coprime to their constants. Include n itself. On enlarging to all positive n `≪X/Q`, the sum of τ on each form is `O((X/Q)Z)`: the same small-divisor proof works since their size is `O(X)` and `X/Q≫√X`. Thus on the primes (23) the averages are `O(Z²)`. Use Markov for n and N, the average over the retained subsets for u,c,y, and §13.2 for the nonresonant count. With large enough fixed log powers we retain all these conditions for some prime and at least a quarter of the original subsets. No independence of divisors over subsets is assumed.

In A use `p+4tw=cd`, `τ(d)=2^{⌊J/2⌋+1}`, `τ(x)≤2^{⌈J/2⌉} τ(n)`. Crucially **no one summand contains both x and d**. Hence on the retained block, by submultiplicativity,

    A ≤ 2^{J/2}·polylog,     A₆ ≤ 2^J·polylog,     B₄ ≤ polylog.           (27)

For the second bound use (20). After deleting E there are still `2^{J+o(J)}` words with M bounded below. Their mass beats the entire polylog credited population in the stated §13 ranges of (22). In particular at exponent one for A the gain is `≥2^{J/2+o(J)}` even *after* normalizing. This proves the asserted refutation of (19). ∎

### 13.4. A BV-only version of the prime transfer

The larger `J≍Z/log Z` gain above uses (3). For (22) itself one can drop that input entirely, and obtain at least `X/Z^O(1)` distinct primes in every sufficiently large dyadic interval. Here and only here take a sufficiently large **fixed** L and `J=⌈L log Z⌉`. Keep `Y=X^η` with small fixed η, but allow all R formed from J distinct primes

    Z^100 < l ≤ exp(√Z),       l≡1 mod 4TV.

Thus `R=X^o(1)`. The preceding estimates **conditional on having** `≫X/(QZ)` primes on (23) are uniform and all their polylog **exponents** are independent of L. Indeed the only uses of the l range were the lower bound on each prime, `J≤Z` and `R≤Y^(1/4)`. In particular (25) sums with bounded Euler product and all estimates in §13.3 hold unchanged. The central subsets number at least `2^J/(J+1)`. Thus in each stated range we can choose L so that `2^{J(1−θ/2)}` for A, `2^J` for B₄ or `2^{J(1−θ)}` for A₆,B₆ beats the requisite fixed log powers by a power of Z. Only **after** this choice will the power loss in counting distinct primes depend on L.

By fixed-AP PNT and partial summation, the prime pool has harmonic sum `≫_{T,V} log Z`. In forming ordered products the previously used primes remove `≤J/Z^100` at each step. Divide by J! to get `Σ_R 1/R ≥ (c₃ log Z)^J/J! ≥ Z^(−O_L(1))`. Uniformly for each R, all but an `o(1)` fraction of the allowed λ retain at least half the subsets in §13.3, so these λ have harmonic sum `≫1/Z`. The moduli `840·11TV·Q` are distinct because λ is the unique large prime of Q, and they are `≤X^(1/3)`. By Bombieri–Vinogradov with arbitrarily large fixed log saving, the Q for which (23) has fewer than `c₄ X/(QZ)` primes (small fixed `c₄>0`) have total reciprocal mass `O_A(Z^(1−A))` for any fixed A: each costs at least that order `X/(QZ)` in progression discrepancy. Take A large after L. This leaves `Σ_Q 1/Q ≥ Z^(−O_L(1))` good mass.

For each such Q the Markov estimates of §§13.2–3 keep a positive fraction of those primes by taking the log powers sufficiently large. These selections have `τ(n)≤polylog`, so a retained p occurs for at most `τ(Vp+T)≤2^{J+1}τ(n)≤Z^{O_L(1)}` moduli Q. Summing and dividing by this multiplicity proves the count and (22), with no assumption on exceptional zeros. ∎

## 14. Overdiscounting: a single rough word beats all credited words

This independent proof of (22) for A and A₆ with `θ≥1` uses Bombieri–Vinogradov (BV) and Mertens, not (3). It gives `≫X/log⁵ X` such primes in `(X,2X)` in the chosen class for every sufficiently large X, with constants ineffective here. The reason is quantitative: at a word with one small digit, **seven** distinct factors generically pay a divisor penalty, and the saving `7(1−1/√2)>2` just exceeds the two free logarithms. The nongeneric coincidences must also be handled, especially because the pin itself forces one family of coincidences.

### 14.1. The pin and the sieve estimates

Use fixed digits `t₀,u₀,v₀>K` with `v₀=210l` for a large prime l, `t₀>v₀` prime, `u₀>t₀+v₀` prime. Use subscript 0 for their `c,h,x` as well. Vary w in

    p = 4x₀ w − c₀,        x₀=4t₀u₀v₀−t₀−v₀.

We have `gcd(x₀,210)=gcd(x₀,c₀)=1`, and x₀ is prime to `t₀,l,u₀`. Choose w in a fixed progression giving the desired class mod 840 (divide by 4 and solve mod 210), giving p different from 0,1 at the latter three primes, and `w≠0 mod u₀`. Impose also `p≡−1 mod f` at a fresh large prime `f≡3 mod 4` not dividing `x₀`, to give a §6 peak. This gives a reduced progression for p. The pinned word is outside E when w is large: the first three digits cannot divide N and `w|N` would require `w|t₀u₀`. Its M stays bounded below since the reversed score is fixed and strictly positive.

On these primes require all four linear forms

    p+c₀,      v₀p+t₀,      h₀p+1,      p−1                               (28)

to have no prime factors in `(H,X^δ]`, for H large fixed and δ small fixed; first bound their valuations at primes ≤H by a further **fixed** progression. Indeed take H to contain the prime support of the initial modulus, all leading coefficients and pairwise determinants including the form p. At each small prime lift a compatible unit to avoid the finitely many exact roots and fix a finite precision retaining those valuations. At larger primes the four roots are distinct nonzero. We then have `A₆=O(1)` at the pin: these forms are `4x₀w, d x₀, 4x₀y, 4N`, and `u₀p+w=c₀y`. Each form has bounded Ω since it is `O(X)` and its remaining factors exceed `X^δ`.

**Sieve details.** Put `Z=log X`. The population just specified is `≫X/Z⁵`. We will also use this elementary upper bound: in a variable on an interval of length at most L, `2≤L≪X`, take r hard and j soft linear forms with nonzero slopes and distinct rational roots, coefficients `O(X^C)` and `r+j` bounded. Sieve at primes between a large constant and `L^δ`, avoiding the r roots and charging a factor `1/√2` for a prime hitting a soft root. One may ignore primes dividing any specified nonzero integer of size `O(X^C)`, including the slopes and determinants. Then the weighted count is

    ≪ (log Z)^O(1) L / log(2L)^(r+αj),      α=1−1/√2.                    (29)

We may shorten the prime cutoff to `L^δ′` for any smaller fixed positive δ′. The bound extends trivially to `1≤L≤2`.

Here are details of both estimates (cf. the block argument of `notes/z116/REMDESC.md` §22.2). For (29) at each usable prime independently activate each soft root for exclusion with probability α; the average of the resulting survivors is the weight. Use primes above a fixed bound so each local deleted density is <1/2. For the lower count on primes in (28) the local density is `4/(q−1)` at prime q, and for (29) it is the number of activated or hard roots divided by q. For cutoff z split these primes into `(z^(2^(−i−1)),z^(2^(−i))]`, `i≥0`. Each block's local densities sum to at most an absolute constant for the lists used here, by Mertens. Use even Bonferroni through `2⌈C₁(1+i)⌉` and the next odd lower bound. In the independent model the gap is at most the corresponding power of this constant divided by the odd factorial, hence at most `2^(−i−4)` times the survival product for large fixed C₁ (the product in the block is bounded below). The product of even polynomials is an upper; subtract the sum replacing one block at a time by its gap for a lower, by telescoping. Thus the main terms are comparable to the independent products, with moduli ≤`z^O(1)` by summing `(1+i)2^(−i)`. Each squarefree modulus a carries bounded coefficients (the odd degree identifies the gap block), and at most `O(1)^ω(a)` classes.

Choose δ sufficiently small that the levels are ≤`L^(1/3)` and ≤`X^(1/3)` respectively, with room for the fixed progression. For (29) the integer errors are `O(L^(1/3+o(1)))`; averaging the main product gives factors `1−(r+αj)/q`. Omitting the indicated primes costs at most `(log Z)^O(1)` by Mertens through `Z²` and the trivial bound for the larger divisors. This proves (29). For the prime lower bound apply BV to the fixed modulus times a: the total error with the indicated class weights is `o(X/Z⁵)` by Cauchy, BV with arbitrarily large fixed log saving, and the trivial discrepancy `O(X/φ(a))`, since `Σ_{a≤X} C₂^ω(a)/φ(a) ≪ Z^O(1)` for fixed C₂ by Euler products. The main survival product is comparable to `Z^(−4)`, on prime mass `≫X/Z`.

### 14.2. The exceptional root analysis

We will show on that population

    Σ_p Σ_E 1/A = o(X/Z⁵).                                                (30)

First remove words with minimum digit `>Z^20`. A credited digit then divides N. For d one of the four digits (in this paragraph only), this means d divides the product of two other digits or one digit times the sum of two others, by the formula for N. Over **all integer** levels in the interval the count is `≪X Z^5/Z^20`: weight by `X/(tuvw)≥1` from (5), sum `1/d` over the indicated divisors by τ divided by `Z^20`, then use `Σ_{n≤2X} τ(n)/n≪Z²` and `Σ_{a,b≤2X} τ(a+b)/(ab)≪Z³` by grouping a+b. This is negligible.

Fix the smallest digit `a≤Z^20` and denote the others in increasing order by `C≤B≤z`, breaking ties arbitrarily. We sum all possibilities, but still excluding the specific pin and its reverse, which are known not to be credited. For `p∈(X,2X)`, `z≫X^(1/4)`, and its available length and size are `O(X/(aBC))` with this last expression comparable to z by (5). By reversal take z=w or u. In

    A ≥ 2√(τ(tw)τ(cd) τ(uv)τ(xy)) ≥ 2 · 2^(ω(twcd uvxy)/2)              (31)

we may thus charge `1/√2` per **distinct** prime across the eight factors `t,w,c,d,u,v,x,y`. Ignore a. Assign each other factor to the last variable it involves, in the order C,B,z. Sieve z first, then B, then C. At each stage ignore primes dividing the product of all earlier factors as well as that stage's exceptional determinants and slopes. This avoids any double charge, and costs only (29)'s allowed losses. The z stage has five hard forms: p, prime of size >X, and (28). Take its cutoff exponent small enough that the enforced roughness covers it. The soft forms depending on z and the values of **−p** at their roots are

| z | soft forms | −p at the roots, respectively | remaining factors before ignoring a |
|---|---|---|---|
| w | `w,d,y` | `c, t/v, 1/h` | `t,u,v,c,x` |
| u | `u,c,x,y` | `4w(t+v)−1, 4tw, t/v, d` | `t,v,w,d` |

These follow by substitution into (4). The five hard values are `0,c₀,t₀/v₀,1/h₀,−1`. Delete a soft form when it hits a hard root, or all but one when several have the same root.

* **At least one z saving always remains.** For u use the value `4tw`, a positive multiple of four distinct from all hard values. For w the three values are strictly decreasing (use `c>t`, `h>v`). Losing all forces `c=c₀, h=h₀, t/v=t₀/v₀`. Then `tu=t₀u₀, vu=v₀u₀`, so `u|u₀` by coprimality. With u=u₀ this is the excluded pin; with u=1 the required last digit would be the pinned w divided by u₀, impossible by construction.
* **All z savings remain** except at boundedly many C per a or boundedly many B per a,C. Indeed the only possible soft-soft collision in the u row is `t/v=d`. Each collision equation after clearing denominators is of bounded degree in B, hence either costs boundedly many B or is identical in B. In the latter case one must have a constant hard match: `c` when `B=v`, `1/h` when `B=t`, `t/v` when `B=u` in the w row; `d` when `B=t`, `t/v` when `B=w` in the u row. Each fixes C up to boundedly many choices per a, as the quantity depends nontrivially on the remaining digit C. At such exceptional C there is at most one identical loss. Indeed the listed possibilities have different B positions within a row. In particular `4w(t+v)−1` always varies with B.
* **The B and C savings.** In the w row the B lists for `B=t,u,v` are respectively `(t,c,x),(u,c,x),(v,x)`, each with distinct roots by `x=cv−t=ht−v`. In the u row for `B=t,v,w` they are `(t),(v,d),(w,d)`. The remaining C forms are C itself and possibly one of c,d, again with distinct roots. Thus in the generic case the counts `j_z,j_B,j_C` sum to seven with `j_z+j_B≥5`. Even at exceptional C, outside the bounded B exceptions one retains `j_z+j_B≥4`.

### 14.3. Summing the savings

Apply (29) at z with `L≍X/(aBC)` for tuples capable of lying in the interval. This gives, up to factors `(log Z)^O(1)`,

    X/(aBC) · Z^(−5−α j_z)

multiplied by the retained B and C penalties. We may drop any subsequent restrictions for an upper bound on the nonnegative majorant. For the bounded B exceptions use just `j_z≥1` and `Σ_C Σ_{B exceptional ≥C} 1/(BC)≪Σ 1/C²`. For exceptional C use `1/C≤1` and sum B harmonically in dyadic intervals, gaining `log(2B)^(−α j_B)` on each by (29). Since `j_B≤3` this costs `O(Z^(1−α j_B))` up to log-log losses. Together the savings here are at least `4α−1>0` beyond the five powers.

For all other C,B apply (29) successively on the dyadic intervals for B,C. The B bound was uniform in fixed a,C and retained all C penalties, since a B-stage omitted-prime list only depends on the earlier digits a,C; likewise the C list only depends on a. These two harmonic sums cost `O(Z^(2−α(j_B+j_C)))` up to log-log losses, since also `j_C≤2`. The net saving is `7α−2>0`. Finally `Σ_{a≤Z^20}1/a≪log Z`. All these log-log losses are absorbed, proving (30). More explicitly one may stratify each of the finitely many assignments by the retained z count before enlarging the B and C sums.

Thus on a positive proportion of the sifted primes the credited mass is o(1), by Markov. For either D=A or A₆ and any fixed `θ≥1` this upper bound remains valid. The single pinned word has weight bounded below, proving (22) in the remaining cases. This mechanism is the opposite of §13: the τ products heavily penalize *potential* splittings of the credited words, without establishing that those splittings ever gave a competing label. ∎

## 15. What remains, and second-pass checks

**A repair still open (Assessment).** Try (19) with denominator `B₆`, not A₆. Compute it by counting only compatible splits, *including g in (21)*, that reconstruct integral positive digits. Each signed summand has modulus at most `1/B₆`. Thus the whole resonant union of §13 contributes at most two in absolute mass, one per ratio position, and F's block costs at most one. Conversely the seven-factor suppression in §14 no longer follows from a supply of divisors. There is also a way to remove *all* multiplicity from simultaneous rescalings, make the six fibres nearly disjoint at each word and give the weight an exact random-packing interpretation.

**Projective lemma (PROVED, W (29), `MINWIND` §2).** At fixed p collapse words with the same six keys to a cell. In this paragraph denote the first four keys by `(a,b,c,d)=(tw,uv,tu,vw)` (not the shifted factors), and the last two by `s=T/V, r=W/U` in lowest terms. Then

    ab=cd,     N=4ab−c−d−a,       s=c/b=a/d,    r=d/b=a/c.

Write `G=gcd(a,b,c,d)`. The cell consists exactly of

    (gT, (G/g)U, gV, (G/g)W),       g | G.

Indeed the reduced ratios require the two independent common multipliers, whose product is G by primitivity. Every splitting preserves the level. In particular every key and both multiplicity denominators Bᵢ are constant across all those splittings.

1. The maximum M in this cell occurs at one of `g=1,G`. In W (29) reversed, `x=g X₀` for constant `X₀>0` and `1−R_x` is a positive constant times `(gT−1)(gV−1)/(g X₀+1)²`. Each of the two ratios with one linear numerator increases in g. Similarly `1−R_y` increases with `G/g`. Also, **some** word in the cell pays by the elementary digit test iff one of `T,V,W,U` divides N: necessity by divisibility and sufficiency at one of the same two endpoints. Thus one paid reduced ratio pays *every* incident cell, whether or not its current splitting passes.
2. Any two distinct key positions determine the cell, except that `(a,b)` can leave the reversal. Indeed `(a,b)` fixes the sum and product of c,d. Given c,d recover a then b. Given a,c solve linearly for d, coefficient `4c−1`; given b,c solve for d with coefficient `4c−1−c/b>0`; likewise after swapping c,d. One ratio and a product determine one of these unambiguous product pairs. Two ratios give `N=4sr b²−(s+r+sr)b`, with only one positive root. Hence if `q_i` counts cells sharing key i in position i with the given cell, the number L sharing **at least one** key, self included, is exactly

       L = Σ_i q_i − 5 − [c≠d].

   The only other repeated neighbour is the distinct reversal when `c≠d`.

**A precise alternative to (19) (open).** Give each cell score F equal to 1 if the elementary test pays there, and otherwise its endpoint maximum M. Test

    Σ_cells F²(2F−1)/L > 0.                                               (32)

Strict positivity suffices for ES. The sum is the expected total signed score of a six-key packing: draw independent continuous uniform marks on cells, keeping a cell when it is first among all L neighbours. Its chance is exactly `1/L` and kept cells cannot share a key in the same position. In particular (32) enforces the same one-per-shift cap, including (20), without charging possible but unrealized splits. This is a reason for the correction, **not** a sign proof. It still needs a lower bound for successful cells relative to losses from genuinely different fibres. No bounded-step pairing was found. Neither a score above threshold at every prescribed prime nor ES follows here.

**EVIDENCE (same script/log and replay as §12; exact integer and Fraction arithmetic).** No broad second census. Use a stress panel of 42 primes:

* The five largest listed `top` scores per class in `data/z52b/pass2/NC0/leastfam_*.json`, as selection proxies only; six more from the family `(5,11,4,w)`, one per class minimizing A on the first forty prime levels `3484w−219` with `w>10500, 11∤w` (the illustrative pin trials need not avoid E); and six controls in the log, including the gap record `119945383009` from `data/z80/gap/records.txt`.
* The r=0 variant of (19) was negative on six. At `278893729≡289 (840)` it lies in `(−0.014517,−0.014516)`; (19) itself lies in `(0.011551,0.011552)` there. The maximum negative/positive mass ratio for (19) was `<0.091` there. No negative on this panel for (19), its B₄ or B₆ replacements or (32). Thus the sign changes proved for the first two are **asymptotic**, not inferred from seeing a reversal at moderate size. Check the projective cell formula, both endpoint rules and L against explicit sets for all panel words.
* Factor consecutive `(p−1)/4+tu` in blocks, use `x|((p−1)/4+tu)`, `t=−x mod (4tu−1)` with `1≤t≤tu`, and include reversals. Compute both scores by W (29). On the top-ranked level per class and the three controls below a million, compare full word sets to §12's t,u,w loop and compare every score maximum and A to the Euclidean method and a separate divisor computation. The first-pass `weighted` also checks the two controls below `10⁵`. Trial primality and the alternate loops are in the same script, not independent review.
* A finite instance of (20),(24) at prime `326802093697921`: `T=17,V=11, λ=307, R=5237·6733`. All four subsets have `M<1/3`, none of the four digits divides N, and the six distinct-key counts within this block are `4,4,4,4,1,4`. This checks the algebra, not the full sum at that prime; it does not impose all auxiliary conditions of (23).
