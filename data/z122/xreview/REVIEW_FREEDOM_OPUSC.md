# Hostile cross-lab review: z122 `notes/z122/FREEDOM.md` R2 (§0, §§6–8) at `a11e948b0` and §9 at `ceecc0be5`

Reviewer: Claude Opus (side agent z122-rfreedomc), reviewing Astra work. I read the note with
`git show a11e948b0:notes/z122/FREEDOM.md` and `git show ceecc0be5:...`. The scope is the second-round diff
`b4b6f095c..a11e948b0`, which touches only the note: §0 is rewritten into R1/R2 and §§6–8 are new. I also review the
update `a11e948b0..ceecc0be5`, which appends only §9. Neither commit adds scripts or data. I took R1 (§§1–5) as stated,
per the Opus R1 report `REVIEW_FREEDOM_OPUS.md`, and checked only where R2 relies on it (the §2 bridge, §1 signs).

## Verdict (final, on `ceecc0be5`)

**The mathematics of §§6–9 is ACCEPT-WITH-FIXES.** I found no gap in the arithmetic (15)–(16), in the coverage
lemma (17), in the moment bounds (18), in the weighted transfer (19) or in the §9 corollary. **The HEADLINE triage is
REJECTED. STATUS delta: none.**

The underlying ES content is classical. (15) is exactly the Elsholtz–Tao Type II parametrization, so the theorem
amounts to Type II existence with prescribed ET pair `(b,c)=(u,T)` at almost all p, in a weak shift-uniform sense. The
exceptional set saves only `(log H)^.01` against Brun–Titchmarsh. STATUS §1A already has much stronger shift-uniform
Type II rows. The "mixed" property is a bookkeeping choice of factorization, made after the solution is known.

Proposed triage: **METHOD-CX / scoped positive construction**. This means one FRONTIER §6 line, merged with the R1 §5
line: "mixed exits are generic off a sparse set, so a descent obstruction is not in mixing or reachability." It also
gets a WAVES line. §9 is a NULL-level corollary.

I found no CLAIMED proof of ES and no major flaw, so I sent no early alert.

## 1. What R2 really is (form, scope, priority)

**1.1 (15) is ET Proposition 2.6/2.7.** I checked the archived PDF `sources/elsholtz-tao-1107.1010.pdf`, p.14. In ET
notation a Type II solution is `4abcd=a+b+nc`, with `(x,y,z)=(abd, acdn, bcdn)`, `e=(a+b)/c` and `f=4acd−1`. The note's
(15) is exactly this with

`(a,b,c,d,e,f) = (W, u, T, F, (u+W)/T, m)`.

So the "terminal diagonal" m is ET's f, and the smallest denominator `x=uWF` has offset `t=4x−p=e=(u+W)/T`. The
divisor test "`W|N`, `W≡−N mod 4uT`" is the standard criterion in ET Prop 2.7, bullet 4. "m on both sides of p" is just
`c>b` versus `c<b`, because `m/p = T/u + O(1/p)`. The note says "No priority claim", but §6.1 calls (15) only "this
standard Type II identity". **Fix R2-1:** cite ET Prop 2.6–2.7 with the dictionary above.

**1.2 The "mixed" exit is built after the solution is known.** The source (16) is constructed *from* the solution:
`qQ=uM=pT+W`, with `q=d²A` and `Q=cB`. The payment step is REM (12) row 1, which the note admits. Mixing
(`m|qQ`, `m∤q`, `m∤Q`) holds for **any** factorization `m=AB` with:
* `B≡d² (mod T)`, which gives `q≡−1 (mod T)`;
* `χ(B)=1`, which gives `χ(q)=−1`;
* sizes that make the source active and, in reverse, a short packet.

