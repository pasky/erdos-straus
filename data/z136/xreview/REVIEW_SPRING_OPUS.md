# Hostile cross-lab review of z136 SPRING (`7ebb6db1c:notes/z136/SPRING.md`)

Reviewer: Claude Opus (Anthropic), side-agent z136-rspring. Author lane: GPT/Astra (OpenAI). Review only. I made no
changes to the note, the master files or other agents.
Object: `git diff fe0055107..7ebb6db1c`. This adds only `notes/z136/SPRING.md` (221 lines) and no scripts or data.

## Verdict: **ACCEPT-WITH-FIXES** (triage BARRIER-SCOPED confirmed, STATUS delta "none" confirmed)

There is no CLAIMED proof or disproof of ES, and I found no major flaw. Every main deduction in §§1–5 that I could check
by hand holds, including the §3 N^{3/5} count, the §4.1 and §4.2 level-one classification, and the §5 weight and load
bookkeeping. Independent replays agree with the profile description (1) at large-enough non-exceptional q, with the
length formula (3), with the negative-representative bound, and with the one-move escape. There are two needed fixes:
one wrong intermediate deduction (the conclusion still holds) and one missing scope sentence. Neither changes a theorem.

## Required fixes (by location)

**F1 (§4.2, the paragraph after "x(βe−nDw)=αw−ne ≠ 0"). The stated intermediate values are wrong; the conclusion
survives.**
* *What the note says.* "At β=1 this gives D=w=n=1, e=5, x=q+5, …"
* *Why it is wrong.* At (α,β)=(5,1), D=w=n=1 with e=5 violates βe=nDw, since 5≠1.
* *Correct derivation.* e=nDw and 5w=ne give n²D=5, so n=1, D=5 and e=5w. Then e=xDw−q gives q=5w(x−1). That is
  divisible by 5, or zero when x=1, which is impossible.
* *The β=5 sentence.* "n|w forces n=1, e=w=1 or 5" should read as follows. 5e=nDw and w=ne give n²D=5, so n=1, D=5
  and w=e. Then q=e(5x−1), so e=1 and q=5x−1≡4 (mod 5), which is impossible.

Either way the nonvanishing used in case 2 holds. Replace the two sentences.

**F2 (§0 Result, Thm A, §4 intro and §4.3). Say explicitly that the theorem is asymptotic in q, that small q fail, and
that no explicit q is certified.**
* *Size of the exceptional set.* The §4.2 orientation has a sizeable exceptional set at small q. In my replay, 18 of the
  292 primes q≡11 (20) with q<20800 have a negative length-4 level-one mark outside (1). In order they are 11, 31, 71,
  131, 191, 211, 311, 431, 491, 1471, 1931, 2591, 2791, 3491, 3571, 10211, 10891 and 15551.
* *Density by range.* 9/26 for q<1200, 3/23 on [1200,2600), 3/41 on [2600,5200), 1/71 on [5200,10400) and
  2/131 on [10400,20800).
* *Examples.*
  * q=31: (U,V)=(279,7), (279,14), (2759,69), (2759,138), (3875,68).
  * q=71: 3479/29, 3479/58, 3479/87, 3479/174, where 3479=49·71. All have length 4 and negative sign at a profile-agreeing
    residue.

So "(1) is exactly the negative part" is false at q=31 and 71. This is consistent with the note, which claims all large
q outside O(X^{.98+o(1)}) exceptions, and the decay is consistent with that claim. But a reader seeing "arbitrarily large
q" might test q=31 or 71. In addition, the level-k≥3 removal in §4.3 needs q "sufficiently large" with ineffective
constants. Add one sentence saying this, for example: "no explicit q is certified; e.g. q=31, 71 are exceptional".

## Minor or form fixes (recommended)

* **m1 (§0 Label).** [z79 WILD_ES §§8,9.2–3] is an *internal, unrefereed* note. It was cross-reviewed by Opus over three
  rounds, and the z79 §0 lists its own inputs. Mark it "(internal, cross-reviewed)" in the PROVED-rel. list, as is done
  for HU.
* **m2 (§0 Result).** "★-soluble **hard** primes" uses "hard" without a definition. Define it (p≡1 (840) with least
  nonresidue q) or drop the word.
