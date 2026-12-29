# Hostile review E of z128 REMAINDER at 0dc963882 (Opus 5.5; author Astra)

Scope of this review: the new material of `d4f97ec32..0dc963882`, namely the §0 "Extension" paragraph and all of §5
(§§5, 5.1, 5.2, 5.3). The diff contains only `notes/z128/REMAINDER.md`; it has no scripts or data. §§1–4 already have
three Opus reviews at d4f97ec32 (`REVIEW_REMAINDER_OPUS{,B,C}.md` on sibling branches). Here §§1–4 are used only as the
donor for the §5 Application, and I re-checked only the facts that §5 uses.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §5. The theorem (6)–(7) holds as stated relative to the
listed inputs, at careful-sketch level. So do the §5.2 state algebra, the identity (8) and the §5.3 label avoidance. The
fixes concern scope and framing; one of them, the §5.3 compactness wording, contradicts the commit headline.
**No CLAIMED proof of ES. No major flaw.** Triage for §5: **partial move / METHOD-level positive construction**. It goes
on a WAVES line only, with no STATUS or FRONTIER delta, as the author proposes.

## 1. What §5 actually proves (restated, verified)

The inputs are a prime `p≡1 (8)`, an odd prime q with `(q/p)=−1`, an arbitrary `A≥1` and `Q=qA≤p^{2/5−η}`, with Q large
in terms of η (ineffectively, by Siegel). The theorem then gives `≥Q^{1/2+η−o(1)}` values `K≡−p mod 4Q` with
`K≤Y=Q^{3/2+η}`. Each such K is squarefree and rough, and every one of its prime factors splits for `−q`. Every such K
gives a Type I state with `G=q`:

* `u=AU`, where U is a root of `4qA²U²≡−1 (K)` with `U<K/2`;
* `t=(1+4qu²)/K`, `j=⌊C/U⌋`, `v=jt−u`, `e=A(C mod U)`.

I re-derived the following by hand:

* `4q(uv+te)=t·4qAC−4qu²=(p+K)t−(Kt−1)=pt+1`.
* `L_u=4q(ju+e)−p=4QC−p=K`. ✓
* `t≡3 (4)`, because `K≡3 (4)` and the numerator is `≡1 (4)`.
* `Kt≡1 (mod Q)`, hence `(K,Q)=(t,Q)=1`. ✓
* `jt>2u` holds iff `p≥K+4qu`, and `4qu<2QK≤2Q^{5/2+η}≤2p^{1−2.1η−η²}`. ✓
* `j≥1`, because `C/U≥p^{2.1η}/O(1)`. ✓
* `e<u<AY/2`. ✓

The only unpaid test on this lift is `U|C`, which is equivalent to `u|x′/q`. The note says so.

## 2. §5.1 checked line by line

**Classes and discriminant.**
* The forms have discriminant `−4q`. For `q≡3 (4)` this includes the conductor-2 order, where `h(−4q)` is `h(−q)` or
  `3h(−q)`. That is still `q^{1/2±o(1)}`, so it does no harm.
* Primitivity excludes the case where B and C are both even (it would force a odd, so the content would be 2). Hence an
  odd diagonal entry m always exists, which is what the 2-adic diagonalization needs.
* For an odd m prime to q with `(−q/m)=1`, Jacobi reciprocity gives `(m/q)=1` if `q≡3 (4)` and `(m/q)=(−1/m)` if
  `q≡1 (4)`. Also `(−p/q)=−(−1/q)`, using `(p/q)=(q/p)=−1`. So all classes are compatible for `q≡3 (4)`, and exactly
  the genus with `m≡3 (4)` is compatible for `q≡1 (4)`.
* 2-adically, `⟨m,qm⟩` represents every unit if `q≡3 (4)`, and exactly the units `≡m (4)` if `q≡1 (4)`.
* So the note's compatibility claim is correct, including at `2^j` for j≥3, where it matters when A is even.
* Replay: enumerating reduced forms for nonresidues `q<200` at `p=10^15+241` gives "all compatible" for every `q≡3 (4)`
  and about half for `q≡1 (4)`. My enumeration double-counts boundary forms, so the halves are approximate.

