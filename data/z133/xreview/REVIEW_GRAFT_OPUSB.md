# Hostile cross-lab review B: z133 GRAFT at `2bbeb2119` (Opus 5.5)

Object: `git show 2bbeb2119:notes/z133/GRAFT.md` (142 lines). In `git diff 64dabdfcc..2bbeb2119` the only GRAFT lane
file is that note: **there are no GRAFT scripts or data**. Inputs read at their pins: FUSE §§0–6 (`19796b5ad`; its
§§1–5 are textually unchanged from `4b83e9792`, the version Opus reviewed in `REVIEW_FUSE_OPUS.md`, ACCEPT-WITH-FIXES),
BACKBANK §10 incl. (13) (`66e4948df`), CHARGE §3 lock (2) (`64dabdfcc`). SEED §§7–8, SPLICE, CORREL §2.2, KIT §7.2 were
**not** re-read.

**Verdict: ACCEPT-WITH-FIXES.** There is no mathematical error in the main deductions of §§2–6. I checked every
identity in (1) and (3), the lock in §2, (4), the §4 covering argument and the §5 interleaving by hand, and replayed the
algebra exactly. The fixes concern scope wording in §0 and §6, one implicit definition in §3, and notation. **Triage
NULL is right. STATUS delta none is right.** Nothing here is a CLAIMED proof. ES is not asserted, and the note does not
suggest it.

## 1. §2 arithmetic (hand + replay)

* (1): with `A=4v`, `4Gv=m+y²`, so `4x=D_m(m+y²)=F+D_m y²`, giving `k=v+D_m y²` ✓. Also `mk=py²+4Gv²` ✓, and the lift
  `k | p+4G(D_m y)²` ✓. `k≡3 mod 4`: `m≡−y²≡−1 mod 16` and `p≡1 mod 8`. If `v≡4 mod 8` then `F≡5` and `D_m≡−F≡3 mod 8`;
  if `8|v` then `D_m≡7` ✓. `(y,v)=1` because `y²≡−m` is a unit mod A, so the gcd is `D_m`, the debt y and the credit
  `GD_m` ✓. `Y|G` from `m≡−y² mod Y` ✓. For the sizes: `D_m y²≤pL^{2C}e^{−t³}`, so `k<p` and `k=p^{1−o(1)}` ✓.
* **Lock** (Type I/II competitors with arbitrary `E₁`): I and II follow from `4x≡p` and `py²≡−4J₁ mod k` ✓. The
  vanishing of I gives `D_m y²=4vE₁d²u′²`, which is impossible because the left side is odd ✓. Range 1: `E₁d²≤(x/V)²`;
  size rules out I, and II·y² forces `E₁d²u′²y²=J₁`. That contradicts `ord_r J₁≤1` (r|y, squarefree m) ✓. Range 2:
  `xy²≡−J₁`; I·`E₁Vy²` gives a positive, small dividend ✓, and II gives `E₁V²y²=J₁u′²`. That forces `y|u′`, hence
  `u′=y` (the valuation `2e≤1+2ord u′`) ✓. **Minimality holds.**
* **Terminal (3)**: `4HD_m=p+k`, `dc²=v`, `mk=p+4Hv` and `Gu²=Hv` all hold ✓. `4gB|e` follows from `16gB²|m+1` ✓.
  `(c,j)=1` follows from the maximality of e, because `4gH=G₀j²e²` ✓. The CHARGE (2) hypotheses hold with `g=G₀`,
  `U=jdc`, `D=jd`, `W=c`, `R=Hv≤p^{o(1)}` ✓. **The case c=1** gives `j₀=1`, and `1/x+1/(pH)+1/(pGD_m)=4/p` ✓.
* **Opening**: `r_*x₀=p(r_*+1)/4+y²`, `k₀≡3 mod 4`, gcd one, and CHARGE (2) applies with `t=r_*`, `R=y²` ✓. The count
  of `r_*` uses `(−p/r)=−(r/p)` for `r≡3 mod 4`, with error `L⁴·L²` ✓.
