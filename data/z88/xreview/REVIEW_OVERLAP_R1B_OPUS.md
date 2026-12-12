# Hostile cross-lab review R1b: z88 OVERLAP §§4–7 and the fix pass (Claude Opus)

**Assigned range:** `90804195a..0afa7af1f`, a single commit 0afa7af1f that changes `notes/z88/OVERLAP.md` and adds `scripts/z88_overlap_rank.py`.
**Replay at the exact commit:** `git archive 0afa7af1f scripts/z88_overlap_rank.py scripts/z86_wild.py data/z58/screens` into `/tmp/rov1b`, then run with `ulimit -v 2000000` (0.5 s). Output: least-rank lists `[14,9,18,4,8,16,12,5,10]`, `[56,61,41,4,74,19,11,16,71]`, `[14,18,15]`, `[56,26,71]`, then `trap and escape 746711268909775849 883`, then the five neutral rows, then `star 14 2`, `gstar 30 12`, `r8 11 1`, `exact path checks OK`. Everything matches the note.
**Dependencies:** R1 report `REVIEW_OVERLAP_OPUS.md`, `notes/z86/CARRY.md` §§5–6 (the Type I parametrization and earlier traps), FRONTIER §6 trap lines, `WAVES.md` z86.

## Verdict summary

| item | verdict |
|---|---|
| R1 fixes W1–W5 | **Applied correctly.** The W1 direct application (`t∈Y(1−a/h+[4.25Δ,4.85Δ])` ⇒ `s/X∈a/h+(3.05Δ,3.95Δ)`) is right; the mirror-box wording, W2 left/right labels, W4 label and W5 scope are all in. W3 was taken only partly (equality is now explicit and divisibility mentioned; no heuristic count). That is acceptable, since it was optional. |
| §4 rank/unpaid-cofactor framework | **Correct.** All identities, involutions, the "one end least" lemma and the saturated-prime caution are checked. |
| §5 local trap at p=746711268909775849 plus actual escape | **Correct, independently replayed** with a direct (non-residue-table) engine. Same-slot, fixed-d and transposed moves at rank ≤4 give only the start. No ES completion exists at any of the four retained denominators, and the escape (731,431) is a real Type I triple and the unique rank-1 row in the 3×3 lift grid. |
| §6 neutral closure at 322030801 plus strict paths plus F-supplement | **Correct, independently replayed.** The BFS closure has 5 rows at rank 2, even with transposition added. All 12 strict paths and the panel counts match. |
| §7 cross-word grid proposition (outside the assigned §§4–6, read anyway) | **Correct** as stated (sieve level, deletion cost, progression lengths checked). |
| Triage METHOD-CX (§5) / NULL for ES | **Appropriate.** Suggest merging into an existing FRONTIER §6 trap line (same root cause), not a new line. |

**Overall: ACCEPT.** One required notation fix (N1). The rest is optional. Nothing here is an ES proof or disproof, and none is claimed.

## 1. §4 checks

* `X=(p+a)/4, Y=(pb+1)/4, D=(ab−1)/4=bX−Y` ✓. Integrality needs p≡1 (4), which holds for hard p.
* `d|X² ⟺ d|Y²` for d|D: `Y≡bX mod D` and `(b,D)=1` from `ab−4D=1` ✓. At u=1, `y=bX²/D−X=XY/D` gives `1/X+D/(XY)+1/(pY)=b/Y+1/(pY)=4/p` ✓.
* Converse (every Type I point has this form): for `4/p=1/x+1/y+1/(pz)` with p∤xy, clearing denominators forces `p|4z−1`. So `b=(4z−1)/p≡3 (4)`, Y=z, `a=4x−p`. This is consistent with CARRY §5, which I relied on for the full converse.
* "χ(d)=−1 automatic at any real payment" ✓. My own derivation: for `D|X²` every prime of D divides X, so `p≡−a` modulo it. Reciprocity then gives `(D/p)=(D_odd/a)·[(2/a)(2/p)]^{v₂(D)}`. The bracket is 1, because `2|X` forces `a≡−p (8)`. And `(D/a)=−1` from `4D≡−1 (a)`, a≡3 (4).
* Signed start `d=q`, least `a≡−p, b≡−1/p (4q)`: q≥5 at hard p (2 and 3 are residues), `u=(ab−1)/(4q)<4q` ✓.
* Involutions: at b, `4Y≡1 (b)` gives `u′≡−4d≡1/u` ✓. At a, `4X≡p (a)` gives `u′≡−4d/p²≡1/(p²u)` ✓.
* `d=Tv²`, `M=Tv` is minimal with `d|X²⟺M|X` (valuation `⌈e/2⌉`) ✓. Signed d forces a nonresidue prime in T, hence T≥q ✓. Also `4u′d+1≤16qd−4d+1<16Td=16M²` ✓, and both ends are fixed classes mod 4M (with `M|d`, so `a₀b′≡1 (4M)` gives the b-class automatically). Hence min(a′,b′)<4M is least ✓. The unsigned variant: T≥2 with u≤4 ✓; T=1 holds for u≤3 (the script uses u=2).
* "With d=q at the initial row even one-label freedom cannot move either lift" ✓. Any d=q row has `a′≡a₀, b′≡b₀ (4q)` with `a′b′≤a₀b₀` and both `a₀,b₀<4q`, so it equals the start.
* Saturated-prime caution: `(ℓ/a)=(D/a)/(d/a)=(−1)/(−1)=+1` (using `(d/a)=χ(d)` for `d|X²`, as above), so `ℓ|X` ✓. Example: `X=57477=3·7²·17·23`, `d=10143=3²·7²·23`, `59·2063=4·3·10143+1`, `3d∤X²`, χ(d)=−1 ✓. Seed at 229849 is q=23, (59,39,25) ✓, path to (1991,131,1) ✓.

