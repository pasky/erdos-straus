# Hostile cross-lab review: z136 FOLD (`notes/z136/FOLD.md` at `94ea0c03e`)

Reviewer: Opus 5.5 (Claude side), reviewing Astra work. Internal review only; no external referee.
Diff reviewed: `git diff fe0055107..94ea0c03e` (only `notes/z136/FOLD.md`, no scripts or data were committed).

## Verdict: ACCEPT-WITH-FIXES

§§1–4 (the main structural theorem) hold as stated. I checked them line by line by hand and with an independent
exhaustive replay; I found no gap. §5 (the density theorem) has **one real but local error**: planting rows 3–4 must exclude
`3|t`. Below it is a counterexample. The fix is a congruence restriction, and the theorem survives it. Nothing here
proves ES. There is no CLAIMED item, and the scoping in §0 is accurate.

Triage: agree **BARRIER-SCOPED**, STATUS delta none. The §§1–4 classification is clean and reusable: every multi-row
inverse class is a star around the unique centered ordinary row, with two leaves only at ★. It could be merged into the
PLAIN/CRUX line as proposed.

## Required fixes (by location)

1. **§5 planting table, rows 3–4 (`h=2` / `h=4`, `G=1, u=3, t=(n+1)/12`) and the sentence "since `p=l u v−e` and `(u,v)=1` by
   primality and `n≡−1 (3)`".** This is false as written. From `n v=p c+u` we get `3|v ⇔ 3|c ⇔ 3|t`, and `n≡−1 (24)` does not
   exclude `36|n+1`. When `3|t`, the true primitive coordinates are `u′=1` (`C=gcd(A,B)=3t`, `G′=9`). A pair with `u′=1` always
   passes (4), so the planted near pair is a ★ leaf, not an isolated singleton.
   *Counterexample (replayed):* `n=71≡−1 (72)` (`t=6`, `A=18`).
   * `h=4`, `p=169681` (prime, ≡1 mod 840, ≡−9 mod 71): the class of 71 is `{(18,4780,2) ord ★, (18,344142,144) h=4, …}`.
   * `h=2`, `p=393961`: the class contains `{(18,5549,1) ord ★, (18,399510,72) h=2}`.

   For controls take `n=167` (`t=14`, `3∤t`). Both prices give singleton classes, at `p=278881, 419161` (`h=4`) and
   `193201, 473761` (`h=2`); `n=23` and `n=47` likewise.
   **Fix:** require `n≡23 or 47 (mod 72)`, i.e. `n≡−1 (24)` and `n≢−1 (36)`, which is still a positive-density progression
   for the PNT. Replace the justification with "`(u,v)=1` since `3∤t` and `3∤e`". The second fact holds: `en=p+9l≡1 (3)`. The
   rest of the §5 proof is unaffected.
2. **§1, "If `p|G`, the first term `ph/D` in the equation multiplied by p is at most 2 or equals 4 …"** The sentence is
   garbled. Rewrite it as follows: "multiplying the identity by p gives `4−1/A−1/B=h/(D/p)`. The left side lies in `(2,4)` for
   distinct positive A,B, while `h|4` and `D/p∈ℤ` force the right side `≤2` or `=4`." The argument itself is correct.
3. **§0 Extension: "hard primes".** The term is undefined in the note. Say "primes with least quadratic nonresidue `>H`",
   as in the §5 statement.
4. **§0 Review line.** Update it to cite this review. The "Static meaning of the price" paragraph (QUOTIENT interface) was
   not audited (see coverage), so either mark it as an unreviewed side remark or have it reviewed with QUOTIENT.

Optional:
* §3, example `p=141481`: `T=9` gives a repeated 3 as well as the repeated 2. Saying so would avoid suggesting that 2 is
  the only repeat.
* §5: the statement that the class cuts the allowed unit digits by a proportion at most `φ(840)2^ω(n)/φ((W,n))` deserves
  one more line, covering prime powers of n below Y.

## What I checked by hand

