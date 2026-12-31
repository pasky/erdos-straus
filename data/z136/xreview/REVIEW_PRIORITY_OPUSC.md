# Hostile cross-lab review C — z136 PRIORITY (Astra) at `5826b2dd1`

Reviewer: Claude Opus (side agent z136-rpriorityc), 2026-12-31. Target: `git show 5826b2dd1:notes/z136/PRIORITY.md` and
`data/z136/PRIORITY/sources.tsv`. The diff `20447af27..5826b2dd1` touches only these two files. `fe0055107..5826b2dd1`
contains no PRIORITY scripts. Scope: **only the new or changed material since `20447af27`**: §0 edits, the §1
label/assumption insertions, §1.1 du Val sentence, §1.2 L symmetry and `i=j` clause, the §1.3 height bound and Hu
paragraph, all of §§2–4, and the manifest. Sources were read only from the cached copies in
`…/campaign-z136/bp/` and `/tmp/tmp.5lF22VuDm0`. Nothing was fetched online.

**Verdict: ACCEPT-WITH-FIXES.** All fixes are minor (pinning and precision). I found no mathematical error, no
overclaim, and no CLAIMED proof. ES remains open. Triage **DATA** agreed. STATUS delta: "none separately" is agreed, and
the proposed THROAT-row wording (BP first, Hu adaptation second, both conditional) is fine.

## 1. Manifest integrity (replayed)
* I SHA-256-hashed every cached file and compared the hashes with `sources.tsv`. **All 40 manifest rows match a cached
  file byte for byte.** No row is unmatched.
* Cached files used by the note but **not** in the manifest: `ld` (the DataCite record for Liu II, which is the source
  of the "Dec 27" date), `anah` (the Bhattacharjee repo HTML), and the `*.txt` extractions. This is harmless except for
  the dates; see F1.
* Version pins: the manifest URLs for Elsholtz–Tao (`arxiv.org/pdf/1107.1010`) and Dahan I (`…/2608.24035`) have no
  version, while the note cites v6 and v2. The cached PDFs' arXiv stamps do read `1107.1010v6` and `2608.24035v2`, so the
  content agrees and only the URL rows differ. The Arksine `REFERENCES.md` and the CENTL note were fetched at `HEAD`, but
  the note links REFERENCES at commit `3e32a2e…`. That equality is unverified.

## 2. §1 changes (BP route), checked line by line
* **Labels.** The F1/F2 fixes of reviews A and B are present. §0 Label separates (i) BP's empty-boundary (V) from (ii)
  BP's unrefereed deduction. Both displayed conclusions now carry the "Assuming BP's (V)… and their deduction" clause.
  BP text p. 2: "Only the case η = 1 of (V) enters the proofs of Theorems 1.1, 1.2 and 1.3". Cor. 1.4 follows from
  Thm 1.3, so the note's "η=1 suffices" is accurate. "Claimed special case of OpenAI 2026 Thm A, unrefereed" matches p. 2
  verbatim in substance. "Their paper attributes the work to AI" matches the abstract's "entirely due to GPT-6.3 Astra".
* **THROAT (V) ⊇ BP (V) at D=0.** At `25c551dd9`, THROAT's (V) reads `h_{K+D} ≤ N^{(1)}(D,Q)+α h_{L₀}+O(1)`. At D=0 the
  counting term vanishes and it becomes BP's `h_K ≤ η h_L + O(1)`. Hence THROAT's hypothesis implies BP's, and the
  "trades the more limited height input…" sentence has the right direction. The wording "includes … by setting D=0" is
  acceptable, though "specializes to" would be crisper.
