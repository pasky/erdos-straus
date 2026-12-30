# Hostile cross-lab review of z133 FALL §§5–7 (Opus, review C)

Target: `notes/z133/FALL.md` at `a1acb1396` (diff `6ed2c7229..a1acb1396`: new §0 Result/Label (§§5–7), triage line, §§5–7; no scripts or data in the diff).
Reviewer: Claude Opus (cross-lab review of Astra work). Side-agent session z133-rfallc.

**Verdict: ACCEPT-WITH-FIXES.** The fixes concern form and scope only. I found no mathematical error in §§5–7. No proof or disproof of ES is claimed, and none follows. I agree with the triage: §7 is BARRIER-SCOPED (one FRONTIER §6 line), §5 is NULL for STATUS, and the STATUS delta is none.

## 1. Coverage

**Checked by hand, line by line:**
* **§5 receiver `k₁`.** Integrality (via `16H²≡1 (m)`, `(m,4g)=1`), `k₁≡3 (4)` and `x₁=HV₁`. The gcd `a=(H/g)(b,V₁)=H/g` gives credit H and debt b. I matched the hypotheses of the CHARGE §3 lock: `t=m`, `R=g(Hb/g)²`, `U=Hb/g`, `D_lock=H/g`, `W=b`. Condition (2) there needs roughly `p>ℓ^{75+o(1)}`. Ankeny (`ℓ≪(log p)²`) gives this with room to spare.
* **§5 paid level `k₂`.** I checked `m(p+k₂)=64gD·mV`, `x₂=16gDV` and `(w,V)=(w,J)=c` (using `(w,m)=(w,p)=1`). Credit is `16gDc` and debt `w/c`. Reducing to coefficient g leaves the debt unchanged because w is odd, and the CHARGE lock holds with `D_lock=4Dc`, `W=w/c`. The payment holds iff `w|J`.
* **The `E^{204}` count.** `w>J/E²` gives `J/c<E^{102}`, and the pair `(J/c,w/c)` determines w.
* **Second negative prime.** `χ(p+4gz²)=χ(x_*)=χ(g)=1` since all primes of g are `<ℓ`. With `χ(m)=−1` and `ℓ∥` the integer, a negative prime `>ℓ` follows.
* **§6 opening level.** `n=ℓM=4Gd−1`. `H≡1/4 (ℓ)` together with (6) gives `H²≡−4pG (ℓ)`, and (7) gives the same at M. I checked `nV₀=p+dH²`, `x₀=GdV₀`, the squarefree-form gcd `ad` (which needs `(H,aV₀)=1`, i.e. `(m+1,a)=1` and `(V₀,H)=1`), and the CHARGE lock with `R=G₀(adH)²`, `W=H`. I also checked `ψ_G(ℓ)=(−G/ℓ)=(p/ℓ)=(ℓ/p)=−1` and that `−1/ℓ mod 4G` is a split class.
* **§6 mixing (5).** Only χ∈{1,ψ_d} have mean 1 on the ψ_d-split sample. For any other χ, both χ and χψ_d are nonprincipal, so the GRH bound `√Y log²(YB)` gives `l³/√Y` after normalising.
* **Size budgets.** M: error `l⁹/(ℓ√R)` against `1/G≥1/(4l¹⁰Eℓ)`, ratio `exp(√l−l/(2√log l)+O(log l))→0`. Linked Q at `Y=ℓ^{4/5}R²`: error `R^{o(1)}l¹⁵ℓ^{−2}R^{−5}` against main `ℓ^{−2}R^{−1−o(1)}`. Standalone Q: error `R^{−1/2+o(1)}` against main `R^{−o(1)}`. The resulting sizes are `n=ℓ^{3+o(1)}`, `m=ℓ^{5+o(1)}` (linked) and `ℓ^{1+o(1)}` (standalone). The pairwise coprimality of `64gD, M, P, rad(a)` holds (`G≡1 (2gD)`, and the exclusions).
* **§6 roots.** I checked the CRT cosine factorisation: a sign flip at r reflects the local coordinate about `−v/B`, which gives the factor `|cos|`. Under uniform units, `E cos²=½(1−1/(r−1))≤½`. At most `O(√l/log l)` primes `r∈(l³⁰,2l³⁰]` divide `i≤E²⁰`. So `2^{−J₀/2}≈E^{−346}`. Markov at `E^{−100}` and a union bound over `2E²⁰` cases leave `E^{−226}`. Erdős–Turán then gives discrepancy `O(E^{−20})`.
* **§6 interval and count.** The interval length is `≥(256l¹⁰E³)^{−1}≥E^{−4}`. The count is `≫2^{J₀}E^{−4}=E^{693−4}≥E^{600}`.
* **The `ℓ²` deletion.** Bad b in one subcube lie in a single class mod `ℓm/P>m`, while every b is `<m`. So at most one b per subcube is lost.
* **§7 signs.** Both labels have `χ=−1`: for n by the §2 opening argument with `n<p`; for m by `(u,m)=1`. So `ℓ|n,m`. The credit divides `(m+1)/4`, so `h<T`.
* **§7 count.** The II2 atom count is `τ₃((n+1)/4)·τ((m+1)/4)`. The per-class probability is `O(2^{ω(n)}/φ(n))`. This includes the fixed coordinates at 3, 5 and 7 from `p≡1 (840)`, which cost only the constants 1, 4 and 6 at higher powers. The total is `T^{1+o(1)}/ℓ²=o(1)` at `T=ℓ^{2−ε}`.
* **§7 star solution.** `4/p=1/(BC)+1/(pC)+1/(pBC)` with `rB=p+1`, `r=4C−1`. It keeps ℓ least, since `(r/p)=−1` with `r>T`.
* **"Need to vary g".** `ℓ≡1 (8∏g)` gives `(−g/ℓ)=1`, which is incompatible with `ℓ|m|p+4gu²`.

