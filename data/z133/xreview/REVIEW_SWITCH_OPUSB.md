# REVIEW — z133 SWITCH §§6–7 (shared CUSP debt), hostile cross-lab, Opus (B)

Target: `notes/z133/SWITCH.md` at `e3a0cbccf`, diff `1a72abb59..e3a0cbccf`. That diff is the new §0 "Separate result" and Label
lines plus §§6–7, all in one file. There are no scripts or data in the diff. Base input: `notes/z133/CUSP.md` at `7c57852c3`,
read in full. ISLAND (1) was checked against the current checkout.

**Verdict: ACCEPT-WITH-FIXES** (minor; label, notation and wording). No CLAIMED proof. No major flaw. Triage **NULL** agreed.
STATUS delta none.

## 1. Coverage

* **By hand, line by line:** the §0 additions; §6 table and both readings; the inert-prime exclusions; the local-profile
  paragraph; proof steps 1–4, including the position-count extension to modulus `4gr` and the `r|g` case; §7 (8), the
  size barrier and the c-variant; the `A`, `h` identities and gcds; the two-divisor remark.
* **Against CUSP `7c57852c3`:** (1)–(7) and the §3 good-b, rank and spacing usage, as invoked by §6. I did **not**
  independently audit CUSP (4)'s Kloosterman/Erdős–Turán proof or the FLIP/COVER inputs. §6 inherits them, as its label says.
* **Not reviewed:** SWITCH §§1–5 (commit `1a72abb59`). The only exception is a sanity check of the §2 digit estimate's
  exponent bookkeeping, which §6 step 1 uses. Its derivative sizes `hN^{−1+o(1)}` fall in `[N^−1.01,N^−.97]`; after
  differencing, `λ∈[N^−1.02,N^−.78]` and `Nλ^{1/2}+λ^{−1/2}` give `N^−.38` normalized. The saving after 18 Weyl steps is
  a tiny fixed power. This is consistent but was not checked in detail.
* **Numerical replay** (`uv`, `ulimit -v 1e6`, one process, <60 s, scratch `mktemp -d`). The script took 3 random primes
  `p∈(10⁶,10⁷)` in the six Mordell classes and all `k<1200, k≡3 mod 4`. It kept squarefree `g|x` with `1<g<k`, even
  roots `c` of `k|1+gc²` with `(z,x)=1`, `x` free of primes `<7`, and an inert `r|k`. This gave **69 triples**. All
  passed: both table readings with exact gcds (credit x / debt c; credit g / debt z); a brute-force check over all
  `u mod k` that Type II at coefficient g and Type I at x/g are both absent; `(ph+1)/4∈ℤ`; `hx=A+gz²`; `g|A`;
  `k(A/g)=x/g+pz²`; `(z,h)=(z,A)=(h,A)=1`; and both ES identities `4/p=1/x+1/(pA)+gz²/(xA)` and
  `4/p=1/x+1/(pxh)+gc²/(pxh)` in exact rationals. Every full-credit Type I lift at debt z or c was enumerated over
  `F|x`; there was 1 instance (p=7734409, k=19, g=13, c=4, F=59, d=32773, debt c), and it satisfies the c-variant of (8).
  Hand example: `1+13·4²=209=11·19`, `h=11`, `A=(11p+1)/4=21269625`. These are **small-k identity checks only**. They
  do not test the asymptotic supply.

## 2. Substance: main deductions

**Shared readings (§6 table).** Type I at `G=g, u=z`: `1+4gz²=1+gc²`, and `(z,x/g)=1` gives credit exactly g and debt z.
Type II is CUSP's reading. The inert exclusions are correct: `4gz²≡−1` and `4gu²≡−p` mod r would force p to be a QR mod r,
and the converse holds at `x/g` (g and c are units at r because `gc²≡−1`). The content is genuinely modest: "halving" is
the identity `1+4g(c/2)²=1+gc²`. The work lies in supplying even c with `(z,x)=1` and an inert prime, which the note
does not overstate.

**Step 1.**
* Sieving b and `V` off the primes `<L²⁰` costs `≍w^−2` by Mertens. The Bonferroni depth `~100w` against mass `O(log w)`
  is fine. The moduli are at most `L^{O(w)}=p^{o(1)}`.
* Since `x=bV`, this gives `(x,∏_{r<L²⁰}r)=1`, including `x` odd and `(b,(t+1)/4)=1`.
* The Cauchy step `S₁≫X/w², S₂≪X` gives `X/w⁴` ✓.
* The inert no-hit mass is `L^{−(1−η)/2+o(1)}` ✓. It needs **GRH** for `χ_p` on primes `≤exp(L^{1−η})`; without GRH,
  least-nonresidue bounds cannot exclude a band in which every prime splits. See Fix 1.
* All the deletions are of b and stay below `X/w⁴` ✓.

**Step 2.** The z-roots are `2⁻¹·`(c-roots). The CRT shift `[2z_r(k/r)⁻¹]_r/r` stays uniform nonzero under the uniform
`(k/r) mod r` model. The interval `(Y/2,Y]` has relative length `≥L^−γ/4`, and COVER at `L^−γ′`, `γ′>γ`, applies ✓.
The interval maps to `c∈(Y,2Y]`, which is even ✓.

