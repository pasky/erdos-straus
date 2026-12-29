# Hostile review: z129 FILL (`notes/z129/FILL.md` at `6086cd697`)

Reviewer: Claude Opus (cross-lab review of Astra work). Dependency read: RELAY §§2–7 at `397dfcfb6` as instructed. I
also compared it with the integrated RELAY on main (`611d23906`, blob `ae3f87a31`, after eleven audits).
Diff `1de590e94..6086cd697`: the lane adds only `notes/z129/FILL.md` (95 lines). There are no scripts or data. The other
files in that range are PIVOTS reviews and are not under review here.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical gap in the main deductions. All required fixes concern
labelling, pinning, scope and wording. **Triage: RECORD**, merged into the RELAY §1D row, not a separate row. This is not
a CLAIMED ES proof: the result is almost-all and inverse-log-power only, and the note scopes it correctly.

## 1. What was checked, line by line

### §2: the W-loss mean (2). This was the main focus.
The claim is that every loss in RELAY's (4)/(12), each a power of `log L ≍ V`, can be replaced by a power of `W=log V`,
given that all data are `≤U^{10}`. I traced every source of loss in RELAY §§2, 4, 6.2 and 7:

| RELAY loss | FILL treatment | check |
|---|---|---|
| a coprime to 6P (RELAY: `≫L/log L`) | `φ(6P)/6P ≫ 1/log log(6P) ≍ 1/W` since `P≤U^{10}`; inclusion–exclusion error `τ(6P)Z^{−.01}` | ✓ |
| `φ(a)/a` in the g sieve (the real V-loss, since a reaches `Z^.019`) | deterministic restriction `a/φ(a)≤W³`. Removed mass `≤W^{−3}Σ1/φ(a) ≪ L/W³`, against `≫L/W` retained; `Σ_{a≤Z}1/φ(a)≪L` via `n/φ(n)=Σ_{v|n}μ²(v)/φ(v)` | ✓ (hand-checked) |
| s₀ coprime to 6Pa | `≥W^{−4}`, dyads `≥Z^.001` against `τ(6Pa)=Z^{o(1)}` | ✓ |
| g squarefree, prime to a, class mod `Q≤s₀U^{O(1)}` | error `O(√Y τ(a))` per dyad. Relative error `Qτ(a)/√Y ≤ Z^{.002−.0055+o(1)}` | ✓ |
| r-side local fractions (`1−1/l`, `1−3/l`, `1−1/(l−1)`, one class at 3) | Mertens on primes dividing an integer `≤U^{O(1)}`. Below V this is `≫(log V)^{−3}`; there are `O(V/W)` prime factors above V, each costing `1−O(1/V)` | ✓ |
| upper bound `1/φ(4Gd)` (RELAY: `log L/(Gd)`) | `φ(mn)≥φ(m)φ(n)`, `4AD/φ(4AD)≪W`. Mean of `g/φ(g)` on a unit class mod Q is O(1): v-divisors `≤Z^.002` are coprime to Q, and larger ones are `Z^{−.002+o(1)}` pointwise | ✓ |
| `M/φ(M)` in RELAY §7 (`≪log U`) | `≪log log M ≪ W` | ✓ |

**The crux, unstated in the note.** `W^{O(1)}` with an *absolute* C holds only because every per-marked-prime loss has
the form `1−O(1/l)`. There is no constant-factor loss per prime of the form `2^{−ω(P)}`; with `ω(P)` up to `V/W`, such
a loss would cost `exp(−cV/W)`, which is not `W^{O(1)}`. I verified this in every bullet of RELAY §4, §6.1 (both regular
and singular w counts, `φ(n)…n` w-classes), §6.2 and §7. The only constant-factor losses occur once, at the primes 2 and
3. The note should say this explicitly (fix F7).

**BV and moment errors.** `L≥U/V²` makes polynomial-in-U multiplicities polynomial in L, so BV's `L^{−N}` absorbs
them. `q≤Z^{.04+o(1)}`. The four-s moment needs `s₀⁴≤Z^.008` against `g≥Z^.011`. Disjointness at r needs
`4Gd²≤Z^{.06+o(1)}<Z` and `s=ns₀≤U^{3/2}Z^.002<4Gd`. All ✓.

