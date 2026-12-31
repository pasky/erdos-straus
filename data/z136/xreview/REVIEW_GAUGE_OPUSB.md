# REVIEW_GAUGE_OPUSB — hostile cross-lab review of z136 GAUGE at `034fae348`

Reviewer: Claude Opus (Pi side agent z136-rgaugeb), independent of the author (Astra). Object: `notes/z136/GAUGE.md` at
`034fae348`, read through `git show`. `git diff fe0055107..034fae348` touches **only** the note: there is no author
script or data to replay. Focus as requested: §§4–8 (all-prime construction, rough tails and touched shifts, the lcm claim,
exact endpoints), the main deductions and sharpest claims, exponents, labels, scope and falsifiers. §§1–3 were checked
because §§4–8 depend on them.

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof of ES, no claim beyond the stated scope and no major flaw. I checked every
deduction inside the note that I could check by hand and found no mathematical error. The fixes are clarifications (one
of them closes a real ambiguity about digit precision) and form. Triage **BARRIER-SCOPED** is right, and STATUS delta
"none" is right.

## 1. What was checked and how

| item | method | result |
|---|---|---|
| §1 exit and converse (`R d i j=Z(i+j)` ⇒ `ij|Z`, `R|i+j`), using `(R,Z)=1` on all three faces | by hand | ✓ |
| §2 X/S: every congruence (`R|4dAu²−B`, `R|Av−Bu`, `R|4du²+1`, `R|B²+4dA²v²`, `R|A−4dBu²`, `R|4dAv²−B`), size bounds `O(H³)`, `O(H⁶)` against `R≫X/H`, ET identities `R(u+t)=v(4du²+1)` and `R(v+t)=u(p+4dv²)`, the periods `D/A`, `D/B`, `4dve|BD`, I4/II1 at `(A,B,D)/j` | by hand | ✓ |
| §2 Y: `k=(4du²+1)/R`, (2), root case `Ak²−Bk+D=0` ⇒ I2 period `|4AD`, `(u,t)=1`, `u≫√X/H`, `E`-identity, the Pell discriminant `B²+4AE`, count `X^{1/2+o(1)}H⁴` | by hand, and identities (2) and `Ad(u−v)²=ER²+BR−A` numerically (2000 random cases) | ✓ |
| §2 consequence: `H(R)≤H`, `R>H` ⇒ (1) with `1≤A≤D`, `B≠0`; S at `R≤H` ⇒ II2 period R | by hand | ✓ |
| §3 (3): `uvR=v′u′p+…` and (3a) `A,B`, `0<B<2uvA`, `iv′−vi′=K(P₀ without last)`, splitting bound `v≥K(P₀)v′/(n+1)` | by hand (matrix product) and numerically: **all** proper blocks containing b of 3000 random HJ words and cuts | ✓ (0 failures) |
| (3b) `ℓ|hwF` | by hand, and numerically with ℓ∈{101,103,107,211}, `v=ℓs`, small u, 6 primes p, 8341 blocks under the size and length hypothesis | ✓ (0 failures) |
| §3 labels `iu`, `vj`, `iu+vj=buv−p`: ℓ divides R or p+R | by hand | ✓ |
| §4 `∑N(n)/n≤T^.1` (`c=2^{1.05}(ζ(1.05)−1)≈40.5`, `c^r=T^{.0185}`), digit product `≤2^i n`, choice of ℓ (average `T^{−.89}log T`) | by hand | ✓ |
| §4 the f-pin D,P mass (`3/2` and `2/3 mod f` have least representatives `≫f`), the length bullet (`O(v log v/M)` bad i, union over `T^{.01}log T` pairs), list size `T^{.07+o(1)}≤L^{.08}`, the bullet `hw<T^.8` (`T^{.8−.99}log T`), (6) by the 300th moment and Markov over `T³log T` pairs | by hand | ✓ |
| §4 the probe weights: unpinned `f^{−.784}`, `k≥s/(2T)`, `max(d,c)>s^.3`, two classes, `s^{−1.28}r₀≤f^{−.2}` | by hand | ✓ |
| §4 exponents: `4a<1` (ET, `L^{3a}·L^a`), `3b<1` (D,P), `log W≈32c₀L+o(L)`, `W≤X^.0001`; forms nonzero at f and g (`2w=3h`, `w=2h` force `hw≤6`) | by hand | ✓ |
| §5 minorant `B₋V₊−B₊(V₊−V₋)≤I·J` (all four cases), mean `≥.98δV`, absolute first moment `≤(1.01+o(1))δV≤1.03δV`, `N₀≥X^{.999}`, the switch bound (9) (`∏_{l≤Z,l∤W}(1−1/l)` with all primes of W below `H₀`; `L/log Z=L^{.10}`), the local identity `V∏(1−1/l)=∏(1−(1+ρ_l)/l)` | by hand | ✓ |
| §6 the precision `l^{ord}·R≤T^9<T^{16}`, so N′ mod R is fixed; Y rows of (10) (I4, and I1 via `p+f=4Gb(aN′+b)/R`); NF1 constant-tail periods; digit-group elimination; Brun–Titchmarsh cost; exponent sum `.10+.08+.20+.04−.8=−.38`; probe removal `≪Lf^{−.1}/V` | by hand | ✓ |
| §7 the coincidence list (11) against CLASP (2) (rename v→w, f→k), first entries giving NF1 (`F=b(4hwd−1)` in II, `F=bk` with `k≡−p (4hw)` in I), `he=w`, `we=h`, `hk=w`, `h(4da²+e)=w`, membership in 𝓡 by (3b) and `≡3 (4)`; last Type I: `V(p+V)=4dcΔ`, `ek=4da²+1`, `k|Δ(2c+Δ)`, `p+V≤3Δ³`, `dc≪TX^{2/3}`, `(c,k)=(V,k)=1` (so `≤2^{ω(k)}` roots), count `X^{.99+o(1)}`, the base and probe split at `k=f^.8` (`m≤Vk²<f²`, support below f) | by hand; `ek=4da²+1`, `kb=pa+c` numerically (2000 random Type I tuples) | ✓ |
| §7 gcd transfer: `uvY=(A,B)F`, `(A,B)≤T` ⇒ `gcd≤Tp^.95`, `P⁺≤p^{5/12}` | by hand | ✓ |
| §8 endpoints: `24db′=2p+3+b′` (II2 at `a=3,c=2`, period f), `R=8b′d−1=((2(f+1)/3)p+1)/f`, `R≡3 (4)`, `R≡1/f`, `χ(R)=χ(f)=−1`, `2p+b′=3R`, `M≡−4`, `4B(M)=8b′p|2pb′d`, HJ words of `p/f`, `p/R` (reversed), `p/g` (middle digit ≡0 mod 4, `χ(g)=−1`) | by hand, and numerically at 4 constructed primes (f∈{191,383,479,863}, g=1031, e.g. `p=756519961`: `p/f=[3960838,2,33,2,2]`, `p/g=[733773,516,2]`), including the actual triple `4/p=1/(2pb′d)+1/(6pd)+1/(3db′)` by exact fractions | ✓ |

