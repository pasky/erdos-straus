# Opus hostile review — z98 INDEX R1b (supplement)

**Assigned range:** `f8459c6d1..5389a50ee`, a single commit `5389a50ee`. It touches `notes/z98/INDEX.md` (§§0–3 revisions, new §§6–8) and adds `scripts/z98_index_rays.py`.
**Reviewer:** Claude Opus (cross-lab), 2026-12-13. This supplements `REVIEW_INDEX_OPUS.md` (R1a).
**Dependencies relied on:**
- `DEDEKIND_ES.md` Thm 4.5 / Cor 4.6.
- `Z62_PARITYF.md` Prop 1.5 (the bridge algebra was re-derived here).
- The Pólya–Vinogradov inequality.
- The Burgess–Vinogradov least-nonresidue bound q≪_ε p^{1/(4√e)+ε}, as also used in `notes/z86/ESCAPE.md` §7.

**Verdict:**
- The R1a items S1 and O1–O3 are correctly incorporated.
- Every new PROVED statement in §§6–8 checks out: the return-path price, the ℓ=0 rays, the classification of second marks, the §7 forced-offset theorem with its F<R step, and the bridge.
- The exact negative examples at 529489 and 1714729 replay exactly with an independent engine.
- No required fixes. There are four optional items (P1–P4).
- Triage NULL and STATUS delta `none` remain correct; no promotion is warranted.
- No candidate ES proof or disproof is involved.

## 1. Prior scope and O1 (§§0–3 diff)

- **S1.** The new §1 sentence is correct: a negative length-3 word A=tu−1 has inverse tv−1 with g=t dividing both increments; g=1 gives length 2. So "boundary nonempty ⟺ λ(p)≤3 ⟺ the five slices hold", and §1 now says the sought assertion "asks for at least as much as λ(p)≤3".
- **O1.** I re-checked the new d≡2 (mod 8) exclusion.
  - x≡2u−1 (mod 8), and both u≡1 and u≡3 (mod 4) give (2/x)=(−1/u).
  - x≡1 (mod 4) gives (u/x)=Π(x/l)=(−1/u).
  - So (p/x)=(2/x)(u/x)=1, a contradiction.
  - d≡4 is excluded implicitly, because 4|d forces x≡7 (mod 8) and hence 8|d.
  - With d≡6, both digits are even, so the target has odd g. **Correct.**
- **O2/O3.** h≤4r−1, "closed under all marks" in §4, and the monotonicity remark in §2 are all present.
- **§0.** The label and scope are appropriate. The Review line accurately says "no review of later work"; this report now covers §§6–8.

## 2. Hand verification of §§6–8

**§6 setup.** q is the least nonresidue, hence an odd prime, since 2 is a residue for p≡1 (8).
- y=q⁻¹>q by minimality.
- R=di≤d(h−1)<g<q.
- a<q is a residue by minimality, so b is the negative digit at every mark.
- −b≡a/q (mod p). **Correct.**

**Return price.**
- The starting vector is (a,q), with maximum entry q.
- Primitive §4 matrices and orientation swaps are nonnegative with no zero rows, so the vector stays strictly positive. The maximum entry grows at most by the product of the maximum row sums.
- gcd divisions are units mod p, since they are ≤h<p.
- Arrival at m means A+mB≡0 (mod p) and A+mB>0, hence p≤(1+m)qH.
- For m=q this gives H≥p/(q(q+1)). **Correct.**

**Ray family (ℓ=0).**
- D=gcd(b+1,w+1)=gcd(G,b+1): prime-power argument, using p∤b+1.
- S=(q+aw)/p is integral because aw≡−q, and S≤a because w<p.
- Adding a+qb=pR and q+aw=pS modulo D gives D | R+S, so D<2q.
- The digits (Lq,La) have base-w value LpS. pD | LpS ⟺ K | L. The box and corner conditions give exactly J.
- The J lower bound follows from b,w>p/q−1 and Lq≤p/q−3, with the corner excluded because the value is < pG.
- **Correct.**

