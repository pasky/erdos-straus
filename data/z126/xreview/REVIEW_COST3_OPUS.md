# REVIEW — z126 COST3 (Opus 5.5, independent hostile cross-lab review of Astra work)

Target: `notes/z126/COST3.md` at `95a256832` (diff `c284767f2..95a256832` touches only that note; no scripts or data were committed).
Assigned scope: §1 full parametrization (2) and the portal (O/E-return) claims; §3 planting (4)–(5) and the small-cofactor elimination (6); §7 finite controls; the theorem's part 1 and the general planting claims. Interfaces into §§2,4,5,6 are checked; their internals belong to other reviewers.

**Verdict: ACCEPT-WITH-FIXES** (form and clarity only; no mathematical error found in scope).
**Triage:** agree, BARRIER-SCOPED / METHOD-CX. STATUS delta none. **No CLAIMED proof of ES; no major flaw.**

## 1. Checked by hand, line by line

**(2) parametrization (§1).** Write M for the even prefix of F (2i doubled digits X) and N for the even suffix of G (2j digits Y). Then `F₂₂=M₂₂=ε_i K(X)`, `G₁₁=N₁₁=ε_j K(Y)`, `M₂₁=−ε_i K(X[:−1])`, `N₁₂=ε_j K(Y[:−1])`, with `ε_k=(−1)^k`. `HF=GH` is equivalent to `F₂₁=pG₁₂, G₂₁=pF₁₂, F₂₂=G₁₁, F₁₁=G₂₂`. With `ε_i=ε_j` (i+j even), the first gives the F completion `(pb′+a′)/q` and the second gives the G completion `(pa+b)/q`. The diagonal equality is `K(X)=K(Y)`, and the last entry follows from the determinant. So (2) is necessary and sufficient. The congruence `q|pa+b` gives `q|pb′+a′` after multiplying by `a′b′`. Parity: K of an odd-length all-even list is even and of an even-length one is odd, so a, b are even, q is odd and both completions are even. Each completion is less than `p+1`, so its run is below p. `q≤(2p)^10` holds because K is at most the product of the digits.

**Portal claim (§1).** For a prefix of X (partial last digit allowed), the bottom-row magnitudes are prefix continuants with all digits ≥2. These are increasing and at most `K(X)=q<p`, and they are nonzero. During the last A-run the fixed entry is `±q≢0` and the moving entry reaches `F₂₁=pG₁₂≡0` only at the end, since the step is `≢0` and the run is shorter than p. The same holds for reversed G. Through SWITCH §1 (zero coordinate means a projected portal) and MINWIND §1 (an internal visit needs a proper nonempty prefix in each projection), the claim follows, even after retiming. The turn heights `≤2q` and the marker heights `≤q`, `≤3q` follow from the same bounds. Correct for **every** pair with a diagonal `q<p`, not only for the planted ones.

**(4)–(5) planting (§3).** `K(d₁,d₂,M)=d₁(d₂L−h)−L` gives first-deleted value 2x and total q. Evenness comes from `4x|C|q+L` and from `2x+h≡0 (L)` with `L` odd and `h` even. I checked each item:
* the residue conditions `s≡−13 (37)`, `2·21≡−32 (37)` (V at `x=(sT)²`), `2r≡−4`, `2s≡−6 (7)`;
* `4xy=C` in all three rows;
* `(q+1)/2` is even (`q≡3 (4)`);
* the lengths (1,5), (3,3), (2,4);
* symmetry exactly at w=1 (a=b′, b=a′), and the pairs are distinct for distinct w.

The classes are reduced. I computed the nonsquareness of `−C` mod q **directly**, independently of EISEN (5):
* L=37: `−C=−(2sT)²` and `q≡3 (4)`.
* L=7: `q≡1 (8)` (`32|C` for J≥1), `(r/q)=(r/7)=(5/7)=−1` and `(s/q)=(4/7)=1`.

Both agree with the note.

**(6) small-cofactor elimination (§3).** I re-derived all seven rows. The row table was compared verbatim with `notes/z78/WILD_ES.md` §6, including the coprimalities.
* **I1:** no compatible atom at all. The key identity is `j₀+Ck₀=q(4CA²d−j₀k₀)`. With `j₀,k₀≥1` and `A²d≤n²/4`, the left side is a positive integer that is `O(C²n²)<q`. The case `q|d` fails on size.
* **I2:** gives `c=Ca`, so `s|n`.
* **I3:** impossible.
* **II3:** gives `4a²d=C`, so `s|n`.
* **II1:** gives `b=Cc`, so `s|n`.
* **I4:** gives `c=Cb`, `A=bt`, `qt+1=Ce`, so `n=4b²t` with `Lt≡1 (s)`.
* **II2:** all three subcases give `s|qn+1`.

The size inputs used are `C<q`, `Cn²=o(q)` and `C²n²=o(q)`. These hold for `C≤W^{2B+O_J(1)}` and `n≤X^{1/10}`. The harmonic bound O(W/Z) is right, using that the least positive solution of `Lt≡1 (s)` is at least `s/L`. Also, n=1 is excluded because `s>L`.

**Interfaces.**
* (6) is q-independent given s, as (11) needs.
* The population `≍X/(Z²W)` gives the `W^{2B+1}` in (9).
* (11) is `o(1)` once B is large, because the `O(1)` exponent does not depend on B (as stated in §4).
* §5 to (1): from `p>H₀^{100}` with `H₀=exp((log p)^κ)`, the Lemma gives `H_ES≤H₀^{40}<f`.
* Part 3's input class includes every pair with diagonal `≤R/2`, via the `≤2q` turn bound.
* Tape exchange `(F,G)→(G,F)` (`HG=FH` since `H²=pI`) keeps the diagonal set `{|F₁₁|,|F₂₂|}`, so (5,1) and (4,2) come for free.

