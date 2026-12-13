# Cross-lab hostile review R4 (Claude Opus): z105 `notes/z105/CLOSURE.md` §§16–18 at 11c9e8b6e

Reviewer: Claude Opus 5.5.
* **Assigned:** `git diff e4f864006 11c9e8b6e`, a single commit 11c9e8b6e: the new §§16–18, a §0 "Surviving test" line and two cosmetic edits in §§13 and 15. Final text read at **11c9e8b6e**.
* **Instruction followed:** no reliance on the CONDITIONAL repairs (§§6–10, 12–15).
* **Process:** STOP was absent at the start and at the end. Small exact replays only (§5). No origination.

## 0. Verdict

**§§16–18: ACCEPT as PROVED relative to the stated edge hypotheses. I found no mathematical error.**

What the two high-rank tests are:
* Both are genuine fixed-rank `U` calls: z84 §4.1 Gram-LLL on inputs polynomial in `(x,t)`.
  * **Rank 8** with constant metric of determinant 784.
  * **Rank 16** with a unimodular integer-polynomial Gram.
* Every decisive algebraic and lattice computation replays exactly: the trace metric, the divisibility of **both** pair coefficients, `det G=784`, the gluing, `G₁₆` integral with determinant 1 and positive definite, and the §17 instance.

The Galois/Brauer argument:
* The non-descending class `D=(−1,−(3+√2))` over `L=K(√2)` is correct, including its transfer to `K=Frac B`.
* Its persistence outside the subgroup of all restricted `K`-quaternion classes through untwisted spheres and constant-class twists is correct.

**One required scope fix.** The obstruction **theorem** is independent of the CONDITIONAL repairs. The statement that it **covers the proposed §§12–15 (and §§6–10) twists** is not: it relies on those twists satisfying the §16 geometric hypotheses (fibre injections, contraction after constant extension, geometric integrality). The note derives those only in §§7 and 12.1, under the §6 interfaces. The §0 wording "Independent of §§6–10 and §§12–15" should say exactly this (§3 below).

**Triage:** METHOD-CX, with potential BARRIER-BROAD for "untwisted plus all constant-class (scalar) quaternion twists" after a GPT review. STATUS delta: none. No CLAIMED status arises.

| item | verdict |
|---|---|
| §16 hypotheses (untwisted §2 edges; twists with generic cone similar over the old field to a `K`-quaternion norm, or a constant rank-≥5 quadric; contraction/fibre/integrality after `⊗L`) | precise; the theorem is about such inventories |
| §16.1 `D≠D^σ` (7 splits in `ℚ(√2)`, `v(r)=1` at exactly one prime above 7, `−1` an unramified nonsquare unit in `ℚ₇`), transfer to `Frac B`, `2` nonsquare | correct |
| §16.1 persistence of `[D]∉Σ` (Σ = subgroup of restricted `K`-quaternion classes) | correct: Brauer injection at untwisted spheres; kernel `⟨[Q]⟩⊂Σ` at constant-class twists; zero kernel at rank ≥5 cones |
| §16.1 Bézout/explicit variants over `L` | correct (`t∉C ⇒ t∉C⊗L` by linear independence of `1,√2`; `1+196n²T²` irreducible over orderable `L`) |
| §16.2 rank-8 input, `det B=±m⁴`, both coefficients `≡0 mod m`, metric `diag(A,A,J,J)`, `det=784`, `j≤26`, `|k|√2≤j` | correct; replayed |
| §16.2 "tempting extension" (rank-8 sphere fails hull) | correct |
| §17 Chebotarev choice of `l,q,c,d`, half-trace blocks, inverses | correct; one instance replayed |
| §18 bounded-vector exclusion; gluing of order 784; `G₁₆` integral and unimodular; projection of a short vector | correct; replayed |
| §18 §17-variant gluing (`c` even, `i=2dlx`) | correct; instance replayed |

## 1. §16 details

**The non-descending class.**
* `N(3+√2)=7`, so `𝔭=(3+√2)` and `𝔭′=(3−√2)` are the two primes above 7, with `v_𝔭(r)=1` and `v_{𝔭′}(r)=0`.
* In `ℚ₇`, `−1` is a nonsquare unit (`7≡3 mod 4`), so `(−1,−r)` is ramified at `𝔭` and split at `𝔭′`. Its conjugate does the opposite, so `D⊗D^σ` is nonsplit and `[D]` is not `σ`-fixed.
* Restrictions from `K` are `σ`-fixed, so `[D]∉Σ`.
* The nonsplitting of a fixed algebra is a first-order (existential-negation) statement in pairs, so it transfers to `Frac B`.