**Affine set-up.**
* `F(w+Bz)=F(w)+2q wᵀz+q zᵀBz`, because `MB=qI`. This gives `H`, `K=q(z+θ₀)ᵀB(z+θ₀)`, and `K≡−p (4Q) ⟺ H≡0 (4A)`.
* `L²=Y/(1000q‖M‖)`, so `L=A^{3/4}Q^{η/2+o(1)}`, and the main term per class is
  `L²/N≍Y/(4Q q^{1/2+o(1)})`. Multiplying by `q^{1/2−o(1)}` classes gives `(Y/Q)Q^{−o(1)}`. ✓
* At `A=1` one needs `q^{η−2ξ}≫1000` for `L≥1`. This is part of "Q sufficiently large in terms of η", and it is why ξ
  must be chosen first. It is implicit; see fix 5.

**Local Fourier bound (9).** The author checks this in prose. I replayed it numerically: with `fourier.py` in the
scratch directory I computed the exact 2D DFT of the indicator of `{z mod n: H(z)≡0}`. I used every compatible reduced
form for every nonresidue `q<60` at four primes `p≡1 (8)` near `10^6`. The quantity reported is the maximum over h of
`|V̂(h)|/(n^{1/2}(n,h₁,h₂)^{1/2})`.

| local modulus | range tested | max ratio |
|---|---|---|
| `2^j` | 2≤j≤11 | 2.83 for j≤4, then rising to 3.9999 at j=11, so bounded by 4 with no growth in j. This is better than the `(j+1)` in the text. |
| `q^j` | `3^j≤3^6`, `5^4`, `7^3`, `q²` for q≤43 | ≤1.0000 exactly. This matches the stationary-phase constant 1. |
| odd `l^j`, l∤2q (LIULIFT case) | `3^6`, `5^4`, `7^3` | ≤2.0000, the Estermann constant |

The densities `|V|/n` were 1 or 2 at 2 and exactly 1 at q, in line with "`|V|=NQ^{o(1)}`, both bounds". No set was
empty.

The prose for the 2-adic case also checks out:
* Half-period translation kills odd lowered frequencies for `J≥2`.
* The Gauss-sum factor depends on the variable only mod 8.
* A shift by multiples of `2^{J−3}` keeps the Kloosterman argument odd when `J≥4`.
* The valuation sum `Σ_{2^i|h}2^{(j+i)/2}` gives `2^{j/2}(2^j,h)^{1/2}` times `O(j+1)`.

The prose for the q-adic case also checks out:
* `w∉Im(B mod q)`, because `F(Bθ)=q·θᵀBθ`, while `F(w)` is a unit.
* In diagonal coordinates the y-coefficient is a unit, so `H_y` is a unit.
* y is a unique Hensel function of x.
* If `q|s` there is no critical class; otherwise there is exactly one nondegenerate critical class.
* Lowering by `q^i` gives `q^{(j+i)/2}`.

**Error ranges.**
* Per residue pair mod j, the nonzero-frequency mass satisfies
  `Σ_{f|N}f^{1/2}·[log²/f²+(L′+1)log/(Nf)]≤(1+L/N)log²·τ(N)`. With `|V̂|≤N^{1/2}Q^{o(1)}(N,h)^{1/2}`, this is the
  stated `O(N^{1/2}(1+L/N)Q^{o(1)})`.
* The zero-mode floor error is `(L′+1)|V|/N²≪(1+L/N)Q^{o(1)}`. ✓
* Ratios against the main term `L²/N=A^{1/2}Q^{η+o(1)}`: `N^{3/2}/L²=Q^{−η+o(1)}` and `N^{1/2}/L=A^{−1/4}Q^{−η/2+o(1)}`. ✓
* The note correctly allows `L>N` when A is small. LIULIFT had `L<A`; this is the right generalization.
* Level `D=Q^{η/10}`: the summed remainders are `D^{2+o(1)}·E≤main·Q^{−η/2+η/5+o(1)}`, a power saving. The text leaves
  this implicit (fix 6).
