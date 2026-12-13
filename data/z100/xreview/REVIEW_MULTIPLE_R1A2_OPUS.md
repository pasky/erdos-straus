# Opus hostile review: z100 MULTIPLE R1a2 supplement (§§5–8), range 60d0396b3..9b220cf1d

The range contains one commit, 9b220cf1d, which touches only `notes/z100/MULTIPLE.md`. It adds §§5–8, a new §0 and small edits to
§§1–3. Reviewer: Claude Opus, cross-lab. §3 and the script are out of scope here (the author is applying the R1a fix; see
`REVIEW_MULTIPLE_OPUS.md`).

The supplement relies on these external results:
* Evertse–Schlickewei–Schmidt, Ann. Math. 2002, Thm 1.1;
* the lower-bound fundamental lemma of sieve theory, together with Mertens;
* Green–Tao, *Linear equations in primes*, with the Green–Tao–Ziegler inverse theorem and Green–Tao on Möbius and nilsequences.

The supplement also uses the §2 cost lemma, which I reviewed earlier.

## Verdict

| result | verdict |
|---|---|
| §5 fixed-support rigidity (ESS) | **Correct.** Scope nits: the multiplier must be odd, and the bound is per (T, split). |
| §6 upper bound O_p(H³log⁸) | **Correct.** The proof is terse: one step is implicit. |
| §6 negative control ≫H³/log⁶H unmatchable rows in separated pairs | **Correct** for p≡1 (3), p>7. Hard primes satisfy both. |
| §6 positive control (given ES) | **Correct.** |
| §6 numerator-8 control at 131, 241 | **Correct.** |
| §7 exchange profile: upper O_p(H²/log²H); GT lower ≫H²/log⁴H, negative and positive | **Correct.** |
| §8 closed three-cycle finiteness | **Correct.** Elementary; I checked the algebra symbolically. |
| §1 (17,5) example, §2 numerator-8 remark | **Correct.** |
| Triage METHOD-CX, STATUS delta none | **Agree.** These are scoped no-go results for multiplicity as a forcing mechanism. None of them is a statement about ES. |

There are no required mathematical fixes. Recommended scope edits are listed in §3 below. No CLAIMED-level content: positive
growth (§§6–7) is explicitly conditional on ES(p) and used only as a reverse control, and the note says so.

## 1. Line-by-line checks

### §5: fixed-support rigidity

**Column formula.** This is (2L−rT)(2M−sT)=rsT², with s | 2L−rT because (s,M)=1, and symmetrically. Both factors are positive:
if both were negative, then r/L+s/M>4/T. The identity was checked in SymPy. Equation (3) follows by halving the row; also SymPy.

Only (r,L)=(s,M)=1 is used. For the converse (so that the costs really are r,s) one also needs (d,r)=(e,s)=1. This is irrelevant
to an upper bound, but my §8 brute force had to impose it.

**Clearing (3).** This gives a polynomial with ≤8 monomials x^e, e∈{0,1}³, and rational coefficients.

**The ESS step.** Partition into minimal vanishing subsums. Dividing a block by one of its terms gives a nondegenerate equation
of ≤7 terms, in the image of (positive S-units)³, which has rank ≤3|S|. ESS bounds the number of solutions by A(7,3|S|), and the
number of partitions is bounded. ✓

**Rank-deficient case.** The curve x_i·u^{n_i} keeps every block vanishing, because n·e is constant on a block, so (3) holds for
all u>0. Comparing the limits at 0 and ∞ gives Σ_{n_i>0}1/T_i = Σ_{n_i<0}1/T_i:
* three moving coordinates force 1/T_i=2/p;
* two moving coordinates force T_i=T_j, and then (4T−2p)(4Z−p)=2p² (SymPy-checked) with 4Z−p≡3 (4) is impossible;
* one moving coordinate gives a positive quantity equal to 0.

