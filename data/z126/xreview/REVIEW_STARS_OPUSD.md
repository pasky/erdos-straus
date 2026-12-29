# REVIEW_STARS_OPUSD — hostile cross-lab review of STARS R2 (§§6–8) at `f51d0a3414`

Reviewer: Claude Opus (side agent z126-rstarsd), reviewing Astra-authored work. Scope: `notes/z126/STARS.md` §§6–8 and the
§0 statements that cite them, `scripts/z126_stars_lifts.py`, as in `git diff a3c39ad9f..f51d0a3414`. §§1–5 were reviewed
before (OPUS, OPUSB) and were not re-audited here, except where R2 quotes them ((1), (2), (8)/(9)).

**Verdict: ACCEPT-WITH-FIXES.** No CLAIMED proof, no major flaw. All main deductions of §§6–7 hold as stated: I checked
them line by line by hand and replayed them with my own code on far more data than the note does. The fixes are about scope,
wording and credit: the R2 summary in §0 overstates the cycle exit slightly and omits that every R2 example is at an `r=1`
prime; one sentence of §6 is unclear and I could not check it; the depth-`8m+1` half of the exchange is TILT §1's own
corollary and should be credited to it. Triage METHOD-CX / BARRIER-SCOPED (a structural lemma) is right, and STATUS delta
none is right.

## 1. Hand checks: what is correct

**(1) and (11) algebra.** `a=ev−s=qs−pv`, `R=4(evy−uv−sy)+1` and `4ad=p+eR` were rederived. For the (11) prescriptions
`F=(u,(s+a)/e,W)`, `G=(s,(u+d)/e)` I ran the TILT (2) state symbolically: the tip is `(2yL−2Wq+2u; R, L, 2a)`. The tip
label equals `2(WR−d)`, so it is 2 iff `W=(d+1)/R`. This gives the tip formula and also shows that the tip depends on u only
through (10). Integrality of `(s+a)/e` follows from `ad≡us (mod e)`, because `u` is a unit mod e (a common prime would
divide p). Positivity of the whole `4×3` grid follows from `a,d,R,L>0`. These steps are correct.

**Completeness of the terminal test.** The shape `1+4` gives `E₁₄ ≥ 2E₁₃−E₁₂ ≥ 3E₁₂−2e = 6d−2e`. That is `≥6` at row 3
(`d≥2`) and `≥4` at row 7 (`d≥3`), so it never equals 2. The residue claims are correct: at row 3 a divisor `u≡2` pays II
via `u+1`. At row 7, `u≡6` pays II, and `u≡5` pays I because `M/u + p ≡ w(1+4u) ≡ 21w ≡ 0`. `R=1` would give II at e
directly. The shape `5+0` is excluded because `E₁₁=e`, and `3+2` reduces to (10). Also correct: `R≡9 (12)` at `e=3` makes
`d≡2 (3)` automatic.

**Global exchange.** This is correct, and it is a direct instance of TILT §1: substitution by the state
`(d, x, y mod 2d, i mod 2, j mod 2)`, plus the remark there that a coincidence at depths differing by a multiple of 8 is
impossible.
- The key fact is that both inward neighbours at depth `4k` are `≡1 (mod 4)`. A cleaner proof than the note's: the
  rectangle identity gives `E_{i+1,j+1} ≡ −E_{ij}` and `E_{i+1,j−1} ≡ E_{ij} (mod 4)` for even-depth labels. Hence
  every even-depth label, including the virtual boundary entries `E_{1,−1}=E_{−1,1}=p`, is `≡(−1)^{depth/2} (mod 4)`.
  This holds whatever the orientation.
- The one-step arm `(1),()` has state `(2;1,p)`, the (11) arm has `(2;R,L)` with `R≡L≡1 (mod 4)`, and the parities are
  (odd, even) for both.
- Saving `4k` (k even) or `4(k−1)` (k odd, `k≥3`) keeps the winding odd and positive. Reversal handles depths `≡3 (4)`.
  `2r±1 ∈ {5,4r−5}` forces `r=3`.

**Forcing a three.** For the `p+1` D-arm I ran the continuant by hand: the labels are `1+3m`, `2+2m`, `3+m`, 4 with
`m=(p+1)/t`. The neighbours are `8l−3=t` and `3+m≡5 (mod 8)`; this uses `m≡2 (mod 8)`, which needs `p≡1 (mod 8)`. The
`p+16` numerator identity `8(p(3l−1)+2) = 3pt+p+16` holds. From the tip, the steps `(R+3)/4, 1` give labels 3 and then 4,
with neighbours 3 and `p+2L ≡ 1−2e ≡ 3 (mod 8)` for both `e=3` and `e=7`.

