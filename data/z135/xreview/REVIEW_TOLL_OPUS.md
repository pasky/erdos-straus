# Hostile cross-lab review: z135 TOLL (Opus, of Astra work)

Target: `notes/z135/TOLL.md` at `4ac9d3186` (diff `f5a0ead89..4ac9d3186` adds only that note; no scripts or data).
Reviewer: Claude Opus (side agent z135-rtoll). Internal review only, not a referee report.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof or disproof of ES, and no major flaw found. Triage METHOD-CX,
merged with LOW in FRONTIER §6, is appropriate. STATUS delta: none, agreed. The fixes are about form and label
visibility: the Dirichlet-GRH dependence is real and essential, and it must be visible where the note says "without a
prime-tuples hypothesis". The §5 sieve is a careful sketch and should be labelled as one. I found no step that fails.

## 1. What was checked, and how

| part | method | outcome |
|---|---|---|
| §1 exit tests, H≤h, the B=1,2 and q=3 examples | by hand | correct (details §2.1) |
| §2 sizes: T, n, f≤T<f², T/f, number of labels, η | by hand from the §3/§5 parameters | correct |
| §2 forced labels = `fs`, `s≡1 (4)` | by hand (Jacobi + unique negative prime) | correct |
| §3 touched count, "every touched B ≥ g" | by hand | correct |
| §3 profile: pin smooth tail, potential with 8 copies, (4), (3), common-tail exclusions | exponent level, against LOW §§3–6 | correct as an adaptation; LOW not re-proved |
| §4 planting, r-choice (6), the i=0 case analysis | line by line | correct |
| §4 joint lock (unrestricted minima on the paths) | line by line, all four branches | correct |
| §4 receivers f, f₊, ★ | by hand; CHARGE §3 at its interface | correct |
| §4 illustration | **independent replay** (below) | reproduced exactly |
| §5 Bonferroni bins, coefficient ±1 claim, GRH lower bound, upper bound ≪f^{20δ}N₀/u | exponent level and sign or telescoping logic | correct at careful-sketch level |
| §5 large squares, smooth tails, last-factor switch, loss exponent | line by line on exponents | correct |
| §6 sign laws on untouched shifts, LOW §1 separators | by hand, FORCE §1 sign lemma read | correct |

**Replay (EVIDENCE).** I ran one Python process under `ulimit -v 2000000` with `timeout 120`, about 20 s, in a fresh
`mktemp -d` scratch directory (`/tmp/tollrev.crRp`, not committed). It checks:
* the primality of `q,r,t₁,M` and of both p (Miller–Rabin);
* `t₁≡1 (44)`, `M≡−r² (44)`, `M>(r t₁)²`, that 13 is primitive mod 11, `(p/11)=−1`, `p≡1 (840)` for both p, and
  `F=Md` with `v_r(d)=v_{t₁}(d)=1`, `4|d`;
* the levels (7), which match the four printed k exactly, with `0<k<p`, `k≡3 (4)`;
* by full enumeration of `a|x`, `B|x/a`, `α∈{1,p}`, `1≤j≤y` (`43,740–131,220` pairs `(a,B)` per level), that the least
  X-row debt is **exactly y** at all four levels (`y=1157,13`, on X and Y).

The joint lock therefore holds on this toy, even though the toy does not satisfy the asymptotic size conditions. As the
note itself says, this is not a test of the simultaneous selection or of the asymptotics.

**Not checked:**
* LOW §§4–6 (rigidity (4), moment (6) and its uniformity in a growing J, distortion), which are imported, not
  re-proved;
* CHARGE §3 and FORCE §1 beyond reading the statements used;
* the §1 sentence on VEER §6 face payments at arbitrary q<p (context only);
* the REMDESC §22 comparison;
* the Linnik exponent, any GRH transfer, priority;
* any numerical test of §§3,5. Those are infeasible at these sizes.

## 2. Line-by-line notes on the main deductions

### 2.1 §1
* (1) ⇒ H≤h: this is the LOW §1 identity, fine.
* B=1: `m|p+1`, `m≡3 (4)` at h=1, so every odd prime of `p+1` must be `1 (4)`. ✓
* B=2: `p+2≡2p+1≡3 (8)` and `m≡7 (8)` (odd h; even h impossible since F is odd). A prime `≡7 (8)` pays directly, a
  prime `≡5 (8)` pays through its complement `≡3·5≡7`. ✓
