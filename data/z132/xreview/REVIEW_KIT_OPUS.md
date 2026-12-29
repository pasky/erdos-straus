# Independent hostile review: z132 KIT at `99b57a0c9` (Opus)

Reviewer: Claude Opus (side agent z132-rkit). Object: `git show 99b57a0c9:notes/z132/KIT.md`. The diff
`471e59584..99b57a0c9` contains only this note: no scripts, no data, no certificates.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§2–4, and the bank construction of §1 is correct
as an argument at the interface. The required fixes concern the label, scope and wording. No CLAIMED proof of ES, no
major flaw. I agree with the triage: **NULL** (pointwise partial transfer), STATUS delta none.

## 1. Coverage: what I checked and what I did not

**Checked by hand, line by line:**
* §1: the incidence counting, the assignment of q to banks, the overlap constant D, the identity `|Ω|/l≍N2^J/R`, the
  partition step, the diffuse case threshold, and the parameter check at Z=w^1.2, T=exp(Z). The last was checked only
  against the text of CUT `31da71e96` §§2–4 and the conditions as stated in PRIMITIVE §1/§3/§4 (`471e59584`).
* §2: all of it. That covers the choice of P′ and g′, the GRH margin, the Erdős–Turán and cosine-product mean, the
  Markov and union steps, the lower linear sieve, the derivation of (2), and the distinct-arrival count.
* §3: all of it. That covers A, C, the operator norm, tr A², the off-diagonal Gram bound via GRH, the diagonal δ, and
  Hilbert–Schmidt Cauchy.
* §4: the count of characters, the atoms of the pushed-forward laws, the Markov and union steps, the odd-subset Fourier
  coefficient and its bound, coverage, the class mod 4g, the size of m, the append algebra, (6), and the power
  inequality.

**Replayed numerically** (scratch `mktemp -d`, uv + sympy, `ulimit -v 2e6`, each script under 90 s, single process):
* A. The odd-subset identity `2^{1−n}∑_{|S| odd}∏χ = ∏(1+χ)/2 − ∏(1−χ)/2` (max error 2.5e−16), and
  `|∏(1±z)/2| ≤ exp(−∑(1∓Re z)/4)`: 300 random unit vectors with n≤10, both signs.
* B. `1−ε^j Re z^j ≤ j²(1−ε Re z)`: 20,000 cases.
* C. The cosine second moment over nonzero residues mod r equals `(r−2)/(2(r−1)) < 1/2` exactly, for all primes 3…397.
  This is slightly better than "≈1/2".
* D. A toy Gram/frame check of §3: the 353 primes in (3000,6000], 88 banks of n=12 with overlap D=3 (ρ≈0.997), and 100
  nonprincipal characters mod primes >2Q with uniform ν. The left side of (3), 0.0835 (≈1/n), is at most the exact HS
  bound `(N/W)√(DW/n)·√(tr C²)`=0.614. An adversarial counter-toy used banks inside the kernel of a character mod 7 with
  a point mass: the left side is 1. This shows that both hypotheses (small atoms and large conductor) are needed.
* E. `#{χ of order ≤K} ≤ K^{1+ω}` for (ℤ/B′)^× with odd B′<3000 and K∈{2,3,5,8}: 5,996 cases, no violation.
* F. The Fourier count of odd-subset products `P∏_S q ≡ −1 mod B′` agrees with brute force: 20/20 prime B′ in
  [101,400], with n=7.
* G. The algebra of the append and second-level identities (integrality, `k≡3 mod 4`, `G|x`, `k|p+4Gu²`, debt
  `u/(u,x/G)=b`, credit `=H`): 462 lifts at 60 hard primes near 10⁷, no failure. These are identities, **not minima**.
* H. The exponent margin in §2: `½ln2/100 = 0.003466 > 0.003`, with margin 0.00047·V/w.

**Not checked:**
* the internals of WIDE, CORREL, PRIMITIVE, DENSE and BIT at the new parameters;
* the Hughes adaptations;
* the CHARGE §3 lock, beyond reading its hypotheses;
* the GRH estimate itself, beyond its standard form;
* any minimality of debts in toys;
* onset, effectivity or priority.

## 2. Substance

**§1 (banks).**
* Each retained q has 2^{J+1} roots `z` mod `Pq`, with normalized length `X/(RPq)∈[1/(64R),1/(32R)]`. Since
  `exp(−10⁷Z log Z)=o(1/R)` (because `log R≤450000 Z log Z`), q has at most `C2^J/R` incidences.