The three primes in `B₀` serve only to get `χ(B)=1` by pigeonhole. So R2 shows that this mild factor condition is
generic. It shows nothing about the source charts of R1 (4)–(5), and nothing about descent paths that start from data
unrelated to the solution. The R1 §5 statement (large exits from *tangent* sites must mix) is therefore complemented,
not overturned. §0 Scope says "a new source chart, not (4)–(5)". **Fix R2-2:** say in §0 explicitly that the source is
constructed from the payment, and that "mixed" reduces to the factor condition above.

**1.3 The size of the exceptional set.**
* By Brun–Titchmarsh, any H consecutive integers contain at most `2H/log H` primes. The bound `O(H/L^1.01)` therefore
  saves only `L^.01` against the trivial bound.
* On average, an interval at height x has `≍H/log x` primes. So the theorem is vacuous for typical intervals once
  `log x ≥ L^(1.01+ε)`.
* The note's Scope flags "Absolute exceptional counts", but the proposed STATUS text does not.
* Compare STATUS §1A:
  * the shift-uniform (★) row: outside `H exp(−c(log H)^(2/3))` primes per interval, `≥δ(log H)^(2/3)` witnesses,
    from `notes/z75/ANALYTIC_PUSH2.md`;
  * the least exact Type I gcd row: `H exp(−(log H)^(1/2−η))`.
* Compare also Liu I (Zenodo 25677126) Thm 8.1 and Cor 8.2. They give `≫(log X)³` distinct smallest denominators of
  **each** type, outside `O(H/L³)` absolute exceptions in any progression of step `M≤X^(1/2)` in the dyadic range.
  These are full-length progressions, not arbitrary short intervals.

R2's `≫L^.04` solutions with `L^1.01` exceptions is far weaker on both counts. Its only new features are:
* simultaneity over all prescribed `(b,c)=(u,T)` with `T,u≤L^.01`;
* the factor shape (14);
* arbitrary short intervals at arbitrary height.

A single pair `(T,u)` already fails with probability about `L^(−1/2)` (an odd quadratic character obstruction, as in
Liu I §6.4, but with log H). So simultaneity over all `(T,u)` can never give exceptions below roughly `H/L^1.5` at
heights near H. This is consistent with 1.01, but it shows that the shape costs almost all of the known saving.

**1.4 The STATUS test (AGENTS §3).** A number theorist reading only STATUS would miss nothing about ES without R2. Most
of it is the ET parametrization at almost all p, with a weaker exceptional set than rows already listed. The "near-p"
location means `c/b = 1+1/u` or `1−3/u`. So R2 fails the STATUS test, both as HEADLINE and as RECORD (no listed
quantity is improved). **Fix R2-3:** set Triage to METHOD-CX / scoped positive construction and STATUS delta to none.
If any line is kept for FRONTIER, it must add "absolute count, nontrivial only where the interval has `≫H/L^1.01`
primes; ET Type II with prescribed `(b,c)`".

**1.5 Comparison with Liu I §9 ("common offsets").** The two results are disjoint in content, and there is no priority
conflict:
* Liu's diagonal Type II completion (9.5) is `(x, pkh, 4dpkh)`. Its reduced ratio is `U=b/x=4d^(±1)`, which is
  **even** (9.3).
* R2's ratio is `U=b/x=W²F/(uWF)=W/u`, with W and u both **odd** (`W≡1`, `u≡3 mod 4`). So no R2 solution is a Liu
  diagonal, and R2 says nothing about Type I at the same x.
* Liu Thm 9.1, bullet 1 (uniqueness per type at offsets `t≥L^(B(A))`) is consistent with R2. Distinct W give distinct
  x, hence distinct offsets `(u+W)/T`.
* Liu §9.5 (`≫L²` common offsets per prime) also does not imply R2. R2 needs the prescribed pair `(b,c)` and the
  factor shape (14).

Conversely, nothing "near p" in R2 appears in Liu I §9. Liu's denominators `pkh` correspond to `m≈p/t` with t
polynomial, which is far from p. Liu I is about heights `≍p^(3/2)` and offsets, while R2's largest denominator is
`≍p²T/(4u)`. The near-p label result is therefore distinct from Liu I §9 and not anticipated by it. It is also of
little independent interest (1.1). Search coverage: the cached Liu I and Liu II texts, the ET PDF and a repository
git grep. There was no wider literature search, so priority of the trivial location statement is unchecked.