**Replayed (EVIDENCE; uv/sympy, one process, `ulimit -v 2e6`, under 45 s each, scratch dir `/tmp/tmp.0qcVcnQyTo`):**
* **12 standard-branch tuples.** p ≡ 1 (840), `p∈[8.4e8,8.4e10]`, ℓ its least nonresidue, g the least prime ≡3 (4) with `(−g/ℓ)=−1`, D=1. Here m = ℓ·(1–3 split primes) ≡ −1 (64g), but the "other primes below ℓ" condition was relaxed, since it is not used by the algebra. b runs over the roots ≡16g (32g) with `k₁<p`. All assertions held: the k₁/x₁/V₁ identities, credit H and debt b, `k₂ m=p+4gz²`, `x₂=16gDV`, `(Dw,x₂/16g)=Dc`, `(w,V)=c`.
* **301 opening-level tuples.** p ≡ 1 (840) up to 8.4e11, G=G₀a², `n=4Gd−1`, H a root of `H²≡−4pG (n)` with `(H,a)=1` and `k₀<p`. All held: integrality, `k₀≡3 (4)`, `nV₀=p+dH²`, `x₀=GdV₀`, `(V₀,H)=1`, squarefree-form gcd `ad` with debt H, and `(n/p)=−1`.
* **1000 random instances of the ★ identity** (exact Fractions).

**Not checked:**
* §§1–4. They are outside this diff.
* The CHARGE §3 lock proof itself. I matched its hypotheses only.
* The exact form and constants of the GRH prime-character bound (taken from z131 RANK §2) and of Ankeny/Bach.
* Erdős–Turán constants.
* Priority, and the novelty comparison with z132 CUT.
* No exact-minimum brute force at a §5 level: the lock's range `p>ℓ^{~75}` is out of reach.
* No replay with genuine "all other primes of m below ℓ" (very rare at small ℓ), and no test of the probabilistic existence steps (5), (8) or Erdős–Turán.

## 2. Challenges and how they resolve