Rank 3 is therefore forced, so x is determined by the real logarithms. Then r,s are coprime and are recovered from x, which
gives both rows. ✓ The coefficients may involve arbitrary primes, as claimed. The bound depends only on |S| for each fixed
(T, split d). Summing over (T, split) gives a p-dependent constant.

**Scope nit (recommended).** "with r,s odd" is a hypothesis. If 2∈S, then gcd(r,s) | 2 is no longer 1, and the column formula
changes. The §0 line "every fixed finite pool of multiplier primes gives only boundedly many normalized matches" should read
"…of **odd** multiplier primes … (bound depending on |S| per target and split, hence on |S| and p)".

### §6: moving primes

**Denominator cap.** T₁≤p, T₂≤2pT₁, T₃≤pT₁T₂≤2p⁴, d≤T². This gives L≤(HT+HT²)/2≤4p⁸H. ✓

**Upper bound.** Entries are below 1, so numerators inject into ∏ℤ/L_i. The image of the sum map is (1/Q)ℤ/ℤ, so the fibre has
L₁L₂L₃/Q elements. The step the note leaves implicit is L₁L₂L₃≤X:=(4p⁸H)³, which bounds the fibre by X/Q. Then

    Σ_{Q≤X} τ(Q)³·X/Q ≤ X Σ τ₈(Q)/Q ≪ X log⁸X.

I checked τ(ℓ^k)³ ≤ C(k+7,7) for all k≤200; equality holds at k=1, and induction is easy. ✓ Recommended: write out the step
"L₁L₂L₃≤X, so each fibre ≤X/Q". As written, the sum over τ(Q)³ reads as if the fibres were O(1).

**Negative centre (7/6p, 7/6p, 5/3p).** It sums to 4/p (checked). Both rows (4) sum to 4/p, since Σh=0.
* Reducedness: a prime dividing N and one sign divides the other sign. That contradicts pairwise coprimality, and gcd(a_iN,b_i)=1
  holds because p≠5,7. ✓
* Entries are >1/p, which forces T_i<2p. p divides some T_i, so T_i=p. That leaves 3/p=1/Y+1/Z, i.e. (3Y−p)(3Z−p)=p² with
  3Y−p≡2 (3), which is impossible at p≡1 (3). ✓ Hard primes are ≡1 (24), so this applies.
* The box side must be c_p·H with c_p≍1/p, so that |h_i|/N stays below the margin 1/(6p). "Sufficiently small" covers this. My
  replay confirmed it is genuinely needed: a box that is too wide gives entries ≤1/p.

**Sieve.**
* The six forms are pairwise nonproportional, since the h-parts b_i·e_i with e₃=(−1,−1) are independent across i and a_i≠0 within
  a column.
* Local points:
  * ℓ=5: (h₁,h₂)=(0,1), N∉{0, ±6p/7}.
  * ℓ=7: (1,1), N∉{0, ±6p/5}.
  * ℓ=2, 3 and p: N=1, h=0 gives 7,7,5. ✓
* ρ(ℓ)≤6ℓ² and the box error O(ρ(d)(H/d+1)²) are fine. The error sum over d≤H^{1/2} is H^{5/2+o(1)}. Dimension 6, and s=1/(2δ)
  is large. This gives ≫H³/log⁶H. B=⌈6/δ⌉ is valid.
* The loss from a common prime ℓ>H^δ in a pair of forms is Σℓ(H/ℓ+1)³ = O(H^{3−δ}+H²log H). This needs rank 2 mod ℓ, which
  holds because the minors' primes are among the fixed ones. The loss from square factors is O(H³/ℓ²) for ℓ²≤H, plus the
  ℓ²>H case. ✓

**Positive control.** The centre 1/T_i gives A_i+B_i=2/T_i, i.e. a match. ✓

**Numerator 8.** The centre (9/4p, 9/4p, 7/2p) sums to 8/p. The local points at 3 and 7 are correct, and ℓ=2 with N odd is fine.
8/131 and 8/241 have **0** three-term representations (my enumeration), so no match exists. ✓

