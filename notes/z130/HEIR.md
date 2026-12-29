# HEIR — replanting the next whole-debt test

## §0

Result: At each sufficiently large hard prime, one favorable BIT-type sign can transfer the entire debt into a new minimum **ready to repeat**; for ≫ log₂ p / log₃ p adaptive rounds the only tests left at the indicated labels are the Jacobi conditions (1) (products of Legendre signs), equivalent to the existence of *any* Type II lift there. The gain is inheritance of the next prescription, not the local criterion itself.

Label: PROVED relative to Dirichlet GRH (external Lean check reported in [z84 LIT_SCOUT](../z84/LIT_SCOUT.md) §2, unrefereed; deductions not formalized), its classical prime-character bound, PNT, reciprocity, CRT, Hensel lifting, Cauchy–Schwarz, Markov, Fourier inversion on unit groups, Erdős–Turán and [z129 BIT](../z129/BIT.md) §2 (pooled old locks and prime sampling, including its inputs), [SIGN](../z129/SIGN.md) §§1–4 and [CHARGE](../z129/CHARGE.md) §3 at `17a4f6ec8`, with the caveats there about edits after review. No effective onset. Even `R≥1` requires `w/log w≥25` (on the large-w branch, `log log p` about 120 or more).

Scope: New thinner progressions, not arbitrary BIT arrivals. The first test is one bit per multiplier; later ones can involve several independent signs. No favorable test forced. The drops are between selected unrestricted direct minima, not a minimum over levels; not compact or cumulative. No payment to debt 1 and no ES conclusion.

Review: Independent cross-lab Opus [A](../../data/z130/xreview/REVIEW_HEIR_OPUS.md) `becd221ff` and [B](../../data/z130/xreview/REVIEW_HEIR_OPUSB.md) `966b1faca`, both ACCEPT-WITH-FIXES at `bdaa9c043`. Both checked §§1–4 by hand, including the bank estimates, CRT mixing, lock inequalities and BIT adaptation/deletion, and caught the §1 launch count exponent (corrected below). Toy checks: A tested duality in 3,000 cases, lift existence in 350, 173 unrestricted minima and 12,876 Fourier bounds; B tested 600 lift equivalences, 1,820 reciprocity instances, 3,155 constructions, 60 unrestricted locks plus 10 controls and 5,800 Fourier identities. No realized asymptotic tower, independent audit of inherited analytic inputs, onset or priority; fixes not separately re-reviewed.

Triage: NULL for STATUS (partial descent).

STATUS delta: none.

|Screen|Where|
|---|---|
|F1 odd squares|The split prime 3 mod 4 at launch and the negative Jacobi bit are impossible at a unit square.|
|F2 numerator eight|4 is a square; `4bs−1` supplies reciprocity on every divisor of `bs`, even 2. No extra even-factor requirement; no conclusion at 131,241.|
|F3 composites|Prime p used for the sign projections and exact gcds. No prediction at 4545.|
|F4 restricted|Not an integral triple, much less ★, López or II₁. No restricted prediction at 409,2521,3361.|

All sampling is auxiliary at **fixed p**. The powers in the counts are of unpaid states. The test for a last divisor tied to the level remains open, including near squares. A local sign alone is used here for a *partial* transfer, never to infer an integral ES solution.

## 1. Statement

Fix a prime p in the six Mordell classes. At a direct level `0<k<p`, `k≡3 mod 4`, `x=(p+k)/4`, use the SIGN §1 data

    T=1 or p,   G|x,   k | T+4Gu²,   d=(u,x/G),   credit Gd,   debt u/d.

The minimum is over both types, all positive lifts, coefficients and credits at k. In II (`T=p`) the complementary label is `(p+4Gu²)/k`. Write

    L=log p,   w=log L,   S=⌊w²⌋,   R=⌊.04 w/log w⌋,
    J_i=⌊L^.8 / w^{6(i−1)}⌋,    1≤i≤R,
    X₁=p^.05,   X_{i+1}=X_i exp(−.001 J_i).

**Theorem.** For sufficiently large p there are residue classes `b≡v_i mod M_i`, `log M_i=O(J_i w⁴)`, at stages `1≤i≤R`; set `M_{R+1}=1`. A stage-i integer is in that class and in `(X_i,2X_i)`.

* There are `≫|Ω|/w` distinct stage-1 b in the set Ω of §4 (`|Ω|=p^{.045+o(1)}`) with a preceding pair of II lifts attaining unrestricted minima, of `(credit,debt)=(1,H),(H,b)` as in BIT §1 with `H>8X₁`. On this set the test below is just `(n/p)=−1` for **each** multiplier `1≤s≤S`.
* At **every** stage-i integer b (`1≤i≤R`) choose any such s and put `n=4bs−1`. The test is

      (−p/f)=1 for every squarefree f|n such that
      (r/f)=1 for all primes r|bs.                                  (1)

  Symbols are Jacobi. This is equivalent to the existence of a direct II lift having complementary label n. Whenever it holds there are at least `exp(.5 J_i)` **distinct stage-(i+1) integers c** realized by direct II lifts of complementary label n with **credit bs, unrestricted minimum debt c** at their respective levels. Thus a successful choice does not consume readiness for another round. No lookahead for a short root, a gcd or a suitable factorization of c is required. In (1) every nontrivial f is larger than `exp(.01 J_i w³)` up to rounding as specified in §2.

