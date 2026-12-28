# Hostile cross-lab review: `notes/z121/PACK.md`

Reviewer: Claude Opus (side agent z121-rpack), 2026-12-28 UTC. Author: Astra lane, pinned at commit `b6a2c5c3e`
(branch `side-agent/z121-pack`, 2026-12-28 02:23 +0100; diff `11bdbc0f9..b6a2c5c3e` touches only `notes/z121/PACK.md`,
with no scripts or data). Read via `git show`; nothing was merged or switched.

**Verdict: ACCEPT-WITH-FIXES.** The theorem holds as stated, relative to its inputs: for each of the six hard classes
there are arbitrarily large primes with a peak at 22 at which (32) of `notes/z120/RECIPROCITY.md` §15 is negative. The
digit-≤K enlargement and the key-disjoint packing variant are also negative there. I found no mathematical error. The
required fixes are about scope and export (R1, R2), plus a few places where the exposition should be explicit (R3–R6).
Triage METHOD-CX and STATUS delta "none" are correct. FRONTIER §7, however, currently says "(32) remains open", and that
line must change at export.

## 1. What is claimed, and what the claim needs

The claim is that (32), Σ_cells F²(2F−1)/L with F=1 on elementary-paying cells and F=M otherwise, fails at infinitely many
soluble primes in each hard class.

The logical chain is as follows:
(i) Enlarging the credit to "some splitting has a digit ≤K or dividing N" only raises the sum. Every uncredited cell then has
F≤2/(K+1)<1/2, so it contributes negatively. It therefore suffices to show that the credited 1/L-mass is
o(uncredited 1/L-mass at F≥ε).
(ii) The planted block consists of the words (b,u,v,w) with p+H=4vw(4bu−1) and H=4b(u+w)−1. They have F→1/b and L≪τ(h).
(iii) Every other word is either "old", "degenerate" or a "sum" word (controlled algebraically), or nonexceptional. The
nonexceptional words are counted on average (5) and made rare at one prime by Markov.

Steps (i) and (ii) are correct. For (i), F²(2F−1)≤1 on the credited cells and F≤max(1/u+1/w,1/t+1/v) by W (29). I checked
the step-(ii) algebra directly (§3 below). I checked the analytic step (iii) line by line (§2).

## 2. Line-by-line checks (by hand, no engine)

* **§2 pool and (3)–(4).** Pr(a|Q)=Y^(−.499k)≤(2Y)^(−.4989k) needs Y^(.0001)≥2^(.4989), i.e. Y≥2^4989. That is "large Y";
  fine. The pairs give H∈[R,CR] because C>(1+4b)2^n. The local conditions are compatible: minus primes are −1 mod lcm(4b,8)
  and plus primes 1 mod lcm(4b,8), giving H≡3 mod 8. At 3,5,7,11 a unit avoiding one value always exists. At b,
  r+H≡−2. No pool prime divides H. The loss from pool primes dividing H+1 is O(R²/Y), against R²/(log Y)^(2n). The
  retention is Y^(−.998n)=R^(−.998). This gives (4) with exponent .002. Every B₀ pair is a genuine word: 4|p+H, dw|Q|P, and
  d≡−1 mod 4b because n is odd.
* **§3 setup.** The coefficients are correct: t free, p=t·4(du−w)−d; u free, p=u·4td−(d+4tw). Compatibility requires
  a|c−H. The count is O(Xa/(mQ)) since m≪X^(3/4). The weight is a·Pr(a|Q)≤a^(.5011). The congruences in the t-free list
  and in (6) are correct. So are the exclusions the note uses: old 4vw−1≠H and w≠Hu, their reversals 4tu−1≠H and t≠Hv,
  the reversed sum d+4tw≠H, and the degenerate t≠v(H−d). Each exceptional condition is invariant on cells: the sum
  condition fixes tu+tw, old fixes vw or w/u, degenerate fixes t/v and vw.
* **§3.1 small a.** 1.98·.5011=.9922<1. For u free, the harmonic bound needs no digit ≥a: t∈AZ costs Z/A, and vw≡1/4
  mod B costs Z²B^(−1+o(1)). The second bound comes from the grouping by j=vw; I checked the regime J≥B², where
  O(J log J/B+√J)/J≤O(log J/B). For t free, the large digit has a unit coefficient (see R3). The case with all digits
  below a works because m≪R^6: there a^(.5011)(1/a+1/R)≤1+R^(−.0078). The total is Z³R^(o(1)), better than the stated
  Z⁴R^(o(1)).
