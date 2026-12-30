# Hostile cross-lab review C of z133 HOP (Opus) — `notes/z133/HOP.md` at `07d9a8de4`

Delta reviewed: `git diff 8b49e6278..07d9a8de4` (only `notes/z133/HOP.md` changed: §0 "Additional result", the §2 and
§2.1 `p+1` correction, new §4, §5 and §5.1). The rest of the note was re-read for interfaces only. Reviews A
(`161c5515b`) and B (`58c802770`) covered `8b49e6278`.

**Verdict: ACCEPT-WITH-FIXES.** There is no CLAIMED proof and no major flaw. Every displayed identity in §§4–5.1 holds;
I checked each by hand and replayed them exactly. The §2.1 correction closes the gap that reviews A and B found
(their F1), and it is the minimal correct repair. The required fixes concern §0 coverage and framing, one misleading
phrase in §5, the links and the Review line. **Triage NULL agreed. STATUS delta: none.**

## 1. Coverage

**Checked by hand, line by line:**
* **§4, (8)–(10).**
  * `G_j d_j=A`; `R_{j+1}=4A R_j`; `y_{j+2}=4A y_j`; `k_{j+1}=k_j+4R_j`; `u_{j+1}=d_{j+1}u_j`.
  * Integrality at j=0: multiply `p+4G₀d₀²y₀²` by the unit `4G₀` and use `4G₀d₀≡1 (n)`. The other j follow from
    `4A≡1 (n)`.
  * `k_j≡3 (4)` from `n≡3 (4)`, `p≡1 (4)`.
  * `nx_j=G_jd_j(p+d_jy_j²)`, which gives `x_j=AV_j`, `nV_j=p+d_jy_j²` and `k_j=V_j+d_jy_j²` (h=1).
  * `(y_j,V_j)=1`, because a common prime would divide p.
  * The exact gcd `d_j` gives credit A, debt `y_j` and price `Gu=Ay_j`.
  * Old debt `y_{j+1}` equals new root `u_j` ✔.
* **The CHARGE §3 (2) lock in §4.**
  * Its conditions hold: `p=nk_j−4R_j`, `g=G_j` squarefree, `g|x_j`, `D=d_j`, `W=y_j>1`.
  * Bounds: `x/k≤(n+1)/4`, `k≥p/n≥p^.94`, `R≤p^.22`.
  * The second left side is `≤p^{.12+.44+.32}=p^.88` ✔.
  * The first left side is actually `O(p^.28)`, not the stated `O(p^.44)`. The stated bound is true but loose (nit).
* **§4 polylog end.**
  * `n≡15 (32)` gives B odd.
  * Splitting for −p is exactly the solvability of `y₀²≡−4p (n)` (G₀=1, d₀=4B).
  * The squarefree-B count: the loss is `∑_{l odd} 1/φ(l²)≤∑_{i≥3}1/(i(i−1))=1/2`. The per-l GRH error is
    `O(L^{10}·log²)⊂O(L^{12})`, summed over `l≤L²`. The tail is `l>L²`.
  * Step count `≫L/log L`. Top debt `y_j>p^.08/(4A)` via `u_{j+1}=y_{j+2}=4Ay_j` ✔.
  * The CRT class for y₀ (`(M,n)=1`, `1<y₀≤2nM`) ✔.
  * F1 screen: at an odd square, `(−s²/n)=−1` for `n≡3 (4)` ✔.
* **§5, (11)–(12).**
  * Derivation of (11) from FORCE/§1 (1): `nk=4Gd(v+dy²)−k=p+4Gu²` and `nV=4hx−V=ph+dy²` ✔.
  * `k_i` integral, increasing, `3 mod 4` and direct.
  * `nx_i/G=(A/G)p+u_i²`. For i≥1, `A|u_i`, `(n,u_i)=1` and `p∤u_i` give `d_i=(u_i,dhp)=dh=A/G` exactly.
  * `y_i=4Gd(4A)^{i−1}y`, `h_i=1`, the lock at every retained index, and the price ratio 4A including the last step
    (`Gu₁=4A·Gdy`) ✔.
  * "No factor hypotheses" is correct. The coefficient stays G, so only G need be squarefree. No condition on d or h is
    needed, unlike §4, where `d₀/4` becomes a coefficient.
* **§5.1 interfaces with FALL §§5–6 at `a1acb1396`.**
  * First end (`G=G₀a²`, root `adH`, gcd `ad` by `(a,H)=(V₀,H)=1`): the quotient is `a`, since `aV₀+adH²=ak₀`, and
    `A=G₀a²d=Gd` gives label n ✔.
  * Second end (g, `(H/g)b`, h=1, `A=H`) ✔.
  * Third end. With coefficient g the gcd is `(4Dw,16DV)=4D(w,V)=4Dc` (w odd), so the quotient is `16gDJ/(4gDc)=4J/c`.
    FALL's `J/c` is for coefficient 16g ✔. HOP's correction of FALL's ambiguous sentence is right.
  * The parameters are polylog (Ankeny under GRH), so `n,m≤p^.06` and `u≤p^.08` ✔.
  * Prepending at n leaves `H→b` intact. Prepending at m arrives at the bottom ✔.
