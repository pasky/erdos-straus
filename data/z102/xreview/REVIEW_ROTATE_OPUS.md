# Opus hostile review: z102 ROTATE (R1a)

Assigned commit: **ec329cc30** (`notes/z102/ROTATE.md`, `scripts/z102_rotate.py`), parent ca3e86cff. Files read via
`git show ec329cc30:…`. Dependencies: `notes/z99/RECORDS.md` §4 (signed selection Q, the two-progression row search),
upstream NormRotation (not read; external, no priority check beyond the repository).

**Verdict: ACCEPT with one required (typographical/arithmetical) fix and a few optional clarifications.** Every
mathematical claim in §§1–5 checked out by hand line by line; the identities were checked symbolically and all
inequalities and congruences numerically on ~46k mark/form instances and ~3.5M deficit trials without a failure. Labels
and scope are correct. Triage BARRIER-SCOPED and "STATUS delta: none" are appropriate; at most a FRONTIER §6 line. No ES
claim is made or implied.

## 1. Per-result verdicts

| item | verdict |
|---|---|
| §1 payment ⇒ Type I (`sC=pr+W`, `4qC=pt+1`, denominators `qW, q(tv−W), pqC`) | correct; `(s,4qW)=1` since `W<p/(2q)`; first two denominators are units at p |
| §1 overlap lemma: `M` positive integer, `M+H²=4W(b²N+Dℓ²t)/q`, `M≡−H² (4W)`; `sM=Z+B²Wr`, `CM=WZ'+H²r` | correct (sympy; numerically 42,320 instances) |
| §1 divisor reconstruction `Z | F(HB²Wr,4WM)` | correct: `Ms≡B²Wr (mod Z)` and `M²F(Hs,4W)=F(HMs,4WM)=M²pZ`; Z gives s, then `p=F(Hs,4W)/Z` (q not needed) |
| §2 (3) and (4) `q≪ℓ^{1/2}p^{7/8}` for `gcd(|L|,ρ,σ)` | correct. Uses `8ℓ≤B`, `pr+W≤2pr`, and `2BJW≤2BJWr√p`, `B≥2` to absorb the cross term into `6BJ(J+BW)r/√p`; "automatic" in the omitted case since `J,B≥1`. Burgess corollary exponent `7/8+1/(8√e)≈0.951` correct |
| §3 theorem `O_ε(X^{17/20+ε})` | **correct conclusion, one wrong intermediate display (R1 below)** |
| §3 character lemma `χ(ρ)=χ(σ)=−1` on every reflected mark | correct (Jacobi computation verified; numerically on all 5,895 marks of 165 hard primes in [1009, 59929]) |
| §4 theorem `O(X^{215/216})` for products of whole coordinates from both roots, twists `d≤X^{1/216}`, `χ(d)=+1` | correct (details §2 below) |
| §5 deficit identities, (5), `e|q` ⇒ unlabelled reflected solution, the Type II pairing `s|X+R ⇒ s|X+S` | correct (numerically 3,539,232 deficit trials, 10,264 `e|q` cases) |
| §5/§6 finite near misses and adverse controls | reproduced by an independent engine (§3 below) |

## 2. Detailed hostile checks

**§1/§5 algebra.** Rederived by hand and with sympy for the general form `F=(x−αy)²+5β²ℓ²y²` with deficit e:
`sM_e p = e·F(Hs,4W) + B²Wpr`, `p(M_e+eH²)=4W·(e F(qH,1)+(B²/16)pt)/q`, and for e=1 `CMp = W F(H,4C)+H²pr`. Integrality:
mod q, `F(qH,1)≡α²+5β²ℓ²=B²/16` and `pt≡−e`, so q divides `p(eF(qH,1)/p+(B²/16)t)`, and `(p,q)=1`. This argument does
**not** need `q|L`, so the §4 claim "§§1–2 hold verbatim" is literally true (I checked this because §4's q is a kernel, not
a divisor of L). Alternatively `sM∈ℤ, pM∈ℤ, (s,p)=1 ⇒ M∈ℤ`.

**§2 inequalities.** `F(x,4W)=x²−8αxW+B²W² ≤ (|x|+BW)²` needs `4|α|≤B`, true (`B=4√(α²+5β²ℓ²)`). In the deficit case
`eW≤r` follows from `v≤W` (`eW=vW/g≤W²/g=r`), as claimed. All bounds checked in exact arithmetic on every mark/form
instance and every deficit trial of the panel, including the `p·M²≤(6BJ(J+BW)r)²` branch whenever `max(J,BW)≤√p/2`.

**§3 counting.** Small-ℓ reduction: the Jacobi-symbol second-moment argument is correct (off-diagonal: the character
mod `aa'` restricted to `gcd(n,common)=1` has zero complete-period sum by CRT; incomplete period ≤ `aa'≤X^{2/3}`), giving
`X^{2/3+o(1)}`. Small kernel: `∑_{q≤X^{7/10}}√(X/q)≍X^{17/20}` values of L, each with `O(1)` primes `p≥X` dividing
`F(L,1)≪X²`, times `X^η` choices of ℓ — the extra `X^η` is absorbed in the ε, fine. Large kernel: `q|ρ,σ` because ρ is an
integer in the class of a squarefree q; `q|X` since `q²|X²`. See R1 for the M-count.

**§4.** Checked each step:
* parity reduction to an odd subset (from `χ(ρ)=−1`, `χ(L_i)=−1`, `χ(d)=+1`);
* within-root gcds divide `2(b−b')` (`b'L_b−bL_{b'}=2ℓ(b'−b)`, `L_b−L_{b'}=(b−b')U`, `gcd(2ℓ,U)|2`), so the kernel loss
  is bounded and `A≫X^{k(1−4η)}`;