**§7 classification of second marks.**
- e+wc≡0 (mod p) ⟺ qc−ae=pℓ, multiplying by a and using aw≡−q.
- e+wc≡0 (mod D) ⟺ e≡c, using w≡−1.
- The bounds give −S<ℓ<R.
- q−a≡pS (mod D), so gcd(q−a,D)=F=gcd(D,S)=gcd(D,R) (using D | R+S).
- F | ℓ, because q(c−e)≡0 (mod F) and gcd(q,F)=1 (F≤S≤a<q).
- The general solution is one progression of step (q,a) in t, cut to t mod K by the congruence. **Correct.**

**F<R for the last mark.** If F=R:
- U=(q−a)/R∈[1,q−1] represents −p mod q.
- gU≡1 (mod q) because qy=pg+1.
- gU∈{1,q+1} would give g | q+1, i.e. h=1. Otherwise gU≥2q+1.
- R=g−d≥g/2 for h≥2, so RU>q=RU+a. Contradiction. **Correct.**
- The last mark is genuinely needed: for small i, F=R is possible.

**Theorem bounds for p≥8q³.**
- e ≤ N·Kq < 2q²·p/(8q³) = p/(4q) < p/q−1 ≤ w.
- q(b−c) = p(R−F) − a(1+e) ≥ p − q − p/4 > q, so c<b−1, staying off the corner.
- Re≡−F (mod q), with 0<F<q, so q∤e. **Correct.**

**P–V / least-nonresidue exponents.**
- Kq<2q²<p, so χ along the progression is ±χ over an interval of length N. P–V gives O(√p log p).
- N=⌊p/(8q³)⌋ ≫ p^{1−3(0.15163+ε)} = p^{0.545−3ε}, using 3/(4√e)=0.4549<1/2.
- So the sign proportions are 1/2+o(1). **Correct** as an eventual statement relative to Burgess–Vinogradov.

**§8 bridge.** I re-derived the bridge algebra:
- gcd(r,s) is coprime to k: a common prime would divide p, or 1.
- Type II: 1/M + (u+v)/(pruvt) = 1/M + k/(pM) = (p+k)/(pM) = 4/p.
- Type I: (u+v)/(ruvt) + 1/(pM) = (pk+1)/(pM) = 4/p.

**Decisive missing step.** The six Mordell classes 1, 121, 169, 289, 361, 529 mod 840 are all ≡1 (8). A boundary at q's row already pays. So the ES reduction stated there is correctly scoped as a proposal: sufficient, not equivalent.

## 3. Independent replay (own engine, `/tmp/xr_rays.py`, not committed; every run < 10 s, `ulimit -v 2.5e6`, `timeout 85–88`)

My engine computes the Legendre symbol by Jacobi reciprocity and inverses by extended Euclid. It finds the second marks by **brute-force enumeration of all H−1 marks** at row (w,b) and computes ℓ from each mark. Divisors come from `factorint`, followed by my own residue-pairing test. Every bridge hit is checked as an exact triple.