## 2. Line-by-line audit of §6.1 (the exact arithmetic)

Every item below I checked symbolically. Items marked ✓* were also checked numerically (§5).
* `(N,M)=1` for `N=pT+u`, `M=4u²T`: uses `(T,u)=1`, `p∤u`, `4|T`, `u` odd ✓. Then `W|N` and `W≡−N (M)` give
  `N/W≡−1 (M)`, so `F` is integral and `u|F` ✓*.
* The identity `pT+u+W=4uTWF`, `m=4TWF−1`, and the three-term identity for `4/p` ✓*. The first denominator is `<p` ✓.
* Packet (1): `S=WF`, packet `T=T`, `W_pkt=W` (because `I=u`), `B_pkt=TF`, `z=W²F`, `z*=T²F`, `zz*=U²` ✓.
  `T(4z+p)=W(m+1)+pT=m(u+W)` exactly, using `pT+W=um`. Since `(T,m)=1`, `m|4z+p` ✓.
* `χ(m)=−1`. I checked this directly. Every prime ℓ dividing `U=(m+1)/4` has `(ℓ/m)=1`, by reciprocity with
  `m≡3 (4)` and, for ℓ=2, `m≡7 (8)`. Then `(p/m)=(−4z/m)=−1` and `χ(m)=(p/m)` since `p≡1 (4)` ✓*.
* Source (16):
  * `q≡−1 (mod T)`, because `B≡d²` and `m≡−1 (T)` ✓*;
  * `Q≡c≡u≡3 (mod 4)`, because `B≡d²≡1 (4)` ✓*;
  * REM `c=vt=T/4`, so `r=qQ−Tp=W` and `4w=q(Q+1)−pT=q+W` ✓*;
  * `χ(q)=χ(A)=χ(m)χ(B)=−1` ✓*.
* Mixing: `m∤Q` since `Q<m`; `m∤q` since `B∤d²` (`B>H^.04>u`); `(A,B)=1` from the exact-exponent-one choice ✓*.
* Floor, via REM (3): `J₀=w/(w,t)≥w/t≫W>(W−1)/4`, so no smaller defect exists at fixed `(q,z)` ✓*.
* Activation uses REM §4 (`p>16W²`, with no q cutoff). Here `w≫√p`, so the REM §1 site conditions (`p>200v²q²`) fail
  in the forward orientation, as the note says ("w itself is large"). Activation is taken as cited.
* Row 1 of REM (12): `z=rU/b` with `b=4vt=T`, `r=W` ✓. REM §5 exhaustivity holds since `m≫WT(W+T)`.
* Reverse orientation:
  * `T|cB+W`, because `cB≡u` and `W≡−u (mod T)` ✓*;
  * `w'≡−p (mod cB)` ✓*;
  * `4v'w'−cB=W` ✓*;
  * `0<2w'<cB` needs `T>2+2W/(cB)`, true since `T≥4` and `W<B` ✓;
  * `4w'>W` ✓;
  * `p>200v'²q'²` ✓*;
  * `u'=(w'+p)/(cB)` gives `4u'v'−1=d²A`, so both orientations have the same product ✓*;
  * `χ(cB)=χ(c)=χ(u)` ✓.
* The three-step corollary (interval case): R1 §2 is applied with target the reverse packet at `cB`, with defect
  `W<4cB`. It needs `48q₀cB≤√p`, which holds for `q₀≤√p/H^.07`. Then one row-1 step pays. This is correct given R1 §2
  as accepted. **Fix R2-4 (minor):** list R1 §2 and REM (3), (12)/§5 in Label R2's inputs. At present only "REM §4 and
  UNWIND §§9,12" are named.

