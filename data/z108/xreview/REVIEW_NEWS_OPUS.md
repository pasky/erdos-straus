# REVIEW_NEWS_OPUS — hostile cross-lab review of 5196fecc1 (`notes/z108/NEWS.md`, `scripts/z108_news.py`, `data/z108/news/`)

Reviewer: Claude Opus (author lab: other). Base worktree z107; author files read via `git show`/`git archive 5196fecc1`.
No external network access; only D/news, `/tmp/eslit99/ap.tar.gz` and repo files were used.

## Verdict by claim

| claim | verdict |
|---|---|
| §2 smaller cutoff `V ≤ B^1000500`, `B=10000rpqCK`, `K=E₃(24090)`, `C=500(pq)²` | **ACCEPT**: PROVED relative to (i) the literal Lean statement `AbcInequalityRationals.Statement` at n=2000 and (ii) correctness of the z99 `ENDPOINT.md` elementary chain |
| §2 specialisation `(17,{1,5})`: `V<E₃(24091)`, depth `<E₂(24091)` | **ACCEPT**. Valid but loose (see P1) |
| §2 comparison: older K "has another exponential layer and a much larger argument" | **ACCEPT** (quantified below) |
| §1 external-status statements (Sutherland AA, Vojta, ZP, Schanuel, bridges, openai/math 385) | **ACCEPT** on the cached pages. One unsupported attribution (S4) |
| §3 demarcations (Hu, Allen, Murakami, Note II, cktang88, README-level, 2559v2, 19883, 21341, etc.) | **ACCEPT** on spot checks. None of them is an ES existence result |
| §4 counts and reproducibility | **ACCEPT**. Exact reproduction from raw cache. Limits list incomplete (S3) |
| Triage `DATA; §2 RECORD (internal)` and label | **ACCEPT** with the wording fix S1. No claim to proof of ES, correctly |

**No MUST-level defects found.** The SHOULD fixes are below.

## §2 in detail (the decisive item)