### §3: the moment, exceptions and ranges
* **First family**, `I=⌈V⌉`, `L=cU/I`. Then `Z^{O(I)}=H^{O(c)}`, so the transfer error is `H^{−.8}` for c small ✓.
* **Residue range.** With `R≤M²W/d₀` and `M≤U^{3/2}/V^{2+ε}` we get `b≫V^{1+2ε}d₀/W^{C'}` and
  `(IB′+I²)/b²≪V^{−2ε}W^{O(1)}`. Markov gives `exp(−εVW(1−o(1)))=O_N(U^{−N})` ✓. As a sanity check, Chernoff
  `exp(−cΛ)` gives the same threshold: Λ must exceed V to beat a polynomial union.
* **Valuation range.** `R=ADBJ≤D_*`: at each l it is `l^{e}≤l^{max(1,e)}` ✓. Then `b≫V^{1+ε}/W^C` ✓.
* **δ family.** With I fixed, the failure probability is `U^{−δI+o(1)}`, and I is chosen in terms of δ and A₀ ✓.
* **Discards.** `p≤Z^{100}=H^{100c/V}` is discarded. All small digits are units at the remaining primes ✓.
* **Where the V³ comes from.** It is a method limit: the transfer forces `L·I≲U`. The note does not claim the window is
  sharp, which is fine.

**The bound `R≤2M²/d₀·M/φ(M)`**, recomputed column by column from RELAY §7:
* no zeros: `l^{e+t+t′}=l^{2u−γ}`;
* two zeros: `l^{u+2t}/φ(l^t)=l^{2u−γ}/(1−1/l)`;
* all zeros: `l^u` for odd l, and `2^{u+1}` at 2 via `D=2`.

The l-part of d₀ is `l^γ`, so the bound holds ✓.

### §3: disjointness, fully hand-checked
* **The three slots lie in disjoint ranges.** `x<p/2`; `p≤y=p(m+1)/4<pZ^3` since `m≤U^{3/2}Z^{2.002}`;
  `z≈p²j/(4d)>pZ³`.
* **Equal x or equal y.** Equal x means equal k, which gives equal m, since `mk−p=4Gd²∈(0,k)`. Equal y means equal m,
  which gives equal k, since `4Gd²<m`. Two slots then fix the third.
* **Equal z.** `4z/p²=(j/d)(1+k/p)` and `0<(j/d)(k/p)≤(1+o(1))/(3Gd²)`, using `m≥3Gdj` ✓. If the values `j/d` differ,
  they are `≥1/(d₁d₂)` apart, whereas the error terms differ by `<1/(G_min d_min²)`. This needs `G_min>d_max/d_min`. The
  narrowing gives `Z^{.011}` against `U^{10}Z^{.009}` ✓.
* **Distinct hits are distinct triples.** At most one index succeeds per r, and r is the largest prime factor of m
  because `s<Z<r`. So distinct r give distinct m, and distinct m give distinct y ✓.
* **Novelty is modest.** x- and y-disjointness hold for *any* two triples of shape (5), so only z needs the narrowing.
  The useful consequence is the anti-blocking statement: fewer than `c·`(1) forbidden denominators chosen after seeing p
  cannot block a request.

### §4: upper comparisons
* **Exact liftable count.** I hand-verified the recursion:
  * there are l² smooth nonzero points mod l for a unit coefficient and `l²−1` for a nonunit one;
  * each lifts to `l^{2(u−1)}`;
  * the origin recurses with `w→lw`.

  This gives `N(unit,u)=l^{2u}+l^{2u−2}` and `N(nonunit,u)=l^{2u}`. The nonzero-lift subtlety is handled correctly: the
  cleared equation contains the line `y=z=0`, which the note avoids by solving linearly for z with a unit coefficient.
* **Numeric replay** (scratch `mktemp -d`, `uv`, `ulimit -v 2000000`, `timeout 85`). I sampled `x,y∈[1,l^N]`, solved for
  z over ℚ, kept l-integral z and reduced mod `l^u`. This yields a lower bound that grows with N.
  * The prediction is matched **exactly** at: `(l,u)=(2,1),(2,2),(2,3)` [N=8], `(3,1)`, `(3,2)` [N=6], `(5,1)`, `(7,1)`,
    for p=13 (and p=11 at the small cases).
  * The prediction is approached from below at `(5,2)`: 640/650 at N=4; and at `(2,4)`: 252/256 at N=9.
  * It was never exceeded.