**§7.**
- `h≡1 (mod R)` and `h≡u (mod e)` hold.
- In the `h=1` bridge, (8) gives `B=WR−d=1`, `Δ=Wa−k=e(1−R)/4=(e−J)/4`, `j=J`, `N=X`, `4A=p+JR`, `(A+a)/J=k/e` and
  `(1+d)/J=W/e`. Also `e|W ⇒ e|k`, and `J≤d+1≤X+1 ⇒ J<p`. Here the unit guard of (9) is not even needed, because
  `B+w=1+d` directly.
- The order claims are right. If `e|R`, the kernel of `U(eR)→U(R)` has order e. If `e∤R`, CRT gives `m=ord_e(u)`. Hence at
  row 3 an unpaid entry has `3|R` and `m=3`; at row 7, `m∈{3,6,7}`.
- Cycle lemma (12): this is correct, and it is the best idea in R2. The ratios `p b_i/b_{i+1}∈H₀` telescope to `pⁿ≠1`, so
  one ratio is `h` or `h²=h⁻¹`. That gives `p b_i + d b_{i+1} ≡ 0` or `p d b_i + b_{i+1} ≡ 0`, with `d b_{i+1}, d b_i | ad=X`.
  So this is genuinely Type I, using one copy of p.
- The II variant with `c|a` is also correct.
- (13): a miss forces `S∩hS=∅` on the divisor residues of `pa`. The common-p cases reduce to I or II as stated. So there
  are at most `⌊m/2⌋` entries per h-cycle. Each counted prime step grows `|T|` strictly, since `qT=T` would make T
  h-invariant. Hence `|S|≥1+count`. The threshold is exactly right.
- The `R=9` corollary is correct: `U(27)` is cyclic of order 18, and only `±1` generate subgroups of order prime to 3.

## 2. Independent replay (own code; scratch `/tmp/starsD.GcqE/mine`, not committed)

I wrote my own code for 2×2 products of `A^n, B^n`, for `HF=GH`, for TILT (1) negative continuants, for the divisor-pair
tests (2), for exact `Fraction` ES identities, and for an arm DFS/join. It imports nothing from the author's code. All runs
used `ulimit -v ≤1.5 GB`, one process, and ≤20 s each.

| check | coverage | result |
|---|---|---|
| author `z126_stars_lifts.py` at `f51d0a3414` | as shipped | passes, 0.14 s |
| §8 table | all 5 rows: misses of both types at both 3 and 7; all prime factors of `p+4` are `1 mod 4`; `4ad=p+eR`, `R|d+1`, `t≡5 (8)`, `t|p+16` (or `p+1`); compatible-u lists (`[1,57991]`, `[1,43,6091,261913]`, `[4,412822]`); (11) grids; the §6 three rebuilt from the note's text; `h,m`; 231961 bridge lists equal to the note's; `159|11607`; the ES triples at `159, 27, 35` checked exactly; `p³≡10 (27)`, `15407=7·31·71`; `p≡4 (35)`, `h=11`, `p²≡16∈H₀`; 2521 raised rows miss both types; II at `39,11,11,23` | all agree |
| generic (10)/(11) | all 384 primes `p≡1 (24)` in `[97,30000)`, both rows, **all** entries (12,181, failed rows or not) | full grid positive, tip `(2;R,L,2a)`, `E₁₂=2d`, `RL=p+4a` |
| `h=1` bridge | all 3,048 entries with `e|W` | paired cost-two words, II at J, `J<p` |
| m prediction | all entries with `h≠1` | `m=e` if `e|R`, else `ord_e(u)` |
| §6 three | 12,524 constructions (first `t` per shift for each entry) | all paired, 12 switches |
| (12) | 138 instances with premises satisfied | all pay I at J |
| (13) | threshold reached **0 times**; core lemma `S∩hS=∅` checked on 113 raised misses | lemma holds; criterion unexercised |
| failed rows | 311 failed (p,e) rows below 30000 | residue sets ⊆ `{1}` / `{1,2,3,4}` |
| completeness | brute-force of **all** formal depth-5 `3+2` prefix pairs with `E₁₁=e` and tip 2 at the 78 failed rows below 6000 (bounds derived from `W≥1`, i.e. `d(4v−1)≤4sy`, exact) | set equals (10)'s entries exactly; no `1+4` hit in 21,900 bounded tries |
| exchange mechanism (falsifier test on **non-minimal** words) | winding-3 returns from my arm DFS/join at 97, 193, 241 (29,768 words × 4 orientations); winding-5 sample at 97, 193 (162,164 words) | all 50,576 depth-`4k+1` label-2 cuts have neighbours `≡1 (4)`. 27,508 depth-9 cuts replaced by `(1),()` give paired winding-1 words. 23,068 depth-5 cuts × all (11) arms give 120,084 paired same-winding words. 43,167 depth-13 cuts × all arms give 320,013 paired winding-3 words |