**Input provenance.** `/tmp/eslit99/ap.tar.gz` has SHA-256 `8320c39d…6796`, which equals the z99 ledger (`data/z99/lit/sources.tsv:65`) and the NEWS hash. Its member `statements_only/AbcInequalityRationals.lean` is byte-identical to `D/news/abc41` (SHA-256 `3272d992967a…f1af`). The cited lines 15–18, 28–30, 40 and 46–49 are correct. `tower` matches `E_j`. With n=2000 one gets `12n+90=24090` and `ε=1/2001`. Hypotheses: `0<a`, `0<b`, `a.Coprime b`, `a+b=c`; conclusion `c ≤ K·rad(abc)^(1+ε)`. ENDPOINT (3) needs exactly this. Elaboration risk: if `1/(n+1)` had been ℕ-division, then ε=0 for n≥1, and the statement would be false. A kernel-accepted proof therefore also rules out that reading, assuming Lean is consistent. (Lean 4's `binop%` uses the expected type ℝ in any case.) Sutherland's page (`D/news/mitaa`, updated 2026-12-14 16:28 UTC) lists **AbcInequalityRationals → `AbcInequalityRationals.Statement` (project-11): "pass"**. This row has no "checker reached a limit" mark (15 of the 41 rows have one). The page warns: "whether those statements say what is intended is a separate question". That question does not matter here, because §2 uses the literal inequality.

**Transfer of (3).** Old derivation: `V₀h/G = (V₀h/G)^{1/(1+δ)}·(V₀h/G)^{δ/(1+δ)} ≤ K R · (total)^{δ}`. Only the *total* enters, not R. With total `≤ C V⁴` and `C,K≥1` we get `V₀ ≤ G r C K V^{4δ} rad(XY)`, as NEWS states. The z99 proof uses Λ:=KV^{10δ} only through T=10000rpqΛ, Λ≥1, and this abc consequence. Replacing Λ by CKV^{4δ} is therefore literal. I checked that the old proof contains no other abc use: the steps M>T⁴, (6), (8)–(10), the Q L/R steps and `a | qcH+L²` are elementary.

**Independent re-bounding of all four abc totals** (V=U or F; uses `p+q ≤ 2pq`, `max(p,q) ≤ pq`):
* P, `m t²+4ue`: `b ≤ N/(M−2) ≤ 2U²/(ma)` gives `m b² ≤ 4U⁴/(ma²) ≤ U⁴`, so `m t² ≤ (p+q)²U⁴`. Also `4ue ≤ 8ub ≤ 4uU²`. Total `≤ 8(pq)²U⁴`.
* Q1, `pma²+q`: `ma ≤ mac ≤ 3F` and `a ≤ 3F/4`, so the total is `≤ 3pF²+q`.
* Q2, `pf²+qmc²`: `f ≤ F+2` and `mc² ≤ (3F/a)(3F/4)`, so the total is `≤ 4pF²+3qF²`.
* Q3, `t²+4umc²`: `|t| ≤ max(p,q)f*` (both terms positive, `f ≤ f*` from `a ≤ b`), `f* ≤ F²+mc² ≤ 10F²`, so the total is `≤ 109(pq)²F⁴`.

All are `≤ 500(pq)²V⁴`. **Exponent:** `V > B^{1000500}` ⇒ `V^{1/2001} > B^{500}` ⇒ `V > B^{500}V^{2000δ} = T^{500}`. This is exact, because `500·2001 = 1000500`.

**Numerics at (17,{1,5}).** `C=12500` and `10000·17·5·C = 1.0625·10¹⁰` (log₂ ≈ 33.31). So `log₂V ≤ 1000500(33.31+E₂(24090)) < 2^{20}E₂(24090)`, i.e. **`V < 2^{2^{2^{24090}+20}}` and `L,k < 2^{2^{24090}+18}`**. The claimed `E₃(24091)` and `E₂(24091)` (third-level exponent `2·2^{24090}`) are true but loose. Old z99: `⌈64000/η⌉ = 6400128000`, `W^{50} = 2^{320006400000}`, `K = 3^{2^{2^{3W^{50}}}}`, so the old bound is ≈ `E₄(3.2·10¹¹)` against the new `E₃(≈24090)`. That confirms "one layer and a larger argument".

**Not covered by this review:** (a) a full re-audit of the z99 elementary chain. Its two prior audits were both Opus, the same lab as me, so this inheritance has no GPT-side audit in the record I saw. (b) The external Lean proof itself (project-11, 3,434 modules). Its only checker is Sutherland's single external report, and it is unrefereed. (c) Whether a smaller j works. The chain seems to need only about `V > T^{267}`, which would give j≈1068 and `K=E₃(12906)`. I did not verify this, and it is cosmetic.

## Other checks
* Dates, verified against the cache: Sutherland's AA page 2026-12-14 16:28 UTC, 41/41, 15 via named parts, limits without rejections. Bridges 12-14 12:52 (ERH in `Type`, FC copies). Vojta 12-12 21:39 (commit 0a7d702ba75d, 7/7 on three axioms, 1789/1789 for leanchecker and lean4lean, 3/3 lake-comparator v4.36.0 failures on auxiliary proofs). ZP 12-13 23:58 (comparator mismatch, nanoda 31-bit limit, lean4lean OOM not completed). Schanuel 12-12 22:01. Landing page FLT Sep 14 and `/~drew/beal/` 404. openai 385.md says the Lean Beal proof differs from the paper. Hexagon 2612.02171: createdAt 2026-12-14 23:55:52 and publishedAt 2026-12-15 00:47:37. 2612.02249 was posted 12-15 05:46:44.
* Hu's Theorem 1.1 (`h2171.txt`) is an upper bound `Σ_m f_k(m,N) ≪ N^ε` that uses OAI26 Thm A (truncated Vojta). It is AI-generated (its "AI Statement" section) and gives no existence. The demarcation is correct.
* 2612.02559v2 Thm 3.2 is `p+q` or `p+qr`. Its analytic input is "nonvanishing of Dirichlet L in ℜs>1/2" [20,21] (Alpöge's GRH) plus a 4·10¹⁸ binary computation. NEWS's "Dirichlet GRH and computations" is fair.
* Reproduction: `git archive` to tmp, `z108_news.py` gives `{'AIM':12,'DataCite':77,'GitHub':47,'Hexagon':934,'arXiv':854}`. `--cache D/news` rebuilds `index.tsv` and `sources.tsv` **byte-identically**. The category XMLs each return their full total (NT 128 = "128 NT titles"). For the truncated keyword queries (Goldbach 100/365, Kloosterman 100/490, Schanuel 100/173, Zaremba 100/398, abc 100/192), the 100th entry predates 2026-12-13 in every case, so the Dec 13+ window is complete for those phrases. The GitHub item counts are 12 and 35, `incomplete_results=false`.

## Quantified coverage limits (for NEWS §4)
* arXiv category queries select **submittedDate Dec 10–15**, so replacements (v2+) of papers first submitted before Dec 10 are caught only by the 10 keyword phrases. Example: 2612.02559v2 entered via "Goldbach" only.
* There were five fetch failures. NEWS lists three (gh3 403 rate limit, Zenodo 25232198 timeout, mit `/beal/` 404). It omits **gh-3** (`JUANLOPEZ12-OSS/Erdos-straus-lean`, an ES Lean repo pushed 2026-12-15 04:23Z with empty description; its README 404'd at the pinned SHA, so it is **unread**) and **ct6** (cktang88 `research/PrimeSeed.md` 404).
* ES repos read but not discussed: Terrance-0911 (MathDB barrier proposal), Adeel-19U ("Neither is proved here"), calvinmoody121-maker ("It is open"). None claims ES.
* Zenodo 25225475 ("Proposed Final Proof", Emam, access restricted, v1.1, 2026-12-15) was not audited, as NEWS says.

## Fixes (prioritised; none MUST)
* **S1** §0 Result "a separate verified abc statement" → "Lean-kernel-checked proof (Sutherland, 2026-12-14; single external checker, unrefereed) of the published `AbcInequalityRationals` statement". The STATUS §2 item 5 row must name **which input** each cutoff uses: z99 `(10000rpqK)^600` rests on OpenAI EffectiveABC @0a7d702ba75d, and z108 `B^{1000500}` rests on the Alpöge–Anon–Claude project-11. Add the new bound as an alternative; do not silently replace the old one.
* **S2** Ledger: record the abc41 provenance in `sources.tsv` or §2 (tarball member path and SHA-256 `3272d992…f1af`). At present abc41 has no row.
* **S3** §4 limits: add gh-3 (an unread ES Lean repo) and ct6, and the replacement-coverage caveat above.
* **S4** §1 "Scott's ERH project": the cached README (`gh-12`) names no Scott. Use "NuckyDucky/Extended-Riemann-Hypothesis" instead, unless there is a source.
* **S5** Hexagon times: say "API timestamps, timezone not stated".
* **P1** (optional precision) Replace `V<E₃(24091)` and depth `<E₂(24091)` with `V<2^{2^{2^{24090}+20}}` and depth `<2^{2^{24090}+18}`, or keep the loose form labelled "crude".
