# WILD4 — Can the prime carrying the negative sign move to a different solution?

## §0

Result: In a large-prime range, one failed window determines **all** appearances of its large prime q in ordinary ES denominators, by a second congruence with at most one triple; on clusters of mutually negative primes the appearance relation realizes every ordered graph (edges from larger to smaller) even with all the original windows failing.

Result (R2): After fixing t and the markers, we construct primes p where b of one Type I triple has `2s` distinct negative prime factors `q_i` whose windows `X_i` occur in no triple; `U_i=h_i` has each sign s times with `0<|U_i|≤A(s,W₀)` independently of t and p, and a local choice switches a Type II companion on or off.

Label: PROVED (elementary §§1–3,7, using the prime parametrization of [z84 GEOM_LATTICE §2](../z84/GEOM_LATTICE.md); §4 relative also to quadratic reciprocity and the §5 block lemma proved here using Bombieri–Vinogradov and Mertens, ineffective onset; finite checks in §§6–7 EVIDENCE). R2 §8 PROVED (elementary, rel. §7 and the z84 parametrization). §§9–11 PROVED rel. Bombieri–Vinogradov (directly in §10), fixed-dimensional upper- and lower-bound sieves including the fundamental lemma, Mertens, divisor bound, quadratic reciprocity and the §5 block lemma; ineffective onset. R2 replays EVIDENCE.

Scope: A criterion at a prescribed prime under (1), and an obstruction to forcing by retention of a negative prime. The constructed inputs are soluble. §7 gives an exact nonzero-carry transfer outside the size range; the two unit carries together miss at 2521. No claim of ES, even eventually, or of supply of the second congruence at an arbitrary prime. No priority claim.

Review: R1 cross-model (Opus 5.5) on `1c914d624`: [A](../../data/z126/xreview/REVIEW_WILD4_OPUS.md) `cabb2a414`, §§1–4,6–7 and §5 combinatorics, including independent brute-force checks at smaller inputs; [B](../../data/z126/xreview/REVIEW_WILD4_OPUSB.md) `d405b30f2`, §§4–5 including the block lemma and BV transfers, with toy CRT checks. Both ACCEPT-WITH-FIXES; fixes incorporated, not re-audited. Neither report independently enumerates all triples at the §6 examples.

R2 scope: §8 is pointwise on the stated square-discriminant branch. §§9–11 are a supply result on constructed families of primes, **not** at an arbitrary prescribed prime. Only the `2s` retained sources are asserted to fail, not the auxiliary direct slot or intervening levels. No assertion that the target is first. The construction has `|U_i|≥H₀/2`, at least the primorial through P; it does not realize both unit signs (which on a single square-Δ triple with prime markers would require a prime pair of gap eight).

Review (R2): cross-model Opus 5.5 on `cb492e8b4` after R1 fixes `9019e3b18`: [C](../../data/z126/xreview/REVIEW_WILD4_OPUSC.md) `2d0f537db`, §§8–9, §7 interface, §11 arithmetic and §10 interface/uniformity only; [D](../../data/z126/xreview/REVIEW_WILD4_OPUSD.md) `0b0759cb0`, §0 and §§8–11 including §10 sieve bookkeeping and §11 prime realization. Both ACCEPT-WITH-FIXES; fixes incorporated, not re-audited. Neither re-audited §5 or its analytic inputs. Independent §8 enumerations and toy §11 replays detailed below; neither toy implements the full roughness sieve or `s≥2`.

Triage: METHOD-CX (R1 and R2)

STATUS delta: none

**Conventions.** A ★ word is `p=4Cuv−u−v` with `C,u,v>0` integral. We use `u=1,v=z` when `p≡−1 mod ρ`, `ρ=4C−1`, `z=(p+1)/ρ`, giving `4/p=1/(Cp)+1/(Cz)+1/(Cpz)`.

**Question.** If the only negative prime factor q in an additive window does not work there, can it still be used somewhere, even on a different type, in any denominator, with all other factors free? Here there is an exact switch: even the whole divisor table of the failed window modulo its level leaves open a test modulo a *different* number. When that test fires the prime moves out of the least denominator into both other ones. When it fails, one cannot keep the prime anywhere.

Compare [z81 GEOM_COMB §2](../z81/GEOM_COMB.md) (Maynard clusters giving many simultaneous budget failures, even with a negative prime powering to −1), [z104 SPLICE §10](../z104/SPLICE.md) (coprimality in a particular Type II position), [z108 POWER §7](../z108/POWER.md) (large primes excluded at all re-alignments on the indicated slots), [z120 CUTS §§11–13](../z120/CUTS.md) (rational approximations to a denominator) and [z122 MINIMUM §6](../z122/MINIMUM.md) (retaining one prime). Here the marked prime is in a failed slot **and** we classify participation in any of the three denominators of any triple, including denominators much larger than p. The block argument in §5 is a Maynard-weight variant to get mixed outcomes, not an improvement to a prime gaps theorem.

| Screen | Check |
|---|---|
| F1 odd squares | In the cluster construction `(q/p)=−1`; there is no such unit Jacobi symbol at an odd square. The exhaustive prime parametrization is not applied to scaled solutions. The new markers also have negative sign; the §8 decoder uses only its explicit integer hypotheses. |
| F2 C-even / 8 | The relocation uses `f=k+4B`, not `k+8B`, and pays a Type I solution of `4/p`. R2 uses `4t−k_i=q_i` and the ordinary multiplier 4 in the two opposite-divisor tests. No assertion for the C-even part, `8/131`, or `8/241`. |
| F3 composites | The proof needs the prime type split and q prime for the all-denominator exclusion. In particular it says nothing about II at 4545. The R2 marks are prime, and the sieve makes p itself prime. |
| F4 restricted | No supply assumed at 3361 or the three López Type A zeros. In fact the positive switch also gives a Type II word with an outer letter `4B`, so cannot be required where that slice is absent. The prime clusters have a separate explicit ★, so do not model ★ zeros such as 409 or 5569. The R2 family does not prescribe ★ and forces Type I even with Type II absent at that slot in one option; nothing about the choice of branch at a given control. |

**Other screens (FRONTIER §4).** The pointwise calculation uses actual integer factors and the size cut, not genus data, including at a near-square. The tie remaining after the move is `k+4B | q+2`, not known from the old congruences. No class selection by averaging over p, counting asymptotic for solutions, large-factor pooling between windows, bounded-window proof, reflection of signed solutions, cap transfer, logical model or adelic obstruction is used. We vary the input only to refute forcing rules. The clusters have fixed offsets on an infinite subsequence and do **not** require these to be the first failed windows.

## 1. Pointwise switch

Let p and q be primes, B and k positive integers, with

    p = 4Bq − k,      k ≡ 3 mod 4,      q > 5 B² k³,
    H = gcd(k,q+1),   4B²+B+1 < H < k.                                 (1)

Write `g=k/H`, `F=k+4B`. In particular `p>3Bq`, `(k,B)=1`. We say q **occurs** at p if it divides at least one denominator of at least one positive integral solution of `4/p` in three unit fractions. Count triples up to permutation.

**Theorem A.** The denominator `X=(p+k)/4=Bq` is impossible. Nevertheless

    q occurs at p    ⇔    g² | k    and    F | q+2.                    (2)

When it occurs, there is exactly **one** triple containing q. It is of Type I and has least denominator `X+B`. Each of the other denominators contains q exactly once. With

    s=k/g²,    a=(q+1)/H,    c=g,    d=Bs,
    e=(4d a²+1)/F,     b=c e−a,

the triple is `d a c, d b c, p d a b`.

