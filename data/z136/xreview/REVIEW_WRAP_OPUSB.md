# Hostile cross-lab review — z136 WRAP (`notes/z136/WRAP.md` at `95626ddb2`)

Reviewer: Claude Opus (side agent z136-rwrapb). Author: Astra. Scope of the diff `fe0055107..95626ddb2`: the note only
(210 lines). It ships no scripts and no data, so every claim is a proof claim and nothing could be replayed from the lane.

## Verdict

**ACCEPT-WITH-FIXES** (all fixes minor or form). **Triage BARRIER-SCOPED confirmed. STATUS delta none confirmed.**
I found no CLAIMED proof of ES and no major flaw. Section 5 holds the main theorem. With its exceptional set of
`O(X^(1−β))` primes it is an almost-all-p method obstruction for RECUR-type projected moduli. The note scopes it that way
itself ("not ES failure", "need not omit a prescribed prime").

## What I checked, line by line

**Setup / (1).** I checked `p+R=m(s+E)`, `p+V=sD`, `T≡a₀ (mod s)`, and that with `T|C²` the completion
`x''=(pC+T)/s` has label `4x''−p=(p+V)/s=D` (the "direct slot (p+D)/4"). The first representative `T'=a₀` gives
labels `m` and `ps`, and both are coprime to D up to `gcd(D,s)`. So (2) does **not** contradict RECUR's actual static exit
(4). WRAP only kills the D-keeping representatives. Among `T'=a₀+js` the direct label is `m+4j`. Since
`d≍X/S ≫ s>j`, it shares a power-sized part of `D=m+4q²` only when `j=q²`. That matches the "try j=q² in RECUR (8)" link in §6.

**F1 screen.** For a prime `t|C`, `(t/s)=+1` by reciprocity (with `s≡−1 mod t`), and `(2/s)=+1` since `s≡7 (8)` when
`2|C`. The exit therefore forces `(p/s)=−1` and fails at odd squares. Correct.

**§2 parametrisation.** I rederived (3) and (4) from scratch: `rk=p+4Ga²`, `kr=4Ga²+1`, `k′r=4Gb²+1` and
`kk′=p²+4Gc²`. The label list `{k, 4Gac−1, 4Gbc−1}` (II) and `{k,k′,r}` (I) is complete, because every denominator
exceeds p/4 and p divides one or two denominators. I also checked:
* `Gab≤(p+1)/3` (II);
* `0<k<p` (I). The stated reason "4Ga(b−a)>2" is right but only implicit. The identity is `(k−p)r=2−4Ga(b−a)`.
* `(p,D)=1`;
* the size ranges: `S≪X^(.25−99β)`, `Z=64SQ²≥V`, `Z²=o(d)`, and `#(n,q)≪S/Q³+Q≪S/Q³` since `Q⁴≤√S`.

**The two exclusions.** `Vj−1∤n`: here `0<h(4q²Ej−1)≪BE=o(s)` and s divides it. The rational-root exclusion gives
`n=hu(Vv−u)` with `|hu(4q²Ev−u)|≪BE+B²=o(s)`, and it is nonzero because n is odd. Both are correct.

**§3 (5).**
* Small j, `l<X^(10β)`: the identity `Fui=q²(BE−l)` with `i=Bu−4q²lv`, `i≠0` (from `(s,E)=1`, `E>1`) and `i>0` (from
  `Fu≥q√s>q²l`, using `10β≤ρ/10`) are all verified. So are the bounds `i≤BuX^(−ρ)` and the count `SBX^(−ρ)log X`.
* Small j, `l≥X^(10β)`: verified. The bound `O(1+SX^(−ρ)B/j)` is even generous by a factor B.
* Large r: `b(q²H)=q·b(H)` exactly, `qb(H)≪QS≪X/S`, and `Σ1/b(H)≪log²` via `b(Fu²)≥Fu`. Verified.
* The j=s, l=B instance of (5) is exactly the `T|C²` exit, so §3 is where that exit is shown rare.