## 2. §5 trap: independent replay

The independent engine (sympy factorization only; no least-residue lemma, no residue tables) enumerates the following directly:
(i) for a=19 retained, every `d′|X²` and every `u′≤4` with `19|4u′d′+1`;
(ii) the same for b=75 and `d′|Y²`;
(iii) fixed d=89: **every** factor pair of `4u′·89+1` (u′≤4) with both ends ≡3 (4) and `89|X′²`;
(iv) transposition, with 19 and 75 each placed in the other slot.

Result: `{(19,75,4,89)}` only ✓, with no sign filter.

* Primality of `p, w, t, J, K`: sympy `isprime`, deterministic BPSW below 2⁶⁴ (`p<2⁶⁴`) ✓. Least nonresidue of p is 89 ✓. Seed (19,75), u=4 ✓; `X=89w`, `Y=89t`, `(p+75)/4=J`, `(19p+1)/4=K` ✓.
* **Stronger than the note's split Type I/Type II argument:** a direct test of `k/N=1/A+1/B` through `d|N², d≡−N, N²/d≡−N (mod k)` finds **no completion at all** at the denominators X=89w, J, pY (`75/Y`) and pK (`19/K`) ✓. The note's case split (Type I by the rank search, Type II by p-free divisor opposites) is complete: in a coprime opposite pair at most one member is a p-multiple.
* Escape: `731·431−1=4·89·885`, `X=89(w+2)`, `w≡883 (885)`. The triple `X, XY/D, pY` passes an exact `Fraction` check ✓. Over the grid `a=19+356j, b=75+356i`, `0≤i,j≤2`, the **only** row with `D|X²` is (i,j)=(1,2) ✓. So "radius two minimal" holds in the max-norm, and the (1,1) row fails because 227∤w+1 ✓.

## 3. §6 checks

* `x,y,(2p+1)/3,(p+1)/2,(p+2)/3` are prime, and `x≡y≡1 (3)` ✓. The Y/X formulas `x(2p+1)/3`, `x(p+1)(p+2)/6`, `y`, `y(p+1)/2` are re-derived ✓.
* BFS closure from (3,3,2,1) under same-slot moves plus fixed-d moves (fixed d via full factorization of `4u′d+1`, not the least-end lemma), rank nonincreasing: **5 rows**, minimum rank 2 ✓. Adding transposition still gives 5 rows. The note's "not transposition in this example" can therefore be strengthened if desired.
* Strict paths: an independent replay of all 12 (seed q, retained label, strict rank drop, χ(d)=−1, `d|X²`) is ✓. 3361 seeds at (27,31,19) ✓. Several paths (11119687681, 2031121, 266401, 260089) keep **both** labels and change only d, e.g. (15,7,2)→(15,7,1) with d: 13→26. That is legitimate (a retained-a move), but worth a word in the note.
* F-supplement: seed rank one on 1/11 (R₈, 1 mod 8), 2/14 (★), 12/30 (𝔊*) ✓. The odd-square reciprocity claim is re-derived ✓.

## 4. §7 (read for consistency, not assigned)

`L=32q²r²≤p^{.36+o(1)}`, so the progressions have length `≫p^{.13}` in I₀ ✓. The classes give `D=4qr(1+2qrk)`: v₂=2, q∥D, r∥D; X and Y are odd, q|X,Y, r∤X ✓. Linear lower sieve at level p^{.08}, z=p^{.02} (s=4, f(4)>0), error `O(p^{.08})` ✓. Deletion cost `O(p^{.015}(Np^{−.02}+1))=o(N)` ✓; `pL/4` is invertible mod ℓ∉{2,q,r} ✓. The rank-separation remark (`M≫√p`, so at most one b per M in I₀) is correct ✓.

## 5. Required and optional

* **N1 (required, notation).** §5 writes the start as `(a,b,d,u)=(19,75,89,4)`, while §6 and the script use `(a,b,u,d)` (e.g. `(3,3,2,1)`, `row(p,a,b,u,d)`) and §4 uses `(a,b,u)` triples. Use one order throughout, or label each tuple.
* O1 (optional): note in §6 that the closure is unchanged when transposition is added (replayed here). Also note that some strict paths change only d.
* O2 (optional, master hygiene): at export, merge §5 into the existing FRONTIER §6 trap/descent family rather than adding a new line. The same root cause appears in CARRY §6 (least-residue lifts that miss forever at 471241, 26041, 1672609), z86 ESCAPE (fan searches trapped at soluble primes) and the Q3 pivot traps: local move sets from a least-nonresidue start can stall at a soluble prime. The new content is that the move set includes every square-divisor exchange at either retained label, fixed d and transposition.
* O3 (optional): the trap prime is engineered (`p=356w−19`, w prime, so X=89w has a minimal divisor supply). State this, so that nobody reads it as a typical-prime phenomenon.

## 6. Not checked

* The full CARRY §5 converse parametrization (only the integrality step was re-derived).
* The script's Lucas primality certificates themselves (I used sympy BPSW, which is deterministic in range, instead).
* Novelty or priority outside the repository.
* §7 beyond the consistency read above.
* §§1–3, apart from the fix diff, which R1 already covered.