### §7: exchange profile

**Upper bound.** (T, split, u, v) determine x₁, x₂ and hence x₃=z/w in lowest terms. That gives O_p(π(H)²). ✓

**Negative centre (7/4p, 7/6p, 13/12p).** It sums to 4/p, and h=(3j,−2j,−j).
* The A costs are (7N+12pj, 7N−12pj, 13N−12pj), and B is (v,u,z) as stated.
* The forms are pairwise nonproportional.
* Locally: j=1 at ℓ=7 and 13, and N=1, j=0 elsewhere. ✓
* Equalities among u, v, w, z cut out O(H) lines. ✓

**Positive form.** It is N±T₁T₂j, N±T₃(T₁−T₂)j. Nonproportionality needs:
* T₁≠T₂, which follows from the §5 equal-T exclusion;
* T₁T₂≠T₃|T₁−T₂|, which would force 1/T₂=1/T₁+1/T₃ and hence T₂=p/2. ✓

**Green–Tao input.** Pairwise nonproportional forms with fixed coefficients have finite complexity. The local factors are
1+O(ℓ⁻²) and β_∞≍c_p²H², so the theorem gives ≫_pH²/log⁴H. This is unconditional through GTZ and GT. ✓

**Numerator 8 with 11 and 41.** The centre sums to 8/p (checked), and the local tests are the same. ✓

Cosmetic: "(finitely many by §6)" should probably point to §5 or the target enumeration.

### §8: closed three-cycle

**Rotation.** Rotation preserves the cyclic profile, and reversing the cycle is the same as swapping the rows, so u=max is WLOG.

**F(0,v,w).** F(0,v,w)=vw(Av+Bw) with the stated A and B. Verified in SymPy.
* A=0 would give 1/T₁=2/p.
* B=0 would give p=2T₃.
* Pairwise coprimality gives u | Av+Bw, with |k|≤|A|+|B| by maximality. ✓

**The lines.**
* k=0: u is free, and the limits give T₁=T₃, which is excluded by §5.
* k≠0: on the plane each pair of coordinates is independent, so each u_i/L_i has an uncancelled simple pole. A constant sum would
  need all three poles to coincide. That would require a common kernel vector of the L-matrix, whose determinant is
  T₁T₂T₃+d₁d₂d₃>0 (SymPy). ✓

So F is not identically zero on any such line, each line carries ≤3 projective points, and primitivity follows from pairwise
coprimality. The conclusion is finite and effective. ✓

## 2. Replays (each <90 s, `ulimit -v 2000000`, one process, /tmp)

* **SymPy identities:**
  * the column identity, (3), F(0,v,w) and det, all verified;
  * the equal-T identity;
  * the four centres sum to 4/p or 8/p.
* **§1 example (17,5).** (24,255,680) and (40,51,408) are both solutions of 4/85. Their midpoints are (6,17,102), an ES solution
  of 4/17. The costs are (5,1,1) and (1,5,5), and the ratios 3/5, 5 and 5/3 are distinct. ✓
* **8/131, 8/241:** 0 representations.
* **§7 negative at p=2521.** Five (N,j) with N≈10⁸ give four distinct primes. One instance is (u,v,w,z) = (700907791, 699092671,
  1299092869, 1300907989). The actual rows at m=uvwz were checked as solutions of 4/(mp), with no row entry divisible by m.
  Entries are >1/p, and none of the 9 ES targets (in any orientation) admits a positive partner.
* **§7 positive at p=2521.** I used T=(1026,1634,55610739) and N≈1.69·10¹²; three instances had all four forms prime. One is
  fs=(1690568161129, 1690564808161, 1656755155333, 1724377813957). The actual rows satisfy (1) with midpoint T exactly.
* **§6 negative at p=2521.** 48 instances in which all six numerators are odd, >1, squarefree and pairwise coprime. The rows were
  checked, and neither row has a partner.
