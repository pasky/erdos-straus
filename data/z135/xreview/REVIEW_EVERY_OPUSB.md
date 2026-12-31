# REVIEW_EVERY_OPUSB — independent hostile review of z135 EVERY (second audit)

Reviewer: Claude Opus (Pi side agent z135-reveryb), cross-lab review of Astra work.
Object: `notes/z135/EVERY.md` at `f82b9d467` (only file of that commit). Compared with `notes/z135/MESHES.md` at `64ecc5467`
for §2, and with `notes/z128/SCARCITY.md` §§1–2 for the second-moment input.

**Verdict: ACCEPT-WITH-FIXES.** The fixes concern exposition and form. I found no mathematical error in §§2–5. The theorem
statement matches what is proved, and the label is right, provided that MESHES A (which is itself only "Review: none" at
`64ecc5467`) survives its own audit. No CLAIMED proof of ES; scope is honest.

## 1. Coverage

Checked by hand, line by line:
* §1/§3 table (3): derivation of both types from scratch (cancellation `(4x−p,x)=1`, resp. `p|4x−1`, `(4x−1,x)=1`; `x=abd`,
  `D=cd`, `a+b=ce`; pairwise coprimality of a,b,c; `p∤c,d` in II via `x≤p/2`, `a+b≤x+1<p`; `p∤x` in I since
  `4x−1≡−1` otherwise). No solution has p in all three or none (F3).
* II2 identity `me=p+4a²d`, `m=4acd−1≤8abd`, unit; identities (4) `ek=4da²+1`, `bk=pa+c`, `p/4<acd≤p/2+1/(2e)`;
  I1 at `4ad`, I4 at `4ab`, II1 at `4ab` as unit atoms.
* §2 in full against MESHES §§2–3: random pins, the pinned-envelope expectation, the large range, all exponent margins
  (`ρ−κ>s₁` from `c₀,d₀>κ`; `s₁<1−κ` from `κ<1/4`, `λ<1/3`; `ρ<1` from `c₀<1/4`, `d₀<1/3`).
* §3: SCARCITY Cauchy step, every slot deduction in II and I, small-K root count, and the Rankin estimate including the
  `O(√L)` discriminant loss against `L^{1−κ}`, where `1−κ>3/4>1/2`.
* §4 in full: determinant and positivity, Gauss reduction (`2|w|≤α≤β ⇒ d≤αβ≤4d/3`, form `≥½(αx²+βy²)`), count of
  Q, box bounds and `U₂V₁≍A√d`, unit status of e mod dq, congruence (7), class count, lifting `rl−st=1` to period `H=nm`,
  the n-point count, the zero mode, the g-partition into Kloosterman sums, the Weil–Estermann gcd at n, interval
  coefficients, the r-summation, and the final aggregation into (6) and then into the exceptional set.
* §5 in full (the exponent-one argument, II via II1, I via `ak=c` or I4 plus the d-progression count).

Replayed (scratch `mktemp -d`, `uv`, one process, under 40 s): a brute-force enumeration of all solutions of `4/p` at
p ∈ {409, 1009, 1201, 1249, 1321, 1489, 1609, 2521, 3361}, 159 triples. For each triple it recomputes a,b,c,d,e from
the actual denominators and asserts: no `p²` factor; table (3) (the reduced slots are exactly `{abd,acd,bcd}`); the II2
identity; identity (4) and the acd window; `det[[e,2ad],[2ad,dk]]=d`; `2ad≡2dce (mod db)` (so (7) holds); and
`(k,cd)=1`, k odd. Everything passed.

Not checked: MESHES §§1–3 internals (the safe path, the local lemma, ordered squares, clean-scale transfer; audited
separately), BYPASS, z78 atom tables beyond the identities above, and the EXTREME §1 second-moment proof behind SCARCITY.
No numerics on the asymptotics.

## 2. Substance: main deductions and stress points

**Normalizations (§2).** y in the theorem is `exp((log 2X)^κ)`, which is at least `exp((log p)^κ)`. So "not y-smooth"
gives a prime above `exp((log p)^κ)`, as stated. We have `y<F≤f`, since f lies in the dyad starting at
`F=exp(L^{a₀})` and `a₀>κ`. Hence all `m<f` are already small MESHES atoms, as claimed. Rankin at `θ=1/log y` gives
(2) with `log F/log y≍L^{a₀−κ}`. The II2 multiplicity is at most `τ(m+1)²`, all classes are units, and the Cauchy step
halves the exponent. All of this is correct.

