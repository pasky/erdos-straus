## §0
Result: Both P and Q admit a uniform polynomial ceiling on the modulus of a hit at a positive rational endpoint. Label: PROVED relative to the explicit integer abc inequality in §1 (OpenAI Lean challenge, independent checks by Sutherland, unrefereed); the interpretation uses the repository's box reduction.
Scope: Positive rational x=q/p≠1, r∤pq, at the single-r generic line in a nonsquare cell. In particular x=5 and 1/5 at 17 are now finite tests even with free square classes. The cutoff is enormous. Not a decision of those tests, a sterile point, a finite cover or ordinary ES.
Review: cross-model, two independent Opus audits of de6086363, `data/z99/xreview/REVIEW_ENDPOINT_OPUS.md` and `REVIEW_ENDPOINT_OPUS2.md` (both accept, wording fixes applied).
Triage: TARGET (covering target only; no external priority claim)
STATUS delta: §2 item 5: replace the abc-conditional small-de P exclusion by a uniform effective ceiling for both boxes at every positive rational endpoint, relative to the checked explicit integer abc input; keep actual unsearched depths open.

# Positive rational endpoints cannot keep hitting

The extra input from the December literature sweep is **ordinary integer abc**, not higher abc, a moving-target version of Roth, or a zero-free region. The new steps are elementary: two strictly positive integer remainders in P, and a third small quotient in Q. In particular there is no exceptional Zariski subset to resolve.

## 1. Statement and input

Let r be an odd prime. Write p,q for positive integer **weights**, not the ES prime, with r∤pq, p≠q. Take positive integers a≤b, c,d,e with r∤abcde, set m=4d, M=ma, and assume a+b=ce. Test

* P: U=r^L, L≥1, B=U/r, N=UB, Mb=N+e, U | pa+qb;
* Q: F=r^k, k≥1, Mb=Fe+1, F | pa+qb.

These are the relevant necessary conditions in `STERILE_EXPLICIT.md` §3.1, `notes/z77/R17_F3.md` §2 and `notes/z78/R17_ENDPOINT.md` §§1–3. For the endpoint x=q/p one tests both orientations (swap p,q), since the centre is −a/b or its inverse. In Q one only needs odd k; here we allow all k. In either box r|c would force the square cell 1. No further box restrictions will be used. The inequality for the displayed unit data does not require nonsquareness itself.

**Theorem.** Set δ=1/100000. Suppose for all coprime positive integers A,B and C=A+B,

    C ≤ K rad(ABC)^(1+δ),   K≥1.                                      (1)

Then, in the respective tests,

    V ≤ (10000 r p q K)^600,          V=U or F.                        (2)

