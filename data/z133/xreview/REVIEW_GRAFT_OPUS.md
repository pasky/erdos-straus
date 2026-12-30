# Hostile cross-lab review: z133 GRAFT (`2bbeb2119:notes/z133/GRAFT.md`)

Reviewer: Claude Opus (z133-rgraft side agent), reviewing work by Astra. The scope is the lane note only: commit
`2bbeb2119` adds just `notes/z133/GRAFT.md`, and the range `64dabdfcc..2bbeb2119` has no GRAFT script or data. Sources read:
FUSE §§0–5 at `19796b5ad`, CHARGE §3 at `64dabdfcc`, BACKBANK §10 at `66e4948df`, SEED §7 at `81b574fcf`, and the verdict
lines of the seven BACKBANK Opus reviews.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§1–3. That covers every identity, the three locks
(middle, terminal, opening), the extreme-tier endpoint shrink `c|Z` and the tag congruence (4). §§4–5 hold up at the level I
checked. All required fixes concern labels, scope and exposition.

This is **not** a CLAIMED proof of ES. Triage **NULL** is confirmed, and so is "STATUS delta: none". The long chain does
nothing for payment: whether ES holds at a level is decided only by the terminal congruence (see S1).

## 1. What I checked by hand (line by line)

**Setup (§1).**
* `v=b²/(4g)=4g D⁴E² z²`, so `4|v`. `A=4v=16gB²Z²`, so `16|A`, and `A₀=16gB²` divides A.
* `4gF=b²+4pg`, so Pq divides F. `(F,v)=(p,v)=1` because `p>v`, and F is odd.
* Every allowed p is `≡1 mod 8`.
* `log(D²E)≈4.04·10⁵ a log a ≤ .00045J`. So `log A₀ ≤ .0009J+.0002J+O(1) ≤ .0012J`.
* `log(D²E)/log n ≍ log a → ∞`, which is the "every fixed power of n" claim. `log(D²E)=O(J)=o(log X)`, so there is no
  power saving on X, as stated.

**Middle move (1).** I verified every claim:
* `4Gv=m+y²` gives `k=v+D_m y²`.
* `mk=py²+4Gv²`.
* `4GD_m·k = p+k+4Gu²` gives the lift congruence.
* `(u,x/G)=D_m(y,v)=D_m`, using that y is odd and coprime to the odd primes of A (since `m|F`).
* `k≡3 mod 4`: here `y²≡1 mod 8`, `m≡7 mod 8` and `D_m≡3 mod 4`, for either value of `v mod 8`.
* `k<p` and `k=p^{1−o(1)}`, because `m≥exp(t³)≫y²` and `m≤exp(t^100)`.
* An earlier debt Y is funded: `Y | m+y²` and `(Y,A)=1` give `Y|G`.

**Middle lock.** The lock is correct, with one exposition fix (F1 below).
* I is the `T=1` congruence multiplied by `Vy²`, using `xy²≡−J₁ (mod k)`, which follows from `py²≡−4J₁` and `p≡4x`. II is
  the `T=p` congruence divided by the unit `E₁d`, using `(k,x)=1`.
* I cannot be zero: it would force odd = even.
* For II, the range dichotomy is never derived in the note. It holds trivially because `V+du′²>0`.
* First range: I is excluded by size, and II gives `E₁d²u′²y²=J₁=Gv²`. That is impossible because y>1, `(y,v)=1` and
  `ord_r G≤1` at the primes of y (m is squarefree).
* Second range: I has a positive dividend below k. II gives `E₁V²y²=J₁u′²`, and the valuation bound then gives `y|u′`, so
  `u′=y`.

**Terminal switch (3).**
* `16gB²|m+1` gives `(4gB)²|4gH`, so `4gB|e` and `c|Z`.
* `4g|e²` and `d|H` hold.
* `4HD_m=p+v+D_m`, `dc²=v`, `mk=p+4Hv` and `Gu²=Hv` all hold.
* `k≡3 mod 4`.
* The gcd is d because `(b,D_m)=1`. The credit H is divisible by odd Y.
* The maximal e is unique, since the admissible set is closed under lcm prime by prime. `(c,j)=1` because otherwise `er`
  works: `4gH=Ge²`.
* For `G₀=G/j²`, `x/G₀=j²dD_m` and the gcd is `jd`, so the debt is c.
* CHARGE §3 (2) applies with `R=Hv`, `U=ju`, `D=jd`, `W=c` and `t=m`. Both of its inequalities hold, since every quantity
  except k is `p^{o(1)}`.
* When `c=1`, `j₀=1` and `4/p=1/(HD_m)+1/(pH)+1/(pGD_m)` holds identically, with `G=H/v`.