In particular the sign hypotheses can be applied successively, with each multiplier and sign test chosen after seeing the actual preceding debt. The gain per round is at least `exp(.001 J_i)/2`. All debts are still `p^{.05+o(1)}`. Even if every test succeeds the summed log gain is only `O(L^.8)`.

## 2. A bank for moving an arbitrary sign-correct root

For each i and s take a product `P_{i,s}` of `J_i` distinct primes from `(L³⁰,2L³⁰]`, disjoint throughout. They need **no** splitting hypothesis. Put `N_i=⌈J_i w³⌉`. Choose `D_i` a product of `N_i` distinct primes from `(L⁴⁰,2L⁴⁰]`, disjoint across i, with both properties:

1. For every odd squarefree `1<f≤exp(.01 N_i)` coprime to `D_i`, some prime r of `D_i` has `(r/f)=−1`.
2. For each `P=P_{i,s}` the law of `a mod P` for a uniform divisor a of `D_i` is within `exp(−.08 N_i)` in total variation of uniform units.

Indeed sample the primes independently uniformly, allowing repetitions for the estimates. Every nonprincipal character of modulus `≤exp(.02 N_i)` has mean `o(1)` on the sampling interval by the GRH prime-character error `O(√Y log²(Y·modulus))` at scale `Y=L⁴⁰` and partial summation; `N_i=o(L)`. Thus failure in 1 for given f costs at most `(.51)^{N_i}`, and over all f at most `exp(.01 N_i)(.51)^{N_i}`. In 2 a nonprincipal character ξ modulo P has Fourier coefficient `∏_{r|D_i}(1+ξ(r))/2` (count positions even on repeats). Its mean absolute value is at most `(.72)^{N_i}` by Cauchy–Schwarz for each independent draw. Since `log P=O(J_i w)=o(N_i)`, Fourier inversion, summation over characters and Markov give 2 except with exponentially small probability. Union over i,s,f as applicable and the `o(1)` collision probability prove existence.

Prescribe the stage class by CRT from `i=R` downwards:

    D_i³ M_{i+1} | b,      4bs−1 ≡ P_{i,s} mod P_{i,s}²    (1≤s≤S),
    M_i=D_i³ M_{i+1} ∏_{s≤S} P_{i,s}².                              (2)

These are single classes since the banks are disjoint and all their primes exceed S. In particular (1) has the claimed lower cutoff by property 1. We have `J_i≥L^.55`, `log M_i=O(J_i w⁴)`, `log M_{i+1}=o(J_i)` uniformly by geometric summation. The cube reserves a square even if the sign correction uses every prime in D. The factor `M_{i+1}` in b makes the next progression modulus a unit modulo n.

## 3. From local signs to all the next prescriptions

Fix b,s as in §1. Any II lift at n has `G|bs` since `n≡−1 mod 4Gd` (SIGN §1), and `−pG≡(2Gu)² mod n` is a unit square. This gives (1) by multiplicativity, including SIGN §4's necessary reciprocity test. Conversely (1) is precisely the linear-algebra test over F₂ for a squarefree `g|bs` with `−pg` a unit square at every prime of n: take rows indexed by distinct primes of n and Legendre sign columns indexed by distinct primes of bs, and identify annihilators with subsets of the rows. Lift roots to n. For any `G|bs` and integral `k=(p+4Gu²)/n`, `G|x` is automatic since `nx=bsp+Gu²` and `(G,n)=1`. The point below is to achieve the prescribed credit and next minimum. Fix **any** such g.

Write `D=D_i`, `P=P_{i,s}`, `J=J_i`, `M=M_{i+1}`. We will choose `a|D` and then c with

    G=g a² | bs,     c²≡−4pG mod n,    (a,c)=1.                      (3)

For the root count take one fixed root of `−4pg` at each prime power of n and multiply those roots by a, allowing all signs independently. For a modulus m in the list

    M,    M r  (r prime dividing D)

and a prescribed class `c≡v mod m`, consider the normalized representatives `z/n`, `0≤z<n`, of `z=(c−v)/m mod n`. Here `(m,n)=1` by (2).

At frequency `1≤j≤exp(.02J)` the absolute Fourier coefficient for `z/n` is at most

    ∏_{l|P} |cos(2π j a u_l m^{-1}/l)|,

where `u_l` is the fixed local root times the inverse modulo l of the integer quotient n divided by l, a unit by (2). Translation by v does not affect the bound. This is the CRT formula omitting the other prime powers. For uniform a on the units modulo P the mean is `≤(1/√2)^{J−o(J)}` by independence and the cosine second moment at the primes not dividing j; only `O(J/w)` can divide j. Property 2 therefore bounds the mean for a uniform divisor of D by `exp(−.30J)`. By Markov at `exp(−.10J)` and a union bound over j,m there is one a with normalized discrepancy `O(exp(−.02J))` by Erdős–Turán for every listed m and any v.