* **(13).**
  * `g|(p+m)/4 ⇔ g|p−1`, using `m≡−1 (4g)` (also for g=2, since hard p≡1 (8)).
  * Debt `z/(z,(p+m)/(4g))`.
  * The equivalence with `p≡1 (16gD)` and `w|(p+m)/(16gD)` ✔.
* **SMALL §1 (3) translations.**
  * `H²≡−4pG (n)` follows from `nV₀=p+dH²` and `4Gd≡1`, giving `n|4Gt−sH² ⇔ n|pz+y`.
  * At m, `b²≡−4pg` gives the same form. The test is visibly independent of the root b ✔.
* **§2.1 correction.**
  * If `t≡1 (r)` then `1≡t²≡−p`, so `r|p+1`. Hence after the exclusion, a, b and `(a−1)/2` are units at every
    `r|P`, and "free of primes ≤Z" holds literally with ν=0 on 2P.
  * The `(H,x₀)` argument now covers `q|P`.
  * Cost: `∑_{r|p+1} log r≤log(p+1)≪L⁸` ✔.
  * `P≡3 (4)` and `P≡1 (3)` are unaffected (m odd, r≡7 (12)).
  * ν(3)=2 is unchanged. No other small prime can be forced: `ν(l)≤3<l` for l≥5.

**Independent replays** (scratch `mktemp -d` → `/tmp/hopC.tv8vZ3`; uv + sympy, `ulimit -v 2000000`, one process, each
run under 45 s):
1. **§4 identities and lock.** Six random hard p in `[10^149,10^150)`, `n=16B−1` prime with B odd squarefree ≤59, and
   y₀ a root of `−4p`. Full chains to `u_j≤p^.08` (8 levels in the last chain). Every identity of (9)–(10) was
   asserted, including the exact gcd, `y_{j+1}=u_j`, `k_{j+1}=k_j+4R_j` and both CHARGE (2) inequalities, at every
   level: all pass.
2. **Brute-force unrestricted minima (positive control).** 24 levels (j=0,1) at `n=47` (B=3) with random hard
   `p∈[10^17,10^19)`. Minimum debt over both types, all `G|x`, all `d|x/G` and coprime c: it equalled `y_j` in 24/24.
   This also holds at sizes where the asymptotic lock bounds need not hold.
3. **§5 (11)–(12).** 117 instances with random squarefree G<30, d≤12, **h≤6** and y≤40, `n=4Gdh−1`, p a hard prime
   near 10^120 fitted by CRT. Asserted (11), `d_i=A/G`, the closed form of `y_i`, `h_i=1`, the ratio 4A and the lock
   at every retained i: all pass.
4. **§5.1 third end and (13).** 240 instances with `m=64gDJ−1`, `z=4Dw`, g∈{1,2,3,5,6,7,10,11} and p≈10^30 fitted.
   Asserted `x₂=16gDV`, `mV=pJ+Dw²`, `(w,V)=c`, the reduced gcd `4Dc` and quotient `4J/c`, FALL's unreduced `Dc`, `J/c`,
   `g|x′⇔g|p−1`, and the three-way equivalence in (13). All pass. Only one paying (13) instance was seen, so the
   positive side of (13) is thin.
5. **§2.1 correction.** At review A's prime `p=761606168926176098281` (19 | p+1) I used the bank {43,67,79}, all
   `≡7 (12)`, split and `∤p+1`. Over all 8 sign patterns, 3,192 t had no bank prime in `(H,x₀)` or `(a−1)/2`. With
   19 in the bank, 1,596/3,192 were hit (all t with `t≡1 (19)`). So the exclusion is exactly what is needed.

**Not checked:**
* The GRH analytic inputs themselves, or the sieve and rank deletions §§2.1 (beyond the delta) and 2.2, which were
  reviewed in A and B.
* FALL's own proofs. §5.1 takes them as inputs, as HOP says; FALL is `Review: none` at `a1acb1396`.
* BACKBANK's content, beyond the §2 orientation identified in (13).
* The later commit `aa857fc3d`.
* No asymptotic-range brute force beyond replay 2. No priority audit.

## 2. Substance: what the new results are, and are not