**Persistence along the tower.**
* *Purely transcendental steps.* A relation `[D]=res(c)` with `c∈Br(K(T))` specializes at a good `K`-point to a relation over `K`, which is impossible.
* *Untwisted spheres.* `Br(κ)→Br(κ(Q))` is injective for forms of dimension ≥5.
* *Twists.* At a twist with cone `≅` the constant cone of `N_Q` (`Q` over `K`), the minus-degree-then-generic residue has Brauer kernel `⟨[Q]⟩⊂Σ`. So `[D]∈Σ` after the step would give `[D]∈Σ` before it.
* *Rank-≥5 cones.* Constant cones of rank ≥5 have zero kernel.
* No involution on the residues is needed. ✔
* **What the hypothesis excludes:** twists whose generic cone class is **not** constant over `K`, for example a cone similar to `N_D` itself over `L`. The theorem does not claim to cover them. §16.2's "tempting extension" and §17's "coupled" decision address that boundary.

**The rank-8 input.**
* `i=14x` and `m=1+196x²`. The inverses are `2i·(−7x)=1−m` and `2ir·(−xr′)=−196x²=1−m` (`rr′=7`).
* The polynomial basis from free pairs `u,v,p,q` has `|det B|=m⁴`.
* The 1-part of `N_D` gives `M=diag(A,A,J,J)`: `a²` gives `a₀²+2a₁²`, and `r c²` gives `3c₀²+4c₀c₁+6c₁²`. So `det M=2·2·14·14=784`.
* The s-part form `diag(S,S,J_s,J_s)` is also divisible by `m`, by the determinant identity in the pair ring.
* Gram-LLL gives `|b₁|²≤2^{7/2}(28m⁴)^{1/4}`, so `j≤26` (`j⁸≤2²⁸·784<27⁸`).
* Both real substitutions are positive definite (`3±√2>0`), so `|k|√2≤j`. Hence `j` and `k` are ordinary integers, and `j+k√2≠0`.
* The norm lies in the `L`-core. The relative pole lemma for `N_D` over `L` and the transverse slope then finish the argument as in §4. `2`, `i` and `r` are units mod `m` because `rr′=7`. ✔

**Truth in ℤ.** The rank-8 and rank-16 requests are LLL instances, so they are true in ℤ by the existence of LLL. As in R1, the requests are true sentences.

## 2. §§17–18 details

**§17.**
* A prime `l≡3 (4)` splitting completely in a totally real `E₀` exists by Chebotarev in `E₀(i)`.
* `q | k²/l−1` gives `k²≡l (q)`, with `q∤2l` and `q` outside the ramified primes. Of `c` and `c+q`, one has `q²∤c²−l`, since `q∤c`.
* With `d=c²−l` we have `v_q(d)=1`, so `√d∉E₀`.
* `d≡c²≢0 (l)`, so `l` splits in `E₀(√d)`, which gives the degree-one prime needed for the `l`-adic test. The note does not state this; see the optional fixes.
* `rr′=l` and `r+r′=2c` is a unit at `l`, so exactly one of `r,r′` has valuation 1 there.
* The blocks are `diag(1,d)` and `[[c,d],[d,cd]]`, with `det=dl`.
* The inverses `−lx` and `−xr′` for `i=2lx` check out.
* The note correctly scopes this as a "fixed field of definition".

**§18.**
* The bounded-vector exclusion does not use 26. ✔
* **Gluing.**
  * 2-part: the eight order-2 generators each have norm `1/2` (`7g` on `J` has norm `21/2`). Their pairwise sums span an isotropic subgroup of order `2⁴`.
  * 7-part: the graph of `[[2,3],[−3,2]]`, with `XᵀX=13I≡−I (7)`, is isotropic of order `7²`.
  * Total index 784, so the overlattice is unimodular.
* **`G₁₆`.**
  * `B=V·diag(1⁴,m⁴)`, so `V≡B (196)`.
  * `mG′≡M (196)`, and `m` is coprime to `196` in content, so `G′≡M (196)` in `ℤ[x,t]` by Gauss.
  * `14C₀` is integral, so `G₁₆=C₀ᵀ(G′⊕G′)C₀` is integral, with determinant 1.