**§4.**
* Type II direct: verified, including the `4Ga²=V` reduction to (5).
* Type II static, both orderings: verified, including `rb=pc+a`, `d|4GVc²−1`, the nonvanishing of `(k−V)²−4GVb²` by
  parity, and the `√d` case split with the unit square roots of `4GVc²≡1`.
* Type I direct: verified `r₀|pu+c`, the reduction of `c=Vu` to the `Vj−1|n` exclusion, the `Y≪X²/K` bound for the
  larger leg, and the `C>ZX^(5β)` case via `d|(k−V)²+4Ga²V²`. `4G` is a unit mod d because `(V,d)=1`.
* `w₀=0` branch: verified `a|n`, `c|V²`, `(n,c)=1`, `(n/a)|4Gc+V²/c`, and the cost `(S²+XB)X^(−ρ)`.
* `w₀≠0` branch: verified `a≪CS`, the bound on `|w₀|`, both nonvanishing arguments (`Va=c⇒d|k`; `pVa=c(k−V)` is
  impossible), and the final exponent `S⁸Q⁸X^(15β−ρ−1)≤X^(1−.92ρ−777β)`.

**§5.**
* (7) is verified: `d·e=(k−V)a+c`, `a|e²−Vlce+nlc²` using `(a,d)=1` from `pr=4Gab−1`, the reduction of `e=0` to the
  rational root at `z=k`, and `C≪SA` from `K≥1`.
* The spacing lemma is verified, including `(u−v)²≤uv/2` on a dyad, which is tight at the endpoints but true.
* (8): verified, with interval length `≍(K+Z)S/(XGc)`.
* `J≥0` and the `J=0` branch `G(a−b)²=Vr−1` are verified.
* For `J>0`: verified `G(c−2y)²=J/l+V/r−1/r²`, the interval length `Z√l/(R√(GJ))`, and the weight sum
  `O(√S+S/q⁴)`, which gives `S/Q³`.
* The balance step is verified. It uses `min(A+B,C)≤A+√(BC)` and `KR≍X²/(FC²)`. The final costs are `S³`,
  `X^.625S^1.5` and `√X S²`.

**Exponent bookkeeping.** The tightest savings before the B-sum are 5β (the `K>SZ²X^(5β)` and `C>ZX^(5β)` branches)
and 9β (small j, after the B-sum). Everything else saves at least ρ−β. Summing over `B≤X^β` therefore leaves
`X^(1−4β+o(1))`, so `O(X^(1−β))` holds as stated.

**Application to RECUR §§1,4.** `s≤24p^δ₀≤X^δ`, `q≤T₀^(α/4000)≤X^(ρ/100)`, `16q⁴|s+1`, and
`E/s≤T₀^(−7α/8)/q²≤X^(−ρ)` with `ρ=δ₀α/2`. `E≡1 (mod W)` gives E=1 or E≥W+1. RECUR §4's enlarged
`q^b h≤T^(α/1000)` and arbitrary h², e are covered, since no structure of E is used. Correct.

**E=1 paragraph.** The Rankin bound at 2θ with `θ<1/(2B+2)` is correct, and `P≤X` removes the "+1" per class. Correct
as a sketch. The exponent is not made explicit ("possibly a different exponent").

**Orientation paragraph.** `a₀=Gh₁u+j` and `h₁≤4ηv` follow from RECUR (8). `Σ1/s≪η log³X` and `η=X^(−.98ρ)≥q²X^(−ρ)`
are correct. It only applies at the original s, as the note says.

## Independent replays (uv; one process; <1 GB; <10 s each; scratch from `mktemp -d`, then removed)

1. **sympy, exact symbolic identities.**
   * The §4 elimination identity `c w₀(4Ga²+1)=j a²k+(Va−c)(n(Va+c)−aj)`, together with consistency of
     `nd=p+V`. Free variables: a,c,G,k,V,d.
   * The two expressions for e in (7) agree under `r=ld`, `kr=4Ga²+1`, `p=4Gac−k`, `nd=p+V`.
   * The expansion behind the spacing lemma.

   All differences are 0.