## 2. Independent replays (exact integer Python, `uv run --offline --no-project`, `ulimit -v ≤2 GB`, each ≤90 s, private `mktemp -d`)

1. **Brute force against (2).** At p=5, every positive pair with all runs `<p` was enumerated from both tapes and matched by word matrices, then compared with (2) built from even-digit lists X, Y. The sets are identical for (i,j) = (1,1), (1,3), (3,1), (2,2), (2,4), (4,2), (3,3), with 20 pairs at (3,3). The same holds at p=13 for (1,1) and (2,2). (1,5)/(5,1) were not exhausted because of memory.
2. **§7 examples.** For `(s,q,p)=(61,193432427,14485939529)` and `(r,s,q,p)=(19,11,73561,1538093)`, J=1:
   * s, r, q and p are prime, and (4) and the digit hold;
   * K and first-deleted values match for U, V, S, W₀ and for every D(M,x);
   * `HF=GH`;
   * `|F₂₂|=q`;
   * the allocation counts are right;
   * symmetry holds only at w=1;
   * all runs are below p;
   * **letter-level** portal freedom holds on F, G and both reversals (solving the linear zero mod p per run);
   * turn heights on F and rev G are `≤2q`;
   * the quoted tapes `(4,4,2,2,126,41724,3915203242)`, `(4,4,2,2,4762,1098,3918327906)` and partner `(3915121014,1585512,4,2,2,4,4)` agree exactly.

   **Note:** these p are `89` and `53 mod 840`, so they are not in the theorem's class.
3. **(6), toy brute force.** I enumerated all atoms of all seven rows with period `qn` that are compatible with `P≡−C (q)`, using a necessary q-part test that is a superset. Divisors were found by exact factoring. Runs:
   * `L=7,s=11,C=44,q=10000000069`, n≤400, with I1 for n≤80;
   * `L=37,s=61,C=244,q=100000001287`, n≤400, with I1 for n≤40.

   The two runs give 77 and 6 compatible atoms respectively, and **all** of them are in list (6) with the predicted alternatives (I2/II1/II3 give `s|n`, II2 gives `Ln≡1`, I4 gives `4b²t`). No I1 or I3 atom appeared. These toys use C that only satisfies what the proof of (6) uses (`2|C`, `s|C`, `q≡−L (s)`, size), not the exact §3 C.
4. **Other controls.**
   * The 4545 inline script passes.
   * Separately, `HF=GH` holds at n=4545 for `F=(1,3,7,1,1,10,1241)=rev G`, with `q=8387>n`, so the portal lemma is not in play.
   * The F4 pair `(1,290,29),(841,10,29)` is an actual non-symmetric winding-one pair at 3361.

Compact replay of item 2 (abbreviated; the full scripts were not committed per assignment): build `pair(X,Y,p)` from (2), check `H·word(F)=word(G)·H`, and run the per-run linear zero test mod p on F, G and their reverses.

## 3. Required fixes (all minor)

* **R1 (§7, form).** State that the two finite examples have `p≡89, 53 (mod 840)` and illustrate only (4)–(5), (2) and the portal geometry. Alternatively, replace them with primes `p≡1 (840)`. Add a replay command for them, as is done for 4545. At present nothing in the repository replays them.
* **R2 (§0 Result / Thm part 1).** "All switch allocations" is only literally true up to tape exchange. Say that (5,1) and (4,2) are the exchanged pairs `(G,F)`, which have the same diagonal set and are also portal-free.
* **R3 (§0 Label).** Add that the finite §7 checks are illustrative EVIDENCE with an inline replay. The label currently reads as if everything were PROVED.
* **R4 (notation).** Several symbols are overloaded:
  * X: a list in (2), and the real scale in §3;
  * W: `log X`, and the list W₀;
  * T: `38^J`/`8^J`, and the summation bound in (8);
  * D: `H₀` in §2, the exponent D in §4, and `D(M,x)`;
  * C: the cofactor, and absolute constants C, C₁.

  Rename at least the §3 scale and `log X`.
* **R5 (§3 I1, one phrase).** In "O(C²n²)", say that the bound uses `j₀,k₀≤4CA²d` individually, since both are at least 1, together with `A²d≤n²/4`.
* **R6 (optional, §3/§4 clarity).** (6) in fact forces `n≥s/L` for every compatible atom. So atoms whose cofactor is made of earlier fixed pins (for example modulus `q·q₁`) are excluded **deterministically** once `Z≫L·n`, not only through `C₀` in (11). This is worth a sentence, because the earlier pins are fixed rather than random.

## 4. Coverage pinned / not checked

**Checked:** all of the above, together with the screens F1–F4 as they bear on my scope.

**Not checked:**
* §2 Lemma (both directions, (3));
* §4 potential argument and the moment bounds (8)–(10), (12);
* §5 STEER transfer;
* §6 depth and height bounds (13) and the Bézout/floor semantics, apart from the interface statements listed in §1 above.

**Upstream taken as stated:** EISEN §§5,9,10 (realization, character), SWITCH §§1–2, MINWIND §1, SPLICE §1, TILT §1 and z78 §6.

**Not done:** no external priority search, and no exhaustive (1,5) enumeration.