* **§1 normalization (2).** Derived `ph=4Guv−G(u+v)/C` and the step `p∤G ⇒ C=Gt`. Checked `e=(u+v)/(ht)=wuv−p ∈ ℤ_{>0}`,
  `ne=p+wu²` and `nv=pc+u`, and pairwise coprimality of `u,v,c`. For the sign: `(n/p)=−(w/n)`, which is automatic at `h=1,4`
  and forces `n≡7 (8)` at `h=2`. Checked the parities `t` even at `h=2` and `e` even at `h=4`, `e+w≡3 (4)` in all three
  cases, and price symmetry. Small-end lemma: `A=D·t/v<(ph/2)(2/(he))≤p`, which is correct and is what makes my enumeration
  below complete.
* **§2 test (4).**
  * Checked the integrality of j and k, and `jf=Gu²k` from divisors alone. Checked the substituted identity, both
    instances of (5), the parity exclusion (D even preserves the parity of m) and why the negative case is void at `h=1`.
  * Checked `z≥0` via `k<hGt`, then `j=G` from gcd 1, `k=b` from `z<u/(4G)`, and the converse via (6): `d−bu²=bn`,
    `f=bu²|A²`, `u<v`, new partner `<p`.
  * The SMALL §4 (11) descent was re-derived; it is correct.
* **§3.**
  * At most one near row per slot: the 2-adic valuation of `wu²` is in {0,1}, against `16|s` from the positive-case
    descent. That descent uses only `r≡s (n)` and that r,s are divisors.
  * At most two ordinary rows per slot, and not two ordinary plus a near row.
  * Every collision contains the unique centered row. (7) and the fractional-part argument give `u=1`, i.e. ★.
  * Converse ★ construction and the price patterns `1,2,4` / `1,1,4`.
  * Valuations `max(v₂(bu²),v₂(G²t²/b))=2v₂(t)−v₂(b)` and the parity flip of `t/(2b)` under (6) at `h=2`. Checked
    against the ALLOY §2 repeat criterion: `A(UVt)²` is not fourth-power-free.
* **§4, line by line.**
  * `s_i>0`, including the `J=d₀` case. (8) was also replayed numerically. Reversal swaps the diagonals; `k` and `r` are
    common by the count of L minus R and by length.
  * The prefix-substitution argument for `U_j=pref_r(H_i)`, and the derivation of (9) using the palindromic C.
  * Overlap ≤1 and the L-run bound `max(e_i−1,v_i−1+[e_j=1])`, which uses `v≥4` so that no runs merge across R blocks.
    The offset table A–D is complete: every R start, with the `e_j=1` merge excluded mod 4.
  * Case A: A at both indices, `v` common, Cayley–Hamilton with equal initial values, then `c|vp`, `c>v`, so `p|c`, which
    contradicts the sign.
  * Case B: B/C offsets, B/D via `z_j=e_i<m`, B twice gives `e|a_i`.
  * Case C: C twice, and C/D via the R-run lengths `e_i−e_j`, `v_j+1 ≢ 2 (4)`, ending in LRR vs RRR.
  * Case D: D twice, mod-2 reduction of Z to F, `f` even and `≥e_i,e_j`, initial R runs `z−f=2+[f=e_j]` with z odd.
  * All cases close. Primality is used exactly at `c|vp`, as F3 says.
* **§5 logic.**
  * The positive-depth parameter count `n≥(4Glb)³`. The `n>√P` trivial count and the `n≤√P` BT and fixed-W PNT split.
  * Deletion `O(Y^{−2/3+o(1)})` against planting `≫(log Y)^{−4J}`.
  * The planting signs `(−5/n),(−4/n),(−18/n),(−9/n)=−1`. `V≡2 (8)` in row 1, which gives prices 1,2,4.
  * The local squarefreeness conditions on `p+5` at 2, 3, 5, 7, and distinct planted classes.
  * Apart from fix 1 I found no error. I did not audit the BT/PNT constants.

## Independent replay (scratch only; nothing committed besides this file)

Scratch dir `/tmp/foldrev.drOx7t`, `ulimit -v ≤3 GB`, one process, each run under 45 s.

* **Engine** (`pairs.c`, own code, md5 `1cce362e…`). For each prime `p≡1 (8)` it takes every `A<p` with Jacobi
  `(4A−1/p)=−1` and every divisor d of `4A²` with `n|1+4pd`, and outputs the row and its price `h=d/(d,A²)`. By the §1
  small-end lemma this enumeration is complete.
