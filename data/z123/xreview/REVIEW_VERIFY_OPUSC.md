# Hostile cross-model review: z123 VERIFY R2 (§§5–7)

Reviewer: Claude Opus (side agent z123-rverifyc). Author: Astra.
Commits reviewed: **`2ec87503a`** (R2: §§5–6, §0 edits) and the superseding author pin **`3c5eea8f6`** (§7, `--screen`, §0 Scope).
Verdict on `3c5eea8f6`: **ACCEPT-WITH-FIXES** (fixes are wording, labels and scope only; no mathematical error found).
No CLAIMED proof of ES. No major flaw. Triage: note stays **BARRIER-SCOPED**; R2 and §7 are a WAVES line only (METHOD/DATA level). **STATUS delta: none** (agree).

Scope of review: only `git diff b87bb365c..3c5eea8f6` on `notes/z123/VERIFY.md` and `scripts/z123_verify.py`. §§1–4 are taken as stated (earlier Opus reports `cd6266979`, `78b318339`). I checked only where R2 uses them: (1), (2), the switch-count formula for `r`, the three-run shape of Type II returns, and the geodesic-realization lemma. Upstream EISEN/MINWIND/THREE/LOAN/GEOM_LATTICE are inputs. In particular I did **not** re-read LOAN §3.

## 1. What I checked, and how

**Symbolic, sympy, all parameters free:**
* `p=RE+4PD=(4hZ−1)P−RZ=4wZ−E`, `pn−Ru=−D`, `R+4D=4hZ−1`.
* `y=B^j A^n B^S D A^u=[−E,2P;−2D,−R]`, `x=yB⁻¹=[−E,2Z;−2D,−R−4D]` and `B^Z A^h x A^w=D`. So V, e and W close to O as stated (g prefix reversed with A↔B).
* `M=A^b B^g A^v y A^i` has `M₁₂=z` and `M₂₂=−K`, and `M₂₁=2((vQ−b)E+QD−iK)`. So the integrality of i in (6) is exactly the condition `M₂₁=M₁₂`. Also `K=2b|z|−N`.
* Terminal-test case (i), `M=A^s B^c D A^a B^l`, gives `U=4ac−p`, `a=sU+z/2`, `c=lU−z/2` and `K=4lsU+2(l−s)z−1`.
* Case (ii), `B^c D A^a B^l A^t`, gives `K=4al−1` and `z=2a−2tK`. Its tape exchange, `B^t A^l B^a D A^c`, gives `z=−2a+2tK`.
* Arrival: the first row and lower-left entry of `A^s B^c D A^a B^l` give exactly `ac=wZ`, `c=lE−Z` and `sE=a+D`. Since `E≠0`, the determinant then fixes x.

**By hand, line by line:**
* The inequalities `R≥3S`, `2P>R`, `N>2P`, `|z|>N`, `K>|z|`, `U>K` (from `p+z²>K²`), i>0 and `0<N−1<2|z|`.
* The r=1 case split. With initial A, `r=(switches+[last letters differ])/2=1` leaves exactly the shapes: both tapes `A·B·`, or one tape `A·B·A^t` (t≥0) with the other pure A, in either order. Case (i) gives `K≥(2·max+2·min)U−1>U`, which contradicts `U>K`. In case (ii), t>0 gives `|z|>K` (since `K≥4a−1>2a`), and t=0 gives z>0 in one order and `2|z| | K+1` in the other. So the terminal test is correct.
* The "exact scope" iff.
  * Let `J′=I e L′` be shortest (any L′). Apply (2) to `H′=V L′`. Then `Δ≥0` and `ν(IW)≥1` force `ν(IW)=1`, and `IeL` has cost 3.
  * The g tape of `IW` must have three runs, so `I_g=A^cB^s`. Then the g tape of `IeL` has 3 switches with last letters differing, so f has 2 switches. Hence `I_f=A^aB^l`, and the matrix entries give (7).
  * The converse direction is immediate. The iff is correct as scoped ("uses e"); the note rightly adds that it excludes nothing about ties avoiding e.
* Survival: `T_f=A^u B⁻¹ A^w` is freely reduced, so the negative letter survives regardless.
* Multiplier claim of §6: `IW` has runs `(25,l,w),(c,5l,5)`. In the EISEN template this is `k=5, m=1, b=5, a=c, d=l, e=E=39, D₀=5`, and `p=100c−39` checks.

**Numerical:**
* §6 for m=0,1,2: p matches `62465761+339939600m`, p≡1 (840), i integral and equal to `3763+20475m`, `p+z²>K²`, `ac=wZ`, `gcd(D,3)=1`. Also `gcd(62465761,339939600)=1` and `840 | 339939600`, so the progression is reduced and Dirichlet applies.
* p=181 instance by hand (K, z, i, U, l, c, s all as stated).
* Engine (`3c5eea8f6` script, author engine): at 181, M=(23,−16,19) has r=3 with 7 pairs, and both `V L` = `(29),(2,1,1,1,1,1)` and `I e L` = `(1,17,2),(46,4,1,1)` are among them.
* 7681 (§7), engine and own matrix walk:
  * y, x, `xB=y`, W→O, `M=(355,22,23)`, and the f-B crossing at x all hold.
  * r_M=3, with 37 pairs including both `(3,14,1,8,1),(644,22,3)` and `(1,13,8,7,1),(1958,49,3)`.
  * The author's full II enumerator finds 68 Type II tuples at 7681, none symmetric, so the II₁ miss is confirmed and r_sym=3.
  * `IW=(3,14,138),(644,3,14)` is the Type II tuple `k=3, m=14, b=1, a=46, d=1, e=47, D₀=42`, and `4·42·46−47=7681` ✓.