* **m3 (§5 A).** Say explicitly that in A the profile z may depend on T. Only z mod q² (the fixed second digit) and the
  level-≥3 removal are common, and that is what makes S₄ independent of p. The text implies this ("one may still sample
  z…", "one choice has at most twice this bound"), but the quantifier order matters for the 2× Markov choice.
* **m4 (§0).** "No computation … for this result" is accurate. But nothing is replayable. A small CERTIFIED supplement
  would help: the formula (3) check, the (1)-window, the escape check and the §4.2 tuple census, along the lines of the
  replays below.
* **m5 (§4.1).** "Order the two outer variables a≤b temporarily". The swap exchanges F and F′, and the later sentence
  "These are also in the original order since 5≢1/5" carries this. One more clause would make the logic easier to
  follow.

## Line-by-line checks (by hand)

### §1 and §2
* **Signed height and negative representatives.** I checked the definitions.
  * *Bound.* A negative rational representative −U/V has length ≥p/(UV)−1, by the record-minimum argument.
  * *Replay.* Also replayed, with 0 violations in all windows below.
* **(2)–(3).** The middle digit is (p+Ux+Vy)/(UV). The arms are reduced, and the atom is p≡−Ux−Vy mod UV (CRT
  equivalence checked).
* **(4).** Agreement with 1 mod UV/N gives exactly (Ux+Vy+1)/(UV)=D/N, with D≤LN.
* **Unit-fraction step.** Expansion via convergent differences 1/(K_iK_{i−1}); spot-checked, e.g. 2/5=1/3+1/15.
* **Finiteness without HU.** It follows by the standard smallest-denominator induction. HU's f_k is the ordered positive
  count, per `notes/z108/HU.md` §4, which matches the usage here.
* **Profile sign.** The sign is (−5/q)^k. Here (−5/q)=−1 because q≡3 (4) and q≡1 (5).

### §3, case I
* **Reductions.** I checked these:
  * g=(A,y);
  * U+1=gbch, with (b,c)=1 so that the lcm gbc divides U+1;
  * ghd=N₂B+1;
  * B|h+N₁g, by multiplying Vy+1 by h.
* **The identities in (6).** I verified all of these algebraically:
  * Eh=Ng+t;
  * Fg=N₂h+t;
  * EF=NN₂+dt²;
  * (ghd−1)(hdt−N)=N+N₂h²d, which reduces to N₂Bt=N₂(h+N₁g).
* **The case split.** I checked each branch:
  * t≤2N₂(h+N₁g)/(ghd);
  * N₁g≤h ⇒ gdt≤4N₂ and BE≤2(Ng/t+1), with t≤4N₂≤4Ng, so the five-factor product is ≪N(gdt)²≪N³;
  * N₁g>h ⇒ hdt≤4N; if also t≤N₂h then BF≤4Nh/t and the product is N(hdt)²≪N³;
  * otherwise gF<2t, which gives gt·F<2N^{6/5} when t≤N^{3/5}, and hd<4N^{2/5} otherwise.
* **Reconstruction.** Each of the seven small coordinates reconstructs the tuple at divisor cost, and all products are
  polynomial in N. **OK.**

### §3, case II
* **Identities.** bF=Nc+a, eF=N+da² and FF′=Ndc²+1 all verify.
* **Size bound.** dab≤4N for b≥4, and is trivial for b≤3.
* **Five-factor product.** e²(ad)(ac)(cd)=(a+b)²(ad)²≪N², so the minimum is ≪N^{2/5}.
* **Length-3 arm conversion.** j=(B,u) gives (c,a)=1, c|t, j|v and c|a+b, hence (7) with d=jD and F=y=tu−1.
* **Second use (N₂=1).** (j,U)=1 because j|U+1, so U|V+k becomes Ub=N₁c+a, and (7) follows with d=jh, F=U. **OK.**

### §4.1
* **Congruence and size.** F≡5 or 1/5=S. Also e(F−1)≤2q, so F∈{5, q+5, S, S+q}.
* **The q+5 branch.** It gives da²=5, which forces q≡4 (5). Impossible.
* **The S and S+q branches.** jda²=(je−5)F+1 with da|6−je≠0. Impossible for large q.
* **The F=5 branch.** The only triples are (a,c,d)=(2,3,1),(3,2,1).
* **Mapping back.** These map to 3q/5=[[(3q+2)/5,3,2]], 2q/5=[[(2q+3)/5,2,3]], and in I to (U,V)=(5,3q),(5,2q).
**OK.**

### §4.2
* **Derivation.** g/h≡5, the gcd normalisation (B coprime to the gcd m since m|qB+1), and the e,e′ system all check.
* **Size bound.** xDw≤2q+2.
* **Exact coincidences.** βx=αy and βx²D=α are excluded by the f|6, f≡4 (5) contradiction. The βxe=αw case gives
  e|α and x|α, which is fine. The nonvanishing sub-case is OK after F1.
* **The three counts.** Case 1 costs X^{.98}. In case 2, e≪X^{.55}, |n|≪X^{.1} and x divides a nonzero number, for a
  cost of X^{.67}. Case 3 checks in detail:
  * Dw(1+|n′|)≪X²/(xe)<X^{.9};
  * the identity (2βe+n′q)²−(n′²+4αβ)q²=4αβDw² verifies;
  * n′²+20 is a square only at n′=±4, where the difference of squares is handled;
  * otherwise ideals of norm 20Dw² and O(log X) units.
* **Conclusion.** Exceptions number X^{.98+o(1)}, against ≍X/log X primes q≡11 (20) in (X,2X]. **OK.**

### §4.3
* **Removal.** Levels k≥3 cost Σ q·Q^{−2/5+ε}=O(q^{−1/5+ε}).
* **Remaining levels.** Levels 0 and 2 are finite and have positive sign. The z≢−5 (q²) condition is used in §6.
  **OK.**

### §5, case A
* **Setup.** For 3/5<σ<1, each of U,V ≤T has at most one prime above Y, and that prime appears to exponent 1. Also
  ω(n)≤2/σ, so n/φ(n)=O(1).
* **Two large primes.** I checked these costs:
  * T^{1+o(1)}/r marks;
  * total T^{1−σ};
  * load at either prime T^{1−2σ}.
* **One large prime.** Expected total (Qℓ)^{3/5}·(1/Q)·(1/ℓ) summed gives T^{3/5+o(1)}.
* **Loads.** All of the following are o(1) iff σ>3/5, which gives c<5/3:
  * T^{2/5}/ℓ;
  * T/ℓ²;
  * T^{3/5}/ℓ;
  * T^{6/25}ℓ^{−2/5} at Q≤T^{2/5};
  * T^{3/5}/ℓ at larger Q.

  The 5/3 is a method limit coming from the §3 exponent. The note does not claim it is sharp, and correctly so.
* **n=1 atoms.** No forbidden atom has n=1: such an atom matches π at every prime power ≤T, so it is in S₄.

### §5, case B
* **Counts.** N=Qn≤T² gives T^{o(1)} per N, so S≪T^{o(1)} and the load at ℓ is ≪T^{o(1)}/ℓ.

### §5, transfer interface
I read the z79 §§8, 9.2 and 9.3 statements against what the note uses:
* the LLL condition x_E≤η=(3/4)log β with loads at most η;
* δ≥e^{−4S/3};
* the energy weight λ^{v_q(m)}≤√2, which needs the log scale log(2T²) for moduli ≤T²;
* n₀<T⁴ atoms;
* log D≪L(L+S);
* the clean-scale lemma (4), which needs only Q′D≤U.

These match. The parameters are consistent:
* the modulus is exp(T^{σ+o(1)})=exp(o(log Z));
* (log p)^c<T=(log Z)^b because c<b;
* p/T²→∞.

I did **not** re-prove z79's lemmas.

### §5, escape
* **Algebra.** p/A=[[(p+5)/A,(A+1)/5,5]] has continuant mA−5=p.
* **Residue.** A≡4 (5) via d₂≡2 and d₃≡3 (mod 5).
* **Sign.** (dᵢ/p)=(−5/dᵢ)=+1 for d₂≡7 and d₃≡3 (mod 20), so (A/p)=−1.
* **★ via f.** ★ via f≡7 (8) is exact, and 4/p=1/(duv)+1/(pdu)+1/(pdv) holds.

### §6, the equivalence
* **R has no fixed prime factor.** At ℓ≠q, compare p+5 with 6; at q use the second digit.
* **Composite R.** If R=de, one of 2qd and 3qd is ≢1 (5), the rescaled A/5 has length ≤3, and its height is unbounded.
* **Prime R.** If R is prime, divisors reduce via R≡5/(6q). The reverse-move bound is plausible as written; I did not
  check it in detail.
* **Consistency.** On A's own sequence d₂d₃|R, so R is composite. That is consistent: the escape *is* this move.

### Theorem C (conditional on Dickson)
I checked the main points:
* the subword-continuant intercept positivity, via LR(b−s−t);
* the content c_F is finite, using irrational z at q and F(1)≠0 off q;
* after content removal every exposed datum reduces mod p to a fixed rational (F(p)≡F(0));
* by induction on admitted labels, everything stays in the finite S_L;
* admissibility at unpinned primes;
* ★ planting with F(−u)≠0.

The proof is sound at the level of detail given.

## Not checked (exact coverage)
* **Upstream internal results.** I did not re-verify z79 WILD_ES's minorant and clean-transfer proofs, z108 HU (already
  conditional and external), z110 FREE, z135 LOGJAM, or z132 OPEN's cut moves.