* **§3.2 large a.** H≤CR≤D^(1/1.98)≤D^(.506). The case split (one long digit with the other two ≤2D, or two digits >2D)
  covers everything. Every dividend used is nonzero:
  * d−H, w−Hu and t−Hv by the old exclusions;
  * 4Huv−H−1 by size;
  * 4tw−H by parity.

  The bounds are Z³D^(−.0009+o(1)) and Z³D^(−.4989), both summable over dyads. In the u-free (v,w)-large subcase the
  costs Z/A, Z/B and Z/a are correct (v>2D≥B).
* **§3.3 short triples.**
  * *t free.* 1≤j,k≤D^(.01), from sizes and signs (a negative j or k would need |·|<D≤a). Also u≥D^(.494) and
    w(4jv+k)=j(H+1)+kHu. The count is D^(.522+o(1)) and the weight D^(.522+.5011−1.494)=D^(−.47).
  * *u free, R<D^(.47).* I verified j(4w(t+v)−H−1)=kt(t−Hv), the two divisibilities by t+v, and the nonvanishing:
    j+kt²=0 ⇔ 4tw=H, and j+kv²=0 ⇔ t=v(H−d), whose other root −v is negative. The bound is
    D^(.005+.502+.471−1−.497)=D^(−.519).
  * *u free, R≥D^(.47), A<D^(.1).* I verified both relations in (8). Then s,|e|≤D^(.115) and the count is TD^(.335).
    With VW≥B/4>D^(.9)/4 this gives D^(−.565).
  * *u free, A≥D^(.1).* Here B≥D^(.498). If v<D^(.02) then |e|+vs<D^(.06)<A, which forces the degenerate case. The step
    using the average over H is A·(4wr₁−kB)=H−d with |H−d|≍d≍VW, which allows O(1+RA₀/(VW)) values of A. This gives
    D^(.005)(D^(−.57)+D^(−.516))=D^(−.511).

  All of these absorb D^(.5011).
* **§4.** (9) follows from Z=R^(2/n) and averaging mass ≤C.

  For the transfer in (10): primes of Q divide P by design, primes of H cannot divide P, and P is a unit at M. The error of
  the Bonferroni truncation at depth J≍log log H is ≤(log log H+O(1))^J/J!=o(1/log H) for a large constant (see R4).
  The moduli are ≤MQH^J=X^(o(1)), so R20 (3) gives mass ≥(4/5−o(1))·IXδ/φ(MQ).

  Markov: the exceptional fraction is ≤Z^(−2)log H for τ(N)>Z⁴. For the nonexceptional words it is
  ≤R^(−.0001)Z log H=R^(−.0001+2/n+o(1))→0; this needs only n>20000. The peak is p=88t−23=K₄(t,1,6,1), with y=22.
* **§5.**
  * *Divisors of P.* Every divisor ≤H of P is ±1 mod 4b, and b∤PN (N≡−1/2 mod b; h≡0 mod b).
  * *Degenerate set empty.* Here d|P and b|H−d, so b|P. Contradiction.
  * *Sum words (2).* b|tu and b|t(u+w) give b|tw. Since b∤w, b|t. So t ∤ N, t>K, and v∤N because v>h. Credit therefore
    goes through u or w, giving O(τ(h)(K+τ(N))) credited cells, and the condition is invariant on cells.
  * *Per-key count.* Each key fixes O(1) sum words per t|h.
  * *Old cells.* The four old fibres contribute ≤4 to the credited mass and O(1) to L elsewhere (R20 §15 part 2).
  * *Planted cells.* They are singletons: gcd(b,v)=1, and gcd(u,w)=1 because Q avoids the primes of H+1. They are off
    the old fibres: d,w≍R gives w/u=O(1). Their scores are F→1/b by (29) reversed.
  * *Final count.* ≥B₀−o(B₀) planted cells survive with L≪τ(h). The credited mass is
    4+O(τ(h)(K+Z⁴))+R^(−.0009)B₀=o(B₀/τ(h)), since Z⁴=R^(8/n) and B₀≥R^(.0019).

I could not break the strongest claim. The attacks I tried were these:
* other splittings of a planted cell (impossible, G=1);
* the one-key bound failing through the reversal or through ratio keys (it holds, giving quadratics);
* hidden zero dividends in §3.2 and §3.3 (each is excluded or ruled out by size or parity);
* missed regimes in the §3.2 case split (none);
* the H-dependence of the pool (harmless, because (3) is uniform and the constraint gcd(a,H(H+1))=1 is only ever dropped).

## 3. Independent replays (exact integers; `uv`, `ulimit -v ≤1.5 GB`, one process, each run <25 s; scripts kept outside the repo)

* **Random identity checks.** 2×10⁴ random words: (2); the degenerate identity p+H=d(H−d)(4uv−1); the reversed-sum form
  d+4tw=4w(t+v)−1; both free-digit coefficient forms; the t-free elimination; both equations of (8); and the j-relation.
  Also ~2.5×10³ integral instances of the t+v divisibilities, and the two nonvanishing equivalences over 2×10⁵ samples.
  All pass.
