# REVIEW_HINGE_OPUSG — hostile cross-lab review of z132 HINGE §5 (and the §0 delta) at `0565630e4`

Reviewer: Claude Opus (side agent z132-rhingeg), independent of the Astra author. Object: `git show 0565630e4:notes/z132/HINGE.md`,
delta `4a3e5c3b1..0565630e4` (the only HINGE change is §0 Result/Label plus the new §5; no HINGE scripts or data in the delta).

**Verdict: ACCEPT-WITH-FIXES.** The fixes are minor, about form and scope. I found no mathematical error in §5. Theorem (9) is
correctly stated and not overstated. The two power drops (by factors `c>p^.006` and `2r>p^.002`) are real at the stated levels.
Both unpaid minima are unique. Triage NULL and STATUS delta none are right. No CLAIMED proof of ES, and no major flaw.

## 1. Coverage

* **Checked line by line:** the §0 delta (Result, Label), all of §5 (theorem, arithmetic, first level, supply, variance,
  transfer, union over λ), and §2's lock together with §5's new uniqueness addendum, re-derived in full. CHARGE §3 at
  `0565630e4` was read (statement (2), proof) and its use at `k₀` checked.
* **Re-derived at careful-sketch level:** the BV/Cauchy–Schwarz transfer of the first and second moments to actual primes.
* **Not checked:** §§1, 3, 4 beyond what §5 uses (other reviewers have those). I did not re-prove BV, Mertens-in-AP or
  fixed-AP PNT. I did not audit priority against Elsholtz–Tao-type restricted Type II counts. I did not check effective
  thresholds ("sufficiently large P").

## 2. Line-by-line findings for §5

**Middle level (10).** `v=r+2q≡3 mod 4` holds because `r≡1 mod 4` and q is odd. Then `p=8rtq−v≡1 mod 4`, and
`x=(p+k)/4=rt(r+2q)=rtv` ✓ with `k=v+4r²t=v+dY` (h=1). `(2r,v)=1`, because `(r,2q)=1` (q a prime >r) and v is odd. The third
denominator `pGvh/Y=pv/(4r)` is nonintegral ✓. The §2 hypotheses hold: `G=r` squarefree, `(r,v)=1`, `v>1`, and
`G,v,y=r,r+2q,2r ≤p^.06`; `k<p` since `r<2q`. The step "Y|Gz² ⇒ y|z" is valid for squarefree G and any y: at each prime,
`2a≤g+2b` with `g≤1` forces `b≥a`.

**§2 re-derivation.** I checked each congruence (I: `k|V+paz²`; II: `k|V+az²`; `pY≡−4Gv²`; `xY≡−Gv²`). I checked the
branch bounds (`Fa≤2GvY` resp. `2Gv`; `FV≤8G²v³` resp. `2Gv`) and the dividends `O(p^.6)`, `O(p^.48)`, `O(p^.84)`, `O(p^.72)`,
all `<k≥p^.88/4`. The I-equality exclusion holds: `v²|V` gives `v|d`, so `v|(k,x)=1`. **New uniqueness addendum ✓.**
`FV²=Gv²` with G squarefree and `(G,v)=1` forces `V|v` and `F=G(v/V)²`, hence `ab=d`, `b|(d,v)`. And `(d,v)|p=(4Gv−Y)d−v`,
so `b=1` and the minimizer is `(G,dy)`.

**Final lift.** `x′=(p+v)/4=2rtq`. `p+4tr²=4rtv−v≡0 mod v`. The gcd is `(r,2rq)=r`, so the credit is `rt` and the debt is
1. `V=2q` and `(V+az²)/k′=1` ("quotient one") ✓. §1 equality row: `R′=dY/4=tr²|C²=r²t²` and `(p+4R′)/(4rt−1)=v` ✓. Identity
`4/p=1/(2rtq)+1/(prt)+1/(2pqt)` ✓ (exact rationals in toys). The middle second denominator `pC=prt` is retained ✓. The
middle price `Gu=2r²t` is not paid, as the note says ✓.

**First level (11).** For `λ≡3 mod 8`, `(λ+1)/4` is odd. `p+4W²≡p mod 16` since W is even, so `k₀≡3p≡3 mod 4` ✓. Also
`λx₀=p(λ+1)/4+W²`. In CHARGE §3, `t=λ`, `g=1`, `U=W`, `D=(W,x₀)=1`, `x₀/k₀→(λ+1)/4`. Both sides of (2) are `O_λ(P^.096)≪p`,
so CHARGE gives minimum W, every minimizer Type II with `Gu²=W²`, and uniqueness at `D=1` ✓. The credit is `(W,x₀)=1` ✓.
Divisibilities: `2rc|rt ⇔ 2c|t` and `2r|rt` ✓.

