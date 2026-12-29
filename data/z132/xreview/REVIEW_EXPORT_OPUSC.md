# REVIEW_EXPORT_OPUSC — hostile Opus audit of the z132 master export

Reviewer: Claude Opus (independent, cross-lab against Astra's export). Pin audited: `cf9ef8672` (diff `471e59584..cf9ef8672` of `STATUS.md`, `WAVES.md`, `FRONTIER.md` and `OPERATIONS.md`), with the §0 blocks of all 18 `notes/z132/*.md` at that pin and relevant body passages of HINGE §§5–6, FIVE §5, OPEN §1 and PUSH §4.
Method: `git show` and reading only. No computation, no reproof of inputs, no web.

## Verdict: ACCEPT-WITH-FIXES (no serious problem)

No changed claim overstates ES. ES is open everywhere, and no z132 item enters STATUS §1/§2, which agrees with every note's `STATUS delta: none`. Conditional (Dickson, Schinzel H, THREE stack, (Q)/(MT), Dedekind ERH), relative (GRH, Hughes internals, BV) and almost-all (HINGE §5) statements are kept apart in §7 and WAVES. The defects below concern proportionality and labelling.

## Required fixes

1. **FRONTIER §7, "Three strict moves", PUSH/SHOULDER sentence, and the WAVES z132 PUSH bullet.** The export says "four strict drops CONDITIONAL … if `m|5p+1, m≡11 mod 20, 1024X²≤m≤p^.156`". It omits PUSH §0/§4: z127 WILD §§2–2.1 **already pays this whole branch** at `p≡4 (5)`, and pays all of it at `p≡1 (5)` outside a relative-density-zero residual. SHOULDER makes no escape claim either (SHOULDER §§2–3, line "We make no claim that primes satisfying (2) escape previously known solutions"). WAVES flags elementary ES coverage only for PUSH §§5–6's towers, which suggests that §§1–3 are different. Add to both places: "the branch is already ES-paid by z127 WILD §§2–2.1 except a density-zero residual (PUSH §4); no ES coverage".
2. **FRONTIER §7, "Actual endpoint" (HINGE).** The parent sentence of the bullet says the results "use … Dirichlet GRH and, for the pointwise strict chains, Hughes". HINGE §0 says explicitly "No GRH or prime-values hypothesis". Append "(no GRH)" to the HINGE label so that no reader carries GRH over to it.
3. **WAVES z132, first `+` bullet.** "HUB's second drop … use Dirichlet GRH and Hughes" leaves the first HUB drop looking hypothesis-free. HUB §§1–4 (the first drop and its count) also use Dirichlet GRH, and only §5 adds Hughes/CORREL. Reword to: "HUB (GRH; second drop also Hughes), …".

## Minor (recommended)

4. **FRONTIER §6, FORCE §4 clause.** Add "at infinitely many p per selected ℓ (order J, C, ℓ, p)". As written, the unconditional §4 exclusion reads as if it held on the Dickson trap family.
5. **FRONTIER §6, OPEN clause.** "directed" does not appear in OPEN. The rule there is the WILD §4 two-deletion rule (1) together with reversal, and since reversal is allowed, "directed" is confusing. Use "all WILD §4 two-deletion/reversal walks". Optionally add "(★ elsewhere, so soluble)", as OPEN §0 states.

## Checks passed

* **STATUS:** only the header and the campaign-state line changed ("no status change"). The file is 250 lines, exactly at the cap. The no-promotion decision fits the §3 test: HUB/CUT/KIT/TAIL/SMOOTH are partial or conditional descents, and HINGE §6 reduces the last move to a short ★ test, i.e. a B2-shaped no-go.
* **WAVES:** the z132 entry is 10 lines (cap 12). "14 Astra lanes + director (4)" agrees with 18 notes in `notes/z132/`. "97 specialist Opus reports" agrees with the 97 files in `data/z132/xreview/` at the pin. Bullets match the §0 labels; for FIVE §5's "arbitrarily long fixed paid chains" I checked the §5 theorem: `2^(2j−1)` moves via CRT-imposed credit.
* **FRONTIER §6:** the z132 LAST/ISLAND/EIGHTH/HINGE §1/FIVE/RIVER §6 additions are merged into the z131 "Reusing an arrival" line, as LAST's and HINGE's triage request. The statements match the §0s: LAST components of three triples with minima 2,4,8, and its sieve marked sketch-level; EIGHTH §5's `P^{73/75}` and `hk′≤v`; `y≫p^{1/8}` sharp under H; RIVER §6 elementary and rule-limited. The new "Activated shifts" line (FORCE, OPEN) carries correct Dickson labels and scopes ("not 5p+1, higher ceilings or arbitrary starts"; "no blanket Type II exclusion").
* **FRONTIER §7:** the descent item was rewritten in place, not stacked. Figures agree with the notes: HUB `4L^.47, L^.09/2, X L^−.13`; CUT `Y=L^1000, exp((log Y)^8/4)`; TAIL `γ>4 log 2−2` with the construction modified; HUB §6 (5) and TAIL (10) both stated as open; (Q)/(MT)/(A)/(B) "all open"; the HINGE chain `(1,2rc)→(rt,2r)→(rt,1)`, `2c|t`. The HINGE §6 equivalence (15) is quoted faithfully ("t even or 4|A", `A+B≤p^.06`). The pointers to z129 CHARGE, z130 HEIR, z128 REVERSE and SCARCITY are kept.
* **OPERATIONS:** "PAUSED after z132; do not resume", the authorization quote, start and export meters (Codex 63→72 within "75% or so"), the reviews-only Claude role, local-only status and "ES open" are internally consistent. The meter readings themselves are not checked.

## Not checked

The meter readings, director authorship and credit for the four named notes, the note bodies beyond the passages listed above, every analytic input (GRH, Hughes adaptations, INTERSECT, SIDESTEP, BV, Dickson, H, ERH), the specialist reviews' contents, priority, and FRONTIER/STATUS sections outside the diff (spot reads only). The "Export review pending" placeholder is ignored as instructed.