## 3. Audit of §§7–8 (analysis), including the weighted transfer (19)

**§7.1, coverage (17).**
* `Σ_P 1/(l−1) = λ−2log λ+O(1)` ✓.
* The one-sided bound `Re Σ_P ψ(l)/l ≤ log log M + O(1)` holds uniformly in ψ. It comes from
  `log|L(1+1/log Z,ψ)|`, the weight change and tail (both `O(1)`), and `|L|≪log M` from the vanishing complete sum.
  Only an upper bound is needed, so Siegel zeros are harmless ✓.
* `1−2^(−a)≥3a/8` on `[0,2]` by concavity ✓.
* The exponent `−3/8+(log 2)/3+.03 = −.114 < −.10` ✓. This includes the union over at most `4L^.03` characters.
* Fourier coverage: `|1+e^{iθ}|/2 = (1−a/2)^(1/2) ≤ e^(−a/4)` ✓. `φ(M)L^(−1/12)→0` ✓. `|D|≥λ/6` ✓.
* `2^(λ/6)/φ(M) ≥ L^.0855/4 > L^.07+1` ✓.
* `W≤Z^(4λ)=H^.004` ✓.

**§7.2, moments.**
* Disjointness of `I_{b,W}` across W, since `|W−W'|<b` ✓.
* `σ∼log(3/2)/φ(T)` by Siegel–Walfisz at modulus `≤L^.01` ✓.
* `μ ≥ (.405)³L^(.07−.03)/6 ≫ L^.04` ✓.
* `Var X≪μ`: covariance across W is ≤0, disjoint triples are independent, and overlapping triples give `O(σ³+σ⁴+σ⁵)`.
  `σ<1` ✓.
* `E X_W^j≪σ³` for `j≤4` ✓.
* `Cov(X_W²,X_{W'}²)≤0` term by term ✓.

**§8, large D.** The count is `H(Σ1/l)^h/h! + Z^h`, with `(e/4)^(4λ)=L^(−1.545)` ✓.

**The transfer (19).** I re-derived it.
1. Fix a and D. The class a is one j-class modulo `M'=M/(M,K)`. Each `l∈D` gives one class.
2. The excluded residues are 0 at every `l≤Z` with `l∤KM`, and also `−u/T` at `l∈P∖D`. They are distinct since
   `l∤u` ✓. The primes `l|M` need no exclusion since a is a unit ✓.
3. The even Bonferroni truncation is a **pointwise** upper bound for the sieve indicator. Multiplying by `f≥0` keeps it
   an upper bound ✓. The signed monomial expansion of f then makes the sum an exact combination of CRT counts. Each
   count is exact to ±1, so the count errors are at most `#terms × Σ|coeff|`.
4. Moduli are at most `M'Z^(24λ+2)H^.36 ≤ H^(.384+o(1))`. There are `L^O(1)` weighted terms per modulus:
   * the partition D versus S, at most `2^(24λ+2)`;
   * at most two residues per sieved prime;
   * a, at most `L^.03`;
   * monomials, with `L^O(1)` coefficient mass per b-set, since J²-many W pairs each fix distinct classes.

   So the error is `H^(.39+o(1))` ✓.
5. Density term. B₀ is not sieved, so CRT makes the B₀ factor exactly the §7 "all residues" model, independent of the
   small primes ✓. The truncation remainder is at most `e_{2k+1}≤(2λ+O(1))^j/j!≤L^(−26)`. Summed over a and D with
   `∏_P(1+1/l)≪L` and `E f≪L²`, it gives `≪HL^(−21)` ✓.
6. The full product divided by the model law of D is
   `(1/M')∏_{l≤Z,l∤KM}(1−1/l)`, independent of D. I verified the `(l−1)/l` and `(l−1)/(l−2)` cancellations ✓.
7. `Σ_a 1/M' = [φ(M)/M]/[φ(g)/g] ≤ 1` with `g=(M,K)` ✓. The roughness density is `≪_C λ²/L`, using
   `KM/φ(KM)≪_C λ` for `K≤H^C` ✓.