* `q=AE/g²≥A/g≥A/E` holds even if values in P and R coincide or share large factors, so cross-root cancellation never
  breaks the argument; `k−j≥2` (in fact ≥3) gives `q>X`, impossible;
* `h²z²=hdR/g=qdR/A≪X^{(4k+1)η}` (identity checked: `q=Ah/g`);
* the ratio `P/R≡ℓ(a+cU/ℓ)/f`: R-factors are `ℓ(2−bω)` with inverse `(2+bω)/(ℓD)`, so the exponent of ℓ is
  `k−j=1` — the statement is only valid for `k−j=1`, which is where it is used (my first numeric test without this
  restriction failed, as it should). Brute force: all 40 odd multisets of `{2±√−5, 2±3√−5}` with multiplicities ≤2 have
  nonzero `√−5` coefficient; the congruence `fP≡(aℓ+cU)R (mod p)` held for all 2,800 (prime, subset) cases with `k−j=1`
  at 30 hard primes in [10⁵,3·10⁵] with two primitive roots. The mod-3 / mod-7 specialization argument is sound;
* exponent count `(4k+2)+(4k+1)+(8k+3)+(8k+2)=24k+8≤104` and `104/216<1/2`. Exception term `X^{1−2η}·X^{η}=X^{215/216}`.

**§5 scope.** "No complementary trial exists when q ≫ max(ℓ^{1/5}p^{9/10}, ℓ^{1/2}p^{7/8})" follows from (5) with
`J≪T`, `W<T/2`, `e≤W`, `r≤W²`. The "multiplicative exchange cannot exploit" paragraph is an Assessment about one specific
rewriting and is worded as such.

## 3. Independent replays (all <15 s, `ulimit -v ≤4e6`)

* Author script rerun from the worktree: passes in 2.3 s, output as in §6.
* **Independent row engine** (own C, extended-gcd inverse, both progressions `r≡−(4q)^{-1}` for `r≤W` and
  `v≡−4qW² (mod s)` for `v<W`, exhaustive over `0<s<p`), driven by own Python (sympy `sqrt_mod`, `factorint`, Legendre):
  validated against plain divisor enumeration at 120121 (10 hits) and 3072001 (1 hit), identical lists.
  Results: 120121 `ℓ=19`, Q = {19,23,31,37,101,1091,8231,13693,41117}, hits only at 23,31,37 — **101 has no paid row**,
  ℓ misses. 196081: ℓ=11 misses, 13 and 37 have rows. 3072001: sole hit `(109,7084,16623,4232,11858)` (`v>W`).
  21079081: sole hit `(73,72189,107,193009323,27)` (`r>W`). 718966609 (≡529 mod 840, `ℓ=43`, `−p mod 172=99`,
  `−1/p mod 172=139`): exactly the nine listed hits on 137,139,167; ℓ misses.
* Near misses: 120121, `q=101, W=324`: `s=10775`, unique `v≤W` is 96, `e=2, r=2187, t=82, C=24381, M_e=19976542`; both
  direct tests empty. 196081: both deficit-2 trials replayed (`t≡2 mod 8`), all three offsets miss both tests; for
  `(37,1368,384)` all eight `3 mod 4` divisors `<p` of `s, t+1, t/2+2, C+2` miss; `3|C` and offset 3 hits.
* Panel test (own code, 165 hard primes in [1009,59929], every reflected mark, every form): `χ(ρ)=χ(σ)=−1`, overlap
  lemma, congruence, (3); and every deficit trial `v≤W` at every prime `q|L`: identities, `M_e`, (5), `e|q` lift.
  No failure. (Max of `gcd/(ℓ^{1/2}p^{7/8})` observed 0.096 — not a meaningful test of (4) at this size.)

## 4. Required and optional changes

**R1 (required, minor).** §3, the M-count display reads `O(1+X^{2η}T³W/√X)`. From (3) with `J≪T`, `J+BW≪X^ηT`,
`r≤W²` and step `4W`, the count is `O(1+X^{2η}T²W/√X)`. As displayed, summing over `W≪T` and `√T` choices of H would give
`T^{11/2}/√X=X^{23/20}`, which does not yield the stated `T^{9/2}/√X` nor the theorem. With `T²W` the stated final bound
`X^{3η+o(1)}(T^{3/2}+T^{9/2}/√X)=X^{17/20+3η+o(1)}` follows. Conclusion unaffected.

Optional:
* O1. §4, "§§1–2 hold verbatim": add one clause that integrality of M uses `F(qH,1)≡α²+5β²ℓ² (mod q)` (true for any q,
  not only `q|L`), and that the ratio formula is for `k−j=1` (it is, but the sentence precedes the case split's use).
* O2. §6, "needs the other orientation": say explicitly that the 21079081 hit has `r>W` (`v≤W`), so 3072001 and 21079081
  together defeat each single orientation.
* O3. §3 small-kernel count: mention the factor `X^η` for ℓ (absorbed in ε).

## 5. Not checked

Upstream NormRotation and its reviews, and priority outside this repository; Burgess–Vinogradov exponent (standard);
the F2/F4 screens beyond rerunning the author script (no independent engine on the z58 panels); no full Type II
simulation (the note claims none); no interval coverage (none claimed).

**Promotion:** warranted as scoped: a FRONTIER §6 / BARRIER-SCOPED line for the whole-coordinate square-class lift and the
`ℓ^{1/2}p^{7/8}` overlap bound, after R1. No STATUS change.