**Not checked:** TILT §1 closure and realisation (EISEN §10), which were used as upstream results. MIN's "A—D/K4" dictionary.
The sentence about the "least" winding three (F2 below). Every prime with `r>1`: none is known, so the exchange theorem's
hypothesis is never instantiated. Also not checked: (12)/(13) above `p=30000` beyond the §8 rows, and anything in §§1–5.

## 3. Critique and required fixes

**F1 (§0 Result, form/scope).**
- "an order-three cycle on the cofactor forces Type I" is too compressed. It needs `m=3`, `pⁿ≢1 (mod J)`, **and** a full
  p-orbit of `U(J)/H₀` among the divisors of `a`. Say "a full p-orbit of divisors of a in `U(J)/⟨h⟩` (12) forces Type I".
- Add `r>1` to "confines all interior 2's".
- Add, as §0 already says for §§3–5: "all R2 examples are at primes with unrestricted odd minimum one (Type II
  primes). They illustrate §7's algebra and do not instantiate §6's `r>1` hypothesis."

**F2 (§6, "The middle split has half-sum 1+2=3; … this is least at exact winding three …").** I cannot parse what "least" is
minimised over. On my reading it is the TILT §4 middle sum `a+c` among winding-three joins, via TILT (7) with `N=2`,
`P=p+4`. It is not `r=3`: every §8 prime has `r=1`. Rewrite this as a separate, explicitly scoped claim with its proof, or
drop it. It is unverified here.

**F3 (§6 credit and strength).** The `k` even case is exactly TILT §1's "coincidence at depths differing by a nonzero
multiple of eight", with the one-step arm as the shallower prefix. It holds **with no (10) entry**. State the unconditional
part separately: at any odd minimum with `r>1`, there is no interior 2 at depth `≡1 (mod 8)` from either end. Only the
depth `8m+5`, `m≥1` part needs (10). Cite TILT §1 for this, and note the mod-4 neighbour argument (§1 above) as the general
fact.

**F4 (§7, (13)).** (13) never fired on 12k entries. The threshold `⌊m/2⌋φ(J)/m` is about `φ(J)/2`, while `Ω(pa)` is
about `log`. Say plainly that it is a weak sufficient test (for `R=9`, six prime factors of `pa` counted with multiplicity),
unobserved in any example. It must not read as a supply mechanism.

**F5 (§7, minor).** For `e=7` the raised row can have `J>p` in principle (`R≤(p+12)/5`). It does not happen below 30000 at
failed rows. (2) is still a valid ES split there, because `gcd(J,pX)=1`. Either note this, or restrict "row" to the ES
criterion rather than to a TILT offset.

**F6 (form).**
- `[MIN](MIN.md)` and `[CORE](CORE.md)` do not exist in the tree at `f51d0a3414`; they exist on the integration branch.
  Make sure the links resolve after the merge.
- Update the Review line to cite this review (R2 §§6–8).
- The Label says "§8 finite examples CERTIFIED by one author Python script". Add "independent Opus D replay (own engine)"
  with the coverage above.

**Substance (no fix required; for the director).** R2 is a correct conditional mechanism, not progress toward selection.
- An odd minimum may avoid interior 2's altogether. Even with a depth-5 2 from a failed row, nothing forces `h=1`, (12) or
  (13) at a prescribed prime.
- At a hypothetical `r>1` prime, `h=1` is impossible for every (10) entry, since it would give II.
- The §8 gap paragraph says this honestly. The triage stays METHOD-CX / BARRIER-SCOPED, with STATUS delta none.
- (12) is the one genuinely new arithmetic lever: it turns a cyclic p-orbit of cofactor divisors into Type I without any
  subgroup-to-divisor-set inference. A census of how often (12) holds at failed rows (138 of 12k entries below 30000
  generically) would be a cheap follow-up DATA item.

## 4. Verdict

**ACCEPT-WITH-FIXES** (F1–F3 required; F4–F6 recommended). §§6–7 are PROVED rel. TILT §1 and EISEN §10 as labelled. The §8
examples are CERTIFIED and now independently replayed. Triage METHOD-CX / BARRIER-SCOPED. STATUS delta none.