So (19) holds as stated. The sharpest quantifiers I can confirm are:
* per triple `(T,u,d)`, exceptions are `≪_C Hλ²(L^(−1.1)+L^(−1.04)) + HL^(−1.5) + H^.984`;
* the union over `≤L^.025` triples gives `HL^(−1.015+o(1))`, which is within `O_C(H/L^1.01)`;
* the squarefull discard costs `H^(.004)(H^.98+H^.03)` ✓;
* the inputs `p<H^.9` cost at most `H^.9` ✓.

One remark, not an error: the transfer is an upper bound over **rough integers** (primes are a subset), so the loss
`λ²` is real. The method cannot give relative statements in sparse intervals, and the note says so.

**K=1, both sides.**
* `T=u+1` and `T=u−3` are `≡0 (mod 4)` and coprime to u, because `d≡1 (mod 6)` and the primes `c≥V/3>3` make
  `3∤u` ✓.
* `u≤V³/2≤L^.01` ✓.
* The CRT count for "p is a square modulo every c" is `H2^(−J₀)+e^(O(V))`, and `2^(−J₀)` is smaller than any power of
  L ✓.

## 4. §9 (`ceecc0be5`): the largest-denominator spectrum

The corollary is correct.
* `V=(L^.01/(b+2))^(1/3)` with d prime `≡1 (6)` in `[.9V,V]` gives `u≍_b L^.01` and `u≤L^.01/(2(b+2))`. So
  `τu±13∈[1,L^.01]` ✓.
* 13 consecutive integers contain at least three multiples of 4. The primes `c,d>8` each kill at most one of them.
  Since `u=d²c`, an admissible T exists on each side ✓.
* `W>L^10>u`, so `z=pTWF` is the largest of the three denominators ✓ (also checked numerically).
* `4z/p²=(m+1)/p=T/u+(W+u)/(pu)` ✓.
* Simultaneity in τ needs no union bound, because the finite set of T is covered by §6 ✓.

There is no new analytic input.

**Fix §9-1 (wording).** The `≫L^.04` "distinct values" on each side all lie within `O(H^.004/(pu))` of the single
rational `T/u`. The multiplicity is cosmetic, and the result is really "one ET ratio `c/b` per side at resolution
`≍_b L^(−.01)`". The display `|4z/p²−τ|≍L^(−.01)` describes the chosen solutions, not a gap. Say both.

**Prior art.** The fact that ET Type II with pair `(b,c)` has largest denominator `acdp` with
`4acdp/p² = c/b+O(1/p)` is immediate from ET Prop 2.6. A uniform spectrum statement is then a corollary of
prescribed-`(b,c)` existence. I found no direct statement of this spectrum in the cached Liu I and Liu II, the ET PDF or
the repository. Liu's height results concern `H(p)≍p^(3/2)` and `minz`, not `z≍p²`. The wider literature was not
searched. Triage: NULL, as a corollary of R2.

## 5. Independent replay (uv; `ulimit -v 1000000`; timeout ≤ 1500 s; one process; well under 1 GB)

* **The note's example (§6.1).** I verified every printed number: p prime by deterministic Miller–Rabin, the stated
  factorization of `p−1` with prime factors, and the base-11 Pocklington/Lucas test. I also checked:
  * `W|N`, `W≡−N (M)`, F and `u|F`;
  * (15) exactly in `Fraction`;
  * `m`, `χ(m)=−1`;
  * 103, 503 and 1103 each dividing m exactly once, all `3 mod 100` and all χ-negative;
  * A, q, Q, `χ(q)=χ(Q)=−1`, `qQ=pT+W`, `r=2201`, `w=(q+W)/4`;
  * reverse `v'=25`, `w'=5721`, `4v'w'−Q=2201`, `p>200v'²Q²` and `Q'=d²A`.

  All pass.
