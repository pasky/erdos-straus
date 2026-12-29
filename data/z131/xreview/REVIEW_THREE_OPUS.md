# Hostile cross-lab review: z131 THREE at `4691c6d4f` (Opus 5.5, of Astra work)

Reviewer: Claude Opus (Pi side agent `z131-rthree`). Object: `git show 4691c6d4f:notes/z131/THREE.md` (48 lines). The
diff `a0563abc2..4691c6d4f` contains no THREE scripts or data; the review covers the note and its interfaces. Internal
review only, not refereed.

**Verdict: ACCEPT-WITH-FIXES**, as a **CONDITIONAL** assembly note. **Triage NULL for STATUS** agreed; STATUS delta none.
There is **no CLAIMED proof** of ES or of anything near it, and no major flaw. So I sent no alert. Every arrow of the
chain MESH → MANY/INTERSECT (1) → REACH (A) → REACH (5) → SIDESTEP/INTERSECT (9) → REACH (B) → COVER/CHARGE matches its
source at the cited pins. The fixes concern pins and review provenance, a missing input (REGISTER §2), an ambiguous
"two marked estimates", broken sibling links on main, and precision of a few statements. None changes the conclusion.

## 0. What was read

* THREE at `4691c6d4f`, in full and line by line.
* **First half, in full:** MESH `dd56f954c` §§0–5; MANY `889501821` §§0–6; INTERSECT `22980de09` §§0–3, plus
  `git diff 23d29bcd8 22980de09`; REACH `8db1013c0` §§0–3, plus the diff from `454061169` (§§1–3 unchanged).
* **Second half, at interface level:** INTERSECT §6 statement (9) and its corollary, with §§7–10 skimmed but not audited;
  SIDESTEP `c8f7eced4` §§0–7, plus the diff from its reviewed pin `4a6e06976`; REGISTER `bb6b9af85` §§0–4.
* **Context:** WIDE `eab23f878` §0 only.
* **Later edits:** the diffs of the pins against the current branch tips: MESH `03718f530`, MANY `a39a06ba3`, REACH
  `e19625138`. INTERSECT and SIDESTEP are at their tips.
* **Reviews:** the verdict and fix lines of the upstream Opus reviews. These are MESH A,B; MANY A–D; REACH A–C;
  INTERSECT A–E; SIDESTEP A,B; REGISTER A–C, on the `side-agent/z131-r*` branches and on main.

## 1. The chain, link by link (first half in detail)