* **Replay**: `uv`, `ulimit -v 2e6`, scratch `mktemp -d`, under 45 s, over primes `p≡1 mod 8` in `[10⁵,4·10⁵)` (first
  400), `g∈{1,2}`, `4g|b<200`, all squarefree `m|F`:
  * 9,173 instances of (1) satisfy every identity, `k≡3 mod 4`, the lift and the gcd claim;
  * 11,845 instances of (3) satisfy every identity, the lift, the gcd d and `(c,j)=1`;
  * 537 instances of `c=1` give exact ES triples (`Fraction`).

  The lock itself is asymptotic, so it was **not** brute-forced.

## 2. §3

* `A₀=16gB²` divides `A=b²/g=16gB²Z²` ✓, and `log A₀≤2(.00045J)+.0002J+O(1)≤.0012J` ✓.
* (4): even-subset projector; AM–GM gives `((1+.97)/2)^{J/2}=e^{−.00756J}` ✓. Summed over at most
  `exp(.0012J)` characters this is `o(1)` ✓.
* The exceptional ψ: `ψ(−Q₁)=ψ(−1)^{1−|Q₁|}∏ψ(−q)=1` for odd `|Q₁|` ✓. Its coefficient is nonnegative, or at most
  `2^{−J/2}` when the tag values are `±i` ✓.
* This uses only the FUSE §2 tag selection (conductors up to `exp(.006J)`) and the FUSE §3 first deletion, which has no
  multiplicity cutoff (I checked this in FUSE). So **the extreme-tier one-move claim is legitimately tier-free** ✓.
* The sign step (S) follows from FUSE §1's first assertion on an index-2 quotient of Γ ✓.
* For the extension to `t^100≤I_b<n`, I spot-checked FUSE §§3–5. The ambient deletions cost `O(M₀K^{−5})` and
  `M₀e^{−.0002J}`, against a supply of `≫M₀/l`, so they need only `I_b≤K`. The singleton Fourier inversion has no
  N-dependence. The claim is plausible, but it is an **adaptation asserted as "unchanged"**, not written out.

## 3. §4 (fixed fibres)

* The slot count `t^12·t^63·t^12=t^87≤t^100` ✓.
* `2jd≤t^12` and `log R=O_N(t^11)` ✓. `M≥2^{h−1}/(φ(A)φ(R/r))>U³` ✓.
* Collision Markov: `U/(Mt^60)+t^13log U/t^60=O(t^{−45})` ✓.
* The character test: diagonal `t^124/M`. Off the diagonal, BACKBANK (13) with orders at most `t^62` applies. It is a
  per-order sum (`O(√U a⁶t^30)` per order a), so cutting at `t^62<t^100` is legitimate. The ratios `a/b` have exponents
  in `{0,±1}` ✓, and V is chosen without r ✓.
* The Markov/union step is `O(t^18)/t^63·t^12=o(1)` ✓.
* Kneser:
  * index `>t^62` gives a lower bound of about `t³U/2>|G|` ✓;
  * index at most `t^62` gives `|S|≥|H|(1+t^63/2)>|G|` ✓.
* The CRT assembly across positions is correct: other positions' blocks are constant at r ✓.

## 4. §5 (log-interleaving)

* `log U^j≥10⁵(N+10⁴)t>3000t` and `log(2U)^j<3·10⁵(N+10⁴)t=Ct` ✓.
* `k_*<8L^{2008}` ✓. GRH with `q≫U` is still `U^{1/2}log²(qU|τ|)`, which gives `t^{−1000}` ✓.
* `E|mean|≤|μ|+d^{−1/2}` ✓.
* At high frequency, `L^{2020+3B₁}(C₁/t²)^j=L^{3N+2050−20(N+10⁴)(1−o(1))}` ✓. At principal low frequency,
  `O(jt^{−3})=o(1/j)` ✓.