* **"Arbitrary completions" (§6).** I did not check this paragraph: the z126 WILD digit lemma at R=5, Z=q, ET19, and the
  ET-class avoidance. I checked only the polynomial-h step, which is sound (the proper part →0 on a 1/M grid).
* **Reverse-move details in §6.** Not checked line by line.
* **Priority and novelty.** Not checked, and not claimed by the note.
* **Effective constants.** The O_ε constants in §3 and the "sufficiently large q" were not made effective (see F2).

## Independent replays
All replays ran in scratch `/tmp/spring_rev.VKAoD9` (mktemp). I used uv, ulimit −v 2 GB, one process, and each run took
under 45 s. The scripts are not committed, per the task.
1. **HJ length.** `hj_len` uses an accelerated run of 2s. It matched the naive ceiling continued fraction on 20000 random
   fractions.
2. **Window test at actual primes p.** Each p was built as follows:
   * p≡1 mod every ℓ^k≤H with ℓ≠q;
   * p≡−5 (q);
   * plus the f, d₂, d₃ pins, with p prime (about 10^70–10^128).

   I enumerated all coprime U,V≤H, for (q,H)=(11,120), (31,200) and (71,250). The results:
   * formula (3) failed 0 times;
   * the negative-representative bound was violated 0 times;
   * the least nonresidue is q;
   * there are 15 positive short labels in each window;
   * at q=31 and q=71 the negative short labels in the window are exactly the eight of (1);
   * q=11 has extras, as expected.
   * *Caveat.* The window is too small to see the q=31 and q=71 exceptional marks; see item 4.