The replays ran in `mktemp -d` scratch directories under `ulimit -v 1000000` and `timeout 45`, each in one uv Python
process of about a second. They were three small scripts: an endpoint check, the identities and (3a), and (3b). They are
not committed (instructions: report only); the table above specifies them fully.

**Not checked** (taken as imported):
* BYPASS §6 multiscale lemma internals and BYPASS §8's envelope estimates (10)–(13) as adapted in "Projected loads";
* BLIND safe-path law and the cylinder bound (5);
* MESHES §3's upper square and the exact elimination table of MESHES §5 for the X rows of (10). I checked only the two
  Y rows;
* STEER §4's clean-scale inequality and the character-coefficient interface;
* CLASP §2's counting (its exceptional set `X^{.998}`; CLASP has an Opus ACCEPT-WITH-FIXES review);
* BYPASS §7's D,P minimality argument (only the change of the f pin was rechecked);
* z122 WILD2 §4;
* DEDEKIND_ES §2 (HJ length ≤ 1 + ordinary digit sum).

No asymptotic statement was tested numerically; the finite checks are identities and endpoints only.

## 2. Line-by-line findings on the sharpest claims

**(a) Path, list and digit precision (§4 "Path", "Fix both pins…").** The list 𝓕 depends on `p mod uv` (`uv≤T`, possibly
with square factors) and on `p mod ℓ`. It must be known when the path steps through `2T<l≤Y₀`. This is fine because
BYPASS §8 draws *full* coordinates through Y from the safe law. The note never says so, however, and its phrase "at
subsequent primes through `2T` impose the stated signs" reads as if only first digits were drawn. Then `p mod 9, 25, …`
would be undetermined and the bound `L^.08` on the list size would not be justified. Separately, "modulo the least power
`≥T^16` at each `l≤2T` and every prime dividing hw" is ambiguous at the primes `2T<l≤2T³` dividing hw. §6's NF1 argument
needs `N′ mod 4hw` fixed. When `l²|w` this needs `p mod l²`, not just the first digit. **Fix:** state that the path supplies
full coordinates through `Y₀`, and that W fixes at least the exponent of l in `4hw` (indeed `T^16` works) at the hw
primes. No change to the cost estimate.

**(b) Consecutive records (§3, paragraph "For consecutive records…").** The sentence "Unless the two positions include b
it contains b in one of these continuants and has small affine coefficients" is garbled, and it is the only justification
for the part 4 clause about "all eligible smaller cross-products … regardless of sign". The result is plausible: the
prefix or suffix continuant containing b is affine, as in (3a), with coefficients `≤T·4T⁴<f`. **Fix:** write the affine
identity and the coefficient bound explicitly for the two cases (both cuts on one side of b, and the cuts straddling b).