* **Coverage.** All 1,029 primes `p≡1 (8)` up to 40,000, giving 50,593 rows: 26,237 with h=1, 9,699 with h=2 and 14,657 with
  h=4. Classes: 26,295 singletons, 8,088 three-row (5,660 with prices `{1,2,4}`, 2,428 with `{1,1,4}`), and 17 two-row
  (16 with a price-4 leaf, 1 with a price-2 leaf, all `T>1`).
* **Zero violations** (`an.py`) of each of the following:
  * (2) and its congruences; price symmetry.
  * Every multi-row class has a unique centered ordinary row, and every other row shares a slot with it. No disconnected
    class.
  * ≤2 leaves; 2 leaves ⇔ ★ (`d=gcd(A,B)`); the two leaves sit at opposite ends; price patterns as claimed.
  * Per slot: ≤1 near row, ≤2 ordinary rows, never 2 ordinary plus a near row.
  * Two near rows in a class ⇒ ★ with the even endpoint ≡2 mod 4.
  * In every two-ordinary class, both rows have `16|d` or `16|A²/d`.
  * Test (4), applied in **both** slot orientations of every row (101,186 tests), agrees with the actual existence of an
    ordinary partner (smaller carry for ordinary inputs). It never passes at the larger slot. When it passes, `f=bu²`, the
    partner is unique, and the new label is `B−bp<p`.
* **Identity (8)** (`w8.py`) verified exactly on all 11,648 wrap rows with `s>0`; the 16,176 with `s≤0` are not applicable.
  The `t=1` value `v+e₁e₂v³` was verified for `e₁,e₂≤6`, `v∈{4,8,12}`.
* **Falsifier probe** at composite `p≡1 (8)` up to 6,000 (not claimed by the note). The normalization breaks (`p|G`-type
  failures, 1,333 rows with non-integral t), as F3 anticipates, but no disconnected class appeared.
* **Finite examples.**
  * `p=3361`: the star `(25,170,5)`, `(25,16975,500)` with h=4 and `(170,16830,3400)` with h=2. It is ★ with b=5, U=5, V=34.
  * `p=141481`: `A=180` with `(180,157420,800)` (h=2) and `(180,15939,81)` (ordinary), from a full enumeration at that p.
    `(1,20,1771,9)` satisfies `U+V=(4bUV−p)T`.
  * `p=1038601` (prime by trial division through 1019): rows `(546,1119006,2352)` h=4 and `(546,80405,169)` h=1. Checked the
    sign, `(1,42,6185,13)`, `6185=5·1237` with 1237 prime, and `42·6185·13` squarefree, so there is no repeat by ALLOY §2.
    No full enumeration at this p.
  * `p=5569`: all 13 rows are in singleton classes, so ★ is absent, confirming the "PROVED relative to FRONTIER §2.1" item
    independently. `(63,89,4)` h=4 and `(84,3724,224)` h=2 are present (there is also `(114,294,24)`, h=2). The seven
    depth-1/depth-2 residue lists were replayed exactly, the depth bounds checked against `n<4p` (`x=7`: 24359>22276; depth 2
    `x=2`: 70487; depth 3: 137903), and `(2,1,701,18)` checked.
  * `p=409`: 8 rows, all singletons, matching the F4 claim.
* **§5 planting rows** checked on instances:
  * row 1: `n=59`, `p=304081`, ★ with prices 1,4,2;
  * row 2: `n=31`, `p=68041`, ★ with prices 1,1,4;
  * rows 3–4: `n=23`, `n=47` give singletons, `n=71` fails (fix 1).

## Not checked

* The "Static meaning of the price" paragraph and its QUOTIENT §1 interface.
* ALLOY §§5–6, the disjoint-list-output test, which §5 bullet 3 and the "no disjoint list output" claim import. I used the
  ALLOY §2 repeat criterion as stated.
* The analytic constants and uniformity in §5 (BT range, digit-proportion bound, the `O(1/log Y)` second-prime loss).
* The correspondence with WINDSEMI §§11–13, and priority.
* Engine coverage beyond `p≤40000` (plus the single primes listed above).