One may take the explicit K=`cutoff δ` of [OpenAI, EffectiveABC.lean, commit 0a7d702ba75d](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/EffectiveABC.lean), `explicit_abc_bound`, using the actual definitions there: η=δ/(1+2δ), W=2^⌈64000/η⌉, D₀=2^(W^50), K=3^(2^(D₀^3)). [A. Sutherland, MIT, Dec 12, 21:39 UTC](https://math.mit.edu/~drew/abc/) reports successful comparison and kernel checks of this challenge and ClassicalABC; the two Comparator failures are on **MinimalFourTermException**, not used here. The hypothesis and constant were checked against the challenge text, not inferred from the paper's tower notation. No replay here of the external Lean proof; our deduction is on paper. The local `lean/ES/ES/RationalEndpoint.lean` checks only the integer closing steps: `bound_P` bounds max(H,J) by `IΔ+u(Z+q²)min(H,J)` from the carry and defect equations, and `bound_Q` derives the L identity and simultaneous bounds for a and m given the indicated contact data. It does not formalize (1)–(2) or the size estimates. Relative to classical abc alone one gets (2) with an unspecified constant.

Write D=q−p, u=pq. Put T=10000 r p q K V^(10δ). Assume V>T^500; a contradiction will imply (2), since 500/(1−5000δ)<600. Use the following convention in every application of (1). If X+Y=V₀ h≤V^10, V₀ a positive power of r and G=gcd(X,Y), then

    V₀ ≤ G K V^(10δ) r rad(XY).                                       (3)

Indeed reduce by G. For R the primitive radical, `(V₀h/G)^(1/(1+δ))≤K^(1/(1+δ)) R`; hence `V₀h/G≤K R V^(10δ)` and `R≤r h rad(XY)`.

## 2. P: the two positive remainders

Here Mb=N+e, hence b≤2N/M since e≤2b and M≥4. Also gcd(e,mab)=1. Define positive integers

    H=(pa+qb)/U,   J=(pMa+qe)/U,   S=(pMc+D)/U.

Indeed `MH=qB+J` and `eS=pB+J`, using r∤e. In particular

    U(rJS−u)=r(pMaS+qJ).                                              (4)

We have M>T⁴. Otherwise a≤T⁴, J≤T⁹/U+qe/U, e≤pB+J, whence e≤2TU, J≤T³, e≥U/(2q) by J≥1, and S≤T³. Then the positive right hand side of (4) is <U, impossible.

Define Z by

    MZ=rSJ+Dq,     BZ=paS+qH,     eZ=rHJ−Dpa.                        (5)

The first gives the second by substitution, so Z is integral by gcd(M,B)=1, and positive; the third follows from the second and eS=pB+J. These are z78's P identities. Since H≤2(p+q)U/(rM),

    rHJ ≤ 2(p+q)(pa+qe/M),   eZ ≤ 2(p+q)(pa+qe/M)+|D|pa.

Absorb the e/M term using M>T⁴ and Z≥1. Thus

    e≤T³a,   HJ≤T³a,   M≤TU,   ma²≥U/T².                              (6)

For M use H≥1; for the last bound use U≤pma²+qe and M>T⁴.

**One abc contact.** Put t=pa−qb, nonzero modulo r since UH=pa+qb and r∤2pa. We have

    m t² + 4u e = N(rmH²−4u).

The total is ≤U^10 by b≤2N/M and e≤2b. The gcd on the left is ≤4u(p+q)² since gcd(m,e)=1 and gcd(t,e) divides p+q by a+b=ce. Using (3), `rad(m t²·4u e)≤4u m(p+q)b e` and `mb≤2N/a` gives

    a≤T⁸ e,        Z≤T¹¹.                                             (7)

For Z use the upper bound following (5) with M>T⁴. We also have

    e | D²+rmH²,                                                       (8)

by squaring UH modulo e, using b≡−a and ma²≡−N there, then cancelling N.

**Close the gap.** With I=mHZ−uS we have the exact identities

    Ia=JZ+q² H,        U I=pMZ+rq m H²−Du.                            (9)

For the first use MH=qB+J and BZ=paS+qH. For the second multiply the first by U and substitute UJ and eZ from (5). In particular I is a positive integer, and I≤T¹⁶ by (6)–(7) and `m H²≤4(p+q)²U²/(r²ma²)≤T⁵U`. Consequently

    a≤T¹² max(H,J),     min(H,J)≤T¹⁵.

If J≤T¹⁵, then ma²≤UJ≤UT¹⁵. If H≤T¹⁵, (7)–(8) give a≤T⁴⁰ m and so a²≤T⁴¹U by M≤TU. In both cases the **positive integer** Δ given by

    Δ=rHJ−u a,             UΔ=r(paJ+qeH)

satisfies `1≤Δ≤T⁵⁰` by (6) and a²≤T⁴¹U. The displayed equality follows by substituting UJ=pMa+qe and MH=qB+J. Now multiply Δ by I and use the first identity (9) in two ways:

    (rIJ−u q²) H = IΔ+u J Z,        (rIH−u Z) J = IΔ+u q² H.          (10)

Neither coefficient on the left can be zero or negative. If J≤T¹⁵ use the first equality to get H≤T⁶⁸; if H≤T¹⁵ use the second to get J≤T⁶⁸. Thus a≤T⁸⁰, and `U≤UΔ=r(paJ+qeH)≤T¹⁵⁴`, a contradiction. This is precisely where a small *height* result becomes an exclusion, without assuming any leading coefficient is one.

## 3. Q: use both sides of the contact

Write H=(pa+qb)/F and

    f=mac−F,   f*=mbc−F,    ef=ma²+1,   bf=Fa+c,   ff*=F²+mc².

These follow from Mb=Fe+1 and a+b=ce. Thus 0<f≤F+2 by c≤2b, and mac≤3F. We have the divisibilities

    F | pma²+q,   F | p f²+q m c²,   F² | t²+4u m c²,    t=p f−q f*.

For the first multiply FH by ma. For the others use `pf+qf*=F(mcH−p−q)` and the product ff*. In particular t is a unit at r. The last total is ≤F^10: f*≤F²+mc²≤F²+9F², and the other totals are smaller than F^10 as well.

Apply (3) successively:

* G≤pq at the first contact, giving F≤T⁴ma, hence c≤T⁵.
* G≤pq at the second since gcd(f,mc)=1 (r∤mc). Thus F≤T⁹ m f, using c≤T⁵ in `rad(pq f² m c²)≤pq fmc`; hence a≤T¹⁵ f, using mac≤3F. In turn `e=(ma²+1)/f≤T¹⁶F`, `b≤ce≤T²¹F`, `H≤T²³`.
* G≤4uD² at the third: modulo mc one has `t≡DF`, so gcd(t,mc) divides |D|. Here D≠0 is essential. Thus F²≤T¹³ m |t| by c≤T⁵. But `|t|≤T F²/f` by ff*=F²+mc² and f≤f*. So f≤T¹⁴m and a²≤T³¹ F.

Now

    L=H f−q a=(p a f+q c)/F

is a positive integer (multiply FH=pa+qb by f and use bf=Fa+c). Since f≤(q a+L)/H≤q a+L and p a/F<1/2 by a²≤T³¹ F, we get `L≤2u a²/F+2q c/F≤T³⁴`. From `F=mac−f` we obtain `a | q c+L f`, and hence

    a | q c H+L².

The latter positive integer gives a≤T⁷⁰, whence f≤T⁹⁴. Set `R=(p f²+q m c²)/F`, a positive integer ≤T¹³ since pf²/F<1 by f≤T⁹⁴ and F>T⁵⁰⁰, and mc²≤3Fc. Substituting F again gives

    m(ac R−q c²)=fR+p f²>0.

Thus m≤T¹⁹¹, and F<mac≤T²⁶⁶, a contradiction.

## 4. Scope and falsifiers

Both tests are for a **specified** centre modulo the entire power, not a prefix. To decide whether a given positive rational nonsquare endpoint is covered, enumerate finitely many levels through (2) with the actual box conditions (at fixed F, `mac≤3F` and `e | ma²+1` also make Q finite). This is not a practical algorithm at the stated K. No claim excludes early hits, e.g. Q at r=13, a=2,b=9,c=1,d=2,e=11 with 2a+b=13. The arbitrarily deep P centres agreeing with 5 to any fixed precision (`notes/z78/R17_PUSH.md` §2) do not contradict (2). For irrational endpoints the bound does not apply; for signed weights the strict signs in (10) and the Q remainders need not hold.

F1–F4 (`FRONTIER.md` §4): the application is only to nonsquare cells, not a promise of witnesses at squares; m=4d is built into the box reduction, not a comparison with numerator 8; neither composites (including 4545) nor primes (including the fourteen R zeros) are claimed to have any witness. This removes high-level covers of fixed rational points, not failures of 4/n. Even proving that 5 is sterile at 17 would be a restriction on a proof method, not a disproof of ES.
