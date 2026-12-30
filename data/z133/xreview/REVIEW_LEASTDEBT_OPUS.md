# Hostile cross-lab review: z133 LEASTDEBT (Opus)

Target: `notes/z133/LEASTDEBT.md` at `c535c22c9`. The diff `64dabdfcc..c535c22c9` touches only this note (83 lines);
there are no scripts or data to audit.
Reviewer: Claude Opus (Anthropic), independent of the Astra author. I made no changes to the work.

**Verdict: ACCEPT-WITH-FIXES** (the fixes are minor and about form and scope). **Triage NULL agreed.** STATUS delta: none.
No CLAIMED proof of ES. No major flaw found.

## 1. What was checked line by line (by hand)

**§1 setup.** For `p≡1 (8)` and `q≡3 (4)`, both `X=(p+q)/4` and `Y=(pq+1)/4` are integers. I checked identity (2) for
all three rows by clearing denominators:
* X:II: `4Gabc = pc+(b+ah²) = c(p+q)`.
* X:I: `4Gabc = pc+(b+pah²) = c(p+q)`.
* Y:I with T=1: `pc+b+pah² = b(pq+1)`.

Since every h=1 row gives a unit-fraction triple, `H=1 ⇒ ES` holds. `H≤D` holds by definition: H minimises over a superset
of rows. The sentence says "Consequently", but the inequality does not follow from (2).

The "payment at pY" equivalence is correct, and I re-derived the converse. Write `q/Y=1/m+1/n` with `g=(m,n)`, `m=ga₁`,
`n=gc₁`. Then `Y(a₁+c₁)=q g a₁c₁`. Since `(a₁+c₁,a₁c₁)=1` and `(q,Y)=1`, this gives `a₁c₁|Y` and `q|a₁+c₁`.

**`h⁴<p ⇒ p∤k`.** I checked `qk = 1+4Ga²h²`. Since `(p,Y)=1`, p cannot divide G or a, so p divides b. The chain
`a≤c+j≤2cj`, `h²≥2Gcj`, `h⁴≥4G²c²j²≥2Gc·a=2Y>p` is correct. In addition `k≡3 (4)` and `x=(p+k)/4=Gab`, so the row
really is a CHARGE Type I lift with `u=ah`, possibly at `k≥p`. The CHARGE §1 interface is consistent:
* `d=(ah,ab)=a` when `(h,b)=1`;
* multiplying `qc=b+Tah²` by 4Ga gives `q|T+4G(ah)²` with `T=p` in II and `T=1` in I (in I, after cancelling the unit
  p).

The gcd reduction `(ja,b/j,c/j,h/j)` keeps both the product and the equation, since `(q,b)=1`.

**Nonemptiness.** A Dirichlet prime `q≡3 (4)` with `(q/p)=−1` makes `−p/4` a square, which gives X:II with `a=G=1`. This
shows that **H** is finite. **D** (with `q<p`) is not shown finite by this, but the theorem is vacuous when `D=∞`, so
nothing breaks. The z127 LEAST comparison is correct:
* odd index `[G:H]` forces `−1∈H`;
* reducing the exponents mod 2 gives a squarefree `d|X` with `−1≡d s²`, so `−d≡(ds)²`;
* LEAST's k may be `qh` composite, but composite `q≡3 (4)` with `q<p` is admitted, and the cost is at most `k/2`.

**§2 activation ⇔ row.**
* Reverse direction: `(X,q)=(p,q)=1` and `(Y,q)=1` make a, b, c and h units. Then `−ab=(ah)²` (X:II), `−G=(2ah)^{−2}`
  (X:I) and `−ac=(ah)²` (Y:I).
* Forward direction, the costs (3): X:II with `(b,a)=(d,1)` needs `h²≡−d` (cost r); with `(1,d)` it needs `h²≡−1/d`
  (cost 1/r). X:I with `(X/d,1)` needs `h²≡−X/(dp)≡−1/(4d)` (cost t). Y with `(Y/d,1)` gives t, and with `(1,Y/d)` it
  needs `h²≡−d/Y≡−4d` (cost 2r).
* Positivity: the quotients are positive, and `h≥1` is forced because q cannot divide b or c.

**Theorem.**
* *Part 1.* With `u=|t|_q`, we have `|2t|_q=2u` or `q−2u`. Either way `J≤u≤(q−J)/2`; in the first case use `u≤q/4`.
  This gives `Δ≥0` and `−Δ≤3u−q≤Δ/2`, and choosing the sign gives `A≡3t`, `|A|≤Δ`.
* *(4).* `4dA²≡36d/(4r²)=−9`. ✓
* *Part 2.* `2AB≡18rt=9`. The integer `2AB−9` is odd, so it is nonzero and `q≤9+2Δ²`. No primality of q is used. ✓
* *Part 3, `−e` square.* `q|9+4eA²` and `0<9+4eA²<q`, a contradiction. ✓
* *Part 3, `e` square.* Make d squarefree, put `j=(e,d)` and `d′=de/j²`. Then `d′|X` (squarefree with primes of X) and
  `d′` activates. From `dA²≡d′A′²` we get `jA²≡(e/j)A′²`, and both sides lie in `[0,eΔ²]` with `eΔ²<q`. So the
  congruence is an integer equality. `A≠0` because `q>9` and `q≡3 (4)` rule out `q|9`. Hence `j²A²=eA′²` with e
  squarefree and `e>1`, a contradiction. ✓