For m=M use the next class; for `m=Mr` use the next class and `r|c`. Taking `0≤v<m`, the interval `X_{i+1}<v+m z<2X_{i+1}` lies inside the representative range in the sense that all its possible z satisfy `0≤z<n`. Its normalized length is `X_{i+1}/(mn)`. For M this is `≥exp(−.002J)` eventually. Discarding all `r|c` for `r|D` loses at most the sum of those lengths plus `O(N_i exp(−.02J))`; `∑_{r|D}1/r=o(1)`. Hence at least `exp(.5J)` distinct c work, since there are at least `2^J` equiprobable distinct roots. This proves (3) and the next-stage prescription even when g is chosen using unplanted factors of b.

**Exact lock.** Write `F=bs`, `d=F/G`, `u=d c`, `k=(p+4Gu²)/n`. This is integral by `4F≡1 mod n` and (3), is `3 mod 4`, and `0<k<p`. Then `x=F V`, `nV=p+d c²`, so `(c,V)=1` and the displayed credit and debt are F and c. For the squarefree reduction `(g,a u)`, the gcd with `x/g` is `a d(c,aV)=a d` by (3), giving the same debt. CHARGE §3 applies: `Gu²≤F²c²≤p^{.2+o(1)}`, `x/k≤p^{.05+o(1)}`, `k≥p^{.95+o(1)}`, and both left sides in its (2) are `≤p^{.7+o(1)}`. Thus the debt is the unrestricted minimum. It is the displayed G that gives the promised credit, not necessarily its squarefree reduction.

## 4. Launch with a single bit

Use BIT §§1–2 with `X=X₁`, `J₀=⌊L/(4000w)⌋` and `P₀` a product of `J₀` primes in `(L²⁰,2L²⁰]` split for `−p` and avoiding `1+64p s²` for `s≤S`. GRH gives this choice as there. Replace BIT's `B|b` by the stage-1 prescription (2). Call the resulting set of stage-1 b with `b²≡−4p mod P₀` Ω. Its size is asymptotic to `X 2^{J₀}/(M₁P₀)`, hence `|Ω|=p^{.045+o(1)}` since `log M₁=o(J₀)` but `log P₀∼20wJ₀∼.005L`.

BIT §2 gives `≫|Ω|/w` arrivals before rank deletion. Explicitly its pooled old-lock selection for `m=P₀q=4H−1`, `32X<m≤32X exp(.001J₀)` is unchanged: it precedes the choice of b. For roots b modulo m count normalized representatives of `(b−v₁)/M₁` instead of `b/B`. The multiplier is a fixed unit modulo m and the translation is a phase, so the same average over q gives discrepancy `O(exp(−.01J₀))` for all but an `o(1)` fraction on each dyad. The normalized target length `X/(M₁m)` dominates this error. The `≫J₀` dyads, bounded multiplicity of q per b, gcd calculations and CHARGE locks are unchanged. This supplies the preceding minima stated in §1.

For `n=4bs−1`, reciprocity gives `(r/n)=1` for every prime `r|bs` including 2 if present. Here the squarefree part of an integer is the product of its primes of odd exponent. The squarefree part of n therefore gives the necessary test `(−p/n)=−(n/p)=1`. Any further annihilator h in (1), other than 1 and this squarefree part, gives a **nonsquare** `f=min(h,n/h)≤√n` with `(r/f)=1` for all `r|D₁`. Its squarefree part is `>exp(.01N₁)` by §2. We delete these b simultaneously for all s.

Write `P=P_{1,s}`, `J=J₁`. Then `f=e t`, `e=gcd(f,P)`,  `(t,M₁P₀)=1`: use exact valuation one at P, coprimality with `bs`, the fact that any `P_{1,u}` for `u≠s` is coprime to n (common primes would divide `u−s`), and the exclusions at `P₀` as in BIT. Thus `t>exp(.009N₁)` eventually. For fixed e test only `⌊J w⌋` primes of `D₁`; their product has log `O(J w²)=o(N₁)`. On each dyad of t, fixing t modulo 4, reciprocity prescribes one sign per tested prime, so at most a proportion `O(2^{−⌊J w⌋})` of the dyad qualifies by counting full periods and one more. In each class of Ω, `t|4bs−1` costs `O(X/(M₁P₀t))` b including rounding since `t≤√(8XS)` and `(s,t)=1` is necessary. Summing over dyads, e and s costs

    ≪ |Ω| S L 2^{J−⌊J w⌋} = o(|Ω|/w).

Hence `≫|Ω|/w` distinct arrivals remain, and the single bit is sufficient at all of them. ∎

**Gap.** The launch still selects a subset of Ω, not the whole progression. No cancellation on that subset is proved. Later (1) allows a proper divisor obstruction; the mixing of the square multiplier repairs *size and inheritance*, not the square class. At the end the construction deliberately lands far above debt one. Thus this does not remove either the sign problem or the last tied divisor problem.
