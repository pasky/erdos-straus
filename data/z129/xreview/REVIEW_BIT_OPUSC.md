# Hostile review of z129 BIT at `4a5bc1a02` (Opus, side agent z129-rbitc)

Object: `git show 4a5bc1a02:notes/z129/BIT.md`; the diff `9407b4a34..4a5bc1a02` touches only that note (§0 label/scope/triage lines and the new §4). No scripts or data are in the lane diff. The parents SIGN (`d7d5ef947`, at `4a5bc1a02`) and CHARGE §3 (worktree copy, the lock cited at `8c30c331b`) were read so that the §4 notation and the §§1–2 interfaces could be checked.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, no major flaw. The §4 mathematics is correct as literally stated. Its framing overstates what the s=O(A) example blocks. §§1–3 check at sketch level.
**Triage:** agree. §§1–3 NULL (partial forcing); §4 METHOD-CX, scoped. STATUS delta none: agree.

## 1. §4 line by line (hand check)

Notation is SIGN §1: Type II, `n=(p+4Gu²)/k`, credit `C=Gd`, debt `h=u/d`.

* **(5) ⇒ χ(n)=−1.** `−4p≡ℓ^{-2}` is a square mod n and `(−1/n)=−1`, so `(p/n)=−1`. Since p≡1 mod 4, `χ(n)=(n/p)=(p/n)=−1`. ✓
* **Exhibited lift.** With `r≡s/ℓ`: `(4br)²≡ℓ^{-2}≡−4p`, so `n|p+4b²r²`, and k≡3 mod 4. Then `x=b(sp+br²)/n`, so b divides the credit `(br,x)`. For large p, 0<k<p. ✓ (The debt of this lift is not bounded. That is fine, because it only witnesses SIGN's item 3.)
* **`b|C|bs`.** SIGN §1 gives `n≡−1 mod 4Gd`, so `4C|n+1=4bs`. ✓ Also `u=Ch/G`, and `j=bs/C` divides s.
* **(6).** Multiply `n|p+4C²h²/G` by G, substitute `p≡−1/(4ℓ²)`, and use `4C≡1/j` (because `4Cj=4bs≡1`). This gives `ℓ²h²≡Gj²`. Multiplying by `4C/G` gives the second congruence. ✓
* **Square case.** Take G=a². Then `ℓh≤(2s−1)(b−1)<n/2`. Also `a²j²≤Cj²=bsj≤bs²`, so `aj≤s√b<n/2`. The congruence therefore forces `ℓh=aj` (the minus sign is impossible, since `0<ℓh+aj<n`). Now a and j are built from primes of bs, and `ℓ∤bs`, so this is a contradiction. ✓
* **"In particular" construction.** Here n≡−1 mod `4s·lcm(1..A)³` and n≡1 mod ℓ. So `lcm³|b`, and `4sb≡2 mod ℓ` gives `ℓ∤b`. Also `ℓ<2A≤s<2s`. ✓ Consistency with the positive theorem: at s≤S=A/10, every prime ℓ<2s is ≤A and divides B|b, so the hypotheses cannot hold. There is therefore no clash with SIGN §4 or BIT §1. The window `(A+1)/4≤s<ℓ/2` is untouched by either result; the note's "not by much" is fair.
* **All coefficients.** The n-progression forces s≡1 mod rad(2b), and r∤s for every odd prime r≤4ℓ²b³ with r∤b (the latter because `4bs≡2 mod r`). So every prime of s exceeds 4ℓ²b³, and ℓ∤s.
  * For j>1: `j>4ℓ²b³`. Then `4(C/G)ℓ²h²≤4Cℓ²h²<4ℓ²b³s/j<s`, and `j≤s<n`. Hence equality holds, so ℓ|j, which is impossible. ✓
  * For j=1: `G≤bs<n` and `ℓ²h²<ℓ²b²<16ℓ²b⁴<n`. Hence `ℓ²h²=G`, so ℓ|G|bs, which is impossible. ✓
  * Using Dirichlet rather than "s prime" is necessary: requiring both s and 4bs−1 prime is a Dickson-type open problem. Good.
* **Realization.** The moduli 840, n, m, t are pairwise coprime: n,m>7 are primes, m≠n, t>m. All residues are units (`ℓ<n`, `m>4b`, `t>H`). p≡1 mod 840 is a Mordell class, and t and m are split for −p.
  * Debts: `t x₀=p(t+1)/4+H²`. Here (t+1)/4 is odd (t≡3 mod 8) and ≡1/2 mod every odd r|H. So `(H,x₀)=1`. ✓
  * `x₁=H(p+Hb²)/m`, so `(b,I)=1` and the credit is exactly H. ✓
  * The CHARGE (2) inequalities have fixed left sides against k→∞. ✓

Every claim in §4 is correct as written.

## 2. Substantive critique of §4 (main finding)

The s=O(A) example only blocks the **square class** `G=a²`. SIGN §4's own mechanism uses `G=g a²` with nonsquare g, and that route stays open in exactly these instances. When `lcm(1..A)|b`, every prime l≤A is a residue mod n (SIGN §3). So all nonsquare g built from primes ≤A are available.

Replay (scratch `/tmp/bitrev.G0MSZ5/c.py`, sympy via `uv --with`). The test enumerates every `C` with `b|C|bs`, every `G|C` and every `h<b`, and solves `n|pG+4C²h²` with `p≡−1/(4ℓ²) mod n`. Any solution is a genuine lift for large p, because `nx=bsp+C²h²/G` gives `C|x`.
* Instances: 44 "in particular" instances with A=2..8, the stated ℓ and s, and four n per (A,ℓ).
* Square-G drops: **0**. This confirms the note.
* Nonsquare-G drops with `h<b`: found in **36/44** instances. Examples:
  * A=4, ℓ=5, s=8, n=3,151,871, b=98,496: min h=615.
  * A=8, ℓ=13, n=3,831,238,655,999, b=59,863,104,000: min h=39,721,693.

So these favorable bits *do* pay b and drop the debt, often by a large factor. Whether those drops are minima at their own levels was not checked.

The text is literally scoped ("in a single squareclass", "with square coefficient"). But the §4 title ("A favorable bit need not suffice for larger multipliers"), the first sentence ("maximizing over all square multipliers … cannot uniformly beat the first missing prime") and the closing "preclude a uniform short-root lemma at such larger s" invite the reading that s=O(A) is blocked. It is not. Only the astronomically large s of the "All coefficients" case (s>4ℓ²b³ with b fixed) blocks all classes.

Further remarks:
* In §4 b and s are fixed while p→∞, so b≪p^.05, A is a free symbol rather than A(p), and the arrival is not in Ω. §0 and §4 say this ("outside the asymptotic supply"), so this is acceptable. But "even if b contains lcm(1,...,A)³ … at s=O(A)" should say that A is not tied to p.
* The obstruction concerns Type II recipients crediting b. These are exactly the labels `4bs′−1`, so varying s is covered. Type I recipients are not covered, and other credited divisors are not covered either. The closing sentence lists what is not excluded but omits Type I.

## 3. §§1–3 (sketch-level check)

* **Parameters.** `log P≈20J log L=.005L`, `log B∼3A=.0003J`, `|Ω|∼X2^J/(PB)`, `S=A/10∼cL/log L`. ✓
* **Set T.** Reciprocal mass `(log 2)/8` with GRH error `≪L²/L⁴`. The r-sum bound comes from GRH at moduli ≤L for r≤L, and from at most 16 large prime factors for r>L. The product is bounded below via C. Pair overlaps are `O(1/tt′)`. Moments ≫1 and O(1) with Cauchy give a positive fraction of q. ✓
* **Root discrepancy.** Relative error `P/√Q=p^{−.0175}`, against the main term `exp(−.3J)=p^{−o(1)}`. At most o(J) primes of P divide j≤exp(.02J). Markov, the union bound and Erdős–Turán give `≪exp(−.02J)`. The interval length is `≫exp(−.0013J)`. Requiring `z<m` needs `m>2X/B`, which holds. ✓
* **Counting.** `≫J` dyads; at most 23 prime divisors q of `4p+b²≤5p` with `q≥p^{.045}`, so `≫|Ω|/log L` distinct b in Ω. ✓
* **Deletion.** `√A log²(fA)≈L^{.64}=o(A)`. `PB√(8XS)=p^{.03}<X`. Common primes of f and P divide `1+64ps²`, as in the §1 exclusion. The loss is `|Ω|SL2^{−L^{.04}}`. ✓
* **Coefficient divisibility.** `ga²|lcm³` exponent by exponent. ✓
* **§3 implication.** For every b, `∑_{s≠u}=(∑χ)²−S≥−S`. So the bad set contributes `≫|Ω|S²/log L` against the `|Ω|S` diagonal. This needs `S/log L→∞`, which holds. ✓
* **Inheritance.** §2 depends on SIGN §§2–4 and inherits its review status. SIGN §0 says "Review: pending", although `REVIEW_SIGN_OPUS*.md` exist. I did not re-audit SIGN §3's hyperplane lemma.
* **Is the §3 estimate realistic?** It is a short quadratic character sum of length `p^{.05}` over progressions modulo `p^{.005}`. That is far below Burgess range, and GRH does not obviously help. The note correctly says it is open. "One-sided o(1/log₂p) … sufficient" is fair.

## 4. Required fixes (by location)

1. **§4 title and first paragraph.** Say that at s=O(A) only square coefficients are blocked, and that all coefficients are blocked only at s>4ℓ²b³ (b fixed). Replace "square multipliers" with "square coefficients `G=a²`, at every multiplier s". Add one sentence saying that nonsquare g from SIGN §4 remain available there, and do give drops in replayed toys (cite this review).
2. **§4, "In particular".** State that A is a free parameter, b is fixed as p→∞, and the arrival is not in Ω.
3. **§4, last paragraph.** Add Type I recipients and other credited divisors to the list of what is not excluded. Weaken "preclude a uniform short-root lemma at such larger s" to "… based only on the square class at s=O(A), or on any class at s>4ℓ²b³".
4. **§0 Review line.** Cite this review once it is applied. Optionally note SIGN's review state.

## 5. Coverage and what was not checked

* **Checked by hand:** all of §4; §§1–3 at the exponent and sketch level.
* **Replayed:** the §4 congruence obstructions.
  * Case 1: the 44 instances above, plus a sweep over s≤3, n<2·10⁵, ℓ<60. Zero square drops when ℓ<2s. When ℓ≥2s there were 109,877 drop instances, confirming that the hypothesis is needed.
  * Case 2: 36 instances, b∈{2,3,4,6,10,12}, two ℓ each, s prime >4ℓ²b³. Zero drops for any G. Sanity check: 12 of 2,229 arbitrary s had drops.
* **Not checked:** a full end-to-end realization with an actual prime p, brute-force minima at k₀ and k₁, and the lock inequalities at a concrete p. The script `r.py` hit its 600 s timeout and was not rerun, at the director's instruction. Also unchecked: whether the nonsquare-G drops attain the minimum at their levels; an independent re-proof of the GRH inputs and SIGN §3; priority. No Lean.