* Banks at one b are disjoint, so each q lies in at most `C2^J/R` banks. That gives D, and `∑|A_i| ≫ |Ω|/l ≍ N2^J/R` is
  correct, with `N≍X/(Pl)`.
* Discarding remainders of size below n at multiplicity ≥n keeps at least half. The diffuse threshold `|Ω|/(ln)` beats
  the deletions T^{−1.98}, T^{−8} and T^{−100}, since T^{.98}≫l.
* The parameter check is right at the level I can see:
  * `log(RP)=O(w^1.2(log w)²)=o(w^{5/4})`;
  * `S=T²=U^{o(1)}` (this is why the exponent 1.2 is below 5/4);
  * `m₀=exp(−O(√w))=T^{−o(1)}`;
  * PRIMITIVE §1's conditions are scale-free in Z (`T^{−200K}`, `D²/r_i≪T^{−200}`);
  * "U exceeds every fixed power of T" still holds;
  * `sM≤T³≤T⁸`;
  * the E-test has `O(l+Z)=O(T)` dyads.
* But this is a **re-run of CUT's and its inputs' proofs at new parameters**, not a use of CUT's statements. See fix 1.

**§2 (rough earlier arrivals).**
* `log P′=(.02+o(1))V`, and `(P′+8L³²)L²/√Q′≤exp(−.46V)` for V≥2l. The ≤ o(J′) primes of P′ dividing a frequency up
  to `Z₀^1000` satisfy `log h/(2w) ≤ 5·10^{−4}V/w²`.
* The cosine-product mean is at most `2^{−J′/2}(1+o(1)) ≤ Z₀^{−3000}`, with a small but positive margin (H).
* The truncation at `Z₀^1000` gives a mean discrepancy `O(Z₀^{−999})`. The union over d≤Z₀^{100} fails with
  probability at most `Z₀^{−399}`.
* The sieve has densities 1/d, level Z₀^{100} and errors `O(D′Z₀^{−400})`. The main term is `≫D′/l`.
* In (2), the numerator counts unrestricted pairs and the denominator the retained pairs. This is legitimate as an upper
  bound.
* The t test has t>2l², so `m′≢−1` automatically at the primes of P′. The lock sizes are all p^{o(1)}, since V=o(L).
* The P′ primes cannot divide B′, and 2 is sieved, so B′ is odd and Z₀-rough. The claims are correct.

**§3 (Gram/frame).**
* The identity "LHS = N tr(AC)/W" is exact.
* `‖A‖op≤D` follows by Cauchy and overlap, and `tr A²≤‖A‖tr A=DW/n≤ND²/n` (using W≤ND).
* For distinct primitive characters, χψ̄ is nonprincipal mod lcm. GRH with partial summation gives `≪l^{5.5}/√N`, which
  is better than the stated l⁹. The imprimitive correction is O(l³).
* So `tr C²≤δ+l^{18}/N`, and HS Cauchy gives (3) with l⁹, a little stronger than the stated l^{10}.
* The dimensions are consistent: the vectors live in ℂ^N over **all** primes of the dyad, and the banks are supported on
  retained q. Nothing needs the split subset to be equidistributed.
* Sign loss: only absolute values are taken in upper bounds. This is harmless.

**§4 (low-order resonance).**
* `Ω(B′)≤(1+o(1))10⁶w` and the local groups are cyclic, so the count of characters is at most `K₀^{1+ω}≤n^{.1}` (E).
* The position-wise pushforward ν_j has atoms at most `μ{f_χ|B′}≪l/Z₀`, because the conductor f_χ divides B′ and
  exceeds Z₀. This is correct, including when several B′ collide on one primitive χ.
* Then `√(Nδ)` is negligible, `l^{10}n^{−.4}=o(1)`, and (4) follows.
* The odd-subset coefficient, the bound `2exp(−n/(4w⁴))` and `n≫Vw⁴` are correct. Coverage of every element of every
  quotient of order ≤K₀ follows by orthogonality.
* The class mod 4g is right: an odd power of `−P^{−1}` mod 4g equals `−P^{−1}`.
* The append is right: `B′|(m+1)/4`, `g|H`, `m|F_i` and `log m=O(nl)=o(L)`. The algebra of the second level (G) gives
  credit H and debt b_i, with `B′>b_i` since `Y=X^{10⁸w}`. This is a strict whole-debt decrease in the sense of CUT §5,
  not a payment.