* X,Y at q=3: `b≡−a (3)`, so any prime `≡2 (3)` pays at h=1. ✓
* These really are restrictions on all primes, as stated.

### 2.2 §2 parameters
`L=f^{1+ε/2}`, `T=f^{1+δ}`, `n=f^{1−3δ}`, `δ<ε/10⁴`.
* `(1−3δ)≥(1−ε)(1+ε/2)`, so `T,n≥(log p)^{1−ε}`; `T,n<log p`. ✓
* `T/f=f^δ`. ✓
* The forced labels number about `f^δ/4`: a positive but **very small** power of `log p` (fix F2).
* `η=50δ`: `(log p)^{50δ}<f^{100δ}=log Z₀`. ✓
* Unique negative prime: the profile is square at every prime through U except f; `p≡1 (840)`; and at f,
  `(−R/f)=−(g/f)=−1`, since `f≡−1 (4g)` gives `(l/f)=1` at each prime `l|g`, including 2 when g is even. ✓
* Forced labels: `(p/q)=(−1)^{v_f(q)}`, and `q<f²` forces `q=fs`, `s≡1 (4)`. ✓

### 2.3 §3
* Touched count: in the dyad separation argument the cross determinant is `≡0 (f)` and nonzero, giving `O(1+T/f)` per
  dyad. ✓
* `B≥g`: either `b=Rc` (then `c=1`, `B=R`), or `b+Rc≥f`, giving `(1+R)B≥f` and `f/(1+R)>g` since `f>g^{30}`. For
  touched X, `q≡R (f)` and `q≢R (4)` give `q>f`. ✓
* Smooth pin tail: `log g/(20 log B₀)=5√log g` beats `J B₀^{.1}`, also with growing `log J≈.0005√log z`. ✓
* Potential `J⁸B₀^{−6.75}→0` since `B₀≥J²`. ✓
* The 1/4 survival with the square requirement (3/4 + 1/2 − 1) is ✓.
* (4): conditional density at most 4 (or 8 at the start) times Haar, and the lift coordinate at f. ✓
* (3): moment of `τ(D)^a` by the nonnegative difference expansion and (4); Markov at `a>4/δ` against `≤f^{1+2δ}`
  pairs. ✓
* Precision: `U^16` covers `4qD`, `4BD`, since local powers are `≤4TU⁶`. ✓
* Common-tail exclusions: all three single-factor allocations map to rows 0/1/2 with `U|D`. The (1) complements map to
  X row 0 at `k=(b+ah²)/c>0` and Y row 0, as in LOW §6. The unit conditions `(q,2Uh)=1` follow from `(q,F)=1` for a
  true hit. ✓

### 2.4 §4 planting and the r-choice
* Mod q, `t_j≡1` and `M≡−r²` give tail `≡−(F/D)r^{−3}`, so the r-exponent is `e_r+2e_M−3e`, which is (6). ✓
* `i=0` forces `e_r=e_M=e`; I checked all `e,e_r,e_M∈{−1,0,1}` and `{0,1}`. Then moving the `t_j` to digit e is a
  genuine refactorization with the same residue, so §3 excludes it. ✓
* `i≠0`: at most `gcd(i,f−1)≤6` classes per equation, and `O(Jτ(D)²)` equations, against `φ(f−1)=f^{1−o(1)}`. ✓
* r's other conditions (mod s, oddness) live at other moduli and are compatible by CRT.
* The r-choice also catches the dangerous planted hit `b=M, a=1, h≡±r (q)` (digits `e_M=−1, e_r=e=0`, `i=−2`). This
  is why r must avoid `±h` mod f; the note covers it implicitly. Making that example explicit would help readers
  (optional).
* Noncollision: cross determinants `≤T²<3T²`. ✓
* Linnik with an auxiliary prime `≍T³` and residues `>3T²` forces `r≥ρ>3T²`. ✓

### 2.5 §4 joint lock (7)
I re-derived:
* `xY₀≡−Gv² (k)`;
* II: `k|B+aj²`;
* I: `k|Y₀B−4Gv²aj²`.