* **Fix F1 (minor, §5 paragraph after (11)):** "coprime to W since … and `λ∤W`" cites the wrong reason. What is used is
  `(W,p(λ+1)/4)=1`, which follows from (11) and `W<p`. The fact `λ∤W` is true (it would force `λ|p`) but not what is used here.

**Target (12)–(13).** `p+r+2q=8rtq` with `2c|t` is equivalent to `16rcq|p+r+2q`. Since `q∤16rc`, this is equivalent to
`q|p+r` together with `q≡−(p+r)/2 mod 8rc` ✓. The class is odd (`p+r≡2 mod 4`), a unit at r, and a unit at c unless
`c|p+r` ✓. The p-test is a single reduced class mod `16rcq` ✓. The conditions `r≡1 mod 4` and `(r,λ(λ+1)/4)=1`, and c in
the ±-class mod λ, are all consistent with the fixed class of p mod 16λ ✓.

**First moment (14).** The BV level `8rc≤8P^.012<Q^{1/2}` at `Q≥P^.03` ✓. The classes depend on p, but the error sum is
bounded by `∑_m max_a|E(m,a)|`, so the bound is uniform in p ✓. The modulus map `(r,c)↦8rc` is injective because c is the
largest prime factor of rc ✓. The omitted `c|p+r` mass is `O_λ(P^{−.006}log P)` in expectation and `O_λ(log P)` at most,
so `E(S−μ)²=o(1)` ✓.

* **Fix F2 (cosmetic, (14)):** write "c is the largest prime of rc (c>P^.006>r)" rather than "because r<c".

**Variance: the correlated c-factors challenge.** For fixed p, `q|p+r` and `q|p+r′` imply `q|r−r′` with `|r−r′|<q`. So each q
has at most one r, and the q-blocks are conditionally independent ✓. The cross terms (common r and q, `c≠c′`) need
`p≡−r−2q` mod r, c and c′ simultaneously. By CRT their probability is `≤1/(φ(r)(c−1)(c′−1))` times `1/(q−1)`. The sum is
`O(1)·O(log P)·O(1)²`, which is `O(log P)` ✓.

I stress-tested this point independently and it holds with room to spare. There is a **stronger, deterministic** bound:
every counted c divides `p+r+2q≤3P` and exceeds `P^.006`. So the c-multiplicity per `(r,q)` is at most `⌊1/.006⌋+1=167`.
Hence `E[X_q²]≤167·E[X_q]` and `Var≤167·E B` without the pair CRT computation. This makes the correlation question moot up to
an absolute constant.

* **Optional F3:** add this one-line bound as a robustness remark.

**Transfer to actual primes.** The pair moduli are `≤16λ·(P^.052)²=16λP^.104`. The multiplicity is `≤τ(M)^6`, since all six
parameters divide M. Cauchy–Schwarz then works with `∑τ^{12}/q≪(log P)^{4096}`, which needs only a larger fixed A ✓. The
model moments are exact sums over single tests and pairs of tests. The "infinite" conditioning model therefore needs only
finitely many CRT evaluations ✓. Chebyshev gives a relative exceptional proportion of `O_λ(1/log P)`.

**Fixed classes and the union over λ.** For each `λ≡3 mod 8`, half of the reduced classes have `(−p/λ)=1`. For distinct λ
these signs are independent by CRT. A finite list leaves a proportion `2^{−L}+o(1)`, and taking the limsup before enlarging
L is correct ✓. No uniformity in λ is used.

## 3. Form and scope: is anything overstated?

(9) and the §0 Result are accurate as literal statements. The concern is how they read:

* The whole chain is built around the classical Type II identity `p=4abc−b−c` with `(a,b,c)=(t,r,2q)`. The final payment
  exists before any "drop". The first two levels are manufactured around it and are linked only numerically
  (`2rc|rt`, `2r|rt`). This is the same kind of link as CHARGE §5.
* The supply theorem is a restricted almost-all count of Elsholtz–Tao type II triples: b squarefree in a range, `c/2` prime,
  `2c′|a`, and a λ-side condition.
