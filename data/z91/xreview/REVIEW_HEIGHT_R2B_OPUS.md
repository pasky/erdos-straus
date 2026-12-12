# Hostile cross-lab review: z91 HEIGHT R2b (§§12–13) (Opus)

**Assigned:** `9cb7388b2..e93e830f0`. I reviewed it via `git diff` and `git show` of that exact range. It contains two commits:
- `028d18ca9`: attribution fixes;
- `e93e830f0`: new §§12–13, note only, no scripts.

**Overall verdict.** Every claim in §§12–13 is **correct as scoped**:
- the growth lemma and the deletion count;
- the reciprocity step and the necessary price;
- the stall lock, the legal quotient and the persistence of the congruence;
- the e-adic valuation bound and the final exponent;
- the cyclotomic power amplification.

I found no mathematical error. The scope is honest:
- §13 works on *any* prime with a closure rule;
- only the price in §12 uses ES failure;
- there is no ES claim, and none is implied.

Triage NULL / STATUS delta none remains right. I recommend one scope sentence about the ℓ-regime (§5). Everything else is optional.

## 1. Prior fixes (`028d18ca9`)
- **R2-1 resolved.** §11 now says the inequality is exactly LONGSHOT_PIGEONHOLE Prop 1.4 at t₀=−1, cites CLASS_FORCING Lemma 4.1 for sharpness, and disclaims any new Kneser bound.
- **Prop K is now cited** at the Dickson stress, and the Review line includes `REVIEW_HEIGHT_R2_OPUS.md`.
- **Still for export:** the recommended FRONTIER merge (Eleven refines the WORD_SIGN line) is an orchestrator task.

## 2. §12 growth lemma (PROVED rel. Mertens and PNT; general prime): correct

**Setup.**
- For bR≡3 (4), p≡1 (4) gives 4 | p+bR.
- χ(X_t)=χ(bR)=−1, so a negative prime of odd valuation exists.
- ℓ is odd because (2/p)=1.

**Deletion count.**
- The candidates b≤H in one class mod 4 number about H/4.
- Each prime r∈[ℓ,H] deletes at most H/(4r)+1 candidates through r|b, and as many again through r|p+bR. The second test is empty when r=R, since R∤p.
- Mertens gives Σ_{ℓ≤r≤ℓ^α}1/r → log α, and π(H)=o(H).
- So at least (1/4−(1/2)log α−o(1))H survive. This is positive exactly when α<√e.

**Survivors.**
- Every prime of a survivor b is ≤H and non-negative, so χ(b)=+1, which is the actual sign and not a proxy.
- Successors divide p+bR and are negative, so they are >H.
- A common successor r would divide R(b−b′), with r∤R and |b−b′|<H<r. So successors are distinct.
- With R=ℓ we need ℓ^{1+α}<p, which Burgess or Vinogradov supplies.

**Replay.**
- I took the first 8 primes p≡1 (24) below 6·10⁷ with least nonresidue ℓ≥40 (ℓ=41 or 47), and α∈{1.3,1.5}.
- Survivors: 17–41 versus the bound 12.4–17.7.
- Every survivor had χ(b)=+1 and all successors >H, and no successor was shared.
- This is small-ℓ sanity only; the o(1) is log log-slow.

## 3. §12 necessary price (uses failure): correct

**The miss condition.** The window x=X_t has 4x−p=t. A miss means −1 is outside the full ratio box of pX_t mod t (z80 ES_JUGULAR §11). The ratios r^j·u/w with |j|≤v and u,w | L lie in the box, so r^j u≢−w. If r^d≡−1 with d≤v, take j=d and u=w=1. Hence v<d.

**Reciprocity at a prime level t≡3 (4).**
- From r | X_t we get p≡−t (mod r), so (r/p)=(p/r)=(−t/r).
- Since t≡3 (4), (r/t)=(t/r)(−1/r)=(−t/r).
- So (r/t)=χ(r)=−1. The order is then 2d with d odd, so r^d=−1.

The caveat for composite t is correct.

**Replay** (300 random p≡1 (24) <2·10⁵, prime t≡3 (4) <800):
- 19 670 negative prime divisors all satisfied r^{(t−1)/2}≡−1 (mod t).
- On actual misses (full box computed), 14 241 negative occurrences all had v<ord/2.

## 4. §13 stall lemma and amplification (PROVED rel. Bertrand/PNT; general prime + closure rule): correct

**Rule.**
- b and d are supported below ℓ, so χ(b)=χ(d)=+1. The quotient (p+bZ)/d is therefore negative.
- It is <p because b≤d−1 and Z<p.

**Bound on a_D.**
- The pair (D−a_D, D) with D<ℓ is legal: Z is prime and ≥ℓ>D, so Z and p are units mod D.
- Its chosen prime is ≥R and divides the quotient, so (p+(D−a_D)Z)/D ≥ R. This gives a_D ≤ p/Z+D(Z−R)/Z.
- At Z=R, D=M this gives a≤c<M.
- The condition D=Mn≤MY=ℓ/2<ℓ holds.

**Lock.** In the interval, a_D ≤ c+M/4 < M, because c<M/16. Since a_D≡p/Z≡a (mod M) and both lie in [1,M), a_D=a. So Mn | p−aZ. No coprimality of n with M is needed. Correct.