The branches:
* I with equality: `dY₀=4vAa²j²`. For `v=q` this contradicts `(q,dy)=1`. For `v=1`, the valuation-parity argument at
  each `l|y` (`v_l(Aa²)≤2`, total 3) forces `l|j`, hence `y|j`. ✓
* Large B: I reduces to `k|1+4Aa²j²`, impossible by size. II gives `Y₀Aa²j²=Gv²`, impossible since `(y,Gv)=1`. ✓
* Large a: I gives `k|Y₀²AB²+4G²v⁴j²`, positive and `<k`. II gives `Y₀AB²=Gv²j²`, so `y|j`. ✓
* Sizes: `log M=O(n log f)=o(log p)`, `k≥p/(qM)`; `0<k<p` follows from `d(M−y²)>2v`. ✓
* `(y,Gv)=1` and `ord_l(d)=1`. ✓
* G need not be squarefree. ✓

### 2.6 §4 receivers
* `x′=g′V`, `f′V=pE′+j²`, `(j,V)=1` from `(E′,j)=1`. ✓
* `g₊` is squarefree and coprime to J+1. CHARGE §3 (2) holds, since `x′/k′,R,W=p^{o(1)}`. ✓
* All path roots divide `g₊`, so every path links to the J+1 minimum, then to J at f (credit `(J+1)z`). ✓
* f₊ and l divide no F, by size. ★ checked. ✓
* (8) `log W≤f^{1+2δ}`. ✓

### 2.7 §5
* `ρ(t)+1<t/2` above U, since `U=10T log 2T` exceeds 5×(number of pairs). The identity
  `1−(ρ+1)/t=(1−ρ/(t−1))(1−1/t)` makes the integer-sieve factor exact. ✓
* Binwise Bonferroni: the `Λ^{K+1}/(K+1)!` against `e^{−2Λ}` bound, the pointwise telescoped lower bound
  `∏S_j ≥ ∏S_j^+ − Σ_j(S_j^+−S_j^−)∏_{i≠j}S_i^+`, and the coefficient in `{0,±1}` (at most one bin at order `K_j+1`
  contributes). ✓
* Level: `log r≪C d₀ log Z₀+C d₁ log Z`, i.e. `f^{1+102δ}+Lf^{−18δ}`. ✓
* GRH: per-class errors `√X₀ log²` times at most `X₀^{f^{−15δ}}` classes is `≪N₀`. ✓
* Upper bound ratio `f^{20δ}/u`. ✓
* Smooth tails: `f^{20δ}(2f^{−8δ})⁶`. ✓
* Last-factor switch: a differing-digit tail prime must lie in u. The exponent `e_t−e*∈{±1,±2}` gives
  `≤2^{ω(B)+1}` classes mod `B≥g`, and Brun–Titchmarsh mass `≪2^{ω(B)}log f/φ(B)≤f^{−1/A+o(1)}`.
* Total loss `f^{85δ−1/A+o(1)}→0` since `δ<1/(10⁴A)`. ✓
* The union bound over all touched F is what gives **joint** coverage of every forced q (both shifts), every touched
  non-forced label and every touched pair at the same p. ✓

### 2.8 §6
* `(l/q)=χ(l)` on untouched X/Y (including 2). The row needs `(ab/q)=−1`, and `(F/4 / q)=1` then forces `(G/q)=−1`.
  The two negative primes are distinct by the large-square exclusion, and all of them exceed `Z₀` because of the low
  tier and W-noncollision. ✓
* Pairs: `χ(B)=χ(b)=1` and FORCE (2) give `χ(m)=−1` for both α. ✓
* LOW §1 separators `(−4B/·)` and `(·/B)` evaluated. ✓

## 3. Challenges and debate (no failure found)

* **Is the GRH input avoidable?** Probably not cheaply. §5 counts primes in a single class mod `Wr` with
  `log W≈f^{1+2δ}` and `log r` up to `Lf^{−17δ}`, i.e. moduli `X₀^{o(1)}` but far beyond Siegel–Walfisz, with no
  averaging over the fixed modulus W. So the result is "no Dickson, but Dirichlet GRH". In this repository's convention
  that is "PROVED rel. Lean-checked Dirichlet GRH (unrefereed)", but the claim "without a prime-tuples hypothesis" in §2
  needs that qualifier next to it (F1).