**(c) Part 3 "if R≥√p".** §2 needs only `R>H(R)`. `√p` is a sufficient convenience, which is fine, but say so; the X/Y
clause holds for all `R>f>H(R)`.

**(d) `a>.18` (§4).** Its only visible use is §6's `Lf^{−.1}/V=o(1)` with `log(1/V)≪L^{.08}log L`, which needs `a>.08`.
The restriction costs nothing, because the theorem only needs `a>κ`, but it is unexplained. **Fix:** justify it or replace
it by the needed bound.

**(e) (6) moment.** `𝔼τ(D_F)^{300}≪(log T)^{O(1)}` has an astronomically large but fixed exponent (`≈8·2^{300}`). That is
legitimate asymptotically. Any fixed moment above 150 works. No fix needed; a remark that only fixedness matters would
help readers.

**(f) Part 4 strength.** Everything in §7 is a true deduction from CLASP (2) once the five coincidences are sealed: NF1 (§6),
three labels in 𝓡 (§6), one small II3 period (base), and the last Type I (base, probes, and counting for `k≥X^.01`).
I looked for a sixth coincidence or a missed orientation and found none. CLASP allows either order of a,b, and the note
inherits this. The "dropping `p^.04`" sentence in part 4 is correct (`Y/p^{.04}≥p^{.96}/(2T)>Tp^{.95}`) but cryptic.
**Fix:** rephrase it as "no solution's lcm contains `Y/m` for any `m≤p^.04`".

**(g) Endpoint and minimality (§8).** These are correct, including that `H(R)=f` exactly: the upper bound comes from
`(v,u)=(f,1)`, the lower bound from part 3. The pin swap relative to BYPASS (`−2/3→−3/2`, `24|f+1 → 96|f+1` for `4|d`)
is consistent. It forces no deterministic D/P event: `n=f` would need `(f+3)/2 | f+1` or `p≡−1 (f)`.

**(h) Exponent bookkeeping.** All exponents I checked are consistent:
* `4T⁴<f`, `64T⁸<4f²`, `H=2f≤X^{.01}`;
* list `≤L^{.08}`;
* `J∈[T^{.8},8T³]`;
* `u≤N′^{2/3}≤X^{.70}`, `X/(Wu)≥X^{.29}`;
* `W≤X^{.0001}`;
* `dc≪TX^{2/3}`;
* `|E_X|=X^{.998}=o(N₀)`, `N₀≥X^{.999}`.

## 3. Required fixes by location

1. §4 "Path" and "Fix both pins": state full-coordinate drawing through `Y₀` (BYPASS §8), and the digit precision at the hw
   primes (≥ the exponent in `4hw`). See (a). *Clarity bordering on substance.*
2. §3 "consecutive records" paragraph: rewrite with explicit affine identities and coefficient bounds. See (b).
3. §0 Result: it is two sentences, and AGENTS asks for one. Split it into Result, plus a scope clause.
4. §0 Label: add the inputs used in the body: Z68_SIGN Lemma 1, DEDEKIND_ES §2, TRYHARD §2, MESHES §§3 and 5, z122 WILD2
   §4 / LOGJAM §6, z78 §6 table (I3 row). Note the review status of CLASP and the BYPASS §§6–8 label.
5. Theorem: define ★ locally (the length-three word at g with middle digit ≡0 mod 4, as in BYPASS §7).
6. Notation: Z is both the budget (§1) and the sieve cutoff (§5); V is both the Bonferroni product and the probe parameter;
   D is both the coefficient in (1) and `D_F/4`; W is both a word and the modulus; b is both the central digit and ET's b.
   Rename at least the §5 Z and the probe V.
7. §4 `a>.18`: justify or relax it. See (d).
8. Part 3 `R≥√p`, and the part 4 "dropping `p^.04`" sentence: rephrase as in (c) and (f).
9. Optional: add a small replay script for §8 and (3a)/(3b) as an EVIDENCE illustration. The note currently has no
   finite check.

## 4. Labels, scope, falsifiers, triage

* **Label:** PROVED rel. the listed imports is appropriate once item 4 is fixed. The internal, unrefereed status of the
  BYPASS/OMEGA energy inputs is correctly flagged.
* **Scope:** this is a method obstruction at *constructed* soluble primes. The note correctly disclaims smaller pieces,
  fresh factors, words without short records, unforced small integer labels and every-p conclusions.
* **Screens F1–F4:** adequate. F2 (numerator eight) is correctly limited to the budgets' factor 4.
* **Triage:** BARRIER-SCOPED, to be merged with the z135 LOGJAM/TOLL line in FRONTIER §6. The lcm clause of part 4 is
  the strongest new item (all denominator slots, varying shifts read from all short-record words, no prime-tuple input).
  It still scopes only cut continuants of short-record words, so it is not BARRIER-BROAD.
* **STATUS delta:** none, agreed.

Ordinary ES remains open; nothing here is a proof or disproof.