**Step 3 (subcube).** A prime `r|x` with `r>R` has `r∤k`, because `r|k` would force `r|p` while `x<p`. With
orientations frozen off P, the roots in an interval shorter than k differ by `(k/P)j` with `|j|<P<R<r`. So each
subcube has at most one bad z per such r. The loss is `(log x/log R)·2^{ω(k)−n}=exp(w^.98)·2^{ω(k)−n}=o(2^{ω(k)−m})` ✓.
`P<R` follows from `ηw−w^.98−log n→∞` ✓. The supply of n exact `M₀`-factors follows from CUSP's block counts with
error `εhw` and `ρ′<(1−ε)(1−η)` ✓. This is consistent with `ρ<1` because `γ<log 2`.

**Step 4 (position-count extension).** This is the item the parent flagged.
* For `r∤g`: imposing `k≡−p mod 4gr` and `c≡0 mod r` in CUSP (4) is legitimate, because `(k,gr)=1` holds
  automatically.
* The modified (5): on the class mod `4gr`, χ is still fixed. Removing multiples of r from each hyperbola half changes
  the harmonic sums by `|S(y/r)|/r`. The square overlap is `Z/(4gr)+O(√Z)`. Together these give
  `≪YL^{o(1)}/(gr²)+O(X^.995)` ✓.
* For `r|g`, `∑_{r|g∈𝒢}1/g≤L^{1+o(1)}/r` ✓.
* Over `r≥L²⁰` the total is `YL^{−19+o(1)}`. There are `p^{o(1)}` pairs `(g,r)` because `R=p^{o(1)}`, so the errors
  total `X^{.995+o(1)}` ✓.
* The deletion is made on the ambient set (1). It is negligible against the linked lower bound `YL^{1−O(ε)}` ✓.
* The partition of the primes of x (`<L²⁰` / `𝓜` / `>R`) is complete ✓.

**Local profiles.** `z≡0 ↔ c≡0` and `z²+4pf≡0 ↔ c²+16pf≡0` ✓. A common hit with `gc²≡−1` forces `r|1−16pfg≠0`.
That gives `O(L)` exceptions, within CUSP §4's `O(L²)` hypothesis ✓. The mean for the second class uses
`(−pf/·)`, which is nonprincipal (ramified at p) ✓.

**§7 (8).** Full credit means `u=dz` with `Fd=x`. Then `1+4xdz²≡1+pdz²`. Combined with `4gz²≡−1`, this gives
`k|pd−4g`. Route (2) gives `k|p²−16Fg` ✓. The c-variant uses `(4,1)` ✓. Both dividends are nonzero (p is odd and
`p∤4g`), and they have `p^{o(1)}` divisors. With `X^{1−δ+o(1)}` pairs `(F or d,g)` and at most `2^{ω(k)}` values of c,
the exceptional set is `X^{1−δ+o(1)}` ✓.

**§7 second denominators.** These match ISLAND (1): for I, `c_ISL=A/g` and `pFac=pA`; for II, `c_ISL=h` and
`pFac=pxh` ✓. Since `(z,h)=1`, `(z,A)=(z,hx)=1` ✓. The "cannot credit" conclusion follows almost by definition,
because credit `Fa` divides the retained slot's cofactor. It is correct but shallow. `4/p−1/(pA)=h/A` holds, with
`(h,A)=1` because `4A−ph=1` ✓.

## 3. Required fixes (all minor)

1. **§0 Label (§§6–7):** name **Dirichlet GRH for `χ_p`** explicitly. It is needed for the new inert-band mass in §6.1,
   and the extended (5) also uses the GRH `L(1,χ)`-type bound. "Classical prime estimates as above" is ambiguous here.
2. **§6, local-profile paragraph vs. proof:** the tolerance ε (in "`εw`", with δ=δ(ε)) collides with the construction ε
   of steps 2–4. Rename one of them, and state the order of choice: tolerance first, then construction `ε` small enough
   that `O(ε)<δ`.
3. **§0 "Separate result":** "no **transfer** can credit even one prime…" overreaches the body. §7 says "next lift" and
   ends "not a prohibition on arbitrary transfers". Say "no next lift (I or II) retaining x, pA or pxh in that slot".
4. **§7, last paragraph:**
   * state the two-divisor criterion with `(r,s)=1`, or point to ISLAND's proof of it;
   * the "tied divisor" is undefined in this note, so add a pointer (ISLAND/LAST).
5. **§6 step 1 (optional):** say that the subinterval `X<b<1.5X` and the fractional-part arc are covered by the §2
   digit estimate. On a progression in b, the joint V-class and arc is one arc of length `.02/m` in `p/(4bm) mod 1`.
   The note swaps CUSP's FLIP §2.1 input for this one.

## 4. Labels, scope and triage

* The label "PROVED relative to CUSP §§1–4 at `7c57852c3` (not an independent audit)" is accurate. CUSP itself is
  **Review: none**, so §6 must not be quoted as reviewed beyond this pass, and a CUSP refutation propagates to §6.
* The F1–F4 screens carry over: the inert prime needs p non-square, and the note makes no 4545/131/241 or
  restricted-family predictions.
* **Triage NULL agreed.** At most, §7's retained-slot coprimality could merge into ISLAND's existing FRONTIER §6 line
  (same root cause: retained denominator coprime to the debt). No STATUS row.