* **§8 brute force.** At p=13, 17 and 29 I searched odd pairwise coprime u,v,w≤31, over all T orientations and splits, keeping
  only reduced costs. Every hit satisfies the line test u | Av+Bw with |k|≤|A|+|B| (asserted). Cycles with all costs >1 do exist:
  at p=29, T=(232,8,116), d=(116,4,58), (u,v,w)=(23,7,15), with k=0. This matches the note's "finiteness is not emptiness".

## 3. Recommended (non-blocking) edits

1. §0 and §5: state that the multiplier is odd (S of odd primes), and that the bound is per (T, split), i.e. depends on |S| and p
   overall.
2. §6 upper bound: make "L₁L₂L₃≤(4p⁸H)³, so each fibre ≤X/Q" explicit.
3. §§6–7: state in each proposition which properties of a "hard prime" are used. The unmatchability needs p≡1 (3) (and
   p≡1 (4) for the distinct-T step). The local tests need p∉{5,7,13}. §6 negative also needs c_p≍1/p.
4. §5: note that the converse (exact costs) additionally needs (d,r)=(e,s)=1.
5. §0 still carries the old R1a Result/Label line with "EVIDENCE (exact one-engine falsifiers, §3)". Update it with the §3 fix.

## 4. Not checked

* The internal constants of ESS, the sieve and GT beyond their applicability conditions. The asymptotic lower bounds are not
  numerically tested; only individual instances are.
* §3 and the script (out of scope).
* Priority of §§5–8 against the earlier repository notes.
* No Lean formalisation.
* §8's effective enumeration at a hard prime: the "adverse next test" at 2521 has not been run.

## 5. Addendum: verifying the script fix at exact 358665195 (range 9b220cf1d..358665195)

**The diff.**
* `scripts/z100_multiple.py` drops the `T1[1] > T1[2]` filter. All six orientations are now tried, and `joins` keeps W≤V. It also
  adds `assert p % 4 == 1 and isprime(p)`. This is exactly the fix R1a required, plus the optional assertion.
* The note changes:
  * the §2 bound becomes r<2a/(p−2X);
  * §3 now states two hits at 13;
  * a correction paragraph adds the 241 match and the 17 count, and says that every null survives.

**Replays** (each <90 s):
* **The fixed script at 358665195**, on 13 17 97 193 241 409 577 2521 3361 under `ulimit -v 500000`, runs in 10 s.
  * Its output is identical to my earlier corrected replay: 13 mixed 2, 241 mixed 2, 241 common 4, 409 common 2, and every other
    count 0.
  * The new input 17 gives mixed 3 and common 0.
  * The original 60d0396b3 script gives mixed 2 at 17. The note's "from two to three" is confirmed.
* **17, which my earlier review had not covered.**
  * My independent engine (`q|2X−p` filter) finds the same three all-mixed hits: m=5 with T=(6,17,102), and two at m=7 with
    T=(5,30,510) and (5,170,34).
  * A definitional brute force for odd prime powers m≤125 finds exactly these hits at 5 and 7, their scalings at 25, 49 and 125,
    and nothing else.
* **The 241 match** quoted in the correction is verbatim the one from my R1a report.

**Verdict.** The fix is correct, and the amended §3 claims agree with all independent replays. The 2521/3361 (and 97/193/577) nulls
are unchanged.
* Promotion of the §3 nulls to CERTIFIED is now warranted: two engines, a reviewed reduction, and a definitional check at small m.
  §3's heading still says EVIDENCE; relabelling is the author's or orchestrator's choice.
* The note's "except 17" coverage caveat can now be dropped.
* Stale bookkeeping: the §0 Review line says "not §§5 onward". §§5–8 were reviewed in this report (0f7447c62, at 9b220cf1d).
* Not yet applied: the non-blocking R1a2 scope edits in §3 above (odd S, the fibre step, hard-prime properties, the old §0 EVIDENCE
  line).
