# Hostile cross-lab re-review: z134 STITCH after director repair — Opus B

Object: `notes/z134/STITCH.md` at `70cea7db9`, the only file changed in `a8b8e583f..70cea7db9`. No scripts or data were committed.
Prior review: [Opus A](REVIEW_STITCH_OPUS.md) at `35c92c42c`, verdict HOLD. Reviewer: Claude Opus (other lab than the Astra author). This is an internal review, not a referee report.

## Verdict: **ACCEPT-WITH-FIXES** (all fixes are form or scope; none touches a deduction)

Triage: **BARRIER-SCOPED**, as proposed. STATUS delta: none. Nothing here is a CLAIMED proof, there is no ES conclusion, and there is no master-file impact.

### Changed verdicts by section (A → B)

| item | A at `a8b8e583f` | B at `70cea7db9` |
|---|---|---|
| §1: (1), exhaustiveness at z=1, `q∣1+4Fi²Z`, F1 sign | ACCEPT | ACCEPT (unchanged; positivity now stated) |
| §1: product sentence (A's F6) | wrong as worded | **ACCEPT** (`V₁V₂∣M ⇒ V₁V₂∣H` is correct) |
| §2 statement II | ACCEPT with F5 | **ACCEPT** |
| §2 statement I | REJECT (missing `{q,1/L}`) | **ACCEPT**: branch added, ranges restricted |
| §2 corollary `(B₁,B₂)>1`, II | PROVED, F5 owed | **ACCEPT** (the ℓ∣z case is now handled) |
| §2 corollary, I | conditional on the a>0 gap | **ACCEPT** in the two stated ranges |
| §2 exact exits | ACCEPT | **ACCEPT** (the new `{q,1/L}` exit and A's family are replayed) |
| §2 proof II | ACCEPT | ACCEPT (re-derived) |
| §2 proof I, a<0 | ACCEPT once the branch is added | **ACCEPT** |
| §2 proof I, a>0, `K=0` | HOLD (gap) | **ACCEPT**: range 1 by A's fix (ii), range 2 by the new b-divisibility |
| §2 proof I, (9)–(10) and (4) | ACCEPT | ACCEPT (re-derived) |
| §3 application | not on disk | **ACCEPT-WITH-FIXES**: the math is correct, §0 should quantify the loss |
| §0 Label/Scope | unsupported reliance | **ACCEPT**: §4 and its CHARGE/GRH reliance are gone, PAIR is for comparison only |

## A. Re-audit of A's objections

* **F1 (missing `{q,1/L}`).** Fixed in the §2 I bullet. §0's "only at one of the explicit joins" now matches. The corollary gives the right reason the branch fails when `(B₁,B₂)>1`: a reduced `1/L` has numerator one. The a<0 proof gives exactly this branch (`Aᵢ=BᵢL` with lowest terms forces `Bᵢ=1`, `Aᵢ=L`). ✓
* **F2 (`K=0`).**
  * Range 1 adopts A's fix (ii), with `≤` in place of `<`. That is still fine, because `g=γ−ε/2` gives `3g+2σ+4δ ≤ 1−1.5ε`.
  * Range 2 is new; see §B below.
  * The false parenthetical "`4Fbq≪J/C`" and the dangling "detail below" are deleted. ✓
* **F3 (§§3–4 absent).** §4 and its examples are dropped, together with CHARGE §3, Dirichlet and GRH. §3 is written. The label is now purely elementary. ✓
* **F4 (positivity, `.10` floor).** Both are stated. ✓
* **F5 (ℓ∣z in II).** The note now writes: `ℓ∣q`, so `ℓ∤z` (by `qj=b+iZ` and `(b,z)=1`), so `ℓ∣4Fi` or `ℓ∣4Fb`, which contradicts `(q,X)=1` with q odd. I re-derived the `4Fb²/Z` case through valuations: `v_ℓ(t)≥1` and `v_ℓ(q)≥1` give `v_ℓ(4Fb²/Z)≥1`, and `ℓ∤Z` then gives `ℓ∣Fb`. ✓ The wording is compressed but complete.
* **F6.** Fixed. ✓
* **F7 (definitions, Exact Type I lemma).** Partly done:
  * The `{q,1/L}` exit states that Type I at q is `qL=1+4Fi²` with `4Fi∣p+q`.
  * §3 defines c and Vᵢ.
  * "payment", "lift", "credit" and "retained slot" are still undefined beyond (1). See fix 4.

## B. Line-by-line check of the new material

### B1. Type I: (6), (7), the a<0 case, the a>0 bound
* (6) re-derived:
  * `q(4Fij−1)=p(1+4Fi²Z)` gives `4Fij=pL+1`;
  * `q(iZ+j)=b+iZ(p+q)=b(1+4Fi²Z)` gives `iZ+j=bL`;
  * `4Fb²(1+4Fi²Z)=4Fb²+Z(4Fib)²` gives the third identity.
* (7) re-derived:
  * `PT=4MC`;
  * `RT≡PT≡Cb (mod p)`, so a is an integer;
  * `aP=Cb(RL−Dp−S)`.
* a<0:
  * `Cb(Dp+S) ≥ P ≥ p(Dp+S)` (positive shifts), so `Cb≥p` and `Fi<C/2`.
  * `Hᵢ ≥ H/(A_jp+B_j) ≥ p^{1−g}`.
  * The exponent is `2sᵢ+3g+2δ ≤ .10+.50+.40−1.5ε`. ✓
* (8) and the formula for `KP` re-derived by expansion. ✓
* The bound `4DFbqa < J(1+q/p)² < 4J` gives `b < J/(DFqa)`, hence both `b/a ≤ J/q` and `b ≪ J`.
* The K terms:
  * `J(q+S/D)/p ≤ J²/p + J p^{.2}/p`;
  * `DCEq/p ≤ CbJ/(ap)` via `Eq=b·4Fbq`;
  * the remaining terms are smaller.
  * This matches the note's `|K|≪p^{o(1)}J(q+p^.20+Cb/a)/p`. A's missing factor C is now present. ✓

### B2. Range 1 (`3γ+2σ+4δ≤1`)
`CJb/a ≤ CJ² ≤ p^{3g+2σ+4δ+o(1)} ≤ p^{1−1.5ε+o(1)}`. The first two terms use `J² ≤ p^{2g+2σ+4δ} ≤ p^{1−ε}`. ✓

### B3. Range 2 (`s₁=s₂=.15`, `δ=0`, `γ≤.18`), the director repair
This range is genuinely outside range 1: `3γ+2σ+4δ=1.14`. It satisfies the base constraint, `γ+σ+2δ=.48`. The repair has three steps:

1. **q equals a shift.** Then that shift has `A=1, B=q`, so `R/q=B_other≤p^{.15+o(1)}`. Hence `b/a ≤ J/q = C·B_other·Z ≤ p^{.33+o(1)}`. ✓
2. **Otherwise: the b-divisibility.**
   * `b ∣ aP` by (7), since `C(RL−Dp−S)` is an integer.
   * `b ∣ p+q` because `4Fib=p+q`, so `p≡−q (mod b)`.
   * Hence `P ≡ (B₁−A₁q)(B₂−A₂q) (mod b)` and `b ∣ aΠ` with `Π=(A₁q−B₁)(A₂q−B₂)≠0`.
   * As `a>0`, this gives `b ≤ a|Π|`, so `b/a ≤ p^{o(1)}(q+p^{.15})²`. ✓
3. **Splitting at q = p^{.16}.**
   * At `q≤p^{.16}` the bound is `≤p^{.32+o(1)}`.
   * At `q>p^{.16}`, `b/a≤J/q≤p^{.48−.16+o(1)}=p^{.32+o(1)}`. ✓

   Hence `CJb/a ≤ p^{.18+.48+.33+o(1)} = p^{.99+o(1)} = o(p)`. The first K terms are `J²/p ≤ p^{−.04}`. So `|K|<1` and **K=0**. ✓

After K=0, in range 2:
* The (10) exponent is `2g+2σ+4δ ≤ .96 < 1`.
* The `q≤p^{.2}` case gives `σ+.4 < 1`.
* The a<0 case gives `.84 < 1`.
* Type II's `s+3g+6δ` is `.69`. ✓

### B4. (9), (10) and (4)
Re-derived (9) from `K=0`. The (10) numerator factors as `(Dq−S)(Dq²−Sq+R)`. ✓ Substituting gives:
* `q=s+t ⇒ 4Fb²=Zst`;
* `q=s ⇒ 4Fb²=Zt(s−t)`.

Both rows of (4) are exact. ✓

### B5. The Type I corollary
* L-branch: `ℓ∣R,S` gives `ℓ∣Dp`, which is impossible because `ℓ∤Aᵢ` and `ℓ≤p^{.2}`.
* Rows of (4): clearing `A₂²` (resp. D) gives `ℓ∣q` and `ℓ∣4Fb²`. This contradicts `(q,X)=1`. ✓

### B6. Exact exits
* The `{q,1/L}` test: `4Fi(b+pi) = p+q+4Fpi² ≡ p·qL ≡ 0 (mod q)`. ✓
* The L-test (already checked by A): `qj=b+pi` holds identically, and `q≡−p≡3 (4)`. With `j>i`, `q<p`. (`i=j` would force `L∣2`, which is impossible for `L≡3 (4)`.) ✓

### B7. §3, the application
Checked against PAIR §5 (5) at `70cea7db9`:
* `nV=p+dc²` with `n=4bs−1=p^{.05+o(1)}`;
* `Y<c<2Y`, `Y=p^{.05}L^{−.001}`, so `1<c≤p^{.05+o(1)}`;
* `d=B/e≤bs≤p^{.05+o(1)}` and **positive**;
* `(V,c)=1` is listed in PAIR §5;
* the credit is `bs=B` and the first denominator is `x=BV`, so `V=x/credit` is the uncredited factor. ✓

The deduction:
* With `Aᵢ=1` and `Bᵢ=dᵢc² ≤ p^{.15+o(1)}`, z=1 at the payment, `δ=0`, `σ=.30` and `γ=.18`, the hypotheses of II and of I-range-2 hold.
* `c²∣(B₁,B₂)` with `c>1` gives `H≤p^{1.82+o(1)}` for both types.
* `(V₁,V₂) ∣ (d₁−d₂)c²`, and `(Vᵢ,c)=1` reduces this to `d₁−d₂`. Since `d₁≠d₂` and `Vᵢ≥p^{.95−o(1)}`, `lcm(V₁,V₂) ≥ p^{1.85−o(1)}`.
* The parts of `Vᵢ` present lie in the p-free part of the denominator lcm, which divides M. Their lcm divides `(P,M)=H`; here `p∤Vᵢ`, since `p∤dᵢc²`.
* The missing factor is therefore `≥p^{.03−o(1)}`. ✓

The direction is right: the lcm of the denominators divides `pM`, so bounding H bounds what can be present. Nothing is assumed about supply, consistent with the label.

**The bound is not vacuous.** In Type I, M is about `bpL`, which can far exceed p². In Type II, `M<p²/4`. So `H≥p^{1.85}` is a priori possible in both rows.

### B8. Non-asymptotic sanity replay
One process in a `mktemp -d` scratch directory, with uv, `ulimit -v 1e6`, `timeout 45`, finishing in a few seconds.
* **Type I solutions.** I took every z=1 Type I solution for all `p≡1 (4)` with `100<p<3000`, over all direct q and all factorizations `X=F·i·b`. For each I drew up to three random positive shifts (`A≤4`, `B≤40`, about 30% with shift `=q`).
* **11,111 configurations checked**, all exactly. They satisfy:
  * (6);
  * a integral and (7);
  * (8);
  * the `KP` identity;
  * the new **`b ∣ aΠ`**.
* **A's family.** `P=32M` and `qj=b+pi` hold at p=1000037, 1000213 and 1000357, all `≡5 (8)`.

## C. Stress points considered and found sound
* **Is K an integer?** Yes: `K=4DFbqa−CRZ`.
* **Is the `b∣aΠ` bound used only where `Π≠0`?** Yes: the case where q equals a shift is split off first.
* **Does `b/a≤J/q` need `a≥1`?** Yes, and it holds in the a>0 case.
* **Is "upper exponents only" consistent with the range-2 equalities `s₁=s₂=.15`?** Yes: only `Bᵢ≤p^{.15+o(1)}` is used.
* **Does the II proof need range restrictions?** No. Its tight inequality `s+3g+6δ ≤ 1.4−2σ−1.5ε` is strict through ε.
* **Is the uniformity of "sufficiently large p" acceptable?** Yes. The threshold depends on the fixed exponents and on the o(1) functions. In §3 these are explicit `L`-powers.
* **Could the shifts coincide in §3?** No: `d₁≠d₂` is required explicitly. PAIR's "different e" alone would not give this, because `d=B/e`, and the note says so.

## D. Required fixes (by location; all director-implementable, none blocking a deduction)
1. **§0 Result.** "even allowing a power-sized loss" is unquantified. State the loss: the present part of the joint lcm is `≤p^{1.82+o(1)}` against `lcm(V₁,V₂)≥p^{1.85−o(1)}`, so the payment loses `≥p^{.03−o(1)}`. Also state "at z=1 (an ordinary ES triple), `d₁≠d₂`, sizes as in §3", and say the result is pointwise.
2. **§0 F2 row.** "`4F b²=st`" should read "`4F b²=Z st`", or else say "at z=1".
3. **§2 I hypotheses.** Say that range 2 is chosen for §3, and that the b-divisibility step uses `a>0` and `Π≠0`, i.e. q not a shift. Both are implicit now.
4. **§1 form (A's F7, residual).** Give one-line definitions of, or precise pointers for, "payment", "lift of debt z", "credit" and "retained slot". Currently they rely on CHARGE, HUB and ROUTE.
5. **§0 Scope.** The `[COMPANION](COMPANION.md)` link is absent at `70cea7db9`; it exists on another z134 branch (`ed93d6340`). It resolves only on integration, so check this at export.
6. **§0 Review.** Record this review once it lands.

## E. Coverage
**Checked:**
* All of `70cea7db9:notes/z134/STITCH.md` by hand, line by line, and the full diff from `a8b8e583f`.
* Every exponent inequality in both Type I ranges and in II.
* (6)–(10), the corollaries, the exits, §3 against PAIR §5 (5).
* The replay in B8.

**Not checked:**
* The z>1 lift semantics, i.e. the integrality of `Fbj/Z` and `pFbj/Z` and the "numerators at general z" sentence. §3 does not use them.
* The exhaustiveness of (1) beyond A's p<400 brute force; I re-read A's argument only.
* HUB §5 or PAIR §5 inputs beyond the displayed sizes in PAIR (5), and the supply of pairs with `d₁≠d₂` (which the note does not claim).
* Whether `K≠0` configurations exist asymptotically outside the two ranges.
* Priority.
