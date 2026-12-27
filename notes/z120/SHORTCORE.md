# SHORTCORE — a sharp 2/5 decoder and the failure of largest-digit selection

## §0

Result: On a supplied three-syllable positive core at primes 1 mod 24, score 2/5 suffices and is sharp for the three full splittings: even the first (log p)^η largest-digit K4s can all miss with scores approaching 2/5 from below while a later K4 pays (§9); a variant defeats any additional fixed rational menu (§9.5), while a different family has an exact paying extremum despite dual misses through q^(3−ε) (§8).
Label: PROVED (rel. Dirichlet, quadratic reciprocity, PNT for multiplicity, Linnik for polynomial size; Hardy score reading rel. `notes/z116/WINDSEMI.md` §18; §7 also rel. `notes/z110/FREE.md` §§3–5 and `notes/z79/WILD_ES.md` §§8,9.2–3 including Montgomery density, Landau–Page, Dirichlet zero-free region and smoothed explicit formula, no GRH; §8 uses instead fixed-AP PNT and `WINDSEMI` §20; §8.5 combines these with Siegel–Walfisz; §9 uses `MINWIND` §2, `WINDSEMI` §18, PNT, Mertens, divisor bounds and the same z79 transfer incl. its energy lemma, no Dickson; §9.5 also `MINWIND` §3 incl. ET and Schur). CERTIFIED (§8.6 finite miss, Python, one engine, two maximality checks, no independent review). EVIDENCE for separate small controls.
Scope: §9 gives a universal decoder **given the stated positive K4 and score**, not a 2/5 threshold for longer cores, nor existence of such a word at every p. §§7–9 construct different soluble families; §8.4 is a global digit extremum within the short grammar. No ES disproof or eventual proof.
Review: none
Triage: BARRIER-SCOPED (largest-digit selector incl. fixed rational menus, sharp 2/5 split threshold, §9; dual layers §8); METHOD-CX (§8.6); positive separation of actual certificates §7. No priority claim.
STATUS delta: none

| Screen | Use |
|---|---|
| F1 odd squares | The marked cut requires a negative unit. §3 uses `(−4m/q)=−1`, §9 the negative signs on the planted labels; there is no such Jacobi sign at odd squares. |
| F2 8/131, 8/241 | 131 is outside the geometry. The multiplier in the §3 Type II decode is odd, not the even multiplier needed for 8 in that identity. In §9 divisibility of `(p−1)/4` does not give the extra factor either. |
| F3 4545 | No inference from K4 alone to II. The construction uses primality, and the extra divisibility in §1. At 4545 the I exit in `notes/z115/MINWIND.md` §2 is consistent with II failure. |
| F4 restricted | No (★) inference or fixed-digit postulate. Even t=1 is unavailable at 193,2521,66529 by `MINWIND` §2 and `STATUS.md` §1F. The §3 triple has neither outer argument 1 nor c=1. |

**Road map.** §§1–6 give the elementary separation. The two extensions are independent: §7 preserves the large gap after multiplying the search range far beyond a CRT prefix, while §8 classifies both orientations at once by counting exceptions in the auxiliary prime q. In particular **§8.4 gives an exact digit extremum that decodes**, and §8.5 explains how to get both extensions at the same prime. §8.6 gives a finite miss. **§9 can be read independently** after §§1 and 8.6 for notation and §8.4 for the digit–product comparison: this is the sharp decoder and the main obstruction to selection. §10 gives the gap at an arbitrary input.

## 1. Which cut and why

Use the negative continuant (diagonal digits, adjacent entries 1). In the order of `notes/z116/WINDSEMI.md` §18, a K4 is

    p = K(2t,2u,2v,2w) = (4tu−1)(4vw−1)−4tw,
    k=4vw−1,          y=uk−w=(p+k)/(4t),         x=(4tu−1)v−t.

All four letters are positive. This is the three-syllable positive core at y; `4xy−1=p(4uv−1)`. It need **not** pay by the known splittings (`MINWIND` §§2–3). To select adaptively, try outer digits t in increasing order and all admissible k up to a cutoff H. At `k≡−p mod 4t`, `1<k<p`, one needs

    v ≡ −t/p mod k,      4vw=k+1.                                    (1)

The first constraint is simply `k | p+4tw` multiplied by v when the second holds. Conversely these two constraints suffice: `f=(p+4tw)/k` is positive and `f≡−1 mod 4t`, giving u. Thus this is a search at the **actual** integer p, not over slopes in a limiting digit law. At p prime 1 mod 8 the K4 sign at y is negative (`MINWIND` §2, or §18 and `WINDSEMI` (5)); when t is a square modulo p, k must itself be negative in character. Our unbalanced box has this latter condition for every t tried.

The precise sufficient test we spend is elementary. If `p=fk−AD`, `k=CD−1`, `4A|D`, `fC>A`, set

    a=A,      b=fC−A,      c=C,      d=D/(4A).

Then `p+f=Db`, `a+b=cf`, so `4dabc=a+b+pc`. **The denominators are dab, pdac, pdbc**. Below we will use positive integer data with a particular *uneven* distribution of the factors of 2. Compare the gcd extraction of `MINWIND` §2. This does not assert a decoder at every K4.

## 2. Local minimum theorem

Let J tend to infinity through powers of two. There are arbitrarily large primes q (chosen depending on J), and for each such choice infinitely many primes `p≡1 (840)` with least positive quadratic nonresidue q, with the following properties. Put

    H=q³−1.

* Among **all** K4 with `k≤H`, the least t is **4J**. In the box `t≤J²/2, k≤H` all K4 have one common k and an explicit list of digits (§5). There are at least `exp((log 2+o(1)) log J/log log J)` different indices y in the box, all with `H_p(y)=−1`, `J_y(p)>0`, **all with §18 score R≪J/q**, all giving the **same** integral triple by §1 after unscaling. This does not bound the number of triples obtained by other extractions.
* Even in the larger grammar of arbitrary Hirzebruch–Jung (HJ) digits ≥2, consider every negative label `Y=U/V mod p` with `1≤U,V≤H` and `(U,V)=1` (positive rational height as in `notes/z110/FREE.md`). Take the least positive representative Y. The minimum length of `p/Y` is **four**, not three. Among length-four hits the minimum `min(U,V)` is **4J**, with a unique minimizing pair up to exchange. It too gives the triple. In particular no ordinary integer Y≤H pays via HJ length ≤3, nor does any positive rational of that height.
* In the unbalanced range there is also a **defect gap**, not just a divisibility test. In (1) allow `4vw=k+Δ`, `1≤Δ≤J²`, keeping the residue of v and both box cutoffs. With `(k/p)=−1` the same list is forced and `Δ=1`.

Optional quantification: q can be chosen polynomially bounded in J by Linnik, so the first digit can grow at least as a fixed positive power of q. We do **not** get a positive power of p. The cutoff on k is essential throughout. No threshold or near-square argument of `FRONTIER.md` §4 has been inferred from a density statement. See §7 for a separate, much larger k range at selected primes.

## 3. Parameters and planting the exit

Let R₀ be the largest odd primorial (successive odd primes starting with 3) at most J/8. Choose a multiple Z of R₀ congruent to 3 mod 4 with `J⁷≤Z≤2J⁷`. Put

    L=Z+J(Z²+1),      m=J L,      P=4m+1=(1+2JZ)²+(2J)².

Thus `L≡3 (4)`, `L` is coprime to `2J R₀`, `J¹⁵≤L≤5J¹⁵` for large J. Every divisor of P is 1 mod 4, by primitivity of the sum of two squares. Take an arbitrarily large prime `q>(100m)⁵` in the reduced class

    q≡16J−L mod 32J,       q≡−L mod R₀,      4J q≡−1 mod L.            (2)

These choices are compatible by CRT and Dirichlet. For the optional polynomial bound refine the 2-part of the progression to a power of two between `4(100m)⁵` and `8(100m)⁵`, choosing the residue in its upper half. This still has polynomial modulus in J, and Linnik gives the assertion. Note `q≡1 (4)`.

Take primes `p>q^12` (so `p>100H²`) such that

    p≡1 mod every integer ≤H coprime to q,        p≡−4m mod q.        (3)

Again use CRT and Dirichlet. Now `(−4m/q)=−1`: indeed `(J/q)=(J/L)` by (2) and the supplement at 2; `(L/q)=(q/L)=−(J/L)` by reciprocity and `L≡3 (4)`. Thus for `1≤n≤H` exactly the integers with `q∥n` have negative sign at p, since `H<q³`, p is 1 mod 8 and all the other odd primes here are squares by reciprocity. In particular q is the least nonresidue.