* **Toy prime constructions.** These are my own enumerator and cell code, not the author's engine. Each uses n=1 and one
  planted pair (d,w), Q=dw, the full prescription p≡r mod 840, p≡−1 mod 11b, p≡−H mod Q, and sieve condition (10):
  * b=13, r=1: p=353858278201;
  * b=13, r=121: p=3704224503121;
  * b=17, r=169: p=134899090369;
  * b=19, r=289: p=24221982855289.

  At each of these I enumerated every K₄ word and checked:
  * the planted word is present, its cell is a singleton and uncredited, F≈1/b (.0763, .0766, .0583, .0523), and L=2
    (itself plus its reversal, both sum words);
  * every divisor ≤H of P is ±1 mod 4b, and b∤P,N;
  * every orientation-(2) sum word has b|t (and every reversed one b|w);
  * the degenerate set is empty;
  * paying a reduced ratio is equivalent to paying in some splitting;
  * every uncredited cell has F<1/2, and the enlarged sum is ≥ the (32) sum;
  * the peak word (t,1,6,1) is present.

  As expected at toy scale, (32) is positive there (≈101–183). The asymptotic regime (n>10⁵, Y≥2^4989) is not reachable
  by any finite replay.
* **Cross-check of (29).** At the planted (y,x) of three toys I compared R20's Euclidean Hardy reader
  (`scripts/z120_reciprocity.py` `score`, which is the author lab's engine) with the closed forms (29) used by PACK. It
  gives H=−1, j=u+w−1, k=t+v−1 and both scores equal exactly.

**Not independently checked:**
* the inputs taken as stated: R20 (3) (clean-scale explicit formula, Landau–Page, log-free density; R20 itself says these
  are used "as stated, not independently reviewed"), fixed-AP PNT, W (29) beyond the instances above, and the R20 §15
  projective lemma beyond the toy cells;
* any numerical instance of the asymptotic dominance;
* priority (none is claimed).

## 4. Required fixes (by location)

* **R1 (scope, §0 Scope and §1).** State explicitly that the obstruction is to the **six-key** L of (32). The block shares
  t(u+w)=h, and the reversed block w(t+v)=h. So adding these as a seventh and eighth key collapses all planted cells onto
  one fibre, with mass ≤1. PACK says nothing about such extended packings, or about other choices of L. This is the same
  pattern as R20 §13 (defeated (19); repaired by the ratio keys). The current wording "not an obstruction to … additional
  decoders" does not convey this. Without it, a reader of FRONTIER may think packing weights as such are refuted.
* **R2 (§0 STATUS delta / export).** STATUS delta "none" is right; STATUS does not quote (32). But FRONTIER §7, in the
  "Hardy exit at one prime" bullet, ends "`RECIPROCITY.md` §13 refutes (19) in every hard class; (32) remains open." The
  note's §0 should give the replacement, e.g.: "… refutes (19); z121 `PACK.md` (PROVED rel. R20 (3), fixed-AP PNT, Mertens)
  refutes the six-key packing test (32), even with digit-≤K credit and as a disjoint packing, in every hard class. Packings
  with further keys remain open." It should also give one FRONTIER §6 METHOD-CX line, merged by root cause with the R20 §13
  (19) refutation: "a new shift carries a block unshared by the listed keys." The z120 WAVES line is a dated snapshot and
  needs no change.
* **R3 (§3.1, t free).** Make "possible compatibility" explicit. The existence of an admissible H with a|c−H and
  gcd(a,H(H+1))=1 forces d and d+1 to be units mod a, hence v, w and u units. That is why the large digit has a unit
  coefficient. Also say that the H-dependence of the pool is handled because the bound (3) is uniform in H.
* **R4 (§4).** Spell out the absolute-moment step: S≤1_A gives S⁻≤1_A−S, so E|S|≤ES+2E(1_A−S)=δ+o(δ).
* **R5 (§5).** "w/u=O(1)" uses d,w∈(Y^n,2^nY^n), i.e. d≍4bw≍R. State this.
* **R6 (§0).** The Label should also name the elementary inputs: divisor bound, Bonferroni, R20 §6 peak, and R20 §3.1 for
  positivity of scores. It should note that R20 (3) is inherited as stated in R20. Optionally, (5) is proved with Z³.
  Optionally, add the toy structural replay above as EVIDENCE.

## 5. Triage

I agree with **METHOD-CX**: PACK refutes a proposed sufficient test, not anything about ES. The failures occur at soluble
primes with an explicit peak. It goes to FRONTIER §6 as one merged line, plus the FRONTIER §7 edit in R2, and does not
reach STATUS. A further cross-lab review is not needed for METHOD-CX.