| link in THREE | required by the consumer | supplied at pin | status |
|---|---|---|---|
| p class, L, w, X, η, N, cutoffs | MESH §1; MANY §1; INTERSECT 𝓛 `[L^{10⁹},exp(L/exp(w^.98))]` | `L^{1−η}=L·exp(−w^.98)` exactly; C=10⁹ | ✓ |
| `D`: d primes in `(w²,2w²]` | MANY: any d primes in `[w²,2w³]`, D\|v, D\|B, B≤L^.01; MESH: B≤L^.01, log B≤(.004+o(1))w at g₀=1 | `log D≤d log(2w²)=.004w+O(w/log w)` | ✓ |
| bands, `K=⌈w^.3⌉`, ratio 16 | MESH: deletions of reciprocal mass ≤w^.4; MANY: bands plus bounded extra deletions | band mass ≈`K log 2`; top band `exp(w^.7+O(w^.3))≪L` in log scale | ✓ |
| deletion of `1+64pgs²` divisors | MESH allows them (O(L²) primes); MANY's Φ_su declares no-hit there; INTERSECT needs marks `C(C+ν)≠0` | hand-checked: `t=4sub−u≡0 ⇔ 1+64pg₀s²≡0`, `t≡s−u ⇔ 1+64pg₀u²≡0`; c=0 mark `t=−u` avoids both since r>L | ✓ (2,921 random replays, 0 mismatches) |
| MANY (H) = INTERSECT (1) | β on primes, one class mod `4suB≤L^10`, `(−pg/k)` twist, `x∈[p^.049,p^.051]`, `M,N′≥x^{1/(2w²)}`, `0<\|ν\|≤L`, ≤3 marks | the statement of (1) is identical at `23d29bcd8` (MANY's and REACH's pin) and at `22980de09`; the local count in §3 was repaired in `92b2e8b0c` (REGISTER's observation), reviewed in INTERSECT E | ✓; see fix R1 |
| MANY (1) → REACH (A) via MESH (4) | MESH deletion interface: per-profile `μ(E∩t)≤exp(−wI−cd_*)` or `ν(E)≤exp(−cd_*)`. A global **unweighted** deletion is not covered (MESH tip) | MANY §6: I≤10 uses π_t·W≤exp(o(d)), absolute part `L^{−20}·L^{10}`; I>10 uses Cauchy with the second moment `L^{6+o(1)}`. Total `2^{−2d/3+o(d)}+O(L^{−2+o(1)})`; κ=(2/3)log 2−ε | ✓ |
| distinct b after (A) | MESH (4), second bound | `(X/D)L^{−D(2)−o(1)}=X L^{−.390294…−o(1)}` | ✓ |
| inverse estimate REACH (5) | counts **all** tuples, any adversarial selection, uniform in g\|D | exception sets of (B), of `v∉[.2,100]` via (7), of `I>1.80` via `I−Δ≥(I−1)/2>.40`, and the COVER `O(XL^{−30})` set all fit | ✓ |
| subtraction of the b loss | the loss `O(XL^{−.399})` is subtracted **after** MESH (4), not fed back as a MESH deletion | margin `.399−.3903=.0087`; the `I>1.80` tail `.40−.3903=.0097` | ✓ (the right way round; see fix R6) |
| distinct c | pointwise `L^{Δ+o(1)}` per (c,g) after aggregate discards; `Δ≤(I+1)/2≤1.40` | `.3903+1.40=1.7903<1.80` | ✓ |
| final lift and locks | REACH §3 row `(cj,e,z)`; CHARGE §3 (2) | replayed 1,231 small lifts: k≡3 (4), 0<k<p, credit F, debt y in every case | ✓ |

**First half, substantive checks**

1. **Weighted handoff.** MANY's failure event is fixed in advance and the same for all Φ, so applying (1) separately to
   each MESH count profile is legitimate (uniform in fixed choices, not adaptive). The exponents `w^.4`, `w^.9` and
   `(1−log 2)w^.98` are all `o(d)` with `d∼.002w/log w`, but only asymptotically: `w^.02≫log w` requires
   `w≳e^{300}`, and MESH/MANY quote `w>e^{600}` and `log w≈800`. THREE says "numerically vacuous", which is right.
2. **The fixed-digit sieve fix at the MANY tip** (`δ=1/50`, so that `z^δ>B`) is harmless for THREE. Here `B=D` has all
   its primes ≤2w², so the primes left after sifting are coprime to B even at the old pin. Re-pinning to the tip is still
   required (R1).
3. **REACH (5) at THREE's parameters.** For THREE's (B)-exception sets, (5) gives
   `T_g(E)≤L^{o(1)}∑_t X L^{Δ−I−.405}≤X L^{−.405+o(1)}`, using Δ≤I. Summing over `2^d=L^{o(1)}` values of g gives
   `O(XL^{−.399})` as claimed.
   * The `v<.2` cells cost `D(.2)=.4781>.405` by (7).
   * The `.0001` loss for the fixed partition is irrelevant, since THREE uses the growing partition.
   * I replayed the two inequalities behind (5): `tℓ−1≤𝒟(t)` (equality at t=2) and `2(tℓ−1)≤𝒟(t)+1` (equality at
     t=4).
4. **Same D, same g.** The g of the selected (A) tuple is the g at which (B) is tested, and retention is per (c,g).
   This is made explicit at the REACH tip but not in THREE (R6). No uniformity over a retrospectively chosen bank is
   needed. This is correct, because D is fixed before b varies.
5. **Notation.** The note separates `d′` (gcd), `d` (bank size) and u (second multiplier, not lift root). Good.

## 2. Second half: interface checks only

* **(FR) ⇐ INTERSECT (9), corollary.**
  * The lengths `exp(L/exp(3w^.98))≤M≤exp(L/exp(.5w^.98))` coincide with SIDESTEP §5.
  * SIDESTEP §7's `m=uP` lies in `[exp(L/exp(2w^.98)), L·exp(O(wL/exp(w^.98)))]`, inside that range.
  * Both β are 1-bounded and Z-rough with `log Z=.05L/w²>(log x)^.95`.
  * W is truly shared: `r|ah′ ⇔ r|bh′ ⇔ r|h′` off the bands. So W is the medium support of h′, which is exactly what
    (9) handles, while γ(h′) is removed by Cauchy.
  * **Conditional versus independent law.** I computed the exact local total variation between the synthetic law (W
    first, then C,C′ conditionally) and (9)'s independent law (three marks). It is `≈12/r²` at r=101, 1009, 10007,
    confirming the `O(1/r²)` claim. Summed over `r≥L^{10⁹}` and multiplied by the raw mass `xY L^{O(1)}`, it is
    negligible against `xY L^{−1000}`.
* **SIDESTEP (H) ⇒ (1) ⇒ REACH (B).**
  * The saving is `.5−(ℓ−.68)−.07=.41685>.405`, and `.9ℓ=.6238>.5` for the capped column count.
  * `m=⌊w⌋≥⌊.995w⌋` primes of `M_g` occur, all in `(S,Z]`, since `L^{10⁹}>S=L^.68`.
  * e is a squarefree subproduct of the first `min(vw,⌊.9w⌋)` M-primes of c, so `G=e|cj`.
  * I replayed the reciprocity step `(e/n_s)=1` and `(−p/n_s)=−(n_s/p)` (19,996 random Jacobi checks, 0 mismatches).
  * The additive `O(XL^{−7})`, and the `O(XL^{−3})` remainder at the REACH tip, are below `XL^{−2.205}`.
* **COVER.** `.995ℓ=.6897>.686` and `N′L^{−.686}≤2XL^{−.006}<XL^{−.005}`. The e-lists are paid by the CRT reciprocal
  `∏(1+2/r)≤L^{2+o(1)}`, not by a 2^{100w} union bound. ✓
* **Sharpest point of the whole chain (challenge, not a defect of THREE).** Both SIDESTEP reviews (at `4a6e06976`) showed
  that (H) is a **parity-sensitive binary prime correlation**. It needs relative precision `L^{−.055}…L^{−.54}`, and it
  is **false at odd squares**. THREE's third arrow therefore rests entirely on:
  * INTERSECT §§6–10 (9): a new frozen-row/shear argument, **unreviewed** at `22980de09`;
  * SIDESTEP §5 (4): a Hughes adaptation with one variable as short as `x^{o(1)}`, **unreviewed** at `c8f7eced4`.

  THREE does list both as conditions, but it does not say that this is where the parity barrier is claimed to be
  crossed. In THREE's chain the nonprincipality of χ enters **only** through the χ-twisted case of (4), via ramification
  at p in the major arcs. (FR) itself is blind to squares. A second-half reviewer should attack exactly these two
  estimates. I did not audit them.

## 3. Problems found

**Form**

* **P1. Broken links on main.** THREE is on main (`4691c6d4f` is an ancestor of `main`). MESH, MANY, INTERSECT, REACH,
  SIDESTEP and REGISTER do not exist on main, so the links `[MESH](MESH.md)` and so on are dead. REACH's tip has the
  standard sentence "Sibling links resolve on integration; use `git show PIN:…`"; THREE lacks it.
* **P2. Pins are pre-review and the provenance is vague.** "The pins are for the initial assembly, before final edits"
  does not say which edits or whether they matter. The actual state:
  * MESH `dd56f954c` was reviewed (A,B, ACCEPT-WITH-FIXES); the fixes are at `03718f530`. These include the clarification
    that a global unweighted deletion is not covered.
  * MANY `889501821` was reviewed (D); the fixes are at `a39a06ba3` (δ=1/50 sieve cutoff, `T_*`).
  * REACH §§0–3 were reviewed at `454061169` (A,B) and are unchanged at `8db1013c0`. The fixes are at `e19625138`: (3)
    gains `+O(XL^{−3})`, (7) cites COUNT §2, and retention is per (c,g).
  * INTERSECT §§1–5 were reviewed (A–E) at `23d29bcd8`/`92b2e8b0c`. **§§6–10, including (9) and the corollary, are
    unreviewed.**
  * SIDESTEP was reviewed at `4a6e06976` (A,B). Their fixes were **not** applied at `c8f7eced4`: the label split, the
    parity statement, the F1 falsifier for (H), the F3 attribution and the margin wording. **§§5–7 and the
    upper-subinterval edit to §§1–2 are unreviewed.**
  * REGISTER §2 was reviewed (A,B).

  I checked that none of these later fixes breaks THREE's interface (§1 items 2–4 above). But THREE should say so.
* **P3. Name collision.** `notes/z122/THREE.md` is quoted in STATUS, WAVES and FRONTIER as `THREE.md`. Every future
  master-file quote of this note needs the full path `notes/z131/THREE.md`. Otherwise the consistency grep (AGENTS §5)
  conflates the two.

**Label and scope**

* **P4. Missing input.** SIDESTEP §5 obtains (4) for **arbitrary** ξ(a), and §6's Jensen step needs exactly that. Both
  rest on REGISTER §2 (`bb6b9af85`), which THREE never cites. Also INTERSECT §2 `92b2e8b0c` is SIDESTEP §5's pin for the
  unmasked parts.
* **P5. "The two marked determinant estimates"** (Result) versus three estimates in the Label (INTERSECT (1), (9),
  SIDESTEP (4)). Only (1) and (9) carry marks; (4) is unmasked but is equally a new Hughes adaptation and equally
  essential. Name all three in the Result, and separate reviewed from unreviewed. INTERSECT (1) has five internal
  reviews; (9) and (4) have none.
* **P6. "Indicated input stack" is too vague** for a CONDITIONAL label under AGENTS §3. The inputs to list are:
  * MESH (1)–(4);
  * MANY §§1–6 (relative to (1));
  * REACH (5) and §3;
  * SIDESTEP §§1–3 and §7 deductions;
  * the INTERSECT §6 corollary;
  * REGISTER §2;
  * COVER §§1–2 and CHARGE §3, with pins.

  CONDITIONAL, rather than "PROVED rel.", is the correct conservative label, because several of these internal proofs
  are unreviewed.
* **P7. Precision.**
  * §1 writes "(credit, minimum debt)" where REACH (4) writes "(exhibited credit, minimum debt)". Every second-level
    minimizer has credit a multiple of H (MESH tip), and the credits at levels 3–4 are bs and cj, the previous debt
    times `s=L^{ℓ+o(1)}` or `j≤L^.68`, not the previous debt itself.
  * "pays the preceding debt" in §0 should say this.
  * §1 is ambiguous on whether the `1+64ps²` divisors are deleted at launch. Either choice works (MANY allows bounded
    extra deletions, MESH allows w^.4), but say which.
* **P8. Relation to WIDE omitted.** WIDE §§10–12 (`eab23f878`, on main; Opus reviews J, K, L for these sections, A–L for the whole note) is the reviewed result on
  three locked transfers: a net fall with two rises, explicitly "not three strict drops". MANY extends WIDE §§7–8. THREE
  should state that it upgrades WIDE's shape to three strict drops **only conditionally**, and that it neither replaces
  nor depends on WIDE §§10–12. This matters for the WAVES line, so that a reader does not take THREE as superseding a
  reviewed result.
* **P9. F1 screen too thin.** The screen says only "no split prime of class 3 mod 4 at launch". It should add the
  stronger falsifier from the SIDESTEP reviews: at an odd square, (H) is false. So any proof of (9)+(4) must use χ
  nonprincipal, and in this chain only the twisted case of (4) does.

**Not a defect, but debated**

* *Is THREE needed as a separate note?* It mostly restates REACH §§1–3. Its genuine additions are:
  * re-pinning (1) after the INTERSECT §3 repair;
  * choosing the Single convention with the upper-subinterval test;
  * the (9) ⇒ (FR) bridge, including the conditional-law variation.

  These are useful. I would accept it as an assembly note, provided it does not restate REACH's proofs (it does not).
* *Margins.* All margins are positive but thin: `.0087`, `.0097`, `.0097` and `.0119`, as exponents of L. Each is
  absorbed only by asymptotic `o(1)` terms whose sizes are `O((log w)^{−1/2})` (MESH §5) or `w^{−.02}`-type. This is fine
  for an ineffective statement. THREE should write the margins out so that a later change in any constant (e.g. .405,
  .399, 1.80) is visibly checked.

## 4. Required fixes by location

1. **R1 (§2, first bullet and pins paragraph).** Replace "before final edits" by an explicit provenance list (P2). Re-pin
   MESH `03718f530`, MANY `a39a06ba3` and REACH `e19625138`, or state that the pinned texts' interfaces are unchanged
   there (verified here). State that INTERSECT (1) is unchanged from MANY's and REACH's `23d29bcd8`, with the §3 local
   count repaired at `92b2e8b0c`.
2. **R2 (§0 Label).** Add REGISTER §2 `bb6b9af85` and SIDESTEP's INTERSECT §2 `92b2e8b0c` pin. Name INTERSECT (1), (9)
   and SIDESTEP (4) uniformly in Result and Label (drop "two marked"). Mark (9), the corollary, SIDESTEP §§5–7 and the
   SIDESTEP §§1–2 upper-subinterval edit as unreviewed. List the full deduction stack (P6).
3. **R3 (§0 Review).** Replace the bare "none" with "none of this note; upstream internal reviews: …" (P2). Note that the
   SIDESTEP `4a6e06976` review fixes are still unapplied at `c8f7eced4`.
4. **R4 (§0, after the screens).** Add the sibling-link sentence with `git show PIN:notes/z131/NAME.md` and the branch
   names (P1).
5. **R5 (§0 F1 row).** Add: "(H), hence (9)+(4) as used, is false at odd squares (SIDESTEP reviews); nonprincipality
   enters only through the χ-twisted case of SIDESTEP (4)." Also add one sentence in the Label or Scope saying that the
   third arrow is where a parity-sensitive prime-pair correlation is asserted (P9, §2).
6. **R6 (§2, last bullet).** Write out the margins: b-count `.390294` versus loss `.399` and `I>1.80` tail `.40`;
   `1.40+.3903<1.80`; (B) saving `.4169>.405`. Add "retention is per (c,g)", and say that the `O(XL^{−.399})` b-loss is
   subtracted after MESH (4), not fed back as a MESH deletion, since a global unweighted deletion is not covered.
7. **R7 (§1).** Change the heading to "(exhibited credit, minimum debt)" and state the multipliers s, j. In §0, replace
   "pays the preceding debt" by "credit is the preceding minimum debt times s or j". Say whether the `1+64ps²` divisors
   are removed at launch (P7).
8. **R8 (§0 Result or Scope).** One sentence on WIDE §§10–12 `eab23f878` (P8), and "numerically vacuous (already MESH
   needs w>e^{600})".