Define

    A₀=4J,      D₀=q+L,        C₀=(4J q+1)/L,      M₀=C₀+4J,
    k₀=q M₀=C₀D₀−1,          f=(p+4J D₀)/k₀,     B₀=(f+1)/(4J).

Here M₀ is not the (★) mean. We have `k₀≤H` since `M₀∼4J q/L` uniformly, and `q∤M₀`. Also `4J D₀≡4m mod q`, `4J D₀≡−1 mod M₀` (use `L M₀=4J q+P`). Thus f is integral by (3). Since `16J|D₀` we have `k₀≡−1 mod 16J`, hence `16J|f+1`. In particular `4|B₀`; B₀ is large since `p>100H²`. These four HJ digits give `p=K(A₀,B₀,C₀,D₀)`. The K4 digits are obtained by doubling the odd positions and halving the even ones, which preserves the continuant. The §1 triple uses `A=A₀, C=C₀, D=D₀`; its multiplier `D₀/(16J)` is odd by (2).

## 4. Rigidity of the small-side cut

The following proof works even with a nonminimal completion D. Suppose

    1≤A≤J²,   1<K≤H,   (K/p)=−1,   A|p+K,
    C,D>0,     p C≡−A mod K,         CD=K+Δ,   1≤Δ≤J².               (4)

We claim

    Δ=1,     K=k₀,     (A,C,D)=(a A₀, a C₀, D₀/a)                     (5)

for some integer a≥1. In particular the *first* such A is A₀. Write `K=q M`; `q∤M` and `(A,M)=1`. By (3), `C+A=a M`, `4m C=A+i q`, for positive integers a,i (use `4m>A`). Multiplying by D gives `A D=4mΔ+h q`. Since `4mΔ<q`, h is nonnegative. Substitution gives

    h C+Δ i=A M,       M(ah−A)=hA−Δ i.                              (6)

**Zero branch.** If `h=0` then `M | PΔ` by `C≡−A mod M`, `CD≡Δ mod M`, `AD=4mΔ`. Put `M=d s, Δ=d z`, `(s,z)=1`. Then `s|P`, and `z|A` by (6). From `CD=q M+Δ`, `AD=4mΔ`, obtain

    4m z C=A(q s+z).

So for `T=L/gcd(A,L)` we have `T|q s+z`, hence `s≡4J z mod T` by (2). But `T≥L/J²>4J³√P` for large J. If `s≤√P` this forces equality of an odd and an even integer. If `s>√P`, multiply by `P/s≤√P` to get `1≡4J z(P/s) mod T`, again impossible.

**Nonzero branch.** `C≥q/(4m)>A`. Hence `ah=h(C+A)/M<2A` by the first equation of (6), and `M≥q/(4ma)`. Thus

    |ah−A| ≤ (hA+Δ i)/M < (8m A²+8m AΔ)/q < 1.

Here `i<4m C/q`; all inequalities hold with room by the lower bound on q. We conclude `A=ah`, `Δ i=h A`, and hence

    4m M Δ= h(PΔ+h q).

Modulo `L/gcd(h,L)` this gives `h≡4JΔ`. The modulus is ≥`L/J²>4J³`, so **h=4JΔ**. Therefore `M=Δ M₀` and `A=4J a Δ`; as `(A,M)=1`, `Δ=1`. Equations (4),(6) now give (5). This is where the extra exact restriction in (4), beyond small sizes and a character condition, is used.

## 5. All the K4 cuts and their scores

In the K4 search with defect, take `(A,K,C,D)=(2t,k,2v,2w)` in (4). Since `C₀` is odd, (5) forces `a=2b` and therefore

    k=k₀,       t=4J b,       v=b C₀,       w=D₀/(4b).

The congruence `4t|p+k` forces `16J b|D₀`: indeed `p≡1 mod 4t` by (3), and `k₀+1=C₀D₀`; also `b|D₀/4` and `C₀` is odd. Conversely the full list consists of

    b | D₀/(16J),          b≤J/8,         u=B₀/(4b),                   (7)

with the displayed t,v,w. For the converse `k₀≡−1 mod 16J b` and `p≡1 mod 16J b` give `16J b|f+1`. Substitution proves the K4 equalities, including (1). For genuine K4 in this box the negative sign assumption is automatic as noted in §1. For a test with nonzero defect `Δ−1` we explicitly impose that sign. All these cuts unscale to §3's single quadruple and give the same triple. In the direct gcd extraction at `p+f=4wx`, note `x=b(f C₀−4J)` and `gcd(x,t)=b` since `f C₀` is odd. Thus even that extraction has this degeneracy.

The divisors of R₀ are among (7), giving the claimed lower bound by PNT, and `y=(p+k₀)/(16J b)` are distinct. By `WINDSEMI` §18 (28)–(29), they have `H_p(y)=−1, j=J_y(p)=u+w−1>0`, and their scores satisfy

    R < (u+w−1)/(uw) ≪ J/q.

Indeed `w≥q/(4J)`, `u=(f+1)/(16J b)≫H/J²` and `H/J²≫q/J`. The inverse indices need not be in the same box. No lower bound is inferred from counting the many small scores.

## 6. The larger HJ grammar

For `p/Y=[[A,B,C,D]]` of length four, the positive records `(U,V)` with `U≡Y V mod p` are

    (Y,1), (CD−1,A), (D,AB−1), (1,X),       Y=B(CD−1)−D,

where X is the inverse representative. This follows by the ceiling recurrence and determinant p; see `notes/z110/FREE.md` §1. In particular every reduced positive ratio with `U,V≤H` representing Y is a record: `UV<p` excludes another point strictly dominating it by the determinant bound. Reversal exchanges U and V after inversion. No negative record at a length-one or length-two label is possible in the box: at length two the marked endpoint would divide `p+1` and be a multiple of q.

**Length three.** A marked record would give a negative `N=qM≤H` and a positive `d|N+1` satisfying `p≡−d mod N`. At the endpoint this is the HJ recursion; at an interior record `(u,v)` of `p=tuv−u−v`, choose N the negative of the two in character. The other one d is coprime to q, so divides `N+1` by (3). Thus `d≡4m mod q`, `d≡−1 mod M`. If `d=4m` then `M|P`, whereas `4|q M+1` forces `M≡3 mod 4`. Otherwise `d≥q+4m`. Then `(N+1)/d<M` and is `−1 mod M`, so equals `M−1` and `d=q+(q+1)/(M−1)`. The last fraction is ≤`q+1` and congruent to `4m mod q`, so must be `4m`, impossible since `4∤q+1`.

**Length four, interior.** With smaller coordinate at most `J²`, orient the record as `(K,A)=(CD−1,A)`. If K is the small coordinate, then `q|A` and `K≡4m mod q`, impossible. Thus A is small and (4) applies with `Δ=1`, by the two continuant identities. This gives minimum A₀, uniquely at K=k₀, and §3 realizes it. It remains to exclude *endpoints*, whose outer digit need not be small.

**Length four, endpoint.** Suppose `Y=qM≤H` with `p/Y=[[A,B,C,D]]`, and write `k=CD−1`. We have `k≡4m mod q`, `k≡−1 mod M` from `p=A Y−k`, and `Y=B k−D`. Thus

    CD=P+h q,    D=4m B+e q,     e=B h−M,    4m B C=P+r q,    r=h−C e.

The argument below allows **B≥1**, still C,D≥2, and uses just `Y=qM=B k−D`, `k≡4m mod q`, `k≡−1 mod M`. Here `h≥0`, `r>0`, `r≡3 mod 4`. If `h=0`, then `M|P` and `D|P`, impossible since `qM=4m B−D` and both divisors are 1 mod 4. If `e=0`, then `M=B h` so `h|CD` implies `h|P`, contradicting `h=r≡3 mod 4`.

Write `a=CD/M`, `l=(B+D)/M`, positive integers as `k≡−1 mod M`. Also `M|BC` since `M|CD` and `M|B+D`. If `e>0`, then `D>q`, `BC>q/(4m)`, `BCD≤4Y` (divide `B+D` by BCD). Hence `l≤4q/(CD)+4q/(BC)<4+16m`. From `q+l=(BC/M)D` get `BC=M`, so `D=q+l`, `e=1`, `l=4m B`. Thus `q=B(4m B C−P)` with `B<5`, forcing `B=1` by primality, impossible since `4∤q+P`.

We are left with `e<0, h≥1`. Then

    q=a B−l,    a e=h l−P,    a D=(h l−1)q+l(P−1).