**Opening.**
* `r_*≡3 mod 4` gives `k₀≡3 mod 4`.
* `r_*x₀=p(r_*+1)/4+y²` gives `(y,x₀)=1` when `(y,(r_*+1)/4)=1`.
* CHARGE (2) holds with `R=y²`, `W=y` and `x₀/k₀≈r_*/4`.
* Counting `r_*` needs GRH for `(r/p)` on primes up to `L⁸`, with error `O(L⁶)`; the note says the same.
* The F1 falsifier works: if p were an odd square, `(−p/r)=−1` for every `r≡3 mod 4`.

**Tag congruence (4).**
* All even tag products and all `−Q₁` (`|Q₁|` odd, `q≡7 mod 8`) lie in the mod-8 kernel H₈.
* The even-subset projector is `½[∏(1+χ(r))/2+∏(1−χ(r))/2]`. The note drops the ½, which is harmless. The AM–GM bound with
  `.985^{J/2}=e^{−.00756J}` is right. At most `exp(.0012J)` characters times `2e^{−.0075J}` is `o(1)` against the principal
  ½.
* Exceptional ψ: `ψ(−Q₁)=∏ψ(−q)=1` for odd `|Q₁|`. The coefficient is nonnegative when ψ is real. If ψ is not real, then
  `ψ(r)=±i` uniformly, because `ψ²` factors through 8 and every `r≡3 mod 8`, so the coefficient is `≤2^{−J/2}`.
* The conductor is at most `A₀≤e^{.0012J}`, inside FUSE §2's tested range `e^{.006J}`. The tags are fixed independently of
  b, so (4) indeed needs no multiplicity cutoff: only FUSE §3's first deletion on z₀, which FUSE also proves without a
  cutoff.

**Sign step.**
* The separation argument is correct: a functional that vanishes on the span of even-tag sign vectors gives an
  order-two quotient of FUSE's Γ (`mod 4b`) in which `−qT` never hits the identity. This contradicts FUSE §1, first
  bullet, with S={q}.
* Hensel at the odd primes and `≡1 mod 8` at 2 then give a square modulo the whole A.
* The extension to `t^100≤I_b<n` holds. FUSE's §3 ambient deletions and §5's Markov step cost `o(1)` on `{I_b≤K}` only
  through `ΣI_b≫M₀/l` and `I_b≤K`. The first-bullet Fourier inversion with a fixed S never uses N. This is still an
  adaptation and should be labelled as one (F3).

**§4 covering.**
* Fibre sizes: `2^{t^12}/exp(O(t^11))>U³`. The independence logic holds: W is fixed mod A, V mod R/r without r, and the
  other positions' blocks are constant mod r.
* Collision bound: log differences are `O(t^13)` and the dyad prime count is `U/log U`. Markov gives `U/(Mt^60)+O(t^−46)`.
* The character test matches the shape of BACKBANK (13): exponents ±1 on h=t^12 primes larger than every order, order
  cutoff `t^62≤J₀=t^100`, unsifted law, and per-order bounds summed. Seven Opus reviews accepted BACKBANK §10 with
  form-only fixes.
* Kneser: if the stabilizer index exceeds `t^62`, then `(t^63/2)(U/t^60)(1−o(1))>2U`, a contradiction. For index
  `2≤i≤t^62`, each good block meets at least two cosets, which gives `(s+1)|H|>i|H|`. Slot count: `O(t^87)≤I_b`.

**§5 interleaving.**
* `j·10⁴ log t≈10⁵(N+10⁴)t` lies between `3000t` and `C t`.
* `k_*≤L^2020`.
* Nonprincipal characters and principal ones at `|τ|≥t²` cost `(2t^−5)^j` and `(C₁/t²)^j` respectively, i.e.
  `exp(−≥20(N+10⁴)t)`. That beats the `L^{2020+3B₁}` characters × frequencies.
* Low principal frequencies: telescoping gives `O(jt^−3)`, and `j²t^−3→0`.
* Tail: k≥103 suffices.
* P₀ is bounded with support length `j log 2`. So `{P₀≥1/(10j)}` has measure at least `.93/C`, and packing gives
  `≫L^{N+10}` windows.
* Alternating colours gives coprime adjacent y, and the disjoint windows give strict order.

**§6 assembly.**
* Logic of the dichotomy bullet: if `n≤I_b≤K`, then (S) and hence the chain follow. So "no chain and no diffuse outcome"
  leaves `I_b>K` with ¬(S) on `1−o(1)`. This is correct.
* Remark that `m≡−1 mod b` suffices at FUSE's level `k=F/m`: correct. `b|p+F/m ⟺ m≡−1 mod b`, using `b|v`.
* Tiny-root and same-F subtraction remarks: correct.