There is an unmarked Type II companion at the *same* new least denominator: `q+1` and 1 are opposite modulo F and divide `B(q+1)`. Thus this positive answer does not supply a new ES family beyond known word tests. What is rigid is the occurrence of q across all decompositions, not the existence of solutions without q.

**Failure at X.** For any denominator X with `4X−p=k` and `(k,pX)=1`, splitting the residual `k/(pX)` requires two opposite divisors of `pX` modulo k. Indeed after writing the complementary denominators as `L u,L v`, `(u,v)=1`, one has `uv|pX` and `k|u+v`, and conversely opposite divisors give a split after cancellation. Here any ratio is `p^i q^j A/C` with `|i|,|j|≤1`, `A,C|B`. Modulo H, the bases p and q are `−4B,−1`. A congruence to −1 forces equality over the rationals, since the sum of absolute cleared terms is at most `4B²+B` or `2B`. Thus `i=0`, `A=C`, `j=±1`. But `q≢−1 mod k`. This rules out X in *any* position.

## 2. Necessity in Theorem A

Use the classical prime parametrization (e.g. [z84 GEOM_LATTICE §2](../z84/GEOM_LATTICE.md), swapping letters). With `a≤b`, `(a,b)=1`, `a+b=c e` the two rows are

| type | denominators | relation |
|---|---|---|
| II | `d a b, p d a c, p d b c` | `4d a b=p+e` |
| I | `d a c, d b c, p d a b` | `4d a b=p e+1` |

In each row the first denominator x is least, so `p/4<x≤3p/4<3Bq`. In fact some denominator is below p, and only the p-free terms can be. In I, `(a,c)=1` and

    f = 4d a c − p,       e f=4d a²+1,       f b=p a+c.                 (3)

These follow by substitution. For q to occur it must divide `abcd`.

**II.** If `q|x`, write `x=L q`, `L<3B`. Then `e=4(L−B)q+k`, so `L≥B` by positivity, `L≠B` by §1, and `e>4q`. If `q|d`, then `a+b≤ab+1<3B+1`, impossible. As `q²>x` and `a≤b`, only `b=l q` remains. Now `a,l<3B`, so `c=(a+lq)/e< B+1`. Reducing `ce=a+lq` modulo q gives `a≡ck`; by size `a=ck`, impossible since `k>3B`.

If `q|c`, write `c=tq`. Then `b≥etq/2`, `d a e t<6B` and

    4(d a e t−B)q = 4d a²+e−k.

The right side has absolute value at most `144B²+6B+k<4q`. Thus `d a e t=B` and `k=4d a²+e≤4B²+B`, impossible. This exhausts II.

**I, q in the least denominator.** Write `x=Lq` again. Then `f=4(L−B)q+k>4q` since `L≥B` by positivity and X is excluded. If `q|c`, (3) contradicts `da<3B`. If `q|d`, then `d=qD` and `Da c<3B`, so `e=(4qDa²+1)/f≤9B²+1`. But `k e≡1 mod q` by the I relation, impossible since `1<ke<q`. If `a=qA`, then `A d c=L<3B` and `4(L−B)a≡−Ak mod f`. Consequently

    f | d A² k² + 4(L−B)²,

by (3). The positive dividend is at most `9B² k²+16B²<4q`, again impossible.

**I, q in b.** This is the branch allowing two arbitrarily large denominators. Write `b=lq`. Then `k e≡1 mod q`. If `c≥q`, `d a<3B` gives `e≤36B²+1` by (3), again too small. Hence there is a nonnegative integer j with

    k a=c+jq,            f l=4B a−j.                                  (4)

Indeed `q|p a+c` and `c<q`. If `j=0`, `(a,c)=1` gives `a=1,c=k`. Then `fl=4B`, so odd `f|B`, and `p≡−f mod k` contradicts the opposite-divisor miss at X.

For `j>0` we have `d c j<3B k`. Eliminating a from (3)–(4) gives the two restrictions

    f | 4B²+d j²,       k f=4(d c j−B k)q + 4d c²+k².                  (5)

Indeed multiply `4d a²+1` by `4B²` for the first. The crucial point is to use **both**: the first puts `k f≤k(4B²+9B²k²)<4q`; also `4d c²+k²≤(36B²+1)k²<4q`. So the large term must cancel:

    d c j = B k.                                                       (6)

Set `v=(c,j)`, `c=vC`, `j=vJ`. Then `v|k` by (4) and `(a,c)=1`, hence `v²|k` by (6) and `(k,B)=1`. Put `s=k/v²`. We have `s v a=C+J q`; every prime of s is therefore coprime to `CJ`, by `(C,J)=1` and `s<q`. Thus `d=s D` and `B=D C J`. Now

    gcd(H,k/v) | C−J,        gcd(H,k/v) ≥ √H.

The first uses `q≡−1 mod H`; for the second `(k/v)²` is a multiple of k, so the inequality holds prime power by prime power. Since `C,J≤B<√H`, this forces `C=J=1`. Thus `q+1=s v a`, `k=s v²`, `(a,v)=1`, so `H=s v` and `v=g`. In particular `g²|k`. Also `x=B(q+1)`, `f=F` and

    k (4d a²+1) = 4B q(q+2)+F.                                       (7)

Since `(F,4Bq)=1`, (3) yields the remaining divisibility in (2).

**Sufficiency and uniqueness.** Conversely (2) makes `a,c,d` integral as in §1 and gives `F|4d a²+1` by (7), since `(F,k)=1`. With the displayed e and b we have `4d a c=p+F` and `F b=p a+c`, hence `b>a` and `q|b` because `ka=g(q+1)` and `q>F`. Substitution gives `4d a b=p e+1`, furnishing the listed triple. All its parameters were forced in the necessity proof. Also `b/q=(4B a−g)/F<q` since `a<q`, `F>4B`, and `q∤a c d`. This proves A.

## 3. No reverse borrowing

**Lemma B.** Under (1), for `q>10 k⁴`, p cannot divide any denominator of any ES solution at q, regardless of (2).

Use the same parametrization with input q. In II all of `a,b,d` are at most `3q/4`, and `c≤a+b≤ab+1<p`. In I, p can only divide b. Then `p|q e+1`, `p|q a+c`. Since `4B q=p+k`, write

    k a+4B c = j p,       k e+4B ≡ 0 mod p,        j>0.

If `c≥p/(8B)`, `da≤6Bq/p<2`, so `e≤5`, impossible. Thus `a>p/(2k)`, `d c<k/(2B)`. Also `d j≤3q(k+4B)/(4p)<k/(2B)` since `k>4B`. For `f=4d a c−q`, (3) gives `4B f b=p(a+j)`, whence `f|a+j`. Therefore `f|4d j²+1` and `f≤k²+1`. But

    (16B d c j−k)a = 4B j f+4B c+k j.

The coefficient of a is positive, so `a≤2k(k²+1)+2k+k²<4k³`, contradicting `a>p/(2k)`.

## 4. Every ordered appearance pattern, at soluble primes

**Theorem C (relative to §5, ineffective onset).** Fix any number m of vertices and prescribe a bit for every `i<j`. Fix a common unit-square class modulo any W divisible by 840. Infinitely often there are primes `p₁>…>p_m` in that class, each explicitly ★-soluble, such that for every pair `i<j`:

* `p=p_i`, `q=p_j` satisfy (1) with `q>10k⁴`. The numbers `B,k` can be held fixed on an infinite subsequence, separately for each pair. The shifts at each p are distinct. All `g=k/H` are primes, as large as desired.
* `q≡H−1 mod k`, `g²∥k`. All prime factors of B are quadratic residues at p, and q is a nonresidue. In particular q is the **only** negative prime factor of X, and `q^g≡−1 mod k` even though X fails.
* q occurs at p exactly for bit one, as in A. The larger prime p never occurs at q.

Thus for every fixed J one p can have at least J forced windows of **each** outcome (take one root with the prescribed outgoing bits). Here forced means `(p/k)=−1`, since `(p/k)=(k/p)=(4Bq/p)=−1`. This is not a prescription of specific offsets or of the first offsets, and not a comparison of the *same* primes under different outcomes. The CRT construction below permits setting the bits of the whole candidate tuple **after** the affine forms, offsets and residues modulo those offsets are fixed; which indices then yield primes is not controlled.

**Building the tuple.** First take N sufficiently large for the block lemma of §5, with a bit on every ordered pair of indices `1≤i<j≤N` as specified at the end of §5. Choose S divisible by W and all primes `≤6N+11`. Choose a unit `u mod S` lifting the required class with `u≡1 mod 8` and u a square modulo each odd prime of S (CRT; the dyadic condition follows from the unit-square class modulo W). Choose a prime `ρ≡3 mod 4` larger than `10 S^N` and not dividing S, possible by Euclid's argument using a number `4n!−1`. We will use the affine forms in n

    P_N=n,      P_i=S P_{i+1}−z_i,
    P_i=M_{ij}P_j−k_{ij},     M_{ij}=S^(j−i),
    k_{ij}=z_i+S z_{i+1}+⋯+S^(j−i−1) z_{j−1}.

Take `z_i≡−u mod S`, `z_i≡1−S mod ρ`. Thus `k_{ij}≡−u mod S`, `k_{ij}≡1−M_{ij} mod ρ`. For each pair let `B=M_{ij}/4`, `k=k_{ij}`, `F=k+M_{ij}`. We arrange:

1. All numbers `T_{ij}(h)=k_{ij}+h M_{ij}`, `h=0,1,2`, are pairwise coprime and coprime to `Sρ`.
2. For `i<j<t`, `k_{jt}−1` is coprime to `k_{ij}`, and `k_{jt}−2` to `F_{ij}` (where `F_{ij}=T_{ij}(1)`).
3. For each pair there is a different prime `g=g_{ij}>6N+11`, arbitrarily large, with `g²∥k` and `H=k/g>4B²+B+1`.

To see this, add one column j at a time, choosing `z=z_{j−1}`. Each new T is affine with slope `M_{i,j−1}` (use `M_{ii}=1`). For two new rows `i<a<j`, subtract `M_{ia}` times the latter T from the former: the difference is `k_{ia}+(h−h′)M_{ij}`, nonzero by parity. In one row distinct h also give nonzero differences. Outside `Sρ`, at primes dividing these fixed differences or earlier T's, avoid zeros of all new T's and of `k_{ij}−1,k_{ij}−2` for every new row. There are fewer than `5N` forbidden residues and all slopes are units. For each new row choose a fresh g outside these primes and `Sρ` and impose `k_{ij}≡g² mod g³`; no other new T can vanish there by the differences. Conditions at S and ρ keep every T a unit there: at ρ the residue is `1+(h−1)M_{ij}`, nonzero since `1<M_{ij}<ρ−1`. CRT now permits z arbitrarily large, proving the requirements.

**Setting the signs and bits.** Impose `n≡u mod S`, `n≡−1 mod ρ`, so every `P_i` has these same residues. At k impose `P_j≡H−1 mod k`, possible since the slope is a unit. At every prime of k this is −1. No form vanishes there: for earlier indices a the value is `−T_{aj}(1)` and for later indices t use `M_{jt}P_t=P_j+k_{jt}` and condition 2. For bit one impose `P_j≡−2 mod F`; now use `−T_{aj}(2)` and condition 2. For bit zero avoid the N zero classes and the class `P_j≡−2` at each prime of F, possible by size. All these conditions are independent by condition 1. Restrict n to the resulting progression. The affine forms are primitive and admissible: at all primes used they are nonzero constants, at all other primes the slopes are units and the prime exceeds N. They are nonproportional since `k_{ij}>0`.

For any two prime indices and sufficiently large n, (1) holds: `gcd(k,q+1)=H` by the prescribed residue. Each prime of B is positive at p by reciprocity and the 2-supplement. Also `(q/p)=(p/q)=(−k/q)=(q/k)=−1` since `q≡−1 mod rad(k)` and `k≡3 mod 4`. Here `(q/k)` is Jacobi. Since `k|H²`, the binomial theorem gives `q^g≡−1 mod k`. Theorem A and Lemma B give exactly the specified appearances. All selected primes have a ★ word `p=4Cz−1−z` with `C=(ρ+1)/4`, `z=(p+1)/ρ`.

**Short-word check.** Each negative label q here even has a fixed HJ shape apart from one digit. Put `s=k/g²`, `q=l k+H−1`. Then the negative continued fraction of `p/q` is

    [[4B, l+1, (g−1 copies of 2), s+1, g]].                           (8)

Indeed after q and k the remainders are `(g−i)H+i` for `1≤i≤g`, then 1. The next congruence modulo F is not fixed by this shape. Thus forcing by retaining the initial negative prime through arbitrary shortenings is the issue; no lower bound for the minimum negative length at p is implied.

## 5. Selecting both outcomes without assuming a prime-tuple conjecture