* **CRT stress test.** I built 400 attempts with random `u∈{3,7,11,19,27,75,99,147,243}`, `T=4k` (k≤11), d with
  `d²|u`, W a product of three primes, and three primes `b≡d (mod T)` near 10⁶–10⁷. I then planted primes
  `p≈10⁴⁸` by CRT so that `W|N`, `N/W≡−1 (M)` and `b‖pT+W`. 29 complete cases resulted, 20 of them with `χ(u)=−1`.
  In every case all §6.1 assertions held: signs, integrality, `r=W`, floor, mixing, reverse short packet and guards,
  `Q'=d²A`. The §9 assertions also held: z is the largest denominator and `|4z/p²−T/u|<10⁻⁶`.
* **Random primes.** An earlier random-prime run at `p≈10¹²` failed `2w<q` and the reverse guards when `W>q` or
  `B>√p`. These were outside the theorem's size regime (`A≫√p`, `W<b`), so there is no counterexample to the stated
  hypotheses. It does show that those size hypotheses are needed.
* **Not replayed.** The asymptotic analytic statements (§§7–8) cannot be tested at any feasible size. I checked them
  symbolically (§3), with every numerical exponent recomputed.

The scripts were ad hoc in `/tmp`; their logic is described above. Per the brief, only this file is committed.

## 6. Required fixes by location

* **§0 Triage / STATUS delta (R2-3).** Replace "HEADLINE candidate" with "METHOD-CX / scoped positive construction
  (complement to R1 §5); §9 NULL". Set STATUS delta to none. If a FRONTIER line is kept, it must say: ET Type II with
  prescribed `(b,c)=(u,T)`; absolute count, saving `L^.01` over Brun–Titchmarsh; weaker than the STATUS §1A
  shift-uniform rows.
* **§0 Result / Scope R2 and §6.1 (R2-1, R2-2).** Cite ET Prop 2.6–2.7 with `(a,b,c,d,e,f)=(W,u,T,F,(u+W)/T,m)`. State
  that (16) is constructed from the solution, that "mixed" reduces to `B|m` with `B≡d² (T)` and `χ(B)=1`, and that the
  payment is REM row 1.
* **§0 Label R2 (R2-4).** Add R1 §2 (for the three-step corollary) and REM (3), (12)/§5 to the inputs. Also add the
  elementary CRT and Bonferroni steps. "Chebyshev" is used both as the prime bound and as the inequality; say which.
* **Notation paragraph (R2-5).** Extend it to §§6–9. The clashes are:
  * c: the R2 factor versus REM's `c=vt` in "r=W" (write `r=qQ−4vtp` explicitly);
  * u: output versus REM, where REM's u is renamed `u₀`;
  * T: slope versus packet T;
  * B: product versus packet B;
  * d: square versus the Assessment's large divisor versus the §9 prime;
  * M: §3 versus §6.1;
  * H: §2 versus interval length;
  * L: §5 threshold versus `log H`;
  * A, B: §5 splits versus (14).
* **§9 (Fix §9-1).** Note that the values cluster at `T/u`, give the resolution, and state the priority remark above.
* **Review line.** Record this review with both pins.

## 7. Coverage and what was not checked

* **Checked:** §0 (R2 text, the F-table changes, the STATUS delta), §§6–8 line by line, and §9. Interfaces with R1 §1
  (sign lemma) and §2 (bridge hypotheses only), and with REM §1 (3), §4, §5 (12).
* **Numerical:** the note's example and 29 CRT-planted cases.
* **Literature:** the ET PDF, the cached Liu I and II, and a repository grep.
* **Not checked:**
  * REM §4 and UNWIND §§9,12 activation and guards (taken as cited);
  * R1 §2's proof (taken as reviewed);
  * the §8 "What is missing" Assessment paragraph (reasonable, not audited);
  * external literature beyond the sources named;
  * the effectivity of the onset (ineffective via Siegel–Walfisz, as labelled).