## 2. Replay (`/tmp/graftrev.o23pss`, `uv` + sympy, `ulimit -v 2e6`, under 1 s per run)

I ran a toy instance with B=1 and a small b:
* p a random prime of about `10^14–10^15` in the allowed classes mod 840;
* `b∈{4,12,8,20,24}` for the middle and opening runs, and `b∈{60,36,120,84,72}` for the terminal run;
* m a squarefree divisor of F up to 5000, with `m>y²` imposed so that `k<p`. Without that condition `k<p` fails, which
  confirms that the height range is needed.

At every constructed level I asserted every identity of (1), (3) and the opening. I then brute-forced the **unrestricted**
minimum over all `G|x`, `d|x/G`, both `T∈{1,p}` and every `h` below the claimed debt. Results:
* 8 middle levels with y≤59: the minimum is exactly y.
* 13 terminal levels: 6 with c=1, where the ES triple was verified exactly, and 7 with c∈{3,9,21}, where the minimum is
  exactly c.
* 12 opening levels: the minimum is exactly y.
* No failures.

The toy sizes do satisfy the explicit lock inequalities (`m⁵v²y²≪p`, CHARGE (2)). These checks test only the elementary
§2 arithmetic; they do not test asymptotic or GRH-dependent steps.

## 3. Not checked

* The internals of FUSE §2: Gram selection, Hoeffding, and launch (4)/(5).
* FUSE (8) and its KIT §7.2 Hecke estimates.
* The proof of BACKBANK (13), where I relied on its reviews.
* The CORREL §2.2 GRH/Perron details behind `μχ=1[χ₀]ν+O(t^−1000)`.
* The SPLICE §§1–3 distinction claim. SEED §7 was read only for the `h=4g, v=B²` comparison, which is accurate.
* Screens F2–F4: not replayed.
* FUSE itself has **no recorded review** at `2bbeb2119`: there is no `REVIEW_FUSE*` file.

## 4. Required fixes (by location)

* **F1 (§2, middle lock).**
  * Say that I is the `T=1` congruence multiplied by `Vy²` (using `xy²≡−J₁`), and that II is the `T=p` one.
  * Say that the range dichotomy for II follows from `V+du′²>0`. As written, "Hence" derives it only from I.
  * The "multiplied by V" phrasing is misleading as it stands.
* **F2 (§0 Label).**
  * "§§1–3 arithmetic is elementary relative to CHARGE" is too broad. Only §2 is elementary.
  * §3's (4) needs FUSE §2's GRH tag selection.
  * The sign step needs FUSE §§3–5, including the KIT §7.2 Hecke input.
  * The one-move claim of §1(1) also needs §4, i.e. BACKBANK (13) with Dedekind ERH, Kummer and Hecke, plus Dirichlet GRH
    for `r_*`.
  * "The small-factor terminal test alone needs only its §2 and the first deletion" should state that it covers only the
    `A₀` congruence, not the whole terminal move.
* **F3 (§3, sign step for `t^100≤I_b<n`).**
  * Label this as GRAFT's own adaptation of FUSE.
  * Cite where each ingredient comes from: FUSE §3's ambient deletions and §5's Markov step fit the budget using only
    `I_b≤K` and `ΣI_b≫M₀/l`; the first FUSE bullet with fixed S never uses N.
* **F4 (§0 Review/Label).** Record that FUSE, which carries the source law, tiers, (S) and z₀, is itself unreviewed. Until
  it is reviewed, GRAFT's CONDITIONAL label rests on an unreviewed note.

## 5. Recommended

* **S1 (§0 Result, significance).** Say explicitly that the `L^N` chain plays no role in payment. The terminal receiver
  accepts any smooth y, and the outcome is decided by a single congruence: `m≡−1 mod 4v` here, or `mod b` at FUSE's level.
  The note's own `Z=X^{1−o(1)}` remark shows that the endpoint `c|Z` is far from 1. Put this in §0 so that "long whole
  descent" is not read as progress.
* **S2 (§3, (4)).** Restore the ½ in the projector. Add that ψ enters only if `f | lcm(8,A₀)`.
* **S3 (notation).**
  * These letters collide with FUSE: `t` (FUSE `t=b/4g`), `v` (FUSE `v`=the part of z above W), `Q`, `M`, `W`, `F`, `A`,
    `R`.
  * These letters are overloaded within GRAFT: `d` (gcd vs block size), `h`, `j` (block count vs square part vs `j₀`), `V`
    (cofactor vs subfibre), `r` (tags vs draws).
  * Rename locally.
* **S4 (§1, item 1).** Note that `I_b≥t^100` is automatic on both `I_b≥n` and the extreme tier, since `n≫t^100`.

Triage: **NULL**. STATUS delta: none. No CLAIMED proof, and no major flaw.