* **Short vector.** With `z=14C₀y`, `Σ G[V⁻¹z_i]=196·y ᵀG₁₆y≤196·2^{15/2}`, which is a bounded nonzero arithmetic vector. Contradiction by §16. ✔
* **The §17 unimodular variant.**
  * `c` even makes `d` odd. With `i=2dlx`, `m≡1 (dl)²`.
  * The dual quotients are cyclic, since `gcd(c,d)=gcd(c,l)=1`.
  * The graphs of `[[a,b],[−b,a]]` with `a²+b²≡−1` give isotropic subgroups of order `N²`.

## 3. Base assumptions and scope of the unqualified claims

**Base assumptions actually used.**
* `K=Frac B`, `B≡ℤ`. This is needed for the transfer of `D≠D^σ`, of `2` being a nonsquare, and in §17 of the fixed nonisomorphisms.
* The tested ring contains the upper indeterminate `T`, with either a transverse `t` (explicit version: the power-cut free coordinate via z81 profiles and division) or the Bézout and non-polynomial hypothesis.
* Edge hypotheses:
  * the untwisted §2 edges;
  * twists whose generic cone is similar to a **constant** `K`-quaternion norm, or a constant rank-≥5 quadric;
  * contraction, prime-fibre injection and regularity **after** `⊗L` (§17: `⊗KE₀(√d)`);
  * geometric integrality of stages.

**Required fix (scope).**
* §16's sentences "This includes the proposed §§12–15 twists … These hold in the intended inventory: for the twists the geometric fibre over any old point is a copy of `SL₂`, by the regular split presentation after the retained prefix" rely on §§7, 12.1. Those derive the twist geometry under the §6 interfaces (geometric UFD/persistence of `A∞[√−1]`, retained prefix).
* The cone-similarity part is unconditional, from the identity `G=HᵀMH/m`. The fibre, contraction and integrality part is not.
* The §0 "Surviving test" line ("Independent of §§6–10 and §§12–15") should therefore read roughly:
  > The obstruction theorem is independent; its application to the proposed repair twists is relative to their twist-geometry hypotheses (§§7, 12.1, CONDITIONAL on §6).

**Label completeness (recommended).** The §0 "Surviving test" label should also list:
* Arason's Brauer injection (§3);
* Chevalley (Bézout variant);
* the extension hypotheses after `⊗L`.

**Not covered, and not claimed:**
* twists with nonconstant or non-descending cone class (including any `D`-type twist over `L`);
* coupled product torsors (§17 "Decision");
* quotient-coordinate adjunctions (z101 §§8, 10);
* z84 §10 edges.

The note's §17 Assessment and its final endpoint sentence state the remaining gap honestly. "Closure" is **not** claimed: the result is a method obstruction plus two conditional repairs.

## 4. Fixes

**Required:**
1. Scope the "includes §§12–15 twists" / "Independent of §§6–10 and §§12–15" statements as in §3.

**Optional:**
2. Complete the §0 label list (Arason, Chevalley, the hypotheses after `⊗L`).
3. In §17, state that `d≡c²≢0 mod l`, so `l` splits in `E₀(√d)` (the degree-one prime used).
4. In §16.2, display the s-part metric and note that its divisibility by `m` is also needed for `k` to be integral.

## 5. Replay (exact sympy, throwaway, not committed)

* **§16:** at `x∈{1,2,10}` and `t∈{0,1,−1,42}`, I checked `|det B|=m⁴`, that both the 1-part and the s-part of `BᵀMB` (resp. `BᵀM_sB`) are divisible by `m`, and `det G=784`. 12/12 hold.
* **§18:**
  * The glue generators are pairwise isotropic.
  * The HNF overlattice has `|det C₀|=1/784`, `14C₀` integral, and `C₀ᵀM₂C₀` integral and unimodular.
  * For `(x,t)∈{(1,0),(2,5),(3,−7)}`: `V` is unimodular, `G′−M≡0 (196)`, and `G₁₆` is integral with determinant 1 and positive definite (all leading minors positive).
* **§17 instance** (`E₀=ℚ`, `l=3`, `c=4`, `d=13`, `i=2dlx`):
  * The rank-8 checks hold with `det G=(13·39)²=257049`.
  * The unimodular gluing (graphs mod 13 and 39) is isotropic, with `|det C₀|=1/257049`.
  * `G₁₆` is integral with determinant 1 and positive definite at `(x,t)=(1,2)`.

**Not checked:**
* A replay of z84 §4.1.
* The full Chebotarev bookkeeping for an arbitrary `E₀`.
* Whether the hypotheses hold for every proposed twist without the §6 interfaces (this is the required fix).

No provider, auth or quota error occurred.