**Pin averaging.** `E[∏_{r|m} r]≤(1+ω(m)·2F·O(log F)/F)(1+…)≪L^C` by independence. MESHES (3) is a deterministic
function of m, uniform over the lists. So exchanging the pin expectation with the path expectation is legitimate even
though the small lists depend on (f,g). Correct.

**Stress point 1, the pinned hits themselves (exposition gap, not an error).** The theorem would be *false* if f+1 or g+1
were y-smooth:
* The f-pin is the II2 hit `a=2, c=3, d=(f+1)/24`. Its slot acd is `(f+1)/4`.
* The ★ at g is a Type II solution `a=2, b=v=(p+2)/g, c=1, d=(g+1)/8` (since `p=4·2·v·d−(2+v)`). Its II2 period
  `4acd−1` is exactly g, and its slot acd is `(g+1)/4`. Both pinned atoms are identically true on the fibre (residues
  `−2/3 mod f` and `−2 mod g` check).

The proof does exclude this case. If f+1 were y-smooth, the probe at `m=f` would carry pinned weight `β≥1`. Its
contribution `Pr(f+1 smooth)·β` is part of the expectation, so "select f,g with this bound up to a constant" forces f+1
and g+1 to be non-y-smooth. The sentence "a probe identically true … not tacitly permitted" alludes to this, but the two
concrete hits are never named. This is the single most likely place for a reader to suspect a contradiction.
**Fix F1** below.

**§3 slot deductions.**
* SCARCITY is applied with C=10. In fact only `x≤p` is ever used (abd in II, acd and possibly cd in I).
* II: `(bd)²≥abd` and `abd>p/4` give `bd>Z`. The II2 at the smaller p-multiple has `m≤8abd<4p`.
* I: `cd|acd≤p` gives `c,d≤Z`, so `a≥p/(4Z)` and b is smooth with `b≥a>Z`. That is enough for (5).
* Small K: `kq≤2KX^{2ξ}≤A`. The conditions `(c,q)=(k,cd)=1` and k odd give `Δ≠0`. The root bound is the one in MESHES §6.

All correct.

**§4 (the new counting).** I re-derived every step and agree:
* `e·dk−4a²d²=d`; Q has at most `√d τ(d)^C L^C` choices (roots of `w²≡−d mod α` are at most `2^{ω(α)}√gcd(d,α)`);
  `U₂V₁≍√(EK)=A√d`; all four bounds are at most `X^{.51}`, using `K>AX^{−.01}`, `dA≪X` and `d≤Z`.
* `(e,d)=1` by `ek=4da²+1`, and `(e,b)=1` by `ce=a+b`, `(a,b)=1`.
* (7) is `2d(a−ce)=−2db≡0 (mod dq)`.
* The class count is at most m²: for unimodular u mod m the solutions v of det ≡ 1 form `{v₀+λu}`, and λ is unique
  because `uᵀQu≡e` is a unit. One only needs classes with `uᵀQu` a unit; see F4.
* The lift to `H=nm`: `st≡rl₀−1 (H)` together with the classes mod m is equivalent to `rl−st=1`, `l≡l₀ (m)`. B is
  `≡−1 (mod n)`, so s is a unit at n and T is unique mod n, giving at most n points.
* The zero mode is `U₂V₁/(nm²)`. Over `r≡r₀ (m)`, `n>X^{.35}>m`, this sums to `U₂V₁L/m³`; this is exactly why the
  small-r split is needed.
* Nonzero modes:
  * The filters shift frequencies by multiples of n.
  * The partition by `g=gcd(s,H)`: g divides B, hence is prime to n, hence divides m.
  * The t-lifts force `g|j`, leaving g times `S(i, (j/g)(B/g); H/g)`.
  * At primes of n, the gcd in Estermann is at most `m·gcd(i,j,n)`, since g and B are units there.
  * The case where a shifted frequency becomes `(0,0)` is covered, because `gcd(0,0,c)=c` makes the Estermann bound
    trivially true.

  I get the sharper `τ^C m^{3/2}√H√gcd`; the stated `m³` is generous.
* `Σ√gcd(i,n)/i≪τ(n)log H`. The r-sum is at most `X^{o(1)}m^{3.5}(U₁^{1.5}+X^{.51}U₁^{.5})≤X^{.767+o(1)}`. With
  `m≤X^{3ξ}` and at most `X^{4ξ}` choices of (c,d,q), the error stays below `X^{.93}`.