3. **Escape at the same p.** len(p/A)=3 and the sign is −1 at A=2qd₂ and A=3qd₃. There is a slot ≡0 (4): tv−1 for
   i=2, t for i=3, consistent with DEDEKIND_ES §4. ★ holds exactly, and (f/p)=−1 with len(p/f)=3. Both exits lie above
   the cutoff, as the note says.
4. **§4.2 tuple census.** I enumerated (x,D,w) with xDw≤2q+2 under the full system, for q≡11 (20) prime and q<20800;
   the exceptional set is listed under F2.
   * *Rebuilding marks.* Each tuple was rebuilt into marks over the splits m²|D and b·c, with a profile-agreement check
     and HJ length 4.
   * *Cross-check against brute force.* For q=11, 31 and 71, brute force over U=qB with B≤8q², V and y dividing U+1,
     gives a mark set equal to the tuple-derived set.
5. **§4.1 brute force.** I searched II (V=1, B≤2·10⁵, y forced ≡−π mod U) and I with N₁=q (U≤2·10⁴, A and y dividing
   U+1), at q=31, 71, 151 and 211. Only the (1) marks appear: 2q, 3q, 2q/5, 3q/5 and the reciprocal orientations.

## Debate and challenge (Assessment)
* **What the result is worth.**
  * *What is new.* The height-capped island is real, closed under bounded-complexity signed arithmetic, and covers both
    signs. The new elements are a level-by-level q-adic count (§3's N^{3/5}) and the one-digit analysis (§4.2).
  * *Its limits.* The note itself shows that the cap is essential. On the same primes, one divisor rescaling exits.
    §6 shows that bounded-height confinement against rescalings would imply infinitely many prime pairs (R, 6qR−5).
  * *How it relates to earlier no-gos.* This is a method no-go for height-monitored walks, sharper in form than z110
    FREE and z135 LOGJAM on its own axis, but not on theirs. BARRIER-SCOPED is right, and STATUS is unaffected.
* **Merging.** Suggested FRONTIER §6 handling: merge into the existing z110 FREE / z135 LOGJAM bounded-height-closure
  line (same root cause: a height or complexity cap versus divisor-size escapes). Do not add a new line.
* **Falsifiers.** F1–F4 in the note are adequate. I add a fifth: small exceptional q (F2 above).
* **Labels.** PROVED rel. is appropriate for A. Two further labels are right as stated: B is CONDITIONAL on HU, and HU
  in turn on Vojta and Hu's deduction; C is CONDITIONAL on Dickson. Correct "Review: none" to point at this file at
  export.