| check | result |
|---|---|
| author's `z98_index_rays.py` (0.6 s) | runs; output consistent with the note |
| 2521, q=11 top corner | mark 1: a=2, b=229, w=1255, G=114, S=1, K=2. L=114 (n=57>J=56) gives (1254,228) = (w−1,b−1). ✓ |
| §§6–7 structure sweep, all primes p≡1 (8), 17≤p≤150000 (3426 primes; 203 have q's row unpaid) | 6.19M second marks enumerated. For each: −S<ℓ<R, F\|ℓ, e≡c (D). The ℓ=0 set equals {(Knq,Kna): n≤J} **exactly**. J≥⌊(p−3q)/(2q³)⌋ everywhere; D\|R+S; D<2q; S≤a. Last mark: F<R always; the ℓ=F points form one progression from e₀∈[1,Kq], all with q∤e and Re≡−F (q); count ≥⌊p/(8q³)⌋ whenever p≥8q³. **0 failures.** |
| same for the last mark only, 150001≤p<420000 (5366 primes; 368 applicable unpaid cases with p≥8q³) | 0 failures |
| return price: random all-mark walks up to 8 steps from (a,q), every p≡1 (8) <60000 with q's row unpaid | 57083 steps. Each satisfies A,B>0, max≤q·cost, A+mB≡0 (p), p≤(1+m)q·cost. All 91 returns to q's row have cost ≥ p/(q(q+1)). |
| 529489, 1714729 | both prime and ≡289 (840). q=17, h=2, d=6, a=8, R=6, S=1, D=K=7, F=1. J=556 / 1801. Second-row heights H=3337 / 10807. |
| exact negatives at 529489 | start and child: no bridge. All 556 ℓ=0 points fail. All 556 ℓ=1 points fail. First exit in mark order: j=1669, ℓ=3, e=59, Type II, M=132387; (44129,3) gives a valid triple (u+v=748·59, uv=M). ✓ |
| exact negatives at 1714729 | start and child: no bridge. All 1801 ℓ=0 points fail. The first point of each offset ℓ=0…5 fails. On ℓ=1 the 5th point e=575=99+4·119, c=101137, gives Type I, M=246492294; (3866,159) is valid (u+v=7·575, M/(uv)=401). It is the **only** paying point among the 1801 ℓ=1 points. First exit in mark order: j=1806. ✓ |

## 4. Findings

**No errors and no required fixes.** Optional items:

**P1 (threshold transparency, §7).** "For all sufficiently large p" is far from the tested range.
- To guarantee one negative e in the prefix, P–V needs roughly √p > 8q³ log p. That is p ≳ 10¹² for q≈17.
- In my sweep the guaranteed prefix sometimes has **no** negative e: e.g. 153409 (q=19, 0/2) and 150649 (q=13, 1/8).
- Recommendation: state the exponent arithmetic 3/(4√e)≈0.455<1/2 and say that the threshold is unstated and large.

**P2 (corollary worth stating, §6).** The note's own J bound implies the following. For p ≥ 2q³+3q, every first-mark child b of an unpaid least-nonresidue row is itself unpaid (H≥2).
- Proof: J≥1 puts (Kq,Ka) in the box with value KpS ≡ 0 (mod pD) and < pG, so G>KS≥D.
- So an "intermediate boundary exit" is structurally impossible there. This explains part of the 529489/1714729 behaviour.
- In the sweep, H=1 never occurred for any child, at any p≤150000.

**P3 (notation).** "H" means the cost product in §6 but the second-row height in the script. "R" means the control residual in §2 but di in §6. Optional disambiguation.

**P4 (context).** The §§6–7 mechanism applies only when q's own row is unpaid. That holds at 10/341 primes ≤12000 and 193/3085 in (12000,150000]; elsewhere q's row is already a boundary. The low hit density on the forced offset (0/556 and 1/1801 in the hard examples) means the "decisive missing step" carries all the weight. The note correctly states that §7 supplies signs and labels, not payments.

## 5. Per-result verdicts

| result | verdict |
|---|---|
| §§1–3 revisions (S1, O1–O3) | correct |
| §6 return price p≤(1+m)qH, short return ≥ p/(q(q+1)) | PROVED, correct; replayed on random walks |
| §6 ray family L=Kn, n≤J, J≥⌊(p−3q)/(2q³)⌋, corner example | PROVED, correct; exact set equality replayed |
| §7 classification, F<R, forced offset progression, q∤e | PROVED, correct; exhaustive replay to 1.5·10⁵ (last mark to 4.2·10⁵) |
| §7 sign proportion 1/2+o(1) | PROVED rel. Burgess–Vinogradov + P–V; eventual only (P1) |
| §8 bridge triples | PROVED (direct algebra), correct |
| §8 exact negative examples | EVIDENCE, independently replayed exactly |
| triage NULL, no STATUS delta | agree; no promotion |

## 6. Not checked
- I did not check the effectivity of the Burgess constant.
- I did not check completeness of the bridge relative to all ES solutions. The note correctly does not claim it.
- I did not verify the multi-step price bound on paths longer than 8 steps. The proof is general.
- I did not run offsets with ℓ<0 at the big primes beyond what mark-order enumeration covers. That enumeration covers all marks up to the first exit.
- I did not audit priority against `notes/z86/ESCAPE.md` §7's forced prefix beyond reading it: it is a different path, with defect ranks rather than marks.
- I did not use Lean.