Consequently `a,h,l≤P`. If `h l>1`, `C=a(P+h q)/((hl−1)q+l(P−1))≤2P²`. Comparing the coefficients of q is now legitimate: the discrepancy of constants has size at most `P²+2P⁴<q`. Thus `C(hl−1)=a h` and `C l(P−1)=a P`, giving `hl=P`, impossible. Finally `h=l=1` forces `aD=4m`, `a|q+1` and `D|q+P`. Both q+1 and q+P are 2 mod 4, contradicting `8|4m`. ∎

## 7. A stretched search at the same prime as the payment

**Theorem.** For any fixed `0<κ<1/3` there is `η>0` and there are infinitely many primes of §3 with

    (log p)^η < J < q < (log p)^(1/10).

The conclusions of §2 on K4, scores and the defect gap hold with the k cutoff H replaced by `V=exp((log p)^κ)`. So does the rigidity lemma (4)–(5) with `K≤V`. There is **no** negative HJ word of length ≤3 with positive rational height ≤V, although there is one at larger height. The planted negative length-four word has height at most `k₀<q²`, and decodes to an actual solution at this p. The endpoint exclusion at **length four** in §6 is claimed only through H, not V.

This is a separation between two positive solution methods, not an improvement to the exponent in `notes/z110/FREE.md`. In particular the large height required there does not rule out a very low-height positive K4 exit, and for this separation a fixed first letter or a fixed positive §18 score threshold within the indicated K4 search would discard that exit.

### 7.1. Atoms and the exceptional q digit

Use the transfer in `FREE` §§1–5, keeping its P atoms and adding a family with both a varying outer letter and a varying defect. We give details of the uniformity and costs, since pinning the first q-digit is not an allowed black-box substitution in that theorem. Choose a large prime `T≡7 (8)` on the scales specified at the end; put

    N=log T,   Y=N^(2+ε),   H₁=exp((log N)³),
    δ=ε/100,   β=1+N^(−δ),   η₀=(3/4)log β,

where `0<ε<1/20`, `(3+3ε)κ<1`. Choose q by §3 with `q≤J^C` for a fixed sufficiently large absolute C, J the largest power of two ≤`N^(ρ/C)`. Here ρ>0 is a sufficiently small fixed constant chosen after ε. In particular `q≤N^ρ`, `H<Y`. We will absorb **fixed** polynomial losses in J and q by decreasing ρ, not losses with an exponent growing with N.

For `2≤K<T`, forbid the following unit residues π mod K, retaining only those with Jacobi sign `(π/K_odd)=−1` on the odd part.

* `P₂`: `π≡−x−y`, `xy=K`, x,y positive and coprime (the P atoms of `FREE`).
* `D₂`: `π C′≡−A`, `C′ D′=K+Δ`, with positive integers, `A,Δ≤J²`, `(A C′,K)=1`. Delete just the tuples on the right of (5), using C′,D′ as C,D there. (Below C′ avoids confusion with the fixed exponent C.)

The D atoms `π≡−u, u|K+1` of `FREE` are all retained: take `A=Δ=1`, `D′=u`. Thus by its §1 absence of these two old sets excludes every negative label of length ≤3 and positive height `<√T` at p>2T. The enlarged set is still only `T^{O(1)}` indexed atoms. We may distinguish repetitions. At a prime avoiding them, (4) gives (5) for every `K<T` by construction, since `A|p+K` implies `(A,K)=1`, and the congruence then forces `(C′,K)=1`. This uses `p≡1 (8)` for reciprocity. We did not need to include `A|p+K` in the atom.

Initially consider the profile 1 off q, with a Haar unit at q conditioned to be `−4m mod q`. A match has `K=Q M`, `Q=q^e`, e odd positive and `(q,M)=1`. For e=1 no D₂ match is possible: the proof of §4 used only the displayed congruences mod q and M, `gcd(A,M)=1` and the sizes of A and Δ, **not** `K≤H` after writing `K=qM`. For P₂ at e=1 write `x=q d, y=b`. Then `b≡4m mod q`, `b≡−1 mod d`, `b|q d+1`. The length-three argument in §6 (with M=d) gives a contradiction without bounding d.

For `e≥3` the P₂ classes number `O(√Q log Q)` per Q by `FREE` §2 (the divisor count in its (1), counting orientations). For D₂ write

    C′=i M−A,       A D′=l M−Δ,       F=i l M−iΔ−l A=A Q.            (8)

We have `i l M≤J^O(1) Q`: `C′≥i M/(A+1)`, `D′≥l M/(A(Δ+1))`, `C′D′≤(1+Δ)K`. More precisely `i l M≤(A+1)A(Δ+1)² Q≤8J⁸ Q`. One of i,l,M is therefore at most `2 J³ Q^(1/3)`. For fixed i use `l(i M−A)=A Q+iΔ`, for fixed l use `i(l M−Δ)=A(Q+l)`, and for fixed M factor `Q M+Δ`. By the divisor bound these give `≪J^9 Q^(.4)` classes including all A,Δ, since `Q>J^80`. Each class, if compatible, costs `q/Q` in this conditional measure. Thus over all odd `e≥3` the total removed measure is `o(1)`. Sample the q-adic unit from the remainder. Each prescribed residue mod Q now has probability `≤2q/Q`, also a valid bound for `Q=1`. This calculation does not assume independence between different powers of q.

Pin these digits through depth `floor(N/log ℓ)` at each prime `ℓ≤Y` (1 at all except q). Their log modulus is `O(Y N)`; in particular this pins (3). Every live atom has a remaining prime above Y. Write `K=Q M n`, where Q is the exact q-part, M the rest of the Y-smooth part and n is Y-rough. Assign a live atom weight `β^ω(n)/φ(n)` and charge that weight once at each prime of n. We show that on some such pinning the total weight is `≤N^(2+ε)` and every individual load is `≤η₀`.

### 7.2. Weight estimates

Write W(Z) for any `(1+log Z)^O(1)` with fixed exponent. In particular `W(H₁)=N^o(1)`. For P₂ use `FREE` §§3.1–4 directly, with these changes to its budgets:

* In every expectation cancel its Q weight at cost **2q**, by §7.1. In its notation one has `AB=M`, `sr=Qn`, `B|As+1`, `A|Br+1`, and both s,r fixed mod Q once the orientation and the other data A,B and the q digit are fixed. These facts and the probability of one prescribed class are the only q inputs to the estimates. Power counts, tails of geometric series and (2) there are uniform for `q≥2` (Q is the power in (2)).
* Its §3.2 tails `M>H₁`, `Q>H₁` or `ω(n)>N^δ` thus remain smaller than any inverse power of N in expectation. Its §4 total expected cost is `≪q N² W(H₁)`. The deterministic large-variable and small-Q load bounds there are unchanged. The last, aggregated, expected small-box load is `≪q W(H₁)Y^(−.001)`, still `o(η₀)` for ρ small. No constants from its fixed-small-q numerical check are used.

Here are the corresponding details for **all D₂**, not just the old D atoms. The pinned M still gives (8) with `F=A Q n`; `n/φ(n)≪1` by roughness. Thus the weight is

    ≪ J⁸ Q β^ω(n)/(i l M).

For each tuple `i,l,M,A,Δ` there is just one possible Q (the q-part of `F/A`). Hence in expectations the factor Q can again be removed at cost 2q. When q digits are fixed, both i,l are prescribed mod Q by the atom congruences: C′ is a prescribed unit, so D′ is also prescribed, and M is a unit mod Q.

For a prime power d coprime to `AΔ` and variable bound Z we use

    ∑ 1/(i l M) ≪ W(Z) d^(−1/10),                                     (9)

on `d|F, F>0`, `i,l,M≤Z` with the positivity in (8). Indeed some variable is `≥d^(1/3)` since `F≤i l M`. For i or l the coefficient is a unit mod d on solutions (reduce F at the underlying prime), and harmonic summation in that progression suffices. For M, if `gcd(i l,d)≤√d` the spacing is at least √d; otherwise one of i,l is divisible by a power of the underlying prime of size at least `d^(1/4)`. Summing the other harmonics proves (9).

To justify truncation, `∑ 4^ω(F)/(i l M) ≪ J^O(1) W(T)` for each A,Δ. All variables are ≤`3T²` for large N. Split by the largest variable in a dyadic block of upper endpoint X. The linear polynomial in it has content dividing `AΔ` for i or l and dividing `AΔ gcd(i,l)²` for M (bound the gcd with each factor of i l). Its contribution costs at most a fixed power of J times a fixed divisor moment of a remaining variable. For the primitive part `1≤z≤X³`,

    4^ω(z) ≪ ∑_{v|z, v≤X} 64^ω(v),