1. **Does H really work at both levels?** H is fixed by m, and the opening lock needs `H²≡−4pG` at all of `n=ℓM`. At ℓ this is automatic from `ℓ|4H−1` and (6), and at M it is imposed by (7). The order of choices (g → G → M, H₀ → P → Q → m → H → b) is consistent. **OK.**
2. **Hidden dependence on p in the error terms.** Every character bound is at a modulus `ℓ^{O(1)}`, and p enters only through residues below ℓ (all squares) and through the lock range, which Ankeny covers. **OK.**
3. **Repeated Q factors and Hensel.** Root counts stay at `2^{ω(m)}`, and the units are fine since `q∤2pgGDM`. **OK.**
4. **Signed branch "partial payment".** No payment step is constructed on the signed branch: only the bank `m|x_*` and `m≡−1 (gD)` are given. §0's phrase "with actual divisors and partial payment" overstates it (fix F3).
5. **Is §7 vacuous because ES is soluble anyway?** No. It is a method separation: no pair of labels `≤ℓ^{2−ε}` is linked, while the standalone label `ℓ^{1+o(1)}` survives. The ★ solution uses a label `r>T`, consistent with §7 excluding even debt-one Type II lifts at labels `≤T`. Note that `h=1` is included in the §7 count, so §7 also shows that **no Type II payment** has a label `≤ℓ^{2−ε}` at these p. That is worth one clause.
6. **Gap `ℓ^{2−ε}` vs `ℓ^{5+o(1)}`.** The heuristic count `T/ℓ²` suggests the true threshold is near `ℓ²`. The exponents 3 and 5 come from the GRH square-root barrier in (5): three primes with `Y^{3/2}>ℓ` force `M>ℓ²`, and five primes with `Y^{5/2}>M` force `Q>ℓ⁴`. They are not sharp, and the note does not claim they are. The §0 wording, however, does read like a sharpness claim (F1).
7. **Population.** "Every hard prime as ℓ grows" means: every hard p with `ℓ(p)≥ℓ₀`. That is a set of relative density about `2^{−π(ℓ₀)}`, so the result says nothing about typical hard primes, which have bounded ℓ (as stated, "no standalone upper claim for bounded ℓ"). Sublogarithmic debts additionally need `ℓ≤(log p)^{1/5−ε}`. This should be explicit in §0 (F2).

## 3. Required fixes

* **F1 (§0, Result §§5–7, first sentence).** "a strict whole-debt link … **can use only** labels `≤ℓ^{5+o(1)}`" reads as an upper restriction on all links. Replace it with "**admits** a strict whole-debt link … with both labels `≤ℓ^{5+o(1)}`". Also say no sharpness is claimed: §7 leaves `[ℓ^{2−ε},ℓ^{5+o(1)}]` open.
* **F2 (§0, Result §§5–7).** Add "rel. Dirichlet GRH" and "for hard p (six Mordell classes) with `ℓ(p)≥ℓ₀`". State that this is a sparse set of hard primes (density `→0` as `ℓ₀` grows), and that debts are `ℓ^{5+o(1)}`, so they are sublogarithmic only when `ℓ≤(log p)^{1/5−ε}`. Replace §5's unclear "This does not cover all primes at that scale" with that sentence.
* **F3 (§0).** Replace "lands in either requested bank shape with actual divisors and partial payment" with "… with actual divisors; on the standard shape, also a partial payment at the same label".
* **F4 (§0, first Result and Label).** Prefix them with "(§§1–4)". As written, "No GRH or Dickson" sits above a GRH-conditional §§5–6.
* **F5 (§7, "In contrast §5's standalone label fits this cutoff when its inputs are used").** Rephrase as: "§5's standalone single lift (label `ℓ^{1+o(1)}`, needing some squarefree `g≤2l¹⁰` with `(−g/ℓ)=−1`) is not excluded; only pairs are." Add that the `h=1` case shows no Type II payment with label `≤T` at these p.
* **F6 (§0 Review line).** After the review round, record this review and its coverage, including that it did not re-audit the CHARGE lock or §§1–4.

**Optional:**
* Add a small EVIDENCE control for the §5/§6 identities (as replayed above) to the Small controls paragraph.
* In (8), "`≫1/log(3a)`" is true but loose; `≫1/log log(3a)` is what Mertens gives.

## 4. Triage

I agree with the note. §7 and the "Need to vary g" remark are BARRIER-SCOPED: they belong in one FRONTIER §6 line, merged with existing least-nonresidue/label-support lines if those share the root cause (one negative prime below T forces `ℓ|` every label). §5 is NULL for STATUS. STATUS delta: none.