* `--screen 181 3361 7681 31081 225289 231961` replayed. Frames/passing: 3/1, 6/2, 7/1, 15/1, 29/0, 34/0, matching the note.
* Completeness of the screen enumeration, by hand:
  * `p=jRq−RZ−qS≥Rq/2−(R+q)/4≥Rq/3` (using `2Rq≥3(R+q)`, true for R≥3 and q≥7). Hence `R≤√(3p)` and `D≤(3p/R−R)/4`.
  * `D≡−np (R)` follows from `4nS≡1`.
  * `Z|hZ=(q+1)/4` and j is forced, so the loops cover all of (5).
  * (7) reduces to `a | wZ` (since `c=wZ/a`), as coded.

**Not checked:**
* LOAN §3's signed winding formula, and whether it literally covers the 7681 shape (see F5).
* The "direct §3 switch would need `D|gcd(D,n)²S`" claim (LOAN not re-read; only the arithmetic `gcd(D,3)=1, D>2` was checked).
* The II₁ misses at 225289 and 231961 (taken from GEOM_LATTICE).
* The geodesic realization of arms and graph completeness (upstream).
* Any second independent engine for 181/7681 or for the screen. Every replay used the author's engine; the screen's correctness rests on my hand proof of its bounds.
* An attempted parameter stress test of §5 over small primes overran the time budget (killed at 900 s, no output). My fault (an O(wZ) divisor loop plus repeated graph builds). **No result from it is claimed.**

## 2. Critique and debate

* **Substance is sound but thin as evidence for supply.** The R2 construction is correct, and the order "signed input → terminal test → arrival test" is honest. But (7) *is* a Type II tuple: `IW` is literally the splice. The infinite progression is therefore the set of primes covered by one fixed classical parametric Type II identity: `D₀=5, b=5, e=39`, `p=100c−39`, `c≡34 (39)`, plus the congruence making i integral. Such families are classical (Mordell/Vaughan-type congruence identities), and Dirichlet infinitude inside them is routine. The only new content is graph-theoretic: such p have an *actual fixed-cell shortest* half through a surviving signed edge, not paid by LOAN §3's switch. The note's caveats ("congruence family, not a way around B1", "searching (7) blindly would just plant a Type II tuple") cover this. F3 asks to make the identity explicit, so that "hard-class primes" is not read as "hard primes".
* **"Prescribed cell" overstates.** In R2, M is *output* by (5)–(6), not given. The Result line and the commit title say "at a prescribed cell/shortest cell". The text of §5 itself says correctly "the choice of cell is part of the construction".
* **§7 non-supply inference: scoped correctly.** The screen excludes only the narrow frame (5)+(7) at 225289 and 231961, with the signed letter at that one placement and of that one shape. The note states "does not exclude other placements … or other signed shapes". It must not be quoted as "no single-edge loan at these primes", nor as evidence against Type II there. 31081 passes (7) with (6) unchecked; fine, since nothing is claimed for it.
* **Label of the screen.** "EVIDENCE (one engine)" is overly modest for an exact, bounded enumeration whose bounds are now hand-proved. CERTIFIED (author engine, bounds checked by this review, no second engine) is defensible. Either label is acceptable if stated.
* **Shortestness inputs differ by section.** §5's shortestness is self-contained (the terminal test). §7's (7681) and §3's (3361) shortestness rely on the external II₁ miss. That is correctly attributed.

## 3. Required fixes (by location)

* **F1 (§0 Result; commit-title wording).** Replace "at a prescribed cell" with "at a cell M constructed by (5)–(6)". Optionally add "on an infinite progression inside one explicit parametric Type II family".
* **F2 (§0 Label).** The Label line still lists only §§3–4. Move "R2 §§5–6 PROVED rel. the above and Dirichlet; §7 7681 PROVED by substitution rel. GEOM_LATTICE §7.2; §7 screen EVIDENCE/CERTIFIED (author engine)" from Scope into Label, and keep Scope for scope.
* **F3 (§6, after the progression).** State that every member satisfies the Type II identity `p=4·5·5·c−39`, `c=(p+39)/100`, `d=l` (multiplier 5). ES for these p is therefore classical; the novelty is the graph placement only.
* **F4 (§5 "Exact scope", first two sentences).** Replace "By §1, I W has winding one since the signed input is available" with the explicit step: (2) for `J′=IeL′`, `H′=VL′` gives `1=ν(IW)+Δ`, with `Δ≥0` and `ν(IW)≥1`.
* **F5 (§7, "winding one by LOAN §3").** The 7681 shape `(1,13,8,−1,137),(1958,30,14)` is not the (5) shape. Either point to the LOAN clause that covers it, or derive `ν(T)=1` directly from (2): both halves have cost 3 and `IW` is Type II. This review checked the latter derivation.
* **F6 (§0 Review).** Replace "No review of R2 yet" with a pointer to this report (`2ec87503a`, `3c5eea8f6`, ACCEPT-WITH-FIXES, coverage as in §1 above).
* **F7 (minor, §6 last paragraph).** "37 shows the hard-class restriction matters" is opaque, since 37 is not in a hard class and has a unique M. Rephrase it, e.g. "37 shows a soluble prime can have a tie-free M".

## 4. Prior art and status

No STATUS or FRONTIER change is warranted. Infinitude of primes covered by a fixed Type II identity in a progression is classical. The shortest-path and tie statements are internal (VERIFY/LOAN/THREE) and scoped. WAVES line: "VERIFY R2/§7: signed one-edge loan forced at a constructed shortest cell (r_M=3) on an AP in 1 mod 840 (inside one parametric Type II family); 7681 r_M=r_sym instance; (5)+(7) frame empty at 225289, 231961 (narrow frame only). Opus xreview ACCEPT-WITH-FIXES."