using the product of the smallest `floor(ω(z)/3)` distinct primes. Each divisibility costs `O(1/v)` in the dyadic harmonic sum since the linear polynomial is primitive. Euler products and the dyadic sum prove the bound. It handles `ω(n)>N^δ` by the exponentially small ratio `β^ω(n)/4^ω(F)`. For `M>H₁` use Cauchy with this bound and the harmonic tail of Y-smooth M: weighting by `M^(1/log Y)` costs `W(Y)` by the Euler product and saves `H₁^(−1/log Y)`. After truncating ω we have `β^ω(n)≤e` (Euler's number). For `Q>H₁` sum (9) with d=Q, Z=`3T²`. Thus the discarded total is negligible in expectation, even with J and q losses. On the retained boxes, unrestricted harmonic summation gives total expected cost `≪q J^O(1) N² W(H₁)` including the choices of A,Δ.

For any single `ℓ>Y` charging a retained tuple:

1. If `i≥Qℓ` or `l≥Qℓ`, that variable lies in one class mod `Qℓ`: combine its q condition with F mod ℓ. Thus the load is `≪J^O(1) N² W(H₁)/ℓ` restoring the Q weight and summing over `Q≤H₁`.
2. Otherwise all variables are ≤`H₁ ℓ`. For `Q≤ℓ^.01` use (9) at ℓ without cancelling Q, costing `≪J^O(1) W(H₁ℓ) ℓ^(−.09)`.
3. For `Q>ℓ^.01` now sum **all** these remaining incidences in expectation. Variables are ≤`H₁^101` and there are `O(log H₁)` prime incidences per tuple. Cancel Q as above and use (9) with d=Q. The sum costs `≪q J^O(1) W(H₁)Y^(−.001)`.

All fixed polynomial losses can be taken `≤N^min(ε/10,.0005)` by choosing ρ sufficiently small. Hence (1),(2) and the analogous deterministic P₂ loads are uniformly `o(η₀)` (the polylog in ℓ is absorbed by its power). Markov on the total, discarded mass and aggregated incidences gives the asserted simultaneous choice. There is no separate per-prime union loss.

### 7.3. Obtaining the actual prime

Apply `notes/z79/WILD_ES.md` §9.2 to the remaining independent prime digits, just as in `FREE` §5. Its local-lemma and energy proof uses only the load inequalities, the displayed relation between β and η₀ and **absolute atom moduli** `<T`. In its truncation formula use our actual number of indexed atoms (`log(n₀+1)=O(N)`). This yields a cell minorant of avoidance with positive mean μ, mean absolute value `≤1.03μ` and log level `≪N(N+N^(2+ε))`. Append `p≡−2 mod T`. The log of the pinned modulus times the level is `O(N^(3+ε))`. The clean-scale prime transfer of `WILD_ES` §§8,9.3 applies: along unbounded clean U choose T by fixed-AP PNT with `N∼(log U)^(1/(3+2ε))`. Thus the combined level is ≤U. The character coefficient bound is still `1.03` times the principal coefficient, so the smoothed prime sum gives a prime `p∈(x,2x)` with `x=exp(C₁ log U log log U)` for sufficiently large fixed C₁, at which all atoms miss. In particular `p>q^12`, `log p≪ N^(3+3ε)`; `V<√T` and the claimed J bounds follow. This uses a subsequence of scales, not a prime-counting theorem in arbitrarily chosen progressions up to the full product of atom moduli.

At that p the exclusions are literal. The terminal congruence supplies the longer-height length-three hit `p=K((p+2)/T,(T+1)/2,2)` with denominator T of negative sign. Everything about the actual K4 payment is already forced by the small pinned moduli; the prime transfer is used to defeat its competitors, **not** to prove existence at a prescribed prime. ∎

## 8. Leaving the high Hardy layers: a whole product range

Here the choice of q is different from §7, and we no longer require q polynomial in J (see §8.5 for simultaneous conclusions). Fix `0<ε<1` and any sufficiently large J as in §3. For all but `O_{J,ε}(X^(1−ε+o(1)))` of the primes `X<q≤2X` in (2), as `X→∞` with J fixed, the following conclusions hold **at every prime p in (3)**. Thus we can take J and then q arbitrarily large, by fixed-AP PNT. Put `W=q^(3−ε)`.

1. The entire negative HJ locus of length ≤4 at positive **product** `UV≤W`, `(U,V)=1`, consists of the ratios

       (U,V)=(k₀, a A₀)  and their inverses,    a | D₀/(4J),   k₀ a A₀≤W.     (9a)

   All have length four; unscaling gives §3. In particular this time neither side of the cut has to be pinned to be at most a given power of J. The pair `a=1` and the rescaling `a=2` giving K4 occur for large q. Inside `2tk≤W`, *all* positive K4 have §18 score `O_J(q^(−ε))`, and all pay by the same rule.
2. In contrast, through `r=W` **all** the ordered negative layers of `WINDSEMI` §20.2 miss the dual threshold (35) there. This replaces `q^(2−ε)` in the failure assertion of its §20.3 by `q^(3−ε)`; no claim about the full spectrum. It is not a failure of K4 existence: the positive exits in (9a) coexist with these misses.

### 8.1. Common rectangle

Consider positive `A,K,C,D` with `D≥2` (C or A may be 1) and

    A K≤W,    χ(A K)=−1,    A|p+K,    K|p C+A,    C D=K+1.          (10)

Here χ is Legendre mod p. Then `(A,K)=1`, and exactly one of A,K is divisible by q, to exponent one. If `A=q M`, then `K≡4m mod q`, `K≡−1 mod M`, `K|A+C`. At `C=1` this gives `K|A+1`, excluded by the length-three argument in §6 with N=A and d=K. Otherwise write `A=B K−C`. This is excluded by the endpoint proof of §6 with Y=A, k=K, swapping C and D there, including its `B=1` case. Thus

    K=q M,     A|K+1,          M|A+C,
    F C=A+i q,       A D=F+h q,           F=4m.                      (11)

The divisibilities use (3), and `F C≡A mod q` gives the second congruence by `CD≡1 mod q`. Here `h≥0`. The cases `h=0` or `i=0` would give `M|P`: for the first use `CD≡1, C≡−A mod M`, for the second use `(C,M)=1`. Then `K+1≡2 mod 4` since `M≡1 mod 4`. But A and D both divide K+1 and `8|F`; this excludes `AD=F` as well as `A=FC`.

### 8.2. Counting the nonzero discrepancies

All exceptional counts below count possible q at **fixed J**, not p. Only necessary conditions are counted, so multiplicities do not need to be controlled. Put `B_X=(2X)^(1−ε)`; always `A M≤q^(2−ε)`. All nonzero integers to which we apply the divisor bound have size `X^O(1)`.

If `i=−b<0`, then `A>b q`, `M≤B_X`. Put `t=(qM+1)/A`. We have `C|A t` and `A≡b q mod C`; since `(C,q)=1`, `C|b t`. Also

    F C t=1+q(M−b t),        M|C t+1

by (11). Thus `1≤b t<M≤B_X`. Given `b t`, both t and C divide it, M divides `C t+1`, and the equation determines q. This costs `B_X X^o(1)` possibilities.

Now `i,h>0`. Substitution in (11) gives

    A M=h C+i,           i h < F B_X,         F M=h+v A,
    v=i D/A ∈ ℕ,         i h q=v A²−F i.

Indeed `A|CD` and `F C≡i q mod A` give the integrality. Put `z=(A h−i)/M=h(A+C)/M−A`, an integer. It is nonnegative: if negative then `i>M`, but `A M>h i q/F` would give `A>h q/F` and `i>A h`, impossible since `i h<F B_X` for sufficiently large X at fixed F.

Suppose z is positive. Write `u=F h−v z`; then

    u A=F i+z h,     0<v z<F h,     h | v z²−F i.                   (12)

Indeed `M z=A h−i` gives the first identity; the last follows from `A≡−z mod h` and `i h q=v A²−F i`. Thus `i v z<F² B_X`. Count the **product first**: there are `O_J(B_X log²(2X))` possible triples i,v,z. For each, the last divisibility of (12) allows `X^o(1)` choices of h unless its dividend vanishes. In that case `v z²=F i` gives

    u(A+z)=(F+1)h z,       u | (F+1)z,

because `h|A+z`; hence again only `X^o(1)` choices of u and thus h. With the triple and h fixed, (12) fixes A and the equation for `i h q` fixes q. This proves the claimed total exceptional bound. In particular the count did not estimate one modulus at a time after losing the product restriction.

### 8.3. Zero discrepancy, realization and dual peaks

For every remaining q, `z=0` forces

    i=A h,      h|A,       h|F,        F M=h(P+h q).

Let `E=F/h`. We have `E|1+h q`, hence `(h,E)=1`, and `h | q+E` by `h|q M+1`, `E M=P+h q`. Since `F=4J L` and `4J` is dyadic, write L=rs and take the two possibilities:

* `h=4J r, E=s`: (2) gives `s|r−1`, `r|4J s−1`. If `r>1`, write `r=n s+1`, `4J s−1=k r`; then `(4J−kn)s=k+1`, `k<4J`, so `s≤4J`, `r≤4J s`, impossible by the size of L. Thus r=1.
* `h=r, E=4J s`: we get `s|r−4J`, `r|16J² s−1`. For `s≤4J` this already contradicts the size of L. Otherwise r is odd and positive, so `r=n s+4J`, `n≥1`; writing `16J²s−1=k r` gives `s≤4J k+1`, `k<16J²`. Again `rs≪J⁸` is impossible.

Thus `h=4J`, giving `K=k₀`, `A=a A₀`, `C=a C₀`, `D=D₀/a`. Since `a|D₀`, `A|C₀ D₀` and C₀ is odd, `a|D₀/(4J)`. Conversely each a in (9a) gives HJ digits `(a A₀,B₀/a,a C₀,D₀/a)`: `a A₀|D₀` implies `p≡1`, `k₀≡−1` modulo `a A₀`, hence `a A₀|f+1`. The digits are ≥2 by the sizes in §3, and `(a A₀,k₀)=1`. Their interior record has the indicated ratio; the sign is negative by (3). This verifies both directions: the records argument of §6 applies since `UV<p`, and at an interior record, after reversal if needed, the digits satisfy (10). Lengths ≤3 and length-four endpoints are excluded in §6.

With all digits even, `A=2t`, `B=2u`, `C=2v`, `D=2w`, we have a positive K4. Its interior record `(k,2t)` is negative by §1. So the classification gives exactly the scaling of §5, now with `a=2b≪_J q^(1−ε)` from `2tk≤W`. In particular `w≫_J q^ε` and u is still larger in order, giving the score bound.

Finally for the odd positive split `r=N D′≤W` of `WINDSEMI` §20, the pair in (38) there has `2Ny=αp+D′`, `2D′x=γp+N` with α,γ odd. The ordering and threshold characterization hold uniformly since `p>q^12` in (3), so `W≤p^(1/4)`. If `χ(r)=−1` and the dual threshold passes, `γ=1` and `α|N+1`. Thus (10) holds with `A=D′, K=N, C=α, D=(N+1)/α` even. This is impossible since A is odd but our classification forces `4J|A`. This last exclusion uses both the signed layer and the *actual* coupled score; it is not an estimate of the number of large ordinary digits. ∎

### 8.4. An exact digit extremum, not a bulk law

**Corollary at the primes of §8.** Over *all* negative labels of HJ length at most four, the largest HJ digit is exactly `B₀`; over all K4 it is `B₀/2`. The only winning words are the planted one and its reversal, in each grammar. In the corresponding canonical ordinary expansion of `Y/p=[0;c₁,…]`, the largest **odd-index** digit over these grammars is respectively `B₀−2`, `B₀/2−2`, with the same winners. Thus an exact extremum does decode, even though the high signed Hardy extremum misses. The theorem supplies candidates at the constructed primes; it does not presume such a word at every p.

Indeed at a record `(U,V)` the corresponding HJ letter is `p/(UV)` plus two numbers in `[0,1)` by taking the determinant with the preceding record and using the recurrence. So all records beyond W have letter `<p/W+2`. Below W the letter is **B₀/a** by (9a), including the reversed orientation. Since `A₀ k₀≪_J q²=o(W)` the largest is B₀, and with even digits a must be even, with 2 attained. For the ordinary claim, a lower convergent `n/V` with next digit `c_i>2` has `U=VY−pn>0`, `(U,V)=1`, `UV<p/c_i`, so is a positive record. The same product comparison applies, and the winners' ordinary digits follow by expanding their four HJ digits `(A,B,C,D)` as `[0;A−1,1,B−2,1,C−2,1,D−1]` (all four are ≥3). In particular all lower digits off the minimum-product records are too small: their products are at least twice the minimum, by (9a) and the parity in the K4 case. At the winning K4 the reversed score is also small: reversal exchanges `(u,w)` with `(v,t)`, so it is `<1/C₀+1/(4J)`.

This is the positive side of the small-divisor process of El-Baz–Strömbergsson–Wu, arXiv:2612.39726v1, (5), (93)–(95): the mark is `(log p)UV/p`. Its minimum here tends to **zero** far faster than the fixed-scale process, and the short-word condition is compulsory. Their fixed-denominator Cauchy law and independence argument are **not** inputs. The arithmetic controlling the extreme in this family was the bound on `i v z` together with the divisibility in (12), not decorrelation of two approximate cylinders.

### 8.5. Simultaneous version (rel. also to Siegel–Walfisz)

For fixed `κ<1/3` positive, `0<ε<1` in §8 and **any fixed** B>0, the stretched search and length-three exclusions of §7 and the full conclusions of §8 can hold together, with the growth condition on J weakened to `J>(log log p)^B`. Indeed, at the T scale of §7 take J dyadic comparable to `(log N)^(B+1)` and choose `X=N^(ρ/2)`. The modulus in (2) is polynomial in J, hence a fixed power of log X at most. Siegel–Walfisz gives `X^(1−o(1))` primes in the class in `(X,2X]`. In §8.2 the count still costs `X^(1−ε+o(1))`: the only extra scale factors are powers of F, logarithmic here, all divisor arguments remain polynomial in X, and `F²=o(X^ε)` suffices in the sign check on z. All large-J size inequalities in §§3–6 hold. Pick any remaining q. The §7 budgets only used `q≤N^ρ`, `q>(100m)⁵` and the arithmetic hypotheses on q, not a lower power bound on J. This proves the joint version by the same prime transfer. It is not the fixed-power-of-log-p lower bound on J from §7 alone.

### 8.6. A losing global maximizer (CERTIFIED)

**Counterexample to using the largest-digit K4 with the three full divisor splittings of `MINWIND` §2.** At the prime

    p₀=1036302612409 ≡ 169 (840),     least nonresidue 43,

among *all* positive K4 the unique maximizer up to reversal, for either the HJ digit or the odd-index ordinary digit, is

    (t,u,v,w)=(410579482,4,8,5),     y=631,           x=52143594206,
    k=159,       f=4tu−1=6569271711,        h=4uv−1=127.

All three `MINWIND` test pairs `(N,e)` miss: there are no `a b|N` with `e|a+b`. Here are the factorizations and counts of distinct divisor residues checked disjoint from their own negatives.

| N | e | factors | count |
|---|---:|---|---:|
| `ty` | 159 | 2, 631, 205289741 | 8 |
| `wx` | 6569271711 | 2, 5, 11, 31, 76456883 | 32 |
| `xy` | 127 | 2, 11, 31, 631, 76456883 | 30 |

Yet both `(1,125581994,129,4)` and `(256256828,44,6,1)` pay. For example the first gives `(259201235096,534732148003044,34650808301981518691908056)`. This is a failure of **selection with these decoders**, not of the three tests over all words, and not a claim that no other decoder can use the winning word. In contrast, the miss at 87721 in `MINWIND` is at a supplied word, not required to be globally extreme.

**Certificate.** `losing_extreme()` in the §10 replay trial-divides the primes and uses integer arithmetic. First, for every reduced U,V with `UV≤1262` compute the HJ expansion at `Y=U/V mod p₀`, stopping by four digits. The only all-even length-four matches are at `(U,V)=(1262,1),(1,1262)` with the words above (one per orientation). For all larger products we have `p₀/1263+2<2t−1`, enough by §8.4. The winning endpoint has HJ digit 2t and first ordinary digit `2t−1` (respectively the last ordinary digit on reversal).

A second check uses only **congruences**, without modular inversion. Up to reversal, the smallest record product equals `2n` for one of the following choices, with positive a,b,c and `s=4bc−1`:

    n=a s−c,    p≡−s mod 4n             (a,b,c)=(u,v,w);
    n=a s,      p≡−s−4ac mod 4n         (a,b,c)=(t,v,w).

These are the endpoint and interior records of §6. In either case `abc≤n`. Loop through `abc≤631` and keep `n≤631`: **only** the first row at `(4,8,5)` survives. This second certificate therefore persists in a reduced progression.

## 9. A sharp positive decoder; even a growing list of largest-digit K4s can all miss

**Positive exit.** Suppose p is prime 1 mod 24 and we have the genuine positive core of §1, i.e. `(u,v,w)` in (29) of `WINDSEMI` §18. Then **`R≥2/5` suffices for ES**, with

    R = 1 − 16v²uw(u−1)(w−1)/(4uvw−u−w+1)².

Indeed if u or w is 1,2,3 then it divides `(p−1)/4=4tuvw−tu−tw−vw`, giving `u|w(t+v)` or `w|tu` respectively. The latter also holds for `u=w=4`. Otherwise `u,w≥4`, `max(u,w)≥5` and `R<(u+w−1)/(uw)≤2/5`. For the actual extraction take `(N,e,l)=(xy,4uv−1,u)` for the first divisibility and `(ty,4vw−1,w)` for the second. In each case `y≡−l mod e`; with `g=gcd(y,l)`, `a=y/g`, `b=l/g`, `c=(a+b)/e`, `D=N/(ab)` are positive integers: `l|g²(N/y)` follows from `y≡−w mod u, x≡−t−v mod u` or `y≡−u mod w` respectively. The denominators are `(Dac,Dbc,pDab)` or `(Dab,pDac,pDbc)` respectively (`MINWIND` §2). This uses the **three-syllable condition**. It does not lower §18's all-core threshold.

**Sharpness.** No lower constant works on these supplied words using the three full tests of §8.6. In fact:

**Theorem (PROVED rel. fixed-AP PNT, elementary divisor estimates and `notes/z79/WILD_ES.md` §§8,9.2–3 as in §7; no Dickson, GRH or preprint on fixed-denominator statistics).** For some absolute η>0 and infinitely many primes p in the Mordell classes, the first `⌊(log p)^η⌋` positive K4 words, up to reversal and ordered by **decreasing largest digit**, all fail **all three full** `MINWIND` §2 splittings. They have distinct maxima. The same words head the list by largest odd-index ordinary digit. Oriented with their largest letter first, their scores tend **uniformly** to 2/5 from below. Yet a smaller-digit K4 pays at each of these primes. Here and below a splitting miss is not failure of ES, even on a different choice of labels from the same word.

We can simultaneously make these leaders the rescalings of the corresponding leaders among **all** negative HJ words of length ≤4. This does not claim that a general HJ decoder fails. The point is to enforce the order without paying for a square prescription at every prime below the record product, then retain enough freedom to defeat the **full divisor** tests. The last part needs an upper bound *relative to the small surviving prime set*, not a density-zero bound on the ambient interval.

### 9.1. Planting and removing competitors

Use a large scale Y, `d=⌊(log Y)/100⌋`. Choose d distinct primes `y∈(Y,2Y)` congruent to 71 mod 800, **all in one residue class modulo each prime ≤8d+7**. Indeed by fixed-AP PNT there are `≫Y/log Y` candidates, and by PNT the product of those small primes is `exp((8+o(1))d)`. At each y put

    u=4,     w=5,     v=(y+9)/80 ≡1 mod 10,
    k=20v−1=(y+5)/4,      h=16v−1=(y+4)/5.

Prescribe `p≡−k mod y` for each, and `p≡−2 mod r` at one prime `4Y<r<8Y`, `r≡5 mod 8`. Require also `p≡9 mod 16`, `p≡1 mod 3`, `p≡4 mod 5` and a unit square at 7. Then for p large compared to Y the following quantities are positive integers:

    t=(p+k)/(4y),       x=h t−v=(hp+1)/(4y),         f=16t−1.

These are K4 data by §1. Since `v≍Y`, substitution of `u=4,w=5` into R gives the uniform approach to 2/5. The additional prime r gives a paying K4 with `u′=1, w′=2, v′=(r+3)/8, t′=(p+r+2)/(4r)`. For example take the I tuple `a=1, b=r, c=2, D=t′(4v′−1)−v′` as in `WINDSEMI` §18, so `4Dabc=p(a+b)+c` and denominators `Dac,Dbc,pDab`.

Use §8.6's two congruences for all K4 records with normalized product `n=UV/2≤max y`, omitting `n` equal to one of the chosen y's. For n=y itself, an endpoint is the planted word by uniqueness of the HJ expansion at 2y. An interior match requires `t=1,4v′w′−1=y`, so `4w′≡k mod y`, impossible since `4w′≤y+1`, `1<k<y`, `k≡3 mod 4`.

Optionally, and we do so, include the following congruences for **unrestricted HJ** negative records at actual product `n=UV≤max y`, with the same omissions. All letters a,b,c below are ≥2. The two rows per length ≥3 are the endpoint and interior up to reversal:

    n≥2               p≡−1                 mod n    (length 2)
    n=bc−1            p≡−c                 mod n    (length 3)
    n=ac              p≡−a−c               mod n
    n=abc−a−c         p≡−(bc−1)            mod n    (length 4)
    n=a(bc−1)         p≡−(bc−1)−ac         mod n.

At n=y only endpoints are possible since y is prime. Indeed `p/y=[[4t,4,4v,5]]` by `y=4k−5`. For either list keep **only** unit classes with Jacobi sign `(p/n_odd)=−1`; call these atoms. This restriction is necessary by §6's record relation and reciprocity including `(2/p)=1`. No atom uses any chosen y or r as a prime of its modulus: y>Y, `n≤max y<2Y` and equality was omitted. If all atoms miss, the d largest K4 digits up to reversal are exactly `2t` in order of increasing y, and the d largest HJ digits in the unrestricted negative grammar are `4t`. Indeed the product spacing changes `p/(2n)` by `≫p/Y²` per unit near Y, and §8.4 applies with these product cutoffs. The ordinary leading digits are respectively `2t−1,4t−1` and give the same rankings. Here we will have `p>Y^10`.

### 9.2. A small modulus with uniformly light remaining conditions

This version uses no sharp exponent in the minorant. All powers below are fixed, independent of Y. Each atom has modulus `m≤8Y`. For any fixed `b>1`,

    ∑_atoms b^ω(m)/φ(m) ≤ (log Y)^O_b(1).                            (13)

Indeed absorb `m/φ(m)≤2^ω(m)`. In the rows n is bounded above and below by constant multiples of the product of the variables. For `n=c₁abc−a−c`, `c₁=1,4`, use the largest-variable argument of §7.2. The content is 1 if that variable is an outside letter, and divides `c₁ gcd(a,c)²` for the middle one. The primitive part in a dyadic block of upper endpoint Z is ≤`4Z³≤Z⁵` for `Z≥2`. Thus the weight to any fixed base on that part is bounded by the sum of weights to its fifth power on divisors ≤Z, up to a constant by taking the smallest fifth of its prime factors. Sum along primitive linear progressions, then pay the content by a fixed divisor moment of a remaining variable. For `n=a(c₁bc−1)` sum a harmonically with its weight and do the same argument in the larger of b,c; the other rows are immediate by Euler products or the same two-variable bound. This proves (13), including multiplicities.

Start with independent unit coordinates at primes `ℓ≤8Y`, to depth `⌊log(8Y)/log ℓ⌋`, except for the disjoint prescribed y's and r. Pin entire coordinates when selected. At 2,3,5 use the required values modulo 16,3,5 and uniform lifts. At each other pinned prime select uniformly among unit squares mod ℓ for p on which **both** `p+k` and `hp+1` are units for **every** planted tuple, then take uniform lifts. For `7≤ℓ≤8d+7` there are at most two excluded roots by the common residue property; for larger ℓ there are at most 2d. Thus in every case the sampling density relative to uniform units is bounded by 8. The unit requirement holds also at 3 and 5 by substitution (`3∤v`, `v≡1 mod 5`); at 2 one has t odd and `x≡2 mod 4`. At any chosen y′ different from y, `16t≡1`, `16x≡−1 mod y′` by substitution of `4p≡−5`; at r both are units by size. These last assertions concern the *other* tuples, not the variables belonging to y′ itself.

Pin 2,3,5,7 and all primes of all k first. Require, for each tuple, also

    t ≢ ξ j mod k  for  1≤j≤√k,    ξ∈{−1,5,1/5}.                    (14)

For now do not condition on this; its failure probability is `o(1)` in total. Indeed t mod k is an invertible affine function of p mod k. Each specified value has probability ≤`8^ω(k)/φ(k)=k^(−1+o(1))`. A corresponding exclusion for x mod h, `ξ∈{−1,4,1/4}`, holds automatically since `16x≡−1 mod h`, and h tends to infinity.

After any pins let `x_E=16^s P(E)` with P the *remaining uniform unit* probability and s the number of unpinned primes in atom E. Dead atoms have weight zero. No fully tested atom holds by the sign filter. Let S be the sum of weights and the load at a prime be the sum for atoms using it. While some unpinned prime has load `>1/8` pin one such prime with the indicated law. Each incident weight falls in conditional expectation by at least half, so the expected number of these steps is at most 16 times the original S; the mandatory pins also never increase S in expectation. By (13) and Markov we can achieve (14), all final loads ≤1/8, and

    log Q + S ≤ (log Y)^O(1),                                           (15)

where Q is the fixed modulus including y's and r. The mandatory pins involve only `O((log Y)²)` primes at cost `O(log Y)` each. Denote the pinned class by `p=p_* mod Q`.

### 9.3. Relative lower and upper estimates on this fibre

Let δ be the uniform **unit** probability of avoiding all live atoms on this fibre. The asymmetric local lemma argument of `WILD_ES` §9.2 applies: each weight is ≤1/8, the product over neighbours is ≥`exp(−2s/8)≥16^(−s)`, and `δ≥exp(−2S)`. If atoms touching a set of j primes are dropped, avoidance probability increases by a factor at most `exp(2j/8)≤2^j`, by the same conditional avoidance inequality. The bounds also apply if any unpinned primes use uniform **integer** residue coordinates in place of units (atom probabilities can only decrease). In changing a single prime ℓ to this law, the new avoidance probability is `1−1/ℓ` times the old one plus `1/ℓ` times the one omitting all incident atoms. Thus upon changing **all** the primes, by Mertens the loss is at most `(log Y)^O(1)`. It would not be enough to bound an integer exceptional set without the δ factor.

Use a clean scale U as in §7.3, `Y=exp((log U)^τ)` with a sufficiently small fixed τ>0, and `X=exp(C₁ log U log log U)` with a sufficiently large fixed C₁. Thus `log X=Y^o(1)`. The energy and ordered minorant of `WILD_ES` §9.2 give cells of level D with `log D≤(log Y)^O(1)` by (15), since the number of atoms is polynomial in Y, each of modulus ≤8Y. Take τ small enough that `Q D≤U`. As in §7.3 the mean ≥`0.99δ` and relative first absolute moment ≤1.03 give, by the smoothed prime sum and boundedness of the bump,

    ≫ δ X/(φ(Q) log X)                                                  (16)

primes in `(X,2X)` in the fibre avoiding the atoms. The energy argument uses the independent digits, not that 16 is close to one.

Here is the upper estimate we need. For a fixed tuple let T denote t or x, an affine function with integral values when `p=p_*+Q n`, of positive step `W_T=Q/(4y)` or `h Q/(4y)`. The conditions in §9.2 ensure `gcd(T(0),W_T)≤2`: the factor y occurs just once in Q and drops out, and `x≡−v mod h` is a unit. For every integer `B≤(2X)^(2/3)`, the number of **integer** p in this interval and fibre avoiding all atoms with `B|T` is

    ≪ (log Y)^O(1) δ 2^ω(B) X/(Q B).                                   (17)

Indeed n is in one class modulo `B/gcd(W_T,B)` if the divisibility is possible, with gcd ≤2. Drop atoms touching primes of B. Under integer coordinates the remaining avoidance probability δ′ is `≪(log Y)^O(1) 2^ω(B) δ` as just shown. Use a nonnegative **majorant** on these remaining digits. In the notation of `WILD_ES` §9.2 this is

    (1−∑_j I_j u_j)²,

using its same ordered approximations to the avoidance of the preceding atoms on the cylinder `I_j=1`. Without truncation the linear expression is the avoidance indicator. This square equals one on avoidance, and its excess on the complement has mean ≤`δ′/100` by the same conditional squared-error bound and Cauchy (at most the number of atoms times the sum of the individual mean squares). The energy proof there applies verbatim to full integer digits: they too are independent uniform digits, every surviving constraint is a prefix, the bound on the absolute modulus is unchanged. The truncation parameter can be chosen uniformly for all dropped sets by (15) and `δ′≥exp(−2S)`. The majorant has additive Fourier support at reduced denominators ≤D coprime to `Q B` (only untouched coordinates), with each coefficient bounded by `2δ′` by positivity. Along the resulting progression in p all nonconstant frequencies thus cost `O(δ′ D³)` together by geometric summation or full periods. The progression length is at least of order `X^(1/3)/Q≫D³`. This proves (17).

### 9.4. The three splittings

At `N=5x`, `e=f`, the test fails identically for large Y: `N<5v f` and `16N≡−5 mod f`. For `a≥b`, `ab|N`, `f|a+b`, one would have `a≥f/2`, `z=N/a<10v`, `b≤z`, and `f|16zb−5`, impossible since `f≫X/Y` and `v≪Y`.

For the others take `(T,e,l)=(t,k,5)` or `(x,h,4)`. Since `y≡−l mod e` and y is prime, a split at `N=T y` requires

    T=a b c,        a≡ξ b mod e,         ξ∈{−1,l,1/l}.                (18)

Indeed remove one copy of y from one of the two divisors if their product does not divide T. This only uses a necessary condition, and does not assume `y∤T`. We have `gcd(T,e)=1` and `l∤T` by the pins. Both e are odd, of order Y. Also `T mod e` is fixed and avoids `ξ j` for `1≤j≤√e` by (14) and its automatic counterpart.

Fix the two smaller factors in (18), with product B. We have `T≤2X`, so (17) applies. We claim the sum of `2^ω(B)/B` over these pairs is `≪Y^(−1/12+o(1))`. By Cauchy it suffices to show the unweighted harmonic sum `≪Y^(−1/6+o(1))`, since over all pairs up to 2X the second-moment cost `∑4^ω(B)/B` is at most a fixed power of log X by Euler products.

* When c is largest, `max(a,b)≥e/(l+1)` by the congruence: the exact positive equalities `a=l b` or `b=l a` would imply `l|T`. Given the smaller, the larger is in one progression mod e. Summing harmonically costs `≪(log X)²/e`.
* Otherwise exchange a,b if necessary so a is largest, leaving b,c fixed. Then `b² c≡T/ξ mod e`. Hence `b² c>√e`, so one is `>e^(1/6)`. Given the other, that variable has at most `2^ω(e)` classes modulo e, by the unit condition and square roots at odd prime powers. Each such progression contributes `O(e^(−1/6)+(log X)/e)` harmonically, proving the claim.

By (17) the total loss, even over all d leaders, is therefore `≪ δ (X/Q) Y^(−1/12+o(1))`, negligible against (16). For a remaining prime every claimed miss is real and the planted smaller-digit exit at r survives. Finally `d≫(log U)^τ` exceeds `(log p)^η` for any fixed `0<η<τ`, for large U. ∎

### 9.5. Even adding a fixed rational menu (separate construction)

**Theorem (PROVED relative also to the polynomial obstruction in `MINWIND` §3 incl. ET and `NEAR_SQUARE` §§1.1,1.3, and Schur's lemma on prime divisors of polynomial values).** Fix *any finite list* of triples of rational functions over ℚ in the four digit parameters. The growing-list failure of §9 holds simultaneously for the three full splittings and all these additional decoders, **except that we drop the approach to 2/5**. More precisely, for infinitely many such primes no listed triple at **any one** of the leading `⌊(log p)^η⌋` K4s, in either orientation, is a positive integral ES triple. One can prescribe an arbitrarily large constant lower bound for all their digits. It would be false to fix u,w as in §9.1 for this argument, since identities may specialize. This extends the *supplied-word* scope of `MINWIND` §3, not its polynomial unit calculation. It does not exclude using multiple words as joint inputs or using other operations such as arbitrary new factorizations.

Use the variables of §1, including both orientations in the list. Write `Y₀=4uvw−u−w`, `P₀=4Y₀t−k` for the polynomials, with values y,p. Both are irreducible by primitive linearity (in v and t respectively). As in `MINWIND` §3, every **polynomial** ES identity that could specialize to an integral positive solution at large prime P₀ would require a member of a fixed finite set of nonzero rational constants to be a nonsquare at p. Pin all their prime factors to square residues for p as part of the mandatory pins. This is enough by reciprocity and the supplements, including at the sign −1. Triples with a zero coordinate identically can be ignored.

For each triple with a nonpolynomial coordinate write that coordinate `G/H` in lowest terms, clearing numerical denominators. We handle three cases:

1. If H has an irreducible factor R not associated to `P₀,Y₀`, force `R=0` and `G P₀ Y₀≠0` at a fresh prime ℓ>7, requiring **P₀ a unit square** there. To see the simultaneous feasibility, first get an algebraic point of `R=0` avoiding the product, e.g. by specializing all but one variable at integers preserving degree and a nonzero resultant. Adjoin a square root of the P₀ value. In the resulting number field express the finite data (including inverses of the required nonzeros) as polynomials with rational coefficients in an integral primitive element. Outside finitely many primes, a root of its minimal polynomial mod ℓ permits reduction of those data and identities. Infinitely many such ℓ exist by Schur (trivial for the rational field). Choose distinct fresh primes. Lift the prescriptions to mod ℓ² so t and `x=h t−v` are not divisible by ℓ², by adjusting the t lift. If `ℓ|h` then `ℓ∤v`; otherwise each zero mod ℓ excludes only one lift. These lifts force nonintegrality or undefinedness, and cost only fixed constants.
2. If H is supported on `P₀,Y₀` and divisible by P₀, require `G(k/(4Y₀),u,v,w)` nonzero in the order `(t,u,v,w)`. After clearing this substitution the condition is nontrivial since P₀ does not divide G. Choose u,w preserving it as a nonzero polynomial in v. Then at large v its value is nonzero and of size polynomial in Y, hence less in absolute value than p. So p divides H but not G on actual data.
3. Otherwise H is a constant times a power of Y₀. Preserve `G(t,u,(u+w)/(4uw),w)` as a nonzero polynomial in t, possible since Y₀ does not divide G. At each prime y, `v≡(u+w)/(4uw) mod y`. For large y only a bounded number of t residues need be excluded. Assign t mod y avoiding all these roots and `t x≡0 mod y` (i.e. require both units), by pinning `p≡4y t−k mod y²`. This cannot affect the atoms since y is absent from them. It keeps both steps in §9.3 coprime to their initial T at this added prime, since `0<h<y`.

For any remaining polynomial **nonidentity** require the cleared discrepancy to stay nonzero as a polynomial in t for all sufficiently large v. After the other choices, equality can hold at only boundedly many t for each y. These exceptional p can be subtracted from (16) at negligible cost since `log Q+S≤(log Y)^O(1)` and τ is sufficiently small.

Here are the changes to the construction, to check that the choices really coexist. Choose **fixed** coprime positive u,w as large as desired, `4|u`, w odd with `5|w`, `5∤u`, `3∤uw`, meeting all fresh-prime prescriptions and the nonvanishings just specified. The progressions never force a common prime because `Y₀≠0` at the fresh primes. Coprime pairs are Zariski dense here: first choose u avoiding zeros of a nonzero coefficient in each polynomial in w, then force w coprime also at the finitely many remaining primes of u and avoid the finitely many zeros. Now choose an odd v class, nonzero mod 3 and avoiding `Y₀≡0 mod 3`, with `uv≡1 mod 5` and all fresh-prime lifts. This gives a reduced fixed progression of y: at primes of `4uw` use coprimality and the parity choices, and at fresh primes use step 1. Thus the same prime count and pigeonhole work, with `v=(y+u+w)/(4uw)`, `u k=y+w`, `w h=y+u`, `f=4tu−1`. At all sufficiently small primes (≤`8d+7`) the v's coincide mod ℓ when `ℓ∤4uw`; for the finitely many extra primes dividing `4uw` ensure this too by prescribing v modulo those primes in advance, with no new restriction on y being a unit. The r payment is unchanged.

At 2,3,5 the same unit bounds hold; at the other chosen y′ the two units now satisfy `4u t≡1`, `4u x≡−1`. Fresh-prime pins fix p through ℓ² (from the chosen t,u,v,w lifts), which is still square mod ℓ. Use uniform further lifts there; these finitely many mandatory steps may increase S in expectation by a fixed factor. In (17) the gcd is bounded by twice the product of those fresh primes instead of 2. In (14) replace 5 by w and in the x version replace 4 by u: `4u x≡−1 mod h` gives the same automatic exclusion for large h. The probability bound for t changes by at most a fixed factor. At `N=w x`, `16N≡−5` becomes `4u N≡−w mod f` with the same size contradiction (`4u z b≠w` by parity). In (18) the two values of l are w,u with `w∤t` and `u∤x` as before. The forced HJ endpoint at y is now `[[4t,u,4v,w]]`. All estimates thus persist, with fixed-factor changes allowed in the log budgets. This proves the menu assertion. ∎

## 10. Checks, gap and next lead

**Checks (EVIDENCE, one Python engine, no independent run).** From the root:

```sh
(ulimit -v 900000; timeout 60 uv run --offline --no-project python -B scripts/z120_shortcore.py)
```

Among all `1≤t,u,v,w≤20`, with `K(2t,2u,2v,2w)≡1 mod 24` (not testing primality) and `R≥2/5`, the script checks 7,772 integral decodes by cross multiplication; 993 I and 318 II decodes in this order of testing have `R<1/2`. It gets t=1 at all 14 (★) prime misses (each with v>1) and 3361, and exhausts it without a hit at 193,2521,66529. It checks the 4545 I tuple, K4 absence at 9,25,49,121,625, and the lack of sorted triples at numerator 8 on 11,17,131,241. A small specialization **only of the decode** at `p=107194081, q=157, J=2, L=3` gives HJ digits `(8,200,419,160)` and K4s at `t=8,16,40,80` decoding to

    (26798920, 1796572797560, 150456908362458235).

Neither the size assumptions nor the full pins (3) apply there. In fact `p≡33 mod 64` allows an extra scaling `b=2` not dividing `D₀/(16J)=5`, a check against omitting the pin in (7). The (11)–(12) stress test on small moduli uses all `A,C|qM+1` in its loops; 9 negative i, 9 negative z with i,h positive, 30 zero z and 139 positive z cases. No positive-z case there has `v z²=F i`; its treatment is algebraic. None of these checks tests an infinite-tail estimate.

**Gap (Assessment).** The phase distinction is which variable is chosen last. At a *prescribed* p one cannot set its many small digits to (3) or count away other q's. In particular (12) is a scarcity result for rival cuts at selected q's, not a forcing inequality for K4. The actual triple arises on an ET congruence family; what requires the extra work is keeping it while proving that entire competing searches miss. B1–B3 still apply. The large-prime constraints in §7 were paid to forbid competitors, not used to cover a divisor coset. No signed reflection, numerator-independent law, or inference from a p-average to one p.

**Next lead: spend the discrepancy at a moving remainder.** Keep `K=q M=CD−1`, `K|p C+A`, `A|K+1`, and let `r` now be the actual positive residue of p modulo M, not necessarily 1. For `F≡−p mod q` use i,h,v from (11)–(12), assuming q prime and `(q,A M)=1`. Then `M|A+r C`, and substitution gives the still integral

    z=(A h−r i)/M=h(A+r C)/M−r A,
    (F h−v z) A=F r i+h z,     h | v z²−F i r²   (h≠0).

In particular the divisor available in (12) is not lost. Try using an actual factor of this dividend to change the split and reach a paying one, instead of counting and excluding possible q. The missing step is to preserve `K|p C+A` **and** the positivity and size needed to pay. Merely forcing the zero branch in one normalization is unsafe:

* In the planted exit `M=A+C` divides `4dAC−1`, and `M|p−1`. At 3361 the two II tuples `(a,b,c,d)=(1,29,10,29),(5,34,1,5)` (`FRONTIER.md` §4 item 14) give nonzero remainders of `4d a c−1 mod a+c` on both orientations, namely `(4,21)` and `(3,14)`.
* Even a moving version has limits. For `q>1`, `M=A+r C`, `CE=1+A q`, `D=E+r q`, if `q|p+A E`, `M|p−r`, `(q,M)=1`, and `4A|D`, we have `CD−1=q M` and `q M|p+A D` since `M E=r+A D`; hence §1 pays (`fC>A` follows from `p+f=D(fC−A)`). All parameters positive, and q need not be prime here. This works at 3361 with `(A,q,E,r)=(1,19,2,6)`, but the script finds **none at 241**. It enumerates all `4d a b=p+e`, `e|a+b`, using `a≤b≤(p+a)/(4a−1)` and testing both orientations. For each, the split would require `M|4dAC−1`, `M>A`, `M≡A mod C`, `q=(4dAC−1)/M>1`, and `(q,M)=1`. This is a finite falsifier to that restricted payment rule only.