9. **R9 (for the orchestrator).** In any master-file mention, use the path `notes/z131/THREE.md` (P3). Suggested WAVES
   wording: "`notes/z131/THREE.md`: CONDITIONAL on INTERSECT (9)⇒SIDESTEP (FR) and SIDESTEP (4) (both unreviewed), plus
   reviewed MESH/MANY/INTERSECT (1)/REACH: three strict whole-debt drops at selected unrestricted minima at large hard
   primes; asymptotic, numerically vacuous; not over levels, no payment, ES open."

## 5. Triage

NULL for STATUS, as THREE proposes: it is a conditional pointwise partial transfer, and a STATUS-only reader is not
misled without it. WAVES: one `+` line labelled CONDITIONAL (R9). If (9) and (4) later pass cross-lab review, re-triage
against WIDE §§10–12 as a possible FRONTIER §7 update. "Three strict drops" would then replace "net fall with two rises"
as the best reviewed descent shape, still PROVED only relative to Hughes internals and Dirichlet GRH.

## 6. Not checked

* The proofs of INTERSECT §§2–10, including the star lemma, the shear and the trace transfer for (9).
* SIDESTEP §5 (4), including the major arcs and the Lemma 35 changes at `M=x^{o(1)}`, and SIDESTEP §§2–3,7 beyond the
  interface and exponent ledger.