* The sieve has dimension ≤2 because `σ(l)≤2/l`, with sifting limit `Q^{c_η}`, `c_η` small in terms of η. ✓
* Multiplicity over all classes is `≤6·Σ_{g²|K}2^{ω(K/g²)+1}=Q^{o(1)}`. ✓
* Squares: `O(Y/Q^{1+c_η}+Y^{1/3})` and `O(Q^{o(1)}(Y^{1/3}+Y^{2/3}/Q))`, against `Y/Q=Q^{1/2+η}`. Both save a power. ✓
* A squarefree value has a primitive vector, so no prime factor is inert. ✓

**Nothing in §5.1 needs the primes of A to be large.** LIULIFT §10 needed that, but only for its `(A,C)=1` and
rough-a clauses, which §5 drops. Small primes l of A only contribute bounded local factors `1±1/l`, with product
`(log log Q)^{O(1)}`. The theorem does not need `p≡1 (8)`; `p≡1 (4)` would do. The restriction is harmless.

## 3. §5.2, (8), Application and §5.3

* **(8)** is the exact identity `p=4Guv+(4Ge−1)k`, divided by `4Q`. ✓
* **Application to (1).**
  * `θ(2a+θ+.03)=0.398346<.399<.3995=2/5−.0005`. ✓
  * ℓ large forces `p≡1 (8)` and ℓ odd, and `ℓ|k=ℓs`. ✓
  * `G≤ℓ^{θ+η+δ}≤ℓ^{θ+ε}`. ✓
* **BANK §8.**
  * The large-ℓ branch has `k=qh`, where q is a prime with `(q/p)=−1` (LEAST §2 (1)). ✓
  * In the small-ℓ branch, ℓ is odd because `p≡1 (8)`. ✓
  * `2θ+3ε+ε/(10H₀)<.334<.34`, and multiples up to `2p^{.34}` stay below `p^{2/5−η}`. ✓
* **§5.3.**
  * K: only `O_{B,τ,η}(1)` primes of R exceed `Q^{c_η}`. ✓
  * t: as a quadratic in i, the leading coefficient `4qA²K²` is a unit off `2qAK`, and the numerator is `≡1` at primes
    of qA, so at most two classes of i are excluded per prime. The density is `≥3^{−ω(R)}`, against an
    inclusion–exclusion error of `3^{ω(R)}`. Hence `i≤9^{ω(R)}=p^{o(1)}`. ✓
  * `L_v=K−8qju+4qj²t` (re-derived). Its constant term K is a unit, so at most two roots in j per prime. ✓
  * `e<(h+1)u` and `p>K+4q(h+1)u`, by the same `2.1η` margin. ✓
* **End-to-end replay.** `e2e.py` and `e2e2.py`, exact integers, sympy factorisation; all in-code assertions passed:
  * Setup: p is `10^15+241`, `10^15+12345⁺` or `3·10^14⁺`, with ⁺ meaning the next prime `≡1 (8)`. The pairs `(q,A)`
    were `(3,2^12)`, `(3,3^5)`, `(13,2·3³·5·7·11)`, `(397,2³·101)`, `(19,1)`, and `q≈4·10⁴` with `A=1` (both residues
    of q mod 4).
  * Method: I enumerated every C in (6) and kept K squarefree and split. I built the state and asserted the Type I
    identity, `L_u=K`, the `L_v` formula, `t≡3 (4)`, `u<v`, `e<u`, `U<K/2`, `u<AY/2`, `Kt≡1 (Q)`, `Q|x′` and `A|u,e`.
  * Yield: 13/30, 5/8, 88/147, 35/161, 1/1 and 12–22/55 of all C.
  * Donor runs: 6 genuine compact Type II donors `(k,G,u,e)` with `3|k`. I checked (8) in exact rationals, then ran
    §5.3 with `R=k·L_u·L_v`. The resulting t, K and `L_v` were all coprime to R. 7–33 of 11–83 C survived, with
    `i,h` tiny.

## 4. Critique: scope and framing (where a reader could be misled)

1. **In every stated application the move is upward, not a descent.** With donor (1), the old cost is `e<u≤ℓ^{a+ε}` and
   the old unpaid test is `U|Y` with `U≤ℓ^{a+ε}`. The receiving state has cost up to `AQ^{3/2+η}/2`, which is about
   `ℓ^{(2a+θ)(5/2)−1}≈ℓ^{5.5}`, and a new unpaid test `U′|C` with `U′` up to `Q^{3/2+η}`. Replay: donor
   `(k,G,u,e)=(87,34,4,3)` produced receiving remainders up to `1.6·10⁹`. Paying the donor's T in x′ is achieved by any
   `K≡−p (4Q)`; that part is trivial. The content is compactness at split rough K in a short interval. §5.2 says that it
   "does not iterate", but §0 ("fully installed", "moves entire kGu prices") does not say that the price is bought with
   a much larger unpaid test.