* The dimension count `ω(q)−1` follows from CRT: `(ℤ/q)^×/□` has rank ω(q), and −1 is a nonsquare because some prime
  factor of q is `3 (4)`. ✓
* **Known-factors corollary.** If `q≡7 (8)` then `8|p+q`, so X is even. If `p≡1 (3)` and `q≡2 (3)` then `3|X`. The
  residue left at prime `q>9` is `3 (8)` and `1 (3)`, that is `19 (24)`. ✓ (This implicitly needs `p≡1 (24)`.)

## 2. Independent replay

I used throwaway `mktemp -d` scratch, `ulimit -v 1e6`, single process, about 30 s each run. Nothing was committed apart from
this file.

**(a) Per-label test at real inputs.** For each label q (`q≡3 (4)`) I computed `J_loc` = the exact minimum h over **all**
rows of (1) at that label: all divisor pairs, both X types, and least square roots by table. I then checked parts 1–3 and
the 19-mod-24 corollary with `J=J_loc`. Since `J_loc≥H`, and `J_loc≥D` for `q<p`, this check is *stronger* than the
theorem for either J.

Inputs:

| n | labels q< |
|---|---|
| 73, 97 | 1200 |
| 193, 241, 409, 1201 | 1500 |
| 2521, 3361 | 1300 |
| squares 49 and 121 (F1) | 800 |

Results:
* 2,519 active labels (1,436 X and 1,083 Y) with 0 violations.
* At every minimal row, identity (2) checked in exact fractions.
* activation ⇔ row: 0 mismatches.
* `p∤k` and `k=4Gab−p` checked on all 192 Y-minima with `h⁴<p`.
* **D=1 at all eight primes.**
* The part-3 hypothesis `q>9+4eΔ²` held at **0** real labels, and the 19-mod-24 hypothesis also at 0. At actual primes
  the content of the theorem is therefore essentially vacuous, as expected for a NULL restriction at a hypothetical
  `H≥2`.

**(b) Abstract lemma, to exercise the near-floor region.** For primes `11≤q<3000`, `q≡3 (4)`, and squarefree units
`d<60` with `−d` square, I set `J=min(|t|,|2t|)` (at Y, also r and 2r) and checked the following:

| check | instances | violations |
|---|---|---|
| (4): `|A|≤Δ` and `q|9+4dA²` | asserted for all | 0 |
| part 3 for `−e` square | all d | 0 |
| part 2 | all d | 0 |
| part 3 for `e` square, pairs `(d, d′=de/j²)`, `e<60` | 68,854 | 0 |

The floor in part 1 is sharp: 19 cases have `Δ≤3`, for example `q=31, d=21, J=10, Δ=1`. Part 2 is near-tight in 4 cases
(`q≥2Δ²`).

**Observation (optional sharpening).** In every tight case, `9+4dA²=3q`. This is forced: `9+4dA²≡1 (4)` and `q≡3 (4)`, so
the cofactor is `≡3 (4)` and hence at least 3. In the `−e` branch of part 3 the condition can therefore be weakened to
`3q>9+4eΔ²`. The `e`-square branch, part 2 and the corollary do not obviously improve.

## 3. Critique and required fixes

Required fixes, all minor:

1. **§0 Review line.** Replace "none" with this review (and any others).
2. **§2 part 3 and the corollary.** "each prime factor r of X" reuses `r`, the square root from (3). Rename it (for
   example to ℓ or s).
3. **§0 Scope.** Add one sentence saying the constraints are nontrivial only when H is large. Replay: `D=H=1` at all eight
   tested `p≡1 (24)` (73…3361), with zero real labels in the part-3 regime. As written, the Result line can read like a
   structural statement about actual primes.
4. **§1 and the §2 preamble wording.** Three passages are unclear:
   * "This works also near squares, but does not produce a divisor at a moving modulus (B2)": say what "near squares"
     means and cite the B2 entry.
   * "can put the rational one first in size": unclear.
   * "Consequently `H≤D`": it is definitional.
5. **F1 row.** State that the theorem itself uses only `(n,q)=1` and no primality or non-squareness. It therefore holds
   verbatim at odd squares `n≡1 (8)`, which is consistent because it asserts no solution. Only the Dirichlet nonemptiness
   of H uses the split prime. The replay at 49 and 121 found no violation.
6. **Corollary.** Write "if `p≡1 (24)`" (the hard classes) explicitly, rather than "at a hard prime … if also `p≡1 mod 3`".

Optional: the factor-3 sharpening above.

**Challenges considered and dismissed.**
* *Does H exist when the rows are unbounded in q?* Yes: it is a minimum of positive integers over a set shown nonempty.
* *Does the theorem need J attained at the tested label?* No. The proof uses only `J≤` the costs at that label, and the
  note says so correctly.
* *Pooling across shifts?* No. All certificates live on the same N at one q.
* *Composite q in part 2?* Handled: only oddness is used.
* *A row with `h=0`?* Impossible, because `(q,N)=1`.

## 4. Coverage and what was not checked

* Not checked: z127 LEAST's analytic inputs (I used only its stated odd-index conclusion), CHARGE beyond the §1
  congruence form, priority or literature, and asymptotic behaviour.
* The replay ranges are small (q up to 1,500), and H was not computed exactly. That is not needed, because the per-label
  check with `J_loc` implies the theorem at the tested labels.
* There are no tests at an actual `H≥2` prime: none is known, and every tested prime had `D=1`.