* REGISTER §§2–4.
* MESH §§2–4 and REACH (6): the moment, pivot and Bonferroni proofs; I checked only the inputs and outputs.
* MANY §§3–5, COVER, CHARGE, CORREL, WIDE beyond §0, Hughes's paper, the GRH input, priority, and any effective onset.
* The upstream reviews were read for verdicts and fixes only.

## 7. Replay

The script ran in a unique `mktemp -d` directory with `uv run --offline --no-project python`, `ulimit -v 1000000` and
`timeout 90`, as one process taking under 10 s.

1. **Exponent ledger:**
   * `D(2)+.004=.390294`, `D(.2)=.478112`, `.995ℓ=.68968`, `.9ℓ=.62383`;
   * saving `.416853`, and `min_v[𝒟(v)+vℓ]=.5`;
   * both REACH (5) inequalities, with minima 0;
   * `.3903+1.40=1.7903`.
2. **Mark exclusions:** 2,921 random (r,p,g,s,u). The marks `{−u}∪{4sub−u : b²≡−4pg}` contain 0 (resp. `s−u`) exactly
   when `1+64pgs²` (resp. `1+64pgu²`) vanishes mod r. 0 mismatches.
3. **Final-row lift identity** (REACH §3, `(F,a,y)`): over hard primes in `[10⁵,10⁵+3000]`, F<60 and squarefree a|F,
   all 1,231 instances with `0<k<p` have k≡3 (4), credit `a·gcd(u,x/a)=F` and debt y. This checks the identity, not
   minimality.
4. **Reciprocity:** 19,996 random (p≡1 (4), c, s, odd squarefree e|c) give `(e/n_s)=1` and `(−p/n_s)=−(n_s/p)`.
5. **Local total variation** between the synthetic conditional-on-W law and the independent law of (9), computed exactly
   with three marks: `TV·r²=11.73, 11.97, 12.00` at r=101, 1009, 10007.