2. **§5.3 is not compact.** It gives `e<(h+1)u` and `U>K/2` in general, with nonminimal lifts. It also needs `Q≥p^τ` and
   `R≤p^B`. §0 says only "with subpower slack". The commit headline "compact Type I with all old labels avoided" is
   wrong for the label-avoiding variant.
3. **Effectivity.** §§1–3 are effective. §5 is ineffective through Siegel, and "Q sufficiently large" depends on η only
   and is uniform in p. §0 states "ineffective"; keep that next to every reuse.
4. **Novelty.** This is a generalization of LIULIFT Theorem G and REMDESC §17: arbitrary A including 2- and q-powers, no
   d-part, plus compactification. Its A-exponent `5/2+η` beats §17's 3 only for `A≫q^{η/(1/2−η)}`, roughly. The note
   says "Compare", not "improves", which is correct.
5. **Screens.** The F1–F4 table covers §§1–4 only. §5 also passes all four screens (no mark, no 8/n claim, no
   composite or restricted conclusion), but the table does not say so.

## 5. Required fixes (by location)

1. **§0 Extension.** Add: "In the applications to (1) and BANK §8 the receiving cost `≍AQ^{3/2+η}` far exceeds the
   donor's, so this is a lateral move that buys `Q|x′` and `A|u,e` at a much larger unpaid test `U|C`; it is not a
   descent." Replace "fully installed" with "`Q|x′`, with A dividing u and e of a compact Type I state".
2. **§0 Extension and §5.3 heading.** State that §5.3 states are **not compact** (`e<(h+1)u`, `h≤p^{o(1)}`, nonminimal
   lifts) and that §5.3 assumes `Q≥p^τ` and `R≤p^B`. Note in WAVES that the commit headline overstates this.
3. **§0 Review line.** Replace "none" with the review files once they are collected.
4. **§0 screen table.** Add one line: "§5: no mark, no 8/n, no composite or restricted-family claim; screens unchanged."
5. **§5 Theorem.** Write "Q sufficiently large in terms of η (ineffective), uniformly in p". For `A=1`, mention that this
   includes `L≥1`, i.e. `q^{η−2ξ}≫1`.
6. **§5.1 sieve sentence.** Make the level explicit: `D=Q^{η/10}`, with total remainder `D^{2+o(1)}E`, which saves
   `Q^{−3η/10}`.
7. **§5.1 2-adic bullet (optional).** Note that primitivity guarantees an odd diagonal entry. The numerics show the
   `(j+1)` factor is really `O(1)`, but this is harmless.
8. **§5 dependency labels.** REMDESC §17 and LIULIFT §10 are internally reviewed only, by Opus and at sketch level. Say
   "rel. (internal) REMDESC §17, LIULIFT §§10.1–2".

## 6. Coverage and what was not checked

* **Checked by hand:** all algebra in §§5, 5.2 and 5.3; identity (8); the genus and 2-adic compatibility; the q-adic
  rank-one reduction; the error bookkeeping in §5.1; the exponent arithmetic in the Application and BANK; the multiplicity
  and squarefree cutoffs.
* **Checked numerically:** see §2 and §3. The scratch scripts in `/tmp/rev_rem_fAgU` (fourier.py, genus.py, e2e.py,
  e2e2.py) are not committed. Each run took under 2 min, under 4 GB of virtual memory and one process.
* **Not checked:**
  * Siegel, Weil–Estermann and the fundamental lemma themselves, beyond the numerical constants;
  * the sieve constants;
  * a fresh audit of REMDESC §17 or LIULIFT §10.1–2;
  * the `<4p⁵` label bound from REMDESC §2 (any polynomial bound suffices);
  * the asymptotic count `Q^{1/2+η−o(1)}` itself (only small-Q yields were observed);
  * §§1–4 beyond the facts used here (covered by reviews A–C);
  * a literature or priority search.
