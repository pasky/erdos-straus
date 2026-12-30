# Hostile export audit of z134 — Claude Opus 5.5

Object: master export `4ae348847` (diff `2585d112f..4ae348847` of `STATUS.md`, `WAVES.md`, `FRONTIER.md`, `OPERATIONS.md`), against `notes/z134/*.md` at that pin. Author of the export: Astra (director). Reviewer: Claude Opus (other lab). Internal review only, not a referee report.

## Verdict: **ACCEPT-WITH-MINOR-FIXES**

No serious problem. Nothing is claimed as a proof of ES, no STATUS §1 row changes, and every changed FRONTIER/WAVES claim I checked has a source in the cited note with a matching label. ES remains open. The fixes below are about scope and pointers. None touches a deduction.

## Checked claims (source sections read at the pin)

| export claim | source | finding |
|---|---|---|
| FRONTIER §7 VEER: at `p≡1 (8)`, `R≡3 (4)`, X/Y rows, `ω(R)` funded cuts on a root path with (2)–(3) give payment covering the terminal debt; PROVED elementary | VEER §0, §§1–2 (Theorem: “s funded cuts suffice”, `s=ω(R)`) | supported; the label matches |
| WAVES VEER “§§1–6 … a miss bounds the number of root ratios fitting the joint valuation budget” | VEER §0 further result, §6 | supported |
| FRONTIER §7 COMPANION: `V=4t²<k<p`, `k≡3 (4)`, `k∣p−V`, `4V(k−V)∣(p+k)²` gives a Type I solution retaining the whole `p+V`, including on §5 examples that miss both original targets | COMPANION §1 (2), §5, §6 “primitive representation” | supported, **but** the retention needs §6 (fix 1) |
| FRONTIER §6 OPPOSITE iff criterion (`m≤p^(1/5−ε)`, x in `(p/4,3p/4]`, D∣x, divisor of m `≡−1 mod 4V`) | OPPOSITE §0, §1 (hard classes mod 840) | supported |
| FRONTIER §6/WAVES OPPOSITE: `k=nD−1` can pay despite the full sign veto | OPPOSITE §4 | true only on **constructed** primes chosen last (fix 2) |
| FRONTIER §6 COMPANION §§6–7: exact detection off `O(P^.51)` primes `p≡1 (4)` per dyad for `m,V≤P^δ`; positive proportion of `p≡1 (840)` with no whole-shift retention | COMPANION §0 extension, §6 (9), §7 (limiting law, empty with probability in (0,1)) | supported; “retained this way” actually means “in **any** ES solution’s lcm”, which is the stronger, correct reading (optional wording) |
| FRONTIER §6 CLASP: outside `O(X^.998)` primes per dyad among `p≡1 (4)`, all primitive `hp+v`, `hv≤X^.001`; prime `>X^(5/12)` / lcm divisor `>X^.95` forces (2), NF1 for `h,v≡1 (4)`; balanced traps CONDITIONAL on quantitative bivariate Schinzel | CLASP §0, §§1–4 | supported; WAVES' CERTIFIED §5 control (two engines) matches §0 |
| FRONTIER §6 STITCH: same debt c, HUB ranges, `d₁≠d₂`, `(Vᵢ,c)=1`; loss `≥p^{.03−o(1)}` of the joint lcm in any paid lcm | STITCH §0, §3 (`≤p^{1.82+o(1)}` vs `≥p^{1.85−o(1)}`) | supported; HOLD → director repair → Opus B ACCEPT-WITH-FIXES is disclosed correctly in WAVES R and OPERATIONS |
| FRONTIER §§6–7 FIBRE: two whole moves at unrestricted minima on all but `o(1)` of the actual incidence, CONDITIONAL on donor, terminal bank and BACKBANK inputs; §6 thinness | FIBRE §0, §6 | supported (minor: §6 is a post-review edit, fix 5) |
| FRONTIER §§6–7 ANCHOR: Theorem A `N^{1−o(1)}` (PROVED rel. tag hypothesis); closed component miss (GRH; tag claim CONDITIONAL on FUSE); §7 CONDITIONAL | ANCHOR §0 | supported (fix 4 on §7 audit status) |
| FRONTIER §7 DILATION §§4–5; WAVES §§2–3 count `Y exp(−J log J+O(J))`, cap `2Y exp(.001J)` | DILATION §0, §2 (`U=exp(.001J)`), §4 | supported |
| FRONTIER §6 LOW, PLAIN (`FF′=1+4pd`, `≤T^(1/7)` carries, `0` or `2^b`), TURN | §0 of each; TURN §5 Theorem | supported; TURN needs its density scope (fix 3) |
| STATUS header and campaign line (“no status change”) | — | consistent; STATUS is exactly 250 lines (at cap) |
| WAVES counts: 11 notes = 10 Astra lanes + director COMPANION; 15 Opus reports | `ls notes/z134`, `ls data/z134/xreview` | correct |
| OPERATIONS pause block, recovery notes, quota line | — | consistent with WAVES; nothing is claimed beyond local work |

## Required fixes (minor)

1. **FRONTIER §7, VEER/COMPANION bullet:** cite `COMPANION.md` **§§1,6** rather than §1 alone. §1 gives the whole-lcm retention only when `(a,b)=1`; §6's primitive choice `E=Fb²`, `x=Fab`, `(a,b)=1` (with F not necessarily squarefree) supplies it in general. Also state “p prime `≡1 (4)`”, since the bullet's lead sentence is at `p≡1 (8)`.
2. **FRONTIER §6 OPPOSITE sentence (“Moving to `k=nD−1` can pay despite the joint sign veto”) and WAVES z134 line 3 (“`c=−1` can pay … despite an all-factor sign veto”):** add “at constructed hard primes (p chosen last, OPPOSITE §4)”.
3. **FRONTIER §6 TURN:** scope it as “at a positive lower relative density of primes `1 mod 840`” (TURN §5 Theorem). As written, “need not” is true but leaves the scope unstated.
4. **FRONTIER §7, ANCHOR sentence on §7:** add that its β-order extension of FUSE §§3–5 is **not fully audited** (ANCHOR §0 label).
5. **FRONTIER §6 FIBRE §6:** add that the §6 thinness proof is a post-review edit and has not been re-audited (FIBRE §0 Review). Narrow “planted inputs need not pay the two stated bank targets” to “… from products of the displayed bank primes” (FIBRE §6 disclaims other factors of F).
6. *(optional)* **WAVES line 6, “incompatible two-shift retention”:** replace with “two same-debt HUB shifts cannot both be fully retained (loss `≥p^{.03−o(1)}`)”. As written it reads stronger than STITCH §3.
7. *(optional)* **FRONTIER §6 CLASP:** mention the unconditional `O(Y^1.996)` bad-pair bound (CLASP §3), so the Schinzel condition is visibly attached only to the existence of traps.

## Scope and nonchecks

This audit used git show/diff and reading only. I did no computation, replays, re-proofs or audits of imported inputs (GRH, Hughes, Hecke, Schinzel, Dickson, PINCH, FUSE, CHARGE, BACKBANK) and did not read the specialist review reports, apart from the header of STITCH Opus B. VEER, COMPANION, OPPOSITE, CLASP, STITCH and FIBRE were read at §0 and the cited sections. LOW, PLAIN, TURN, DILATION and ANCHOR were read at §0 plus targeted greps. Unchanged FRONTIER sections and the rest of STATUS were not audited. I ignored the “Export review pending” placeholder as instructed. No priority check.
