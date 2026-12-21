# z115 export — cross-lab consistency and scope audit

**ACCEPT-WITH-FIXES** — REXPORT (GPT Astra), reviewing the Claude Opus director's export, 2026-12-21 UTC. The fixes concern master wording, not the pinned results. In particular 4545 is composite, the Pell carrier needs its cutoffs, and connecting negative class pairs does not prove access to all marks. No ES or eventual-ES claim, retraction, or STATUS promotion.

**Pin.** `git diff 31fba10c0 a1bbf04e7 -- STATUS.md WAVES.md FRONTIER.md OPERATIONS.md` (+14/−5; `--check` clean). Offline statement comparison only, not a proof review, computation replay or priority search. D = main checkout's `.pi/side-agents/campaign-z115`. Checked D's two `.done`, three `.audited`, three `incident-*` and `BOARD.md`. The three notes in `notes/z115/` and corresponding `data/z115/xreview/REVIEW_*.md` are unchanged at export from these pins:

| Lane | Author | Opus review | WAVES:20 verdict |
|---|---|---|---|
| LADIC | `470041e1a` (director's final pin; no `.done`) | `a918dfdc2` §5 | ACCEPT-WITH-FIXES, correct |
| MINWIND | `bd07841e9` | `69d32f216` §5 | ACCEPT, correct |
| CRTWIND | `245b972f5` | `6186b02e3` §§0,4–5 | ACCEPT-WITH-FIXES, correct; R21 covers final §13 despite the earlier note and `.done` |

## Verdicts

* **STATUS:3,26; FRONTIER:1; WAVES:14,20 — ACCEPT.** Date, pause, assignments, pointers and lack of general forcing agree. The R-line export pointer is supplied by this report. STATUS has 244/250 lines and no changed §1 item. WAVES adds six content lines (seven counting the blank separator) ≤12; FRONTIER §6 adds one merged physical line. The replacements keep those counts. Keep NULL dictionaries in WAVES; the merged FRONTIER entry should focus on the specific obstructions. No other master quotes need correction.
* **WAVES:17 and STATUS gate — ACCEPT as written.** CRTWIND §§5,9 and review R4,6,10–12, §4: `4e*(p)+3≤3√(p/41)` for **all** primes `p≡1 (8), p≥41`, versus z75's `√(4p/3)`. Only the intermediate `41q²≤9p` needs `p≡±1 (5)` (q least prime nonresidue **3 mod 4**); the other classes pay directly. Dirichlet or Pollack 2018 Thm 1 is for existence of q. This is a repository explicit cap comparison, not ES, an asymptotic improvement or a published-record claim. One cross-lab review exists but priority of Lemma 4 / Theorem 8 remains unchecked. Under AGENTS §3 keep it WAVES-only; after clearance replace only the explicit estimate in §1B. MINWIND §8 improves an unlisted relaxation; no STATUS row.
* **LADIC — FIX WAVES:15,18 / FRONTIER:1585.** §§1–2 and review §6.1 require a nonzero log and primes ℓ≥5 dividing p−1; match the normalization just after (3). The cuspidal criterion is elementary, but 'elementary' does not cover all §§5–9 (review §§6.3–6.5). At a match `(u+v)/e=(J_i+J_y)/g`; the off-match bound is `3|J_i+J_y|≤d` for numerator 4. In §§12–13 (review §§6.8–6.9) the threshold is **1/2 for the sum**, both types, height p², H=p⁴, L first power of two ≥p¹². The mode estimate is specific to that expansion. There is no lower bound. No post-pin lead included.
* **MINWIND — FIX WAVES:16,18 / FRONTIER:1585.** §§1,6–8 and review §§3.1,3.3–3.5: distinguish based from unbased and unordered from ordered. The K4 sieve is reviewer-only EVIDENCE, not universality; the even clause alone is vacuous on that range. The exponent and comparison are correct. Keep §8's congruence expansion and EISEN finite IFS dependency via §0. §§9–10 and review §§3.6–3.8 distinguish fixed hyperbolic trace bounds from fixed lists above an absolute threshold; not arbitrary menus or uniform density. §§8,10 accepted by reading, ineffective. No quantitative ERH clause exported; §10 needs no GRH.
* **CRTWIND mechanism — FIX WAVES:18 / FRONTIER:1585.** §§7–8,12–13 and review R9,18–21: the equation alone defines an infinite set. The involution iff is for Proposition 7's incidence rules, not arbitrary matchings. The two barren components are independently reproduced. At 13148689 the cited failure concerns the one-step test; the full graph reaches a mark via 10123. Distinguish the author's replayed enumeration from independent coset/direct-hit checks. Theorem 12 permits flipping a subset of prime-power signs, with the label chosen per pair, not one universal move or mere ranked turns.
* **WAVES:19 — FIX label.** B2 is this wave's assessment, not an impossibility theorem for all methods.
* **OPERATIONS:55–56 / WAVES:20 — ACCEPT counts and pause; FIX prompt description.** In detection order (UTC): LADIC 23:42, CRTWIND 00:02, MINWIND 00:07, LADIC 00:15, MINWIND 00:18, CRTWIND 02:04, LADIC 02:13. Seven (3+2+2), six same-session recoveries; the sixth prompt was to finalize, not simply continue. Last LADIC left idle (14/0018), no further nudge. All seven notifications are recorded; the incident files explicitly say standalone for four, not all seven. Attribute the format to the director rather than implying independent transcript verification. No evidence of non-notification.

## Exact fixes

At `a1bbf04e7`, replace each `-` line or fragment with its `+` counterpart. No other changes requested.

### `WAVES.md:15`

```diff
-`+` PROVED (`notes/z115/LADIC.md`, elementary): the cuspidal Heisenberg lift at level p exists iff the Merel sum ≡0 mod ℓ (peripheral, not loop-local); Siegel-period group-ring symbol ⇒ exact Type II/ET dictionaries, Hardy-sum pair test with forced cofactor, 1/3 rigidity gap.
+`+` PROVED (`notes/z115/LADIC.md` §§1–2, elementary): for primes `p,ℓ`, `ℓ≥5`, `ℓ | p−1`, and a nonzero log `L₀`, a cuspidal mod-ℓ Heisenberg lift of `(L₀(d),−Ψ/12)` exists iff the Merel sum vanishes mod ℓ (peripheral). PROVED §§5–9 (rel. classical θ/η transformations for Siegel periods, ET and small finite check): at primes `p≡1 (4)` the Hardy-sum pair tests recover both ET types, with forced cofactor `(u+v)/e` and 1/3 rigidity gap.
```

### `WAVES.md:16`

```diff
-`+` PROVED (`notes/z115/MINWIND.md`, rel. z114 EISEN and §0 inputs; by reading): odd paired-positive winding `ν≪p^{1/5}` at every prime `p≡1 (4)`, ineffective (was `p^{3/10+ε}`). ν=1 is full ET Type II; at most one Type II triple per `Y+Z`.
+`+` PROVED (`notes/z115/MINWIND.md` §§6–8, rel. z114 EISEN and §0 inputs): at every prime `p≡1 (4)` some paired-positive return at O has odd `ν≪p^{1/5}` (§8, ineffective, reviewed by reading; was `≪_ε p^{3/10+ε}`). Based paired-positive ν=1 ⟺ full ET Type II; at most one unordered Type II triple `(X,pY,pZ)` per `Y+Z`.
```

### `WAVES.md:18`

```diff
-`−` BARRIER-SCOPED / METHOD-CX (FRONTIER §6 z115 line): Möbius detector lower bound ⟺ ES(p) (B3); even attainment ⟺ Type II ∨ K4 with K4 ubiquitous; unbased rigidity holds at 4545; bounded-trace surgery and finite menus avoidable; CRT windmill second involution iff the odd component meets a mark, barren at 28921, 51913; one CRT flip joins all negative classes.
+`−` BARRIER-SCOPED / METHOD-CX (`FRONTIER.md` §6 z115, labels there): at large primes `p≡1 (4)` LADIC's summed §12 projector ≥1/2 ⟺ ES(p) (B3). MINWIND §§9–10: bounded-trace local changes by two fail on positive-density prime sets; fixed finite menus of sufficiently large unbased traces can be avoided. At primes `p≡1 (24)` CRTWIND §8 incidence support fails at 28921 and 51913; §13 unrestricted flips bridge negative class pairs, with no conclusion for all mixed chambers.
```

### `WAVES.md:19`

```diff
-`→` ES open. Every route reduces again to forcing one tied mark (B2). Paused.
+`→` ES open. Assessment (three notes above): the tied mark (B2) remains unforced by these methods. Paused.
```

### `FRONTIER.md:1585`

```diff
-* (z115, three Astra lanes with live Opus review, `data/z115/xreview/`; BARRIER-SCOPED / METHOD-CX, no forcing) **ℓ-adic Eisenstein lifts** (`notes/z115/LADIC.md`, PROVED, elementary): at level p the cuspidal Heisenberg lift of (dlog, Ψ/12) exists iff the Merel sum vanishes mod ℓ — a peripheral p-invariant, not loop-local; the group-ring Siegel-period symbol gives exact Type II/ET dictionaries (Hardy-sum pair test with forced cofactor `(u+v)/e`, 1/3 rigidity gap), a lower bound on its Möbius detector is equivalent to ES(p) for large p (B3), and sparse additive modes give o(1). **Minimum winding** (`notes/z115/MINWIND.md`; PROVED rel. z114 EISEN, ET, CFT/Chebotarev, Siegel): ν=1 is full ET Type II; even attainment ⟺ Type II or K4, and K4 representations exist at every tested prime (4545 included), so vacuous; unbased ν=1 ⟺ `p+k=4Cxy, k|(x+y)²` with prime rigidity that 4545 also satisfies; at most one Type II triple per `Y+Z`; bounded-trace surgery and finite unbased menus are avoidable (positive density / every progression, ineffective). Odd ν improves to `≪p^{1/5}` (ineffective, by reading). **CRT windmills** (`notes/z115/CRTWIND.md`, PROVED rel. Gauss reduction; finite data independently replayed): chart-switching CRT windmills and the Rédei-odd Pell carrier `U={2xz=p+D²}` (`|U|=h(−4p)/2−1`, unique fixed point) give a certificate-only second involution iff the odd component meets a mark; barren at 28921, 51913 (coset version 13148689); one CRT sign flip at `n≤p^{1+o(1)}` joins any two negative classes, so component parity only restates that some class carries a mark (B2).
+* (z115, live Opus reviews `data/z115/xreview/`; BARRIER-SCOPED / METHOD-CX, no forcing) **ℓ-adic probe** (`notes/z115/LADIC.md` §§2,8,12–13, PROVED rel. §0 inputs and ET): for primes `p,ℓ` with `ℓ≥5`, `ℓ | p−1`, the mod-ℓ cuspidal Heisenberg lift obstruction for `(L₀(d),−Ψ/12)` (nonzero log) is peripheral (Merel sum). At large primes `p≡1 (4)` the Möbius projector summed over both types at §12's parameters is ≥1/2 iff ES(p) (B3); in §13's expansion even `≤p^{3−η}` modes per cell give `o(1)` for fixed `η>0`. **Minimum winding** (`notes/z115/MINWIND.md` §§1,6–10, PROVED rel. z114 EISEN and §0 inputs): at primes `p≡1 (4)` based paired-positive ν=1 ⟺ full ET Type II; even attainment ⟺ Type II or K4; unbased ν=1 ⟺ `p+k=4Cxy, k|(x+y)²` in positive integers. For each such prime some based paired-positive return has odd `ν≪p^{1/5}` (§8, ineffective, reviewed by reading). For fixed H, all hyperbolic loops of absolute trace ≤H have zero winding on a positive-density set of primes `1 (840)` (§9). In any reduced progression inside `1 (4)`, each fixed finite list of unbased winding-one parameters `N≥N₀` is avoided on a positive-density set of primes (§10, absolute threshold, ineffective, reviewed by reading). EVIDENCE: K4 throughout the primes `p≡1 (4)` ≤10⁸ (one reviewer C sieve, `REVIEW_MINWIND.md` §3.1); composite 4545 has K4 and §6 packet uniqueness but no Type II. **CRT windmills** (`notes/z115/CRTWIND.md` §§7–8,12–13, primes `p≡1 (24)`, PROVED rel. Dirichlet, Gauss reduction and the ideal/form correspondence): `U={2xz=p+D², D odd, 0<D<min(x,z)}` has odd size `h(−4p)/2−1` and one swap-fixed point. A certificate-only second involution of §8's incidence type exists iff the odd-token component meets a mark. Any two distinct negative class pairs modulo inversion admit a bridge at some odd p-unit `n≤p^{1+o(1)}` by one unrestricted CRT flip on `G=1` with coherent reduction and axis exchange (auxiliary p-multiples allowed). CERTIFIED: §8's odd component is barren at 28921 and 51913 (`scripts/z115_crtwind_flow.py` and independent component checks, `REVIEW_CRTWIND.md` §§2–3); separately §12's one-step coset test misses 13148689 but §10's graph succeeds (EVIDENCE, `scripts/z115_crtwind_contacts.py`, §12 path). Assessment: full mixed-chamber reachability is not proved; a reachable mark is still needed (B2).
```

### `OPERATIONS.md:56` (substring; record precision)

```diff
-Seven Codex “Request blocked” events (LADIC ×3, CRTWIND ×2, MINWIND ×2), each announced to the user in a standalone message; each of the first six recovered in the same session after one manual continue prompt;
+Seven Codex “Request blocked” events (LADIC ×3, CRTWIND ×2, MINWIND ×2), each announced to the user in a standalone message per director; the first six recovered in-session after one manual prompt each (the prompt after CRTWIND’s second block requested finalization);
```