* The main term `A L^Cτ(d)^C/q`, summed over smooth `q≥Z`, gives the `exp(−ξL^{1−κ})` saving.

Minor rigor point: the zero mode uses `(2V₁+1)(2U₂+1)` and not `V₁U₂`. In the large-r range, `s,t≠0` (otherwise
`|r|=1`), so this is harmless. See F3.

**§5.**
* `r|abd,acd,bcd` together with pairwise coprimality gives `r|d`.
* The p-free slot ≤p (abd in II, acd in I) has its r-free part y-smooth, hence at most Z. The square exclusion forces
  exponent 1, using `r^{⌊n/2⌋}≥r^{n/3}`. The SCARCITY cost is `X^{.875+o(1)}`.
* II: ab is y-smooth and at most Z, which is excluded by II1 at `4ab`.
* I, `r|b`: `r|ak−c` with `|ak−c|≪Z³<r`, so `ak=c` and `a=1`, `k=c`. Then `bc=p+c` forces `c|p`, impossible since
  `3≤c≤Z`.
* I, `r∤b`: b is smooth, and I4 at `4ab` forces `4ab>100X`, so `k≪Z²`. The progression `kq|4ca²d+c−ka` has
  coefficient gcd at most 4, because `(k,ac)=1` (from `k|4da²+1` and `(k,cd)=1`) and `(q,ac)=1`.

All correct.

**Falsifiers/screens.** F1–F4 are present and appropriate. The result is about constructed, selected primes only (F4).
Nothing is claimed at 409/2521/3361, and the replay above is consistent at those primes only in the trivial sense of the
identities.

## 3. Form, labels, scope

* The label "PROVED relative to MESHES §§1–3 … at `64ecc5467`" is acceptable as a relative label. But MESHES has
  "Review: none" there, so STATUS promotion must be gated on MESHES A's acceptance as well as on this note's reviews.
* The Scope paragraph is accurate. It says "Necessary cost in ordinary denominators" at selected inputs, and "No bound on
  how many other primes work / no claim the same prime is shared". Good.
* Triage: RECORD candidate is defensible as a strengthening of the existing joint period/height row. Its content is
  closer to a broad method barrier ("a universal construction must expose a large prime in every slot"). Either way it
  belongs as one clause in the existing row, never as a new §1 row; the proposed STATUS delta does this correctly.
* Notation: §2 reuses `a₀,c₀,d₀` for MESHES's exponents, while MESHES §2 uses `a₀=2, c₀=3, d₀=(f+1)/24` for the
  f-pin's II2 data. Also, "(3) in MESHES §2" sits next to EVERY's own (3).

## 4. Required fixes (by location)

* **F1 (§2, end of pin paragraph).** State explicitly that the selection forces f+1 and g+1 to be non-y-smooth. Name the
  two pinned II2 hits: at `m=f` (`a=2, c=3, d=(f+1)/24`), and at `m=g`, where the ★ is the Type II triple
  `a=2, c=1, d=(g+1)/8`. Without these the theorem would contradict its own first bullet.
* **F2 (§5).** "On the smallest slot x" is wrong as worded: in II, abd need not be the smallest. Replace with "on the
  p-free slot ≤p (abd in II, acd in I)". Also replace "impossible since `3≤k<p`" by "since `3≤k=c≤Z`". The bound `k<p`
  is not shown in general (`k≤p+2/e`), though it is irrelevant here.
* **F3 (§4, one class).** Add one clause: for `|r|>1` both s and t are nonzero, so `V₁,U₂≥1` may be assumed and the
  `+1` terms in the zero mode are absorbed.
* **F4 (§4, class count).** Say that only classes with `uᵀQu` a unit mod m are counted. For other u, (7) does not
  determine λ.
* **F5 (§0/§2, form).** Rename the exponents (for example `a₁,c₁,d₁`) to avoid the collision with MESHES's II2 data, and
  write "MESHES (3)" explicitly. In the STATUS delta add "at the selected primes of that row" and "rel. MESHES A".
* **F6 (§0 Review/Label).** Record that promotion depends on MESHES A's acceptance.

Optional: replace `m³` by `m^{3/2}` in the Kloosterman display, and note that only `x≤p` is used from SCARCITY.

## 5. Triage recommendation

Clause-level RECORD addition to the joint period/height row (or a BARRIER-BROAD reading). It is gated on: F1–F6; a
second independent cross-lab review (this is the second Opus audit); and MESHES A's review. ES remains open; nothing
here is a CLAIMED proof.