* In (6), failure of the full-group hit forces some χ≠1 with `max|Π±|≥1/(4Y)`, hence `∑(1−εReχ)≤4log(4Y)`. The power
  bound is correct (B).

**Stress points and challenges.**
1. **Strength actually available.** Markov gives much more than `1−w^{−4}`. At the same failure cost,
   `|avg|²≤n^{−.3}` for all listed characters. K₀ could also be raised to `exp(c w^{.2})`, using `K^{2·10⁶w}≤n^{.1}`.
   Neither change touches the real gap, so the conservative choice is harmless. The note should not, however, suggest
   that K₀ is a natural threshold.
2. **The real barrier is dimensional, and the note's last sentence understates it.**
   * Per pair there are `|G|≈Y=X^{10⁸w}` characters, while the frame has dimension N≈X.
   * Parseval gives `∑_χ|avg χ|²=|G|/n` for one bank. Any duality or large-sieve charging of characters chosen *after*
     i therefore loses roughly a factor `Y/N`.
   * The missing statement is exactly a Bohr-set non-concentration claim: no χ has all but `O(V)` of the n bank primes
     near 1 (or near −1).
   * Recommend saying this explicitly, so that a follow-up does not retry (3) with i-dependent lists.
3. **The power trick is slightly weaker than stated, and that is fine.** (4) excludes χ for which some power χ^j has
   order at most K₀ with `j≤√(n/(16w⁴log4Y))`. For example, a χ of prime order >K₀ escapes, so "no upper bound for its
   order" is correct.
4. **Falsifiers.**
   * F1 holds through the t mechanism: at `p=s²`, `(−p/t)=−1` for every `t≡3 mod 4`, so no incidences, banks or earlier
     arrivals exist. The character comparison is not what fails, as the note says.
   * F3 holds: `(V,b)=1` uses `r|p⇒r=p>b`.
   * F2 and F4 are as stated.
5. **Independence.** The B′-law depends only on p, P′ and g′, which are chosen before the banks and do not depend on
   them. The lists depend only on B′. The product law is legitimate.

## 3. Required fixes (by location)

1. **§0 Label.**
   * The dichotomy of §1 as a whole is conditional on the Hughes adaptations, because the diffuse alternative is the
     only one guaranteed when the banks fail. Without Hughes, the diffuse alternative weakens to "many b with the first
     two lifts". Say so.
   * Also say that §1 and the banks branch use the **proofs** of CUT §§2–4 and of PRIMITIVE §§1,3,4, DENSE §2, WIDE and
     CORREL, re-run at `Z=w^1.2`, `T=exp(Z)`. They do not use CUT's stated theorem at `31da71e96`.
   * Finally, say that this re-parameterization was checked only at the interface. No CUT review covered it.
2. **§0 Result.**
   * Add the quantifier: "for μ×(bank-weight) probability 1−o(1) of pairs (B′,i)".
   * Replace "one subset per quotient is allowed" with "the subset S may depend on the quotient and on the target
     class; no single S is produced for (ℤ/B′)^×".
   * "At this first scale" is unclear. Say "at V=10⁸lw (the top of §2's range, the only scale used)".
3. **§4, the paragraph on (6).**
   * Say "for a pair satisfying (4)" before (6).
   * Replace "The necessity of a single S for the full group cannot be dropped. Indeed…" with a plain statement: the
     coverage of all small quotients does not imply a hit on −1 in G, and (6) describes the remaining obstruction.
   * Optionally add the Bohr-set and dimension remark from §2.2 above.
4. **§1, the proof.** "where ln here means l·n" collides with the natural logarithm. Write `l·n`.
5. **Links.** The lane branch at `99b57a0c9` does not contain `notes/z132/CUT.md`, because its parent `471e59584`
   predates CUT. The `CUT.md` link resolves only after a merge or rebase onto main, where CUT is unchanged since
   `31da71e96`. Check this at export.
6. **Review line.** Update it to cite this file. Optionally: (3) holds with l⁹, and C is exactly at most 1/2.

## 4. Triage and STATUS

**NULL (pointwise partial transfer).** It gives low-order quotient coverage on random rough earlier arrivals, plus a
correct frame lemma. It closes no branch: there is no full-group hit, no payment, no level minimum, and nothing about ES
or MICRO (M). STATUS delta: none. A FRONTIER §6 one-liner is optional, at most: "frame/Gram charging of character
obstructions fails once characters are selected after the bank (|G|≫N)". It should be merged with any existing
dimension-count dead end.