* The theorem text says "supplied jointly using the elementary ★ solution itself". But §0 Scope still speaks only of "the
  positive result" (§3) and "parameter pairs".

**Fix F4 (required, §0 Scope).** Extend the scope to §5. Proposed text: "In §5 the three levels `k₀`, `k`, `v` are chosen
jointly from one classical Type II solution `p=4abc−b−c` (a=t, b=r, c=2q). They are linked only by the divisibilities
`2rc|rt|rt`; there is no mechanism from `k₀` to `k`. The supply is a restricted count of Elsholtz–Tao type, existence only,
with no priority claim."

**Fix F5 (recommended, §0 Result).** Replace "two power-factor drops ending in payment" with "two power-factor drops at three
jointly chosen levels, ending in a classical payment". This blocks a descent reading.

**F6 (bookkeeping).** Update the Review line when the reviews land.

The §0 Label for §5 is accurate. Its inputs are §3's (BV, Cauchy–Schwarz, CRT), CHARGE §3 (elementary, reviewed), Mertens in
fixed AP and fixed-AP PNT. Brun–Titchmarsh is not needed there, which is harmless. EIGHTH is not used ✓. GRH is not used ✓.

**Falsifier screens.** These are unchanged by §5 and remain apt. Primality is used for `(d,v)=1` and for the class supply.
Numerator 4 is used for the `≡3 mod 4` levels. For the Mordell-hard classes mod 840, λ=3 is unavailable: `p≡1 mod 3` makes
`(−p/3)=−1`. The union over the other λ still covers them.

## 4. Independent replays

All replays used `uv`, `ulimit -v` 3 GB, one process and a `mktemp -d` scratch directory, and each ran in under 90 s. The
scripts are not committed; I can re-create them on request.

1. **Toy chains** with λ=3 and r∈{5,13,17,21,29} at small sizes: 40 chains. I enumerated exactly all `(G|x, d|x/G, h≤bound)`
   of both types. First level: in 40/40 chains the minimum debt is `2rc`, uniquely attained by `(1,2rc,II)`. The
   final-lift congruence and the identity hold in 40/40. The middle lock holds in only 16/40 at toy sizes. That is expected:
   `v≫p^.06` there, so §2's hypotheses fail. The failures are smaller debts, mostly from Type I.
2. **Middle lock at sizes meeting §2's explicit dividend inequalities.** I took `t` with `k>64Y²G⁴v⁶+…`
   (`p` up to `3·10^{22}`), with `(r,q)` from {(5,7),(5,11),(13,7),(5,13),(17,11),(21,11),(5,17)}. In 14/14 cases the minimum
   debt is exactly `2r`, uniquely attained by `(G,u)=(r,2rt)`, Type II. This confirms the uniqueness addendum.
3. **Scaled-down supply**, λ=3, `p≡5 mod 12` in `[2·10^9, 2·10^9+8·10^6]` (93,522 primes). I used 7 values of r in
   `[5,60]`, primes c in `(60,120]` and primes q in `(1000,3000]`. The exact unit-model mean is
   `μ=∑¼·[c∤r+2q]/(φ(r)(c−1)(q−1))=0.0028`. The empirical mean of B is 0.0027 and its variance 0.0030. `P(B=0)=0.9974`
   against the Poisson value 0.9972. The maximum c-multiplicity per `(r,q)` is 2. A smaller window
   (`10^9`, 36,105 primes) gave 0.0034 against 0.0028, which is about 2σ. The model formula (14) and its mod-16 factor ¼
   are corroborated. The asymptotic ranges themselves cannot be tested at this scale.

## 5. Required fixes by location

| # | where | fix | severity |
|---|---|---|---|
| F1 | §5, paragraph after (11) | coprimality reason: `(W,p(λ+1)/4)=1`, not `λ∤W` | minor |
| F2 | §5, after (14) | injectivity of `8rc`: say "c is the largest prime of rc" | cosmetic |
| F3 | §5, variance | optional: add the deterministic c-multiplicity bound ≤167 | optional |
| F4 | §0 Scope | extend the "manufactured from a classical payment" caveat to §5 (Type II `4abc−b−c`, links by divisibility only, Elsholtz–Tao-type restricted count) | required |
| F5 | §0 Result | "at three jointly chosen levels, ending in a classical payment" | recommended |
| F6 | §0 Review | fill in when the reviews land | bookkeeping |

**Triage:** NULL (partial descent, payment independent). STATUS delta: none. These are agreed.