* The tail cut uses the decay of `f̂` ✓.
* `P₀` is bounded, and the set `{P₀≥1/(10j)}` carries mass at least .93, hence has measure ≫1 ✓. That gives `≫L^{N+10}`
  points at separation 4δ ✓. Alternating colors makes adjacent elements coprime ✓.
* Also `d^j=L^{100(N+10⁴)}`, far more than `φ(k_*)/δ` ✓.
* **The length claim is correct as stated.**

## 5. Required fixes

1. **§0 Result / §1 (vacuity).** The exceptional set is an *absolute*, unquantified `o(1)` μ-mass, and it may contain
   the whole intermediate tier. The terminal's dominant loss is the FUSE §3 Markov deletion,
   `O(log W/J)=O(log log a/log a)`, which decays like a fifth-iterated logarithm of p. State that the
   intermediate-tier conclusion is non-vacuous only if that tier has larger μ-mass.
2. **§0 Result.** Add the qualifier `I_b≥t^100` to the "even without the sign hypothesis … one whole move" sentence.
3. **§0 Scope / §6 bullet 2 (direction of the terminal switch).** Say up front that (3) pays only when `m≡−1 mod 4v=b²/g`.
   This is quadratically stronger than FUSE §1's `m≡−1 mod b`, which already pays (confirmed by replay in
   REVIEW_FUSE_OPUS). Under that weaker hit alone, (3) gives only `c≈√(b/g)`. "Change the terminal coefficient" therefore
   moves *away from* payment. Its only gain is crediting R. Right now this appears only as an aside in §6.
4. **§0 / §6 (significance of length).** All debts lie in `(L^3000,L^C]` with `C>N`, so a chain of length `L^N` can never
   pigeonhole to a contradiction. Payment needs only a single level with debt one, and earlier credits are released.
   Say explicitly that the length is a method-internal property, not progress on ES.
5. **§3 Freezing.** Define the Q₁ fed into (4) as the padding times one fixed representative of each block fibre (an odd
   subset product). As written, (4) is stated for "Q₁" and then applied to the frozen product implicitly.
6. **§3 Sign step.** Mark the extension of FUSE §§3–5 to `t^100≤I_b<n` as an adaptation. Either give its two-line
   deletion accounting or downgrade that range's claim to "same proof, not rechecked". Also state the FUSE review status
   (reviewed at `4b83e9792`; §§1–5 are identical at `19796b5ad`).
7. **§2 lock.** Move "Hence V≥k/(2y²) or d≥k/(8J₁y²)" so that it is clearly derived from **both** I (nonzero) and II
   (positive).
8. **§5 Perron paragraph.** Replace it with the standard GRH statement
   `∑_{U<n≤2U}Λχ(n)n^{iτ}=1_{χ₀}∫s^{iτ}ds+O(√U log²(k_*U(2+|τ|)))`. "Height `U²(1+|τ|)`" and "log disk" are opaque.
9. **Notation.** Several symbols are overloaded, and with different meanings in the cited FUSE:
   * v and t;
   * R vs FUSE R (`=R₀`);
   * Z vs CUT's `Z=a`;
   * M (=|V|) vs FUSE `M=4b`;
   * E, E₁;
   * d (block size and gcd);
   * h;
   * j (block count, `G₀j²`, `j₀`);
   * B and B₁.

   Rename them. Also use φ(A) in the M bound of §4.

## 6. Not checked

* SEED §§7–8, the claim of being "distinct from SPLICE", and priority.
* The KIT §7.2 Hecke input and the internals of the BACKBANK (13) proof (used as stated).
* CORREL §2.2.
* The FUSE §2 tag selection and exceptional-class construction (taken from the reviewed FUSE).
* The F1–F4 screens beyond F1. F1 is valid: for `p=s²`, `−p` is a non-square at every `r≡3 mod 4`.
* No numeric test of the asymptotic lock, §4 or §5. These are infeasible at small sizes.
