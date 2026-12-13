# z104 export consistency audit (Opus, scoped)

Reviewed: immutable `.pi/side-agents/campaign-z86/z104-export.diff` (sha256 `88c82f9e…b0ea`), base `718b79ee9`.
`git apply -p0 --check` is clean on the base. Sources: `notes/z104/COMPLEMENT.md` (whole note) and `notes/z104/SPLICE.md` §§0–10,
which end at the reviewed R2a checkpoint and contain no R2b text. Also checked: the nine reports in `data/z104/xreview/`, including the
R2C log-power addendum (9c00d52f1). This is a consistency audit only, not a mathematical re-review.

**Verdict: CONSISTENT. No required fixes.** Two optional wording edits follow.

## Checks per changed passage
| passage | source | result |
|---|---|---|
| STATUS header z104; "z86–104" | WAVES entry | OK. STATUS has 237 lines (cap 250); no §1 change, matching STATUS delta "none" in both notes. |
| FRONTIER header "through z104" | — | OK |
| FRONTIER §6 COMPLEMENT: (12) with odd squarefree Q≤(log X)^γ, γ<2log2−1, o(X/log X), Q adaptive | §14 (12)–(13); the sum over Q is in §14.2 | OK. For b<2 the second exponent 2−b+b log(b/2) is positive, and b→2 gives γ<2log2−1≈.386. The label matches the §14 header. "No claim for unrestricted Q" matches §14 ("not a bound for unrestricted Q through log²p"). |
| same: §18 power-sized prepaid factor, §21 non-ratio wide lines, elementary | §18 effort assessment; §21 theorem | OK. §18 actually bounds every max(m,n)≥X^δ; the prepaid g≥p^.01 is a special case, so the wording is accurate. §21: ≪N log^A/J with J≥N^δ is power-sparse. The log-power clause is confirmed by the R2C addendum. |
| same: CERTIFIED gap-four miss at 5569 (two engines); gap eight pays (EVIDENCE) | §6, §7 | OK. Identity 4/5569=1/1413+1/1748666+1/100242 rechecked exactly. |
| FRONTIER §6 SPLICE §10 | §10 theorem, §0 | OK. Inputs (BV, linear/semilinear sieves, GAP11_JLL §4.1 Thm 3a) and quantifiers (≫X/log^{5/2}X, p≡1 (2520), every level 4r−1 has r>1 and gcd(r,(p+11)/12)=1) match. The scope disclaimer matches §0 Scope. |
| WAVES `+` COMPLEMENT §§10,12 | §12 theorem; §0 label | OK. W≤p^.02 has any prescribed root. P is prime with (−Q/P)=1, i.e. split, and K=WP. Not the required root (§12, "Exact residual task"). The label is rel. Dirichlet GRH, unrefereed and not formalized. |
| WAVES `−` §§13–15 | §14 least-nonresidue paragraph; §15 first bullet ("all primes W≤p^.02") | OK. The saving δ=.0861 was recomputed. Density zero among all primes implies density zero among hard primes. "Neither excludes general Type I" matches §15 ("does not preclude…"). |
| WAVES `−` §21 | §21 theorem | OK. The quantifiers (coprime b,c; J≥6 points with 0<F≤10N; central p/3<D<p/2; bX≠cY) match. The ratio-point disclaimer is present. |
| WAVES `+` SPLICE §§1–7 | §7 theorem | OK. The four pairs and prescribed signs have signed integer multiplicities with fixed sign pattern and span Λ. The nonlinear price is unpaid. |
| WAVES SPLICE §5 EVIDENCE at 1201 | §5 table | OK (see O1). The triples (312,9608,46839) and (306,21618,61251) were rechecked exactly. |
| WAVES `−` SPLICE §10 | §10 | OK; it matches the FRONTIER line. |
| WAVES `R` | xreview directory; SPLICE §0 | OK. There are 9 files, and every verdict is "no error"/accept, or has required scope fixes that are applied, per the note §0 lines and the follow-up reports. SPLICE ends at the R2a checkpoint; R2b is absent from the note. |
| OPERATIONS "Owed (z104): none owed for promoted math" | — | OK. Nothing is promoted to STATUS, and both FRONTIER §6 lines cite reviewed sections. |
| WAVES cap | — | 7 lines (cap 12). |

## Optional edits (not required)
* **O1 (WAVES SPLICE line):** "admitting equal-sign donors" is ambiguous, because the original filter −,− is itself equal-sign. In the §5
  table the subtraction repair comes from **mixed** pair signs (1/225), while +,+ differences give 0/198. Suggested wording: "admitting a
  positive-pair-sign donor (mixed −,+) or adding opposite defect signs repairs the χ(xy)=−1-filtered subtraction miss".
* **O2 (WAVES COMPLEMENT `+` line):** it cites §§10,12 and then says "separate from the prime-displacement theorem", which is §10 itself.
  Suggested wording: "(§12, with §10's analytic inputs)".

## Not checked
I did not re-review the mathematics of any proof and ran no note replay scripts (only the three exact fraction identities above). I did not
check SPLICE R2b, which is excluded by design, or any section of either note beyond what the changed master text quotes.