Here are details of the block version needed for §4. Ordinary fixed-tuple Maynard suffices for all-zero or all-one patterns (compare [z81 GEOM_COMB §2](../z81/GEOM_COMB.md), using Maynard, *Dense clusters of primes in subsets*, Thm 3.1). For mixed patterns we reproduce the weight argument in the style of Banks–Freiberg–Maynard, *On limit points of the sequence of normalized prime gaps*, then use a Ramsey selection (compare Pintz's Maynard–Ramsey method). These are methodological credits, not claims of a particular version or lemma number for the partition of arbitrary affine forms; no priority claim. We give the proof to avoid assuming that an unspecified selection of prime indices has the desired pattern.

**Block lemma (Maynard method, relative to BV and Mertens).** For every sufficiently large integer t take `N=t³⌈exp(Ct)⌉` with C a sufficiently large absolute constant. Partition N distinct nonproportional primitive admissible positive-slope integral affine forms into `t³` equal blocks. For arbitrarily large arguments at least t different blocks contain a prime value. N is fixed before the interval tends to infinity; the onset may depend on all forms.

**Weights and moments.** Write `L_i(n)` for the forms. Take w a sufficiently large fixed bound, including all primes dividing any slope or pair determinant. Choose one progression `n≡n₀ mod W₀`, `W₀=∏_{ℓ≤w}ℓ`, on which no form vanishes at those primes. Use uniform expectation on this progression in `(Y,2Y]`, `R=Y^δ`, `δ=1/20`, `V=φ(W₀)/W₀`, `K=V log R`. Take any fixed bounded nonnegative Riemann-integrable function F on the unit cube in N dimensions supported on `Σ x_i≤1` (F local to this section). Put

    y_{ℓ i}=(1−ℓ·1_{ℓ|L_i(n)})/(ℓ−1),     y_{d i}=∏_{ℓ|d} y_{ℓ i},
    U=Σ_d F(log d₁/log R,…,log d_N/log R) ∏_i y_{d_i i}.

Here the d's are tuples of squarefree pairwise coprime integers prime to `W₀`, product ≤R. For `I=∫ F²`, `J_i=∫(∫ F dx_i)²`, `J_{ij}=∫(∫∫ F dx_i dx_j)²` (outer integrals over remaining coordinates), we use

    E U² / K^N                          = I + o(1),
    E U² 1_{L_i prime} / K^N            = δ J_i + o(1),
    E U² 1_{L_i,L_j prime} / K^N        ≤ J_{ij} + o(1)      (i≠j).   (9)

Errors here can be made arbitrarily small at fixed N,F, first choosing w large enough and then Y sufficiently large. We only need F having the explicit piecewise smooth shape below.

For the first moment in primes, replace each `y_{ℓ i}` in U by `1/(ℓ−1)` since the prime exceeds R; call this freezing i. In the two-prime moment freeze both i and j, then multiply the square by `Z_i² Z_j² / K_R⁴` and drop the prime indicators, where

    Z_i=Σ_{d≤R} y_{d i},     K_R=Σ_{d≤R} 1/φ(d) ∼ K

with squarefree d prime to `W₀` in both sums. This majorizes the desired expression pointwise: the multiplier is 1 on the two primes. The asymptotic follows by the elementary harmonic convolution: the Euler factors for `μ²(d)1_{(d,W₀)=1}/φ(d)` divided by those of `1/d` at exponent zero are `1−1/ℓ` for `ℓ≤w` and 1 otherwise, with absolutely summable nonconstant convolution coefficients off the excluded primes. The same calculation gives Lebesgue measure after normalization by K on the log scale.

For clarity we detail the local evaluation and transfers of these polynomial weights.

* For ordinary interval sums take independent uniform residues at primes `ℓ>w`. For a sum with `L_i` prime use instead the uniform residue *omitting its zero*, independently at these primes, with overall multiplier `(1+o(1))/(V log Y)`. Distinct forms have distinct roots. Under the uniform law a single unfrozen factor has mean 0, its square mean `1/(ℓ−1)`; after omitting the i-root, any unfrozen mean is `O(ℓ⁻²)` and its square mean `1/(ℓ−1)+O(ℓ⁻²)`. In the pair majorant the Z factors use the ordinary law. A product containing two different unfrozen indices has mean `O_N(ℓ⁻²)` in absolute value: at any root only one index has size 1, all others have size `1/(ℓ−1)`. Each unfrozen index occurs at most twice. Each frozen factor is the constant `1/(ℓ−1)`.
* Hence the leading local choices, each with weight `1/(ℓ−1)`, are two copies of the same unfrozen index (including a Z pair), or a single frozen occurrence, distinguishing its copy. All other nonempty choices including the errors in these weights total `O_N(ℓ⁻²)`. This is the independent harmonic model with one d-variable per paired coordinate and **two** per frozen coordinate; both Z pairs additionally get a variable each. Thus the respective numbers of variables D are `N,N+1,N+4`. Allowing collisions between these variables changes the sum by `O_{N,F}(K^D/w)`; the same bound covers the local errors. Indeed mark one colliding or error prime at cost `O_N(ℓ⁻²)` and bound the other local choices absolutely by `1+D/ℓ+O_N(ℓ⁻²)` through R, product `≪_N K^D` by Mertens, ignoring support and bounding the two F factors by their sup norms. The independent model divided by `K^D` tends respectively to `I,J_i,J_{ij}` by harmonic summation (the two extra Z integrals are 1). The factors `K/(V log Y)=δ` and `K⁴/K_R⁴→1` give (9).
* For the ordinary interval evaluations the product of d-variables before local averaging is ≤`R⁶` (two copies of U and four Z sums). Expanding each monomial into residue indicators costs `Y^{o(1)}` terms of bounded or `Y^{o(1)}` coefficient per tuple, from the bounded number of factors per prime. There are `≤R^{6+o(1)}` tuples by the divisor bound. The total normalized interval remainder is `O_{N,w,F}(R^{6+o(1)}/Y)`.
* For one prime indicator the expansion uses moduli `r≤R²` of squarefree products of primes above w. Each nonzero indicator requires a single residue mod r, avoiding the i-root. For each r the **aggregate absolute coefficients**, even summing all residues, are `≪_{N,F} C_N^{ω(r)}(log Y)^{O_N(1)}`. Indeed a prime appearing in r costs boundedly many local choices with bounded coefficients; a prime not used by an indicator contributes only the constant terms, of total absolute weight `1+O_N(1/ℓ)` including the empty choice, after dropping product cutoffs. The prime count runs in a reduced class modulo `a_i W₀ r`, `a_i` the fixed leading coefficient. Its main term relative to the progression population is `((1+o(1))/(V log Y))/φ(r)`, with the same prefactor for every r (use the integral over the full image interval divided by the progression count and `φ(a_i W₀)`). This is precisely the omitted-root law. The errors sum to `O_{N,w,F,A}(Y/log^A Y)` before normalization for every fixed A: use BV with arbitrary log saving up to `a_i W₀ R²`, Cauchy, the trivial `O_{w,L_i}(Y/φ(r))` for one copy, and `Σ_{r≤R²} C_N^{2ω(r)}/φ(r)≪_N(log Y)^{O_N(1)}` on squarefree r. This proves the claimed transfers.

**Choice of F.** Put `L=4N log N`, `h(x)=1_{0≤Lx≤N}/(1+Lx)`, `F=1_{Σ x_i≤1}∏ h(x_i)`. Write `A=∫h²`, `D₀=∫h`. Then `D₀²/A ≍ (log N)/N`. Under density `h²/A`, the mean x is `(1+o(1))/(4N)` by integration. Markov gives probability at least 1/2 that the sum of up to N independent coordinates is ≤`3/4`; the support in one coordinate is smaller than `1/4`. Thus

    A^N/2 ≤ I ≤ A^N,    J_i ≥ A^(N−1) D₀²/2,    J_{ij} ≤ A^(N−2) D₀⁴.

Under the probability proportional to `U²`, the expected prime count is therefore `≫ log N`, while the expected number of unordered prime pairs in the same block is `≪(log N)²/t³`. The constants are absolute since the errors in (9) may be made as small as needed after N is fixed. For example `A=N/((N+1)L)`, `D₀=log(N+1)/L` give a first bound of at least `(log N)/160−o(1)` and a second of at most `(1+o(1))(log N)²/(8t³)` as t grows, choosing the moment errors sufficiently small for each t; `C=161` suffices. Subtract the latter count from the former to lower-bound the number of occupied blocks. For C large and then t sufficiently large the expectation exceeds t, as required.

**Pattern extraction.** For the fixed m and desired ordered bits (the case `m=1` is trivial), choose t sufficiently large. On `t³` ordered blocks one can color the pairs so every t-subset contains the prescribed ordered pattern. Indeed a t-subset contains `≫_m t²` edge-disjoint ordered m-sets: greedily select sets, deleting `O_m(t^{m−2})` intersecting each in at least two vertices. Under independent fair colors the probability of missing the pattern in this subset is `≤exp(−c_m t²)`. The union over at most `t^{3t}` subsets still has probability less than one. Give the N indices consecutive equal blocks, use these colors between blocks and arbitrary colors internally. Construct §4's forms with those bits and apply the block lemma to the restricted tuple. Taking one prime index from each occupied block gives a copy. There are only finitely many index choices; passing to an infinite subsequence holds them fixed. This proves C.

## 6. Controls and remaining problem

**Two explicit inputs with the same original residue data.** Here `B=1`, `g=11`, `s=43`, `k=5203`, `H=473`, `F=5207`. Both primes p are 1 mod 840 and −1 mod 19, so ★ holds with `C=5`, `z=(p+1)/19`. Both markers satisfy `q≡472 mod 5203`. Thus the original slot modulo k has the same list of divisor ratios of `pX` even with the two prime factors individually distinguished.

| q | p | q mod F | all occurrences |
|---:|---:|---:|---|
| 3659800778171 | 14639203107481 | −3 | none by A |
| 5489480734121 | 21957922931281 | −2 | A's unique triple, `a=11605667514`, `b=48941108668808057635`, `b/q=8915435` |

Single-engine check (constant space, trial division; not a direct enumeration of all triples):

```sh
ulimit -v 900000; timeout 20 uv run --offline --no-project python - <<'PY'
from math import isqrt, gcd
for i,q in enumerate([3659800778171,5489480734121]):
    p=4*q-5203
    assert all(v%2 and all(v%l for l in range(3,isqrt(v)+1,2)) for v in (p,q))
    assert p%840==1 and p%19==18 and q>5*5203**3
    assert q%5203==472 and (q+3-i)%5207==0 and gcd(q+1,5203)==473
    assert pow(q,(p-1)//2,p)==p-1
    if i:
        a=(q+1)//473; e=(172*a*a+1)//5207; b=11*e-a
        x,y,z=473*a,473*b,43*p*a*b
        assert b==q*8915435 and 4*x*y*z==p*(x*y+y*z+z*x)
PY
```

**Gap (Assessment).** Ordered pairwise negative signs, the ability to reach −1 by powering the sole negative factor, and arbitrarily many such failed additive windows do not force that factor to be usable *anywhere*. But the only all-input assertion here concerns a special regime, not all negative primes at a given p. In the positive case the activated shift `F` also gives `p+4B=F(4B((q+2)/F)−1)`, a familiar outer-letter word. So appealing to its existence without a new source would be circular.

## 7. A nonzero carry really can rescue the excluded prime

Drop the size bound and take `p=4Bq−k` prime, `q>k>0`, `k≡3 mod 4`, allowing q composite here. In the Type I calculation (4)–(5) take a signed integer carry U coprime to k. Put

    D=B k+U,     E=Bp−D,     0<D<p.

**Lemma D.** Take any positive `T | D²` and `f | E` with

    k f−4T = k²+4U q.                                                (10)

Then q divides both of the last two denominators of an actual Type I solution in the order of §2's table. Here and in the converse use **all** representations `(dac,dbc,pdab)` with `a+b=ce`, `4dab=pe+1`, without requiring `a≤b` or `(a,b)=1`. Conversely every such representation with `b=lq`, `ka=c+jq`, `j>0` and `d c j−B k=U` gives such a pair with `T=d c²`. The congruence `ka≡c mod q` is automatic from `fb=pa+c`. Thus even before selecting a placement of the factors, one can test two ordinary divisor lists at this carry. For composite q this probes only the specified placement in b, not arbitrary occurrence. For instance at 409 the nonprimitive `a=4,b=234,c=2,d=13` has `26|b`, lost on normalization to `a=2,b=117,c=1,d=52` even though `26|dbc` persists (review A §2).

For sufficiency put `h=gcd(T,D)`, `c=T/h`, `j=D/h`, `d=h²/T` (integral since `T|D²`). Thus `dcj=D`, `dc²=T`. Equation (10) says `k(f+p)=4(T+Dq)=4d c(c+jq)`. As `(k,D)=1`, this gives a positive integer `a=(c+jq)/k`, with `4d a c=p+f`. Now

    d c (4B a−j) = B f+E,       q(4B a−j)=p a+c.                     (11)

Since `(f,dc)=1` by `p>dc`, (11) gives `f|4B a−j`. Hence `b=(p a+c)/f` is a positive multiple of q. From `f(a+b)=c(4d a²+1)` we get a positive integer `e=(a+b)/c` and `4d a b=p e+1`. As in §2 this gives the I triple. Primitivity is not required for sufficiency: `4d a b=p e+1` excludes p from `dab`, and `p∤c` by `c≤D<p`. Necessity follows from (5), `D²=T·d j²` and (11), since `4B a−j=f l`. In particular `f≡3 mod 4` in (10).

**A genuine exception if (1)'s size condition is dropped.** At the hard prime `p=197172049≡529 mod 840`, use `B=1`, `q=49297819` prime, `k=19227`, `H=13`. The direct X miss proof of §1 still applies. The sign of q is negative. Neither condition on the right of (2) holds. Yet (10) holds with `U=1`, `T=209`, `f=29483`, giving `a=235887`, `c=1`, `d=209`, `b=32q`. Thus the original slot can lose q and an unrelated offset can recover it even with `k∤H²`.

**Sign control.** The positive unit carry alone fails at 3361, but `U=−1` pays from `B=1`, `k=59`, `q=855`, `T=29`, `f=3`. The direct window X=855 misses even though the relocated triple is `841,942210,91836266490`. This time q has **positive** character. At **2521** both `U=±1` miss even with composite q, no sign filter and without deleting any already successful X. The replay enumerates every `B` with `B<(p+3)/12` since `q>k≥3` implies `(4B−1)3<p`; for each it enumerates all `k≡−p mod 4B` with `(4B−1)k<p` and all divisors f of E. Single-engine EVIDENCE, also checking the examples.

```sh
ulimit -v 900000; timeout 12 uv run --offline --no-project python - <<'PY'
from math import gcd,isqrt
p,q,k=197172049,49297819,19227
assert p==4*q-k and p%840==529 and gcd(k,q+1)==13
assert all(v%2 and all(v%r for r in range(3,isqrt(v)+1,2)) for v in (p,q))
assert pow(q,(p-1)//2,p)==p-1 and k%((k//13)**2) and (q+2)%(k+4)
assert (k+1)**2%209==0 and (p-k-1)%29483==0 and k*29483-4*209==k*k+4*q
x,y=209*235887,209*32*q; z=p*x*32*q
assert 4*x*y*z==p*(x*y+y*z+z*x)
p,q=3361,855
L=[i*m for i in range(1,q+1) if q%i==0 for m in (1,p)]
assert pow(q,(p-1)//2,p)==1 and all((a+b)%59 for a in L for b in L)
x,y,z=841,942210,91836266490
assert y%q==z%q==0 and 4*x*y*z==p*(x*y+y*z+z*x)
for p in (2521,3361):
    hits=set()
    for B in range(1,(p+2)//12+1):
        for k in range(-p%(4*B),(p-1)//(4*B-1)+1,4*B):
            q=(p+k)//(4*B)
            for U in (-1,1):
                D=B*k+U; E=B*p-D
                for r in range(1,isqrt(E)+1):
                    if E%r: continue
                    for f in (r,E//r):
                        if f%4!=3: continue
                        T=k*((f-k)//4)-U*q
                        if T>0 and D*D%T==0: hits.add((B,k,q,U,T,f))
    assert hits==({(1,59,855,-1,29,3)} if p==3361 else set())
PY
```

**Noncoprime carries.** For `(k,U)>1` the same equivalence holds adding the condition `v²|d` on the canonical split in D, where `v=k/gcd(k,c+jq)`. Indeed any other split of these same D,T is `c,j,d → w c,w j,d/w²` with `w²|d` since `c/j=T/D` is reduced in the canonical split. Integrality requires `v|w`, and taking `w=v` suffices by the same proof starting with integral a. This extra test matters: at `p=2521, B=79, k=7, q=8, U=14` one has `D=567, E=198592=107·1856`, and `(T,f)=(63,107)` satisfies (10) but `c=1, j=9, d=63, v=7`, so the test fails.

**Follow-up (Assessment).** For nonzero U, (5) also forces `|4U|q≤k(4B²+d j²)+4d c²+k²`; thus any small-carry supply argument must still create a large factor in a particular position. A sharper test would minimize `|U|` for (10), allowing either sign and composite q after deleting every q for which X already works, and imposing the noncoprime check above. The two-list test need not be easier than finding a Type I solution if all carries and all B are tried. I have no supply of such paired divisors at a given hard prime, and no implication from absence at all failed slots to failure of ES.

## 8. Round two: a split quadratic and two neighboring slots

Notation resets for R2: t is now a displacement, H a gcd in (12), J a factor of f and A the bound in F, independent of the notation in §§1–7. Take p prime `1 mod 4`. At an integral slot `n=(p+f)/4<p`, `f>0`, a Type I solution in §7's notation has `T=dc²` with

    T | n²,       f | pn+T.                                          (12)

Conversely (12) gives the solution: write `H=(T,n)`, `c=T/H`, `a=n/H`, `d=H²/T`, `b=(pn+T)/(H f)`. Indeed `H²/T` is integral, `(H,f)=1`, `4dac=p+f`, `fb=pa+c`, and finish as in §7. Here `p∤c` since `T|n²`. This orientation uses n as the first slot. Now every carry at this T satisfies

    Δ := f²−16T = (2k_i−f)² + 16 U_i q_i.                            (13)

I looked for a positive and a negative correction on the *same* quadratic. When the discriminant is a square the following test makes the two corrections explicit, including the window on which to look for prime factors. It can start from an unpaid square-relaxation; there is no need to have a Type I solution as input.

**Theorem E.** Take `k≡3 mod 4`, `k,t>0`,

    X=(p+k)/4,   n=X+t<p,   f=k+4t,   N=p+4t,
    t | X²,      k | n².                                            (14)

These are precisely direct square-relaxation data with a choice of one leg: put `l=(t,X)`, `x=t/l`, `y=X/l`, `C=l²/t`. Then `X=Cxy`, `t=Cx²`, `k|(x+y)²`, since `(k,X)=1`. Conversely `X=Cxy`, `k|(x+y)²` give (14) with `t=Cx²` provided `X+t<p`. This is the arithmetic condition of [MINWIND §6](../z115/MINWIND.md), not a claim that its directed loop is based. The direct payment by these particular legs would require `k|x+y`, equivalently `k|n` for the displayed normalized legs.

Split f **in any way** as `f=J L`. If

    J | X,        L | N,                                            (15)

then the new slot n pays I with `T=kt`. If `J=1` it also pays II. The test allows a genuine mixed split: the second conclusion need not hold for general J, even allowing **every** Type II completion at n. These (14)–(15) cover **all** (12) with square Δ and `n<p`.

In fact `t|n²`, `(k,t)=1` by (14) and `(k,X)=1`, and

    pn+kt = X N,        N = 4(n+t)−f.                               (16)

Thus (12) is exactly the product test (15) here. If `f|N` then `f|n+t`, `t|n²`. Write `t/n=u/v` in lowest terms, so `uv|n` and `f|u+v`, giving II. Conversely if Δ is square, the two positive roots of `z²−fz+4T` are an odd k and a multiple `4t` of four. Then `k≡3 mod 4`, `T=kt`, `t|n²` gives `t|(n−t)²`, and (16) gives (15). In particular this is a converse for a class of **solutions**, not merely for a prescribed placement of q in b.

**Moving the marker.** Here `k_i` is the least nonnegative residue of `−p` modulo `4q_i`, required to be positive and below `q_i`. For any `q_i|b` in this construction with

    p=4B_i q_i−k_i,     0<k_i<q_i,     k_i n>T,

we have an actual §7 hit with

    D_i=(k_i n−T)/q_i,     U_i=(k_i−k)(4t−k_i)/(4q_i).              (17)

Indeed `q_i|pa+c` gives `j_i=(k_i a−c)/q_i` integral, positive by the inequality. Then `D_i=dcj_i` lies in `(0,p)` and `D_i−B_i k_i` gives (17). This includes noncoprime carries without any dropped integrality condition. In particular any prime `q_i∤Hf` dividing either `X` or N is available by (16) if the inequalities hold.

For **prime** markers there are just two rules: on `q_i|X`, the carry is `v(k_i−4t)` with `v=(k−k_i)/(4q_i)≥0`; on `q_i|N` it is `v(k_i−k)/4` with `v=(4t−k_i)/q_i≥1`. This uses `q_i>k_i` and the two congruences, and the two rules can overlap. It explains a difficulty with asking for *both unit signs on this triple*: `+1` is impossible in the first rule by reduction mod 4, so it requires `k_i=k+4`, `q_+=4t−k−4`. Thus `4t>k`; now `−1` cannot use the first rule either, since that would require `k_i=4t−1`, `k=k_i+4q_i`. Hence `q_−=4t−k+4`. The two prime markers would have gap eight. This says nothing about two unit signs on different triples or outside the square-Δ case.

Instead, on the second rule with `v=1`, **each prime `q_i≡1 mod 4` near the center `4t−k` does the arithmetic of a carry** if it divides N, avoids `Hf` and meets the displayed inequalities with `k_i=4t−q_i`. Its signed displacement divided by four (center minus prime) is the carry. The next result gets both signs from actual nearby primes and lets the center change after their selection. Crucially, a hit from an already successful window is not counted.

## 9. Many signed moves to one target, even after deleting every successful source

**Theorem F.** For each `s≥1` and fixed `W₀` divisible by 840 there is a constant A with the following property. One can take arbitrarily large prime markers `q_1,…,q_{2s}` in a single interval of length `4A`, and find infinitely many primes `p≡1 mod W₀` as follows:

* There is a common (14) with `k∤n`, and distinct `k_i=k+4h_i` with `s` negative and `s` positive `h_i`, `0<|h_i|≤A`. Each `q_i=4t−k_i>k_i` is a negative prime at p, `q_i|X_i=(p+k_i)/4`.
* **No** `X_i` occurs in **any** ES triple at p. Nevertheless all `2s` markers simultaneously divide b in **one and the same** §8 Type I triple at n. The hits (17) have `U_i=h_i`. So this is one common payment changing the marker, not separate solutions promised one at a time.
* At n there is exactly **one** Type I completion. With k, t, the markers and all the source levels fixed, one may choose either **no** Type II completion at n or **exactly one**, in each case on infinitely many such primes. The first uses a mixed split in (15); the second uses `J=1`.

The bound `A` is fixed before t and p, not absolute: §11 gives `H₀/2≤|U_i|≤A`, with `H₀/2` itself at least the primorial through P. Hereafter s is fixed, parameters of the markers are fixed before p tends to infinity, and the proof is ineffective. The construction is about many genuine moves under one arithmetic test. It gives **no** implication from two failed windows by themselves to a solution.

## 10. Keeping one prescribed prime variable and controlling divisors in its shifts

Here is the sieve input for F. It is included to separate two different uses of prime distribution: §5 selects a cluster of **markers**, not the prime p. The argument here gets p itself rather than an unspecified prime in a tuple. We use the standard fixed-dimensional combinatorial sieve (upper bound and fundamental lemma with sufficiently large fixed sieve parameter, e.g. Friedlander–Iwaniec, *Opera de Cribro*) and Bombieri–Vinogradov. The constants in the proportion bound below must not depend on the CRT pins.

**Lemma.** Fix m distinct positive odd offsets `d_j` and positive integers `C_j`. On an AP `p≡a mod W`, put

    V_j=(p+d_j)/(4 C_j),     1≤j≤m.

Assume `W` is divisible by all `4C_j`, every prime dividing W divides `W/(4C_j)` for each j, and `p,V_j` are all integral units at those primes. Include in W every prime through `2m+5`, every prime of the `d_j` and of their pairwise differences. For any one j let `Q>1` be odd, `Q|W/(4C_j)`. On the sequence

    Y<p≤2Y,    p prime in the AP,    all V_j free of prime factors ≤Y^δ,

where δ is sufficiently small depending only on m, the following hold:

1. Its size is `≫_m (W/φ(W))^{m+1} Y/(W log^{m+1} Y)` for all sufficiently large Y.
2. For any unit `b mod Q`, the upper limiting proportion admitting a ratio of divisors of `V_j` equal to b modulo Q, **other than the rational numbers `1,V_j,1/V_j`**, is

       ≪_m 2^{ω(Q)}/φ(Q).                                          (18)

W and all the data are fixed before Y tends to infinity. In particular (18) may be summed over any fixed lists of residues and slots. This is not a bound for classes growing with Y.

**Lower bound.** Outside W the divisibility of some `V_j` removes m distinct reduced classes of p at each prime ℓ. For squarefree `d≤Y^{1/4}`, `(d,W)=1`, there are `m^{ω(d)}` classes mod `Wd`, each with prime main term `(Li(2Y)−Li(Y))/φ(Wd)`. The sum of the absolute remainders with this multiplicity is `O_{m,W,Λ}(Y/log^Λ Y)` for every fixed Λ: apply Cauchy–Schwarz with one factor using Bombieri–Vinogradov and the other using the trivial `O(Y/d)` bound on a class error and `∑_{d≤Y} μ²(d)m^{2ω(d)}/d≪_m log^{m²}Y`. Fixed W leaves these moduli inside the level. The local densities `m/(ℓ−1)` off W have dimension m with uniform product bounds by Mertens (dropping primes of W only reduces the inverse product over an interval). So the lower sieve at `Y^δ` gives at least a constant times the main term times

    ∏_{ℓ≤Y^δ, ℓ∤W} (1−m/(ℓ−1))  ≍_m  (W/φ(W))^m / log^m Y.

Here all primes of W are eventually under the cutoff, and off W the comparison with `(1−1/ℓ)^m` has summable relative errors. This proves part 1.

**Upper bound with a frozen cofactor.** Write `V_j=P w` with P one prime occurrence; `w≪ Y^{1−δ}` with a fixed factor allowed. For fixed w prime to W, rough as in the lemma, P runs in one class modulo `W/(4C_j)` on an interval of progression length `Y/(W w)` by substitution into p. Sieve P, p and the `m−1` other `V_i` as functions of the progression variable. At primes outside `W w` these have `m+1` distinct roots: in the p-coordinate they are `−d_j,0,−d_i`. Dropping all other primes, a dimension `m+1` upper sieve bounds the count by

    ≪_m (W/φ(W))^{m+1} Y/(W w log^{m+1}Y).                         (19)

Indeed the interval length is at least `Y^{δ/2}` eventually. Take level `Y^{δ/4}` and sieve to `Y^η` with sufficiently small `0<η<δ/4` depending only on m, using `O((m+1)^{ω(d)})` total rounding error at squarefree d. The dropped primes of w are above `Y^δ`. Both prime variables exceed the sieve limit.

**Charging the ratio.** A ratio gives exponent `−1,0,1` to each prime occurrence, dividing multiplicities as necessary. If they are not all identical, remove one P as above with exponent e. Group the remaining occurrences into three products `Z_{−1},Z_0,Z_1` by exponent, so `w=Z_{−1} Z_0 Z_1`. Some `Z_i>1` with `i≠e`. Modulo Q, `V_j` is fixed and

    ratio ≡ V_j^e ∏_{i=−1}^1 Z_i^{i−e}.

On fixing the other two groups, the designated nonempty group lies in at most `2^{ω(Q)}` unit classes by the exponent `±1` or `±2` and Q odd. Each class contributes `O_m(1/φ(Q))` to the sum of reciprocals of its eligible products: sum dyadic intervals from `Y^δ/2` up to `O(Y)` and use the one-dimensional upper sieve there off Q. Explicitly in a block of size Z this counts `≪_m Z/(φ(Q) log Y)` by the same level and sieve limit as (19), since `Z/Q≥Y^{δ/2}` eventually. The other groups each have total harmonic mass `O_m(1)` including 1 by the same estimate with modulus one. Sum (19) over all these groupings, ignoring overcount. The lower bound gives (18). ∎

## 11. Construction for Theorem F

**Choose the levels before the primes.** Use m=`2s+1` in §10. Here P is a fixed cutoff, not §10's variable prime occurrence, and M is the number of affine forms, unrelated to §4's multipliers. Choose M large enough for §5 to give at least `2s` prime values at once, taking M exactly of the size in its block lemma. Let P be a fixed integer exceeding `10M+10`, and take

    H₀=8W₀ ∏_{ℓ≤P prime} ℓ,    k_i=K₀+4iH₀        (1≤i≤M).

Allow all intermediate cuts `c=i+1/2` for `1≤i<M`, with `K_c=K₀+4cH₀`. Ultimately `k=K_c`, `h_i=(i−c)H₀`; take `A=M H₀`.

Choose arbitrarily large `K₀≡3 mod 16`, `K₀≡1` modulo the odd part of `H₀`. The `k_i,K_c` are pairwise coprime since all primes of their differences divide `H₀`. We further require for every i that the following numbers all be units modulo `k_i`:

    2−k_j,  1+k_j      (all j);       2+K_c, 3+K_c     (all c).    (20)

Modulo `k_i` these are fixed nonzero integers obtained by replacing K₀ by `−4iH₀`. At each prime of these integers outside `H₀`, forbid a zero of **any** `k_i,K_c` (fewer than `2M` forbidden classes). No prime of `H₀` divides a modulus `k_i`. Finally at distinct fresh large primes `r_c` impose `r_c²∥K_c`. These choices use just CRT. Take K₀ so large that all `k_i>17` and the sum of (18) over the `2s` eventual sources, for up to 9 classes per source modulo `k_i`, is below `1/4` for **any** selection. This is possible uniformly by the divisor bound and `φ(u)=u^{1−o(1)}`.

**Choose t and the markers.** Take distinct fresh primes `J_c` larger than twice every level. Impose on t:

    t≡1 mod 4,    4t≡−1 modulo the odd part of H₀,
    4t≡2 mod k_i (all i),      4t≡−K_c+J_c mod J_c² (all c).

At each prime of any `K_c` choose `4t` nonzero and different from all `k_i`; there are enough classes. Thus t is a unit at the pinned primes, all `4t−k_i` are units there by construction and (20), and `J_c∥K_c+4t`. Also require that **all prime factors of t exceed a fixed bound R**, taken arbitrarily large after the levels and `J_c` (but before t). At every additional prime through R avoid zero and the M roots; take `R>P`. In this progression the `4t−k_i` are primitive, admissible, distinct nonproportional affine forms: away from the progression modulus each has unit slope and there are fewer forms than classes. Apply §5 and choose t arbitrarily large with `2s` of these values prime. Retain those indices, let `q_i=4t−k_i`, and cut just after the s-th retained index in increasing order. Now put

    k=K_c,     r=r_c,     f=k+4t,     L=2k/r.

L here is local, **not** the complementary factor from (15). All `q_i>k_i`, are prime to `k t f`, distinct, and `q_i≡2 mod k_i`. For example `f−q_i=k+k_i` is fixed, positive and smaller than `q_i`.

**Prime progression and the switch.** Choose `J=1` or `J=J_c`. We specify p in a fixed AP as follows, writing `V_i=X_i/q_i` at the retained sources, `G=n/(t L)` at the target. We want `p,V_i,G` all units at every prime in the AP modulus.

* Take `p≡1 mod H₀`. At odd primes there, `k,k_i≡1`, `4t≡−1`, hence `f≡0`, `p+k_i≡2` and `p+f≡1`. At two, `k,k_i≡3 mod 16`, `f≡7 mod 16` give `X_i` odd and `2∥n`.
* Take `p≡1 mod k_i` for all retained i. By (20), all `X_j` and n are units at their primes, since `4t≡2 mod k_i`. In particular `V_i≡1/8 mod k_i`.
* At the primes of k require `n` to have exactly the valuations of `k/r`; this is compatible with `p≡−4t mod k/r` and forces `k∤n`. At these primes `p+k_i≡−q_i` and p is a unit. At the primes of t require n to have exactly the valuations of t. Here `p≡−k` and `p+k_i≡4h_i` are units since all primes of the nonzero `h_i` divide `H₀`.
* At `f/J` take `p≡−4t`, at J take `p≡−k`. These are coprime moduli. Where the first prescription overlaps the odd part of `H₀` it agrees to the common precision. At primes of `f/J`, `p+k_i≡−q_i`; at J it is `4h_i`. Here n is a unit, respectively `−t` and t modulo these factors. This pins (15), and for `J>1` the whole f does **not** divide N.
* Take `p≡−4t mod q_i²` at each marker. Then `4X_i≡−q_i`, the other `4X_j≡−q_j` and `4n≡k` there.

Also include any as yet unpinned prime divisors of the differences `f−k_i=k+q_i`. They exceed P, divide none of the denominators `4q_i,4tL`, and permit a choice of p avoiding the at most `m+1` zeros of p and the m forms. This covers all offsets, differences and denominators needed for §10. All stated residues for p are units. By CRT take W with just these prime factors, increasing exponents as needed and choosing any compatible lifts so that `W/(4q_i)` and `W/(4tL)` still contain the full prime support, and are divisible respectively by `k_i` and f. Exact valuations were pinned with one extra digit. Thus the hypotheses of §10 hold with the `2s` forms `V_i` and G. For every sufficiently large prime in this AP, (14) holds, `n>T=kt`, and `k∤n`. By (16) and `q_i∤Hf` (here H is the gcd in §8) all the markers divide b. Formula (17) gives the promised signed moves. Since `q_i=4t−k_i≡1 mod 4` and `k_i≡3 mod 8`, quadratic reciprocity gives

    (q_i/p)=(p/q_i)=(−k_i/q_i)=(q_i/k_i)=(2/k_i)=−1,

where denominators `k_i` denote Jacobi symbols.

**Delete successful sources, then check uniqueness.** At any source a completion would need a ratio of divisors of `pX_i` congruent to `−1 mod k_i`. If the `V_i` contribution is `1,V_i` or `1/V_i`, the whole ratio is a power of 2 with exponent between `−4` and 4 by the AP (p is 1, `q_i` is 2). Impossible since `k_i>17`. All other cases require a nontrivial ratio on `V_i` in one of at most 9 classes from the p and `q_i` exponents. By (18) these remove in total at most `1/4` in upper limiting proportion.

At n use the same test modulo f. Ratios involving anything but `1,G,G⁻¹` on G are charged to at most `3τ(tL)²` classes. Their upper limiting proportion is `≪_m τ(tL)² 2^{ω(f)}/φ(f)`, below `1/4` by choosing t sufficiently large, since `f∼4t`, L fixed. This selection precedes the sieve in p; its bound is uniform in the pins. Thus infinitely many of the primes survive both deletions.

It remains to check **all** the elementary ratios at n. Orient the p exponent to be `α=0` or 1. They have shape

    p^α (a/b)(u/v) G^e,    a,b|t,  u,v|L,   |e|≤1,

where we take `(a,b)=1`. Modulo `f/J` we have `p≡k` and `G≡−1/L`; modulo J we have `p≡−k` and `G≡1/L`. If `a,b` are both proper divisors, each is at most `t/R`. The test modulo `f/J` forces the rational equality

    k^α (a/b)(u/v) (−1/L)^e = −1.                                  (21)

Indeed after clearing denominators the absolute sum is at most `2kL² t/R < f/J`, taking `R>10 J_c k L²` for every possible cut in advance. If one of a,b is t, the other is 1. Replace t by `−k/4` modulo f; then the same argument gives the rational equality with this substitution since all terms are fixed and t arbitrarily large. In that case the signs require `e=0`. For `α=0` cancellation of `k/4` or its inverse by `u/v` is impossible since `r²∥k`, `r∥L`. For `α=1` the numerator t case fails at r as well, and the denominator t case needs `u/v=1/4`, impossible since `2∥L`.

In (21) with proper divisors we must have `a=b=1` by coprimality with `kL`, and `e=±1`. For `α=0` this gives `u/v=L^e`, hence the ratio `n/t` or its inverse. It passes precisely when `J=1`: modulo a nontrivial J it is +1. For `α=1`, `e=−1` would require `u/v=1/(k L)`, too small. The only remaining ratio has `e=1`, `u/v=L/k=2/r`, and passes at both factors. In full it is `pn/(kt)`, exactly (12). Each rational ratio up to inversion gives a unique unordered completion since it specifies the ratio of the two remaining denominators and their reciprocal sum. These are precisely the Type II and Type I counts claimed in F. ∎

**R2 replays (EVIDENCE).** [Review C §2 and appendix](../../data/z126/xreview/REVIEW_WILD4_OPUSC.md) enumerated all triples for primes `p≡1 mod 4` below 4000, checking both directions in E and 173 markers in (17); [review D §§2,4 and replay scripts](../../data/z126/xreview/REVIEW_WILD4_OPUSD.md) enumerated (12) below 4200, including 183 markers. Short replay of C's two single-engine scripts (retaining only the range below 200 in the first, including five markers and `p=29,n=11,k=11,t=1,J=5` with no II):

```sh
set -eo pipefail; ulimit -v 900000
report=2d0f537db:data/z126/xreview/REVIEW_WILD4_OPUSC.md
git show "$report" | sed -nE '/^### `e.py`/,/^`{3}$/p' | sed '1,2d;$d' | timeout 12 uv run --offline --no-project python - 200
git show "$report" | sed -nE '/^### `f11.py`/,/^`{3}$/p' | sed '1,2d;$d' | timeout 12 uv run --offline --no-project python -
```

The second checks a toy §11 CRT with `s=1,k=69091,h_i=±3360,J=1,53`. It reduces `H₀`, takes t prime and finds J afterwards, and checks only the elementary source and target ratios, **not** unrestricted misses or uniqueness. D's separate `s=1,k=275,h_i=±36,J=1,19` toy omits the odd small-prime pins, pins the markers only to exponent one and uses prime cofactors instead of the sieve; there the full source and target ratio counts agree. Both toys use probable primes, not certificates.

**Remaining gap (Assessment).** In the square-discriminant branch the arithmetic question before taking a marker is now short: at some square-relaxed direct split (14), can the sum `k+4t` be covered by the two actual factors `X` and `p+4t`? For a given p I cannot even supply (14) universally. Nor is the square branch necessary for the signed-carry method. The construction forces many bounded signed moves to a single common triple, not many independent chances to find it. The sieve transfer chooses p *after* the nearby primes and the split are known; reversing that order is exactly what it does not do.