* **Independence caveat** (B's F2). Present. BP says GPT-6.3 Astra. Hu p. 4 says GPT-6.3 for the main argument, with
  rewriting and exposition by **Gemini 4 Neon**. "Closely related GPT models" is therefore true for the mathematics; the
  Gemini role is optional to mention.
* **du Val sentence.** The configurations are correct. M is D₄: one blowup of the origin leaves three nodes on the
  exceptional line, i.e. a central curve with three A₁ arms. On L, `x⁴+tv=0` is A₃ and the node at infinity is A₁.
  Crepancy also follows directly from the multiplicity-two argument already given.
* **L descent (F5 fixes), re-derived by hand.**
  * As a quadratic in x, `x²+x((2−P₀)y+P₀)+y²+P₀y=0`. The root sum is `(P₀−2)y−P₀` and the root product is `y(y+P₀)`, as
    stated.
  * Degree comparison: the LHS degree is ≤2j and the RHS degree is `k+i+j` (leading term of `xy`), so `k≤j−i`. With
    `k>0` this forces `i<j`. The flipped x has degree ≤ `i+max(i,k)−j<j`.
  * Terminal cases:
    * y constant, x nonconstant, and the mirrored case: at a root of `(c−1)y−c`, with `c>1` kept by positivity, the
      numerator `c²/(c−1)≠0`, so P₀ has a pole.
    * Only P₀ constant: centre `c/(c−4)`, central value `c²/(c−4)`, and quadratic discriminant `c(c−4)>0`. Correct.
  * Positivity at the image point stops the flips from producing zero or constant degenerations outside these cases.
    Sound.
* **§1.3 height.** `m/n ≤ 3n^A` gives `m ≤ 3n^{A+1}`. The height of `(m/n)X` is at most
  `max(3n^{A+1}·n^A, n·n^A) = 3n^{2A+1}`. Correct.
  * The m′ argument: the n-coprime part m′ divides the numerator of `m²XY` (M case) or of `mX` (L case), because the
    denominators of XY and X are n-primes. Fine.
* **Hu pins.** Thm 2.2 is on p. 6: "v_p(t_i) ≥ 0 for all i and p ∉ S", either sign, nondegenerate, varying S of weight
  `B log H`. Prop. 3.2 is on p. 8: "reduced union of the coordinate pole divisors". Both characterizations are exact.
  Posting date: the Hexagon record shows "Version 1 / Dec 15, 2026", and the API gives `publishedAt 2026-12-15T00:47Z`.
  v1 is the only version (`versionNumber 1`).
* **Example `(4,12,3/2)`.** The reciprocals sum to 1. The products are `xy=48`, `xz=6`, `yz=18` and `xyz=72`, all
  integral, and `z∉ℤ`. Replayed.

## 3. §2: comparisons with EVERY / MESHES A
* **EVERY / MESHES quantifiers.** These agree with EVERY §0 and MESHES §0 at `5826b2dd1`: κ<1/4, every slot of every
  solution, two primes per triple, soluble p≡1 (840); for MESHES, min P⁺ over periods `m≤p` equal to f, jointly with
  J=g. EVERY §2 explicitly allows any sufficiently large prime to be the least nonresidue, which supports "A fixed least
  nonresidue, allowed in EVERY".
* **Type II slot ↔ period.** For `(AUV,pAUt,pAVt)`, `s=4AUt−1` and `sV=pt+U`. This is Dahan I Thm 3.9(ii), p. 13
  (`s | an+u`, `s≡−1 (4ua)`, with a=t, u=U, α=A), and Liu II (5.1)–(5.2) (`s=4ABD−1`, `sC=pA+B`). Correct.
  * The point that smooth s does not mean smooth `s+1=4C` is correct and well put.
* **Murakami** (Hexagon 2612.01937v1). Thm 8.3 is on p. 23, and the cutoff `exp(κ(log X)^{1/4})` with κ≤κ₀ is set on
  p. 2. The theorem states "number in the progression 1 mod 840 that avoids all witness moduli up to B is
  X exp(−Θ((log X)^{3/4}))".
  * `W_R` ranges over all R≡3 (4), composite included, with `R | pt+a`. Avoiding all of them does force C>(B+1)/4 at
    every Type II p-multiple. Type I p-multiples are ≥(p+1)/4 anyway.
  * "If a solution exists" is the right hedge. Murakami does not prove solubility.
* **Liu II Thm 5.1.** The quantifiers are verbatim: fixed M, w≡3 (4) large, `8m²<p≤exp((log w)^C)`,
  `p≡1 mod lcm(840,M)`, `h(p)=w`, both types at `(p+3)/4`. The DataCite `ld` record shows Issued 2026-12-27, but it is
  unpinned (F1).
  * Thm 6.3: least nonresidue `=min_I g=q` and `min_II m=w` with `m=uv=x/G`. The note's reading is correct.
* **Elsholtz–Tao v6, Prop. 1.9.** Present (ET.txt l. 371). The characterization is fair.
* **Arksine short-witnesses §3.** The separation theorem matches: r≡23 (36), T>r, T≡7 (8), primes, p≡1 (840),
  `h=Q_II=r`, `J=Q₃=T`, "no optimized bound on p in terms of T". REFERENCES.md credits pasky/erdos-straus (DEDEKIND_ES,
  FOREST_H4, z110), as stated.
* **Bright–Loughran Cor. 1.3.** "exists i≠j with u_i/u_j ∈ Z_p^*" and `(−u_i/u_j | p)=−1`. At p≡1 (4) a nonresidue
  prime must divide the ratio. Correct.
* **Algorandius II.**
  * Thm 6: fixed large q as least nonresidue, finite C,Y.
  * Thm 7: `T=⌊δ log X⌋`, `q₀≤q≤T`, `≥X^{1−η}` primes, every reduced witness through T needs a prime >T other than p, and
    some shift >T works with A=p. All quoted correctly.
  * The note's "factors spent (AB), not all denominators" matches the authors' own scope sentence.
* **CENTL title.** "{2,3,5,7}-smooth forced factors cannot produce a Type-II hit". Matches. The file is fetched at HEAD.

## 4. §3: comparisons with ODD
* **ODD at `60ef0cd57` §3.** `2p+1=69Q`, `T:(A,U,V,t,L)=(3,1,3Q,2,(3Q+1)/2)`, `≫_ε X/log²X`, fresh-radical bound (3), and
  two fresh primes overall (§7). These match the note.
  * T is `(9Q,6p,18pQ)`. I replayed `1/9Q+1/6p+1/18pQ=4/p` and `4x−p=(3Q+1)/2` for 9 values of Q.
  * The stripped slot is 6. Correct.
* **C convention.** ODD uses `C=D/p`, while §2 uses `D/p^{v_p(D)}`. These agree because `v_p(D)≤1` for prime p.
  * Type I: `p∤C` since `p|4C−1`. Type II: `t≤U+V≤x+1<p`.
  * Replayed: 0 denominators with `v_p≥2` over all 4/p solutions for primes `5≤p<700` (see §6).
* **Dahan II Thm 9.7(b).** The verbatim content (shared prime q of K_p, K_{p′} divides the difference, so primes >H are
  disjoint across shifts ≤4H) matches.
* **Algorandius III Thm 3.** `F₄(u)=(9(u+4)²+671)/176`, "Any success at d implies q≤F₄(u)", d=3+4hq, h<u, i.e. every
  shift `3<d<p` with `q|x_d`. Correct.
  * IV Lemma 3: "no larger shift d<p can keep Q|x_d" for `p=4UQ−3`, Q primitive `i²+ij+j²`. The note's "retains the
    entire Q" is accurate.
  * IV Thm 1: `H=⌊η(log X)^{2/3}/L⌋` with L=log log X, exceptional set `O(X exp(−γF))`, prescribed list `c≤S^{1/4}`.
    Accurate.
* **Chen.** Hexagon 2611.01226v1 is "disjoint Egyptian fraction representations" (abstract in the pinned
  `q=Egyptian` response). The characterization is fair.
* **Bradford.** INTEGERS 21 (2021) #A24 (v24.pdf), proof of Lemma 4: "requires p|(4y*−1)". Correct.
* **Jiang.** v1 Thm 3.2 rigidity is verbatim. The abs page shows "withdrawn … Comments: some errors", v2 of
  13 Sep 2026. Correct.
  * The note's independent rederivation (`p∤s` in II since `sV=pt+U`, `p∤U`) is right. I replayed it: 0 type clashes
    among shared p-multiples for p<700.
* **Arksine paired.** Thm 1 is the bijection `4w|x`, `H|4w+1`; Thm 2 has p≡1 (24) and `H²≤2p`, giving G=1 or G>16.
  For T, `H=(3Q+1)/2`, and `H²≈2.25Q² ≫ 2p≈69Q`, outside the range. Correct.

## 5. §4: Yan and other leads
* **Release and record dates.** DataCite 10.5281/zenodo.25822794 shows Issued 2026-12-31 (registered 05:21Z), v2.0.0,
  IsVersionOf 25713257. The GitHub release is timestamped 2026-12-31T05:16:27Z. Correct.
* **Preprint text, lines 326–342.** Line 326 is the subsection head and 342 the end of the TCB remark, so the line pin is
  exact. Checked against it:
  * dual L4 CUDA runs, 200/200 shards each;
  * squares skipped 3,072,347,109 in both;
  * primes_solved 1,629,091 (I 665,310 / II 963,781) and 1,473,504 (I 602,856 / II 870,648);
  * combined 3,102,595;
  * zero unresolved;
  * the TCB remark excludes front-end sieve completeness, wheel-lift indexing and the I/O wrapper.

  All of this matches the note and the reconciliation JSON.
* **Microslice JSON.** `primality_oracle` is "gmpy2 … (BPSW)"; there are 40 slices; `primes_1mod24_enumerated` is
  157,481. The note's "reported probable-prime oracle" is accurate.
* **Byte/hash claim (replayed).** The raw files are 6934 and 46194 bytes. After LF→CRLF they are 7157 and 47820 bytes,
  with SHA-256 prefixes `d940fe63dee53733` and `63bb9937aaad9165`. These equal preprint lines 550 and 554 exactly.
* **Orientation pins.** FRONTIER lines 49–50 at `fe0055107` (Salez, Mihnea–Bogdan, Bushko, anonymous sieve), WAVES z125
  line 129 (Yan 10²⁰), and NEWS §1 l. 14 all match. Problem 242 shows "verified for all n≤10^18 [MiDu25]" and "last
  edited 23 December 2026". The page's statement is the distinct `x<y<z` form. Correct.
* **Arksine many-rows.** The table row reads "Paired, L=V^{1/3}, δ=.001, γ=.054", so W=(log X)^{2/3}, plus Type II rows.
  Correct.
* **Bhattacharjee README.** The claims match: Theorem A has c₁>0.6931 at exponent 2/3, ladder below 2.01·10¹¹, and the
  closure theorem requires a rung for every prime >10¹⁸. The "Dec 28 listing" date is not visible in any pinned file
  (F1).
* **Hexagon screen counts.** The pinned query responses contain 22, 8, 10, 58, 8 and 50 entries, as stated.
  * **Challenge: did the screen miss anything that undercuts §§1–3?** Scanning all 2612.* titles and abstracts in the six
    pinned responses turned up nothing applying BP Cor. 1.4 to unit fractions or to M/L.
  * Two relevant items are not named in the note: 2612.00878 (GRH, α<1/4 Type II witness moduli) and 2612.00768 (GRH,
    `(log p)²` depth). These are the "earlier sub-quarter results" alluded to in §2.
  * 2612.12950 makes BP's weak-Manin bound effective. That is projective, so it does not affect §1, which claims no
    effectivity.
  * arXiv responses: the newest ES entry is 2611.14167v2 (Dec 8). Nothing newer.
* **F1–4 exit.** The completion criterion `u/v≡−1 mod R`, `uv|Z` is the standard (Algorandius II Prop. 1) form.
  Replayed: `8/p` has no 3-term representation at p=131 and p=241 (control: 8/137 has 6).

## 6. Replays
I ran one script, `uv run --offline --no-project python`, under `ulimit -v 2000000` and `timeout 45`, in a `mktemp -d`
scratch directory. It took about 2 s and used well under 1 GB. It checked:
* the 8/131 and 8/241 nulls;
* all 4/p solutions for primes 5≤p<700:
  * `v_p(D)≤1` (0 violations);
  * 1275 Type II triples, each p-multiple with `s<p` has `p mod s ∈ W_s` per Murakami/Dahan (0 failures);
  * a shared p-multiple fixes the type (0 clashes);
* the T identity for 9 values of Q;
* the `(4,12,3/2)` M/L check.

I also replayed the manifest hashes and the CRLF byte/hash match. Every other check was by hand against the source
texts.

**Not checked:**
* BP's proof (Prop. 3.2, Thm 1.3, Lemmas 2.3–2.5) and the OAI26 Vojta input;
* the M-surface parts of §1 unchanged since `20447af27` (reviewed by A and B);
* EVERY's, MESHES' and ODD's own proofs;
* Murakami's, Liu's and Algorandius' proofs;
* Yan's code, the full 10²¹ run, or any outside code;
* whether REFERENCES.md at HEAD equals the commit-pinned version;
* any source not cached (Kastoris PDF, Zenodo landing pages);
* completeness of the literature screen beyond the pinned responses.

## 7. Required fixes (all minor)
* **F1 (sources.tsv / §§2,4 dates).**
  * Add the Liu II DataCite record (`api.datacite.org/dois/10.5281/zenodo.25677214`, cached as `ld`, Issued 2026-12-27)
    to the manifest.
  * Pin or drop "Dec 28 listing" for Bhattacharjee et al. No pinned file shows that date.
  * Write the Elsholtz–Tao and Dahan I manifest URLs as `…v6` and `…v2`, or annotate that the cached PDFs are those
    versions.
  * Fetch Arksine `REFERENCES.md` at `3e32a2e…` to match the link, or link the HEAD copy plus hash. Note that CENTL is
    HEAD-only.
  * For "Kastoris v3", say "v3 per z119". The pinned DataCite record carries no version field.
* **F2 (§4 Yan, one clause).** Say that the 3,102,595 witness checks are post-sieve survivors only, and that every other
  prime is eliminated by Lean-checked residue certificates applied by the unextracted C/CUDA enumeration. "Native"
  means a compiled checker, not kernel-checked. This keeps "3.1M" from being read as coverage.

## 8. Optional
* §2: cite 2612.00878 and 2612.00768 by number for "earlier sub-quarter results".
* §1.3: "specializes to" instead of "includes"; mention Gemini's expository role in Hu.
* §0 Triage: "DATA (§§2–4); §1 supports the THROAT conditional row" keeps the alternate-route role visible.
* The §0 Review links point to `144aa0016` and `96dff28bf`, which are not ancestors of `5826b2dd1`. They resolve only
  after merge with main.