**Multipliers.**
- v ≤ 2Y²/ℓ ≤ Y/16 is equivalent to M≥16, which holds.
- The interval [Y/4,Y/2) contains ≥3 consecutive terms of the progression, and v is a unit mod the prime M, so one term avoids M.
- b/v ≤ Y²/(2v) ≤ ℓ/2, so b is supported below ℓ, and b ≥ Y²/8−a > 0.
- d=eu ≤ Y²/2 ≤ ℓ²; e is a prime >Y/2>u, so (e,u)=1 and the lock gives eu | p−aZ.
- e > Y/2 ≫ c ≥ a, so e∤a; and (e,M)=(u,M)=1.

**Iteration.**
- Z_{i+1}=Z_i+(p−aZ_i)/d, and p−aZ_{i+1}=(p−aZ_i)(d−a)/d. Checked symbolically and on random data.
- Each increment is ≤ cR/(Y²/8). So ⌊Y/(64c)⌋ steps stay within R(1+1/(4Y)), well below the room of Y/(32c).
- The quotient is <2R and has a visited prime divisor ≥R, so it is that prime. This is a legal visited prime.
- v_M persists because (d,M)=1.
- v_e drops by exactly 1 per step, since e | d, e∤u and e∤d−a.
- So e^{⌊Y/(64c)⌋} | N=p−aR for every prime e∈(Y/2,Y].

**Final bound.**
- log p > Σ_e ⌊Y/(64c)⌋ log e ≍ Y²/c (Chebyshev suffices) ≍ ℓ²/c³.
- Hence c ≫ min(√ℓ, (ℓ²/log p)^{1/3}).
- The margins hold: c<√ℓ/1000 gives Y/c ≥ 1.5·10⁴, so step counts and the e-range are nonempty.

**Power amplification.**
- x^m+1=∏_{j|m}Φ_{2j}(x) for odd m.
- 2mMa | x makes every Φ_{2j}(x) coprime to 2mMa. A prime q∤2j dividing Φ_{2j}(x) has order exactly 2j, so the factors are pairwise coprime. Each is ≲2^{φ(m)}ℓ^{1/2} ≤ L.
- So the lock gives d | p−aZ, while b=ax^m is supported below ℓ.
- (x+1, b)=1, so each step costs at least v_q(x+1) for every q | x+1.
- ⌊d/(8Lc)⌋ steps with d ≳ ℓ^{m/(2φ(m))} > ℓ^{A+4} give log p ≫ ℓ^{A+2}. Correct.
- Replay: coprimality checked for m∈{3,15,21,105} on 60 random x divisible by 2mMa, plus (x+1,b)=1.

**Size of the constants (Assessment, optional remark).** The construction is valid, but its constants are astronomically weak:
- m/(2φ(m))>5 (A=1) already needs m to be the product of all odd primes up to about 7.5·10⁴ (computed);
- δ=1/(20φ(m)) and B=m+2 then follow.

The note correctly says "fixed-degree construction".

## 5. Regimes, and uses of failure versus a general prime

**Regime (recommended scope sentence).**
- The lemma is vacuous unless ℓ ≥ (log p)^{1/2+ε}.
- The amplification is vacuous unless ℓ ≥ (log p)^η for a fixed η>0.
- For bounded least nonresidue, which is typical and is all that is known at a hypothetical counterexample (ℓ≥11), both say nothing.
- The note states the conditions "ℓ²/log p→∞" and "ℓ exceeds a fixed positive power of log p" inline. I recommend adding them to §0, because "any fixed power of the least nonresidue" could be misread as unconditional. Under GRH, ℓ≪log²p, so the regime is a window of powers of log p.

**Failure.**
- §12 growth: any prime.
- §12 price: uses the window miss.
- §13: any prime with the stated closure rule. Requiring b<d, allowing arbitrary ℓ-smooth d and dropping the mod-4 condition make this a different rule from the §12 ES successor rule.
- No ES consequence is shown to produce a high closed set. The "Missing inference" paragraph says exactly this.

**Prior work.**
- z80 ES_JUGULAR §3 (two-prime trap) and z83 ES_JUGULAR §1 (composite saturation) are cited as contrast.
- I checked z87 SIBLINGS §10: its prime powers come from stalled-pivot defects, not from an ℓ-smooth multiplier lock. So "multipliers are different" is accurate.
- I found no prior stall-lock or valuation-bill argument in the repository's cited notes. I did no wider search.

## 6. Labels
- **§0 R2b label.** "PROVED (elementary, PNT, Burgess as scoped)" should also name Mertens (§12) and Bertrand (§13). Burgess enters only in the "in particular" with R=ℓ.
- **§13 heading.** It says "unreviewed"; this review now covers it.
- **Triage.** NULL is appropriate. This is a method-level constraint on high stalls of a closure rule, not a barrier or record.

## 7. Fixes
- **Required:** none.
- **Recommended:** put the ℓ-regime caveat in §0 (§5).
- **Optional:**
  - add Mertens and Bertrand to the §0 label;
  - remark on the astronomical constants of the amplification;
  - drop "unreviewed" in the §13 heading once this review is recorded.

## 8. Coverage and what was not checked
- **Replays**, all under 5 s with `ulimit -v` 3 GB:
  - the reciprocity and valuation price on 19 670 and 14 241 instances;
  - growth-lemma sanity at 8 primes with ℓ≥40;
  - cyclotomic coprimality;
  - the chain identity and e-adic decrement on random data.
- **No author script was supplied.** §§12–13 are pure proofs, checked line by line.
- **Not checked:**
  - the cited z80/z83 ES_JUGULAR passages beyond their role as contrast;
  - any literature outside the repository;
  - Lean.