2. **§6 deformation, for i = 0, 1, 5, 8.**
   * I checked the data: `256|s+1`, `C=(s+1)/4`, `4E<s`, `T=4u²|C²`, `4E∤C²`, `T=a₀+4s`.
   * I took the least prime with `p≡−16u² (mod s)` and `p≡1 (mod 840)` (e.g. `p=1186670520001` at i=0). At each one,
     D is integral, `R<p`, and `p≡1 (8)`.
   * The solution `(G,a,c,k,b)=(4,u,v,D,vD−u)` satisfies `Σ1/w=4/p` exactly (Fractions).
   * `D/gcd(D,4w−p)=1` at the direct slot, as claimed. For the two static slots the quotients are 6463, 1423, 13183 and
     3103.
   * `E/s` = 0.019, 0.0095, 6e−4 and 7e−5, so it decreases as claimed but is never a power of p.

**Not checked, or not checkable:**
* No numerical falsification of (2) is meaningful: β ≤ 1/400 (and ≪ 10⁻⁵ in the RECUR application), so X^β ≈ 1 at
  computable X.
* I did not re-derive LAST §§1–4 beyond the shape of (7).
* I did not verify priority or literature.
* I did not optimise constants or track the explicit exponent in the E=1 paragraph.
* I did not check any claim at p≢1 (8).

## Critique and challenges

* **Robust spots.** These are the places where I expected a failure and did not find one:
  * every vanishing case of a divisibility gets a correct reduction to (5) or to an exclusion (I checked all eight);
  * the unit claims all hold (`(V,d)=1`, `(c,d)=1`, `(a,d)=1`, `(n,c)=1`, 4G a unit);
  * the larger p-free Type I leg is handled genuinely, through `Y≪X²/K` plus the (6) elimination, not by assuming a
    height bound. The note says explicitly that it does not bound that height.
* **Strength of the claim.** It is an almost-all-p statement with a microscopic power saving. It says nothing at a
  prescribed prime, which is the actual ES use case, and §0 says so. It kills the *D-keeping* route through RECUR. It
  leaves untouched RECUR's own static exits (4)/(8), whose labels are m and s and need not keep D, and any complete
  change of modulus. The BARRIER-SCOPED triage is right; it does not rise to BARRIER-BROAD.
* **§6 is a genuine falsifier screen.** It shows that the hypothesis `E≤sX^(−ρ)` with `s≥X^ρ` cannot be dropped: there,
  D is kept exactly with E>1 while the first representative misses. It does not conflict with (2), because `s=p^(o(1))`
  and `E/s` is a constant on each sequence.

## Required fixes (by location)

1. **§6, "(3) works with G=4,a=u,c=v".** (3) stipulates that a, b, c are pairwise coprime, but `gcd(u,v)=gcd(v,256)`,
   which is 8, 16, … and 256 for i≥5. The denominators still sum to 4/p (replayed). State that the identity is used
   without the coprimality normalisation, or renormalise. Labels do not depend on the representation, so the
   conclusion stands.
2. **§6, "i sufficiently large".** i=0 already works (replayed). Either say what "large" is needed for (only `E/s→0`) or
   drop it.
3. **§1, link to `SQUARE.md`.** The link dangles at `95626ddb2`; the file appears only in the later commits
   `8d416a5bc` and `8d0be388c`. Land it together with SQUARE, or mark it as forthcoming.
4. **§2, "0<k<p since 4Ga(b−a)>2".** Insert the one-line identity `(k−p)r=2−4Ga(b−a)`.
5. **§0, Review line.** Update it to cite this review, and any second one.
6. **Optional, §1 E=1 paragraph.** State the exponent obtained (e.g. `min(cθ/2,3cθ/2)` from the two q ranges).
7. **Optional, §5 (8).** Note that only n (not q) is needed. `S/Q³` is simply the count of admissible n.

## Label and scope

The label "PROVED rel. elementary divisor estimates (+Mertens/Rankin for the E=1 corollary, +Dirichlet for §6)" is
appropriate for an internal note. The scope statements are accurate and sufficiently hedged. No master-file edits are
required by this review.