* **Is "touched" engineered?** Yes, deliberately. With f the unique negative prime through U, *every* sign-forced label
  through T is a multiple of f, so all forced shifts get large moduli `q≥g`. That is what makes the last-factor switch
  cheap (`φ(q)≥f^{1/A}` beats the `f^{85δ}` losses). The untouched shifts, which carry LOW §1's small-B separators, are
  exactly what is left free.
* **Debate: does the obstruction need the atypical profile?** It does: at most primes the small negative primes are
  many. But a proof at a prescribed prime must also handle these primes, so as a METHOD-CX the scope is right. I see
  no GRH inconsistency in having the least nonresidue below `log p` and all other primes through `(log p)^{1+}` be
  residues: GRH character sums are nontrivial only beyond `log⁴p`, and the construction's own GRH count certifies
  existence.
* **"Exponentially many minima."** 2^n with `n≈(log p)^{1−ε}` is `p^{o(1)}`. That is exponential in n, not in log p.
  The wording should say so (F2).
* **No claim of no shortcuts on the paths** is stated and respected. The paths are whole-linked unrestricted minima
  without a uniqueness guard, which is consistent with LOW's definition.
* **Joint coverage.** The planted shifts are excluded by the r-choice plus the sieve, the other touched F by §3 plus the
  sieve, all at one p by summing losses. The S face and all LOW atoms of period ≤T are excluded by the profile. I found
  no touched slot left out: forced X/Y, the X labels `q≡R (f)`, the Y labels `qR≡1 (f)`, and pairs with `f|B` or
  `f|F`. They are all covered, and all have modulus `≥g`.
* **Possible soft spot:** LOW (6)'s uniformity as J grows (the `J^r` loss and the `V≥B₀/2≥J` threshold with "enlarge
  `C_ε`"). TOLL uses `B₀=exp(.01√log g)≥J²`, which looks safe, but this was asserted, not re-proved here (F4).

## 4. Required fixes (by location)

* **F1 (§0 Result/Label, §2 last paragraph).** Surface the Dirichlet-GRH dependence:
  * in the Result sentence, or directly after it: "rel. Dirichlet GRH (Lean-checked report, unrefereed)";
  * change "without a prime-tuples hypothesis" to "without prime tuples, relative to Dirichlet GRH";
  * note that GRH is essential in §5's lower count (single huge modulus W), not decorative.
* **F2 (§0 Result, §2 statement).**
  * Replace "exponentially many" with "2^n, `n≥(log p)^{1−ε}`, i.e. `p^{o(1)}`".
  * Next to "a positive power of `log p` many labels" add "`≍f^δ/4`, `δ<ε/10⁴`".
* **F3 (§5 proof).** Label the sieve argument as a careful sketch, or cite a fundamental lemma that is uniform in the
  dimension, e.g. Friedlander–Iwaniec, *Opera de Cribro*, Lemma 6.3/6.8, with `s≫κ`. Also state explicitly the
  inequality `ρ(t)+1<t/2` for `t>U`, with its reason `U≥5·#pairs`.
* **F4 (§3).** Point to the exact LOW §5.1 lines that give (6) uniformly in growing J. Alternatively scope the
  growing-J option as relying on that uniformity.
* **F5 (Review line).** Record this review and its coverage (§1 above).

**Optional:**
* In §4 give the explicit dangerous planted hit (`b=M, a=1, h≡±r mod q`) as the motivating case of the r-choice.
* In §1 mark the VEER §6 face-payment sentence as context, not proved here.

## 5. Triage and master files

* METHOD-CX; one FRONTIER §6 line merged with LOW.
* Suggested text: "At constructed soluble primes, rel. Dirichlet GRH and without Dickson, the floor J through a cutoff
  `T≥(log p)^{1−ε}` holds for unrestricted factor tests on all f-touched shifts and pairs, including every sign-forced
  label, while 2^n whole-linked funded-root paths (one shared prime per root) reach J. Only untouched shifts with two
  fresh negative primes above `exp((log p)^η)` stay free."
* The LOW line's phrase "unrestricted under Dickson" could note this partial unconditional extension.
* No STATUS change.