* **ET-based upper sides.**
  * The ET Thm 1.1 prime sum `≪XU²V` and Markov give `f(p)≤U³V²` off `O(π(X)/V)` primes ✓.
  * The least missed modulus is then `≪U^{3/2}V` ✓.
  * For the valuation side: SCARCITY §2 gives `ω(x)=O(V)` in this notation (RELAY's `O(log V)` with `V_RELAY=U`). That
    yields `U³V³` incidences against `≫U³V⁴` candidate primes in `(U³V⁵,2U³V⁵]`, so the least missed height is `≪U³V⁵`
    ✓.

### Screens
* F1: `(−p/m)=(G/m)=1` by reciprocity from `m≡−1 (4G)`. I rechecked this for odd `q|G` and for `2|G`; it fails at
  squares ✓.
* F2–F4 ✓.

## 2. Required fixes

* **F1 (Label/§0 pin).** FILL depends on RELAY at `397dfcfb6`, but the audited text is the integrated `611d23906`.
  * The pieces FILL invokes were made explicit only after review: indices `(κ,i_l,w_l,…)` listed before sampling,
    disjointness at r across the K alternatives, activity and choice as functions of p mod T, and the local criterion.
  * Re-pin to `611d23906`. Equation numbers (5) and (8)–(12) are unchanged there, but RELAY's (2) is now (2R).
  * The `[RELAY](RELAY.md)` link is dead at FILL's own commit and is resolved by the merge.
* **F2 (§1, δ paragraph).**
  * State the δ family's exception bound explicitly, `O_{δ,A₀}(H/U^{A₀})`.
  * Replace "refines multiplicity, not the exception exponent of RELAY" with an explicit statement that these exceptions
    are **weaker** than RELAY's stretched-exponential.
  * Move the forbidden-denominator sentence to the first bullet, where it belongs (main family), and write "fewer than a
    small constant times (1)".
* **F3 (§0/§1 scope).** §0 says "the local supply in RELAY §§4–7", but §1 states only residues (§7) and valuations (§4).
  Either add a §6 mixed-height bullet, with `R=ADBJT²`, height `∏l^{max(1,e+2t)}≤U³/V^{4+ε}` and the same proof, or
  restrict §0 to §§4,5,7.
* **F4 (notation).** Add a symbols line covering these clashes:
  * W is `log V` here but `rad(Mh)` in RELAY §2;
  * V is `log U` here, `log X` in RELAY §4 and a dyad in RELAY §2;
  * C is both an absolute constant and the cofactor `x/(Gd)` (§3);
  * A₀ in the text versus A in the STATUS delta;
  * §4 redefines U and V on the dyad.
* **F5 (STATUS delta).** Add the label and pointer (PROVED rel. RELAY §§2–7 @611d23906, BV, BT, …; `notes/z129/FILL.md`
  §§1–4), "per H consecutive integers", and the fact that this exception rate is weaker than RELAY's. Add the
  prime-probability windows:
  * `U^{3/2}/V^{2+ε} ≤` least missed modulus `≪U^{3/2}V`;
  * `U³/V^{4+ε} ≤` least missed height `≪U³V⁵`.

  Merge all of this into the RELAY §1D row rather than adding a separate row.
* **F6 (§4).** State the conclusion "least missed valuation height `≪U³V⁵` in prime probability" explicitly. At present
  it is only implied.
* **F7 (§2).** Add one sentence saying that every per-marked-prime density loss is `1−O(1/l)`, so that no `c^{ω(P)}`
  factor arises, and that `a/φ(a)≤W³` is a deterministic index restriction fixed before sampling. The whole `W^{O(1)}`
  claim rests on this.

**Recommended, not required.**
* Cross-reference z129 PACK (main `66a562316`). With `L=cU`, PACK gets the stronger property of pairwise-disjoint prime
  supports outside {2,p} for unconstrained Type II counts. FILL's disjointness is weaker but compatible with local
  targets. Consolidate the two in one §1D row at export.
* Note that the `V^{3+ε}` gap to the upper side is a transfer-length limit, not a claimed truth.

## 3. Coverage and what was not checked

**Checked by hand:**
* every step of FILL §§1–4;
* the loss accounting against RELAY §§2, 4, 6.1–6.2 and 7 at `397dfcfb6`, and against the post-review diff to
  `611d23906` (clarifications only; nothing that invalidates FILL);
* the exception arithmetic;
* the disjointness inequalities;
* the liftable-count recursion;
* the ET/Markov and SCARCITY incidence counts.

**Replayed numerically:** the exact liftable count only, at the small `(l,u)` listed in §1.

**Not checked:**
* RELAY's own BV/four-s-moment error analysis. It is taken as audited; FILL changes only the scale, and I checked
  the scale-dependent inequalities.
* ET Thm 1.1 and SCARCITY §2 were not re-derived; the constants are as cited.
* Priority: I did no literature search. The note claims no priority.
* No numeric test of the asymptotic mean.