* **§4 is an identity orbit, read backwards.** At a fixed label n, `R↦4AR` preserves `n|p+4R` because `4A≡1 (n)`.
  The orbit's lifts alternate coefficients so that each root is the previous debt. The "power-scale" debts are
  `y₀·∏d_i` (`y_{j+2}=4Ay_j`). They are *manufactured* from the polylog terminal debt, which is polylog only because
  n is. The genuine content is that the CHARGE §3 lock certifies each manufactured debt as the **unrestricted** minimum
  at its level, and so does every link. This is correct and honest in the body ("designed jointly", "a prime factor of
  y₀ not dividing A is never credited"). However, the §0 phrase "≫log p/log log p strict partial drops … from power
  scale to polylogarithmic debt" reads like descent unless it carries that qualification.
* **§5 is the second SMALL position, iterated.** Old debt `y_i=4A y_{i−1}`. The **new raw root is `y_i/(4G)`, not
  `y_i`.** So §5's "each arrow credits A from the old debt" is not the same relation as §4's "old debt is literally the
  new root". The debt falls by 4×(new credit), and the factor 4G is absorbed by the quadratic form, not credited. This
  is a wording issue, not an error, but a reader comparing §4 with §5 will be misled.
* **(13).** The test (13) is exact for the reduced lift `G=g, u=z` at level m. With FALL's z=4Dw it needs
  `16gDw|p+m`. The BACKBANK-style coefficient-16g lift (`G=16g, u=Dw`) would need `64gDw|p+m`, so HOP's form strictly
  dominates. "Complementary test of BACKBANK §2 in these variables" is right in orientation. It should say that it is
  the reduced-coefficient form, because the 4-adic condition differs (`p≡1 mod 16gD` vs `64gD`).
* **Where everything ends.** None of §§4–5 touches B2. The terminal debts y₀, `w/c` and b are unpaid, apart from the
  planted (13) or SMALL tests, which nothing forces. NULL is right.

## 3. Required fixes

* **R1 (§0, coverage).** §0 summarizes §4 but not §5 or §5.1. Add:
  * a Result line for §5: a backwards orbit of exact unrestricted minima above **any** polylog direct Type II end
    with squarefree coefficient (any h, d), price ratio exactly 4A;
  * a separate Label for §5.1: CONDITIONAL on FALL §§5–6 at `a1acb1396` (unreviewed; GRH, Ankeny, …) and on CHARGE §3;
  * a Scope note: prepending only. (13) and the SMALL tests are stated, not forced; the many b at one m are not
    independent attempts.
* **R2 (§0 "Additional result", framing).** Add that the power-scale debts are, by construction, the terminal debt
  times products of the d's (`y_{j+2}=4Ay_j`). The polylog terminal size is inherited from n. Nothing is inferred
  about a given power-scale minimum. The body already says this; §0 must too.
* **R3 (§5, "Read this orbit downwards").** State that the new raw root is `u_{i−1}=y_i/(4G)` (unlike §4), and that
  "credits A" means: the debt ratio is 4·(new credit), with the same credit A reused.
* **R4 (links).** `notes/z133/FALL.md` and `notes/z133/BACKBANK.md` are absent from the tree at `07d9a8de4`; FALL sits
  on `a1acb1396`, which is not an ancestor. Pin the BACKBANK commit (`aff767eaa`) as FALL is pinned, and make sure both
  notes land before or with HOP.
* **R5 (Review line).** `Review: none` is stale. Cite reviews A and B and this review, and record that the A/B F1
  (`r|p+1`) is applied. Their framing fixes are still unapplied at `07d9a8de4`:
  * A-F2 / B-F2: the §0 Result still says "one can transfer a short-root debt H" for jointly engineered levels;
  * nits A(a), "1<c" discards c=1; A(b), "absolute constants for this J"; A(c), the unused `U^γ>L³`.
  
  Either apply them or record them as open.

## 4. Recommended fixes (not blocking)

* §4: the first lock left side is `O(p^.28)`; say so, or say "≤".
* §5.1/(13): add "reduced-coefficient form" and the `16gD` vs `64gD` remark (§2 above).
* §5.1: say that the application holds exactly where FALL §5 holds (ℓ sufficiently large), and that FALL's letter G
  (`=G₀a²`) is not (11)'s squarefree G.
* FALL (separate note; not HOP's duty): its "with quotient J/c" after "Reducing to coefficient g" should say that J/c
  belongs to coefficient 16g, and that the reduced quotient is 4J/c. This is a clarification, not an erratum.

## 5. Labels, scope, falsifiers, triage

* §4 "PROVED rel. CHARGE §3 + GRH inputs" is accurate. The GRH use is the Dirichlet count for the prime `n≡15 (32)`
  split for −p with B squarefree. §5 is elementary given the lock. §5.1 is conditional on FALL (R1).
* The F1–F4 screens for §§4–5 are correct and non-predictive: F1 fails at squares, as stated, and nothing is asserted
  at 131, 241, 4545, 409, 2521 or 3361.
* **Triage NULL** (agree). **STATUS delta: none** (agree). **FRONTIER:** at most a merge into an existing §6 line
  ("partial transfers at a fixed label are identity orbits; terminal tests unforced"). No new barrier.
