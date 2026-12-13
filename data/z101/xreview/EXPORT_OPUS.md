# z101 export consistency review (Claude Opus)

**Scope.** This review covers the following diff, read against its sources at `7a0a4ecc6`, and nothing else:

```
git diff ca3e86cff 7a0a4ecc6 -- FRONTIER.md WAVES.md OPERATIONS.md STATUS.md
```

The sources are:
- `notes/z101/NONSCALAR.md` and `notes/z101/OBSTRUCTION.md`;
- the four Opus reviews in `data/z101/xreview/`;
- the label-fix commits `4735c9d81` (OBSTRUCTION) and `3e0a9f114` (NONSCALAR).

**What was not done.** I did not re-prove or replay anything; the computations were audited earlier. STOP was absent at the start and the end.

## Verdict

**ACCEPT-WITH-FIXES.**
- I found no factual error, no wrong label in a master file, and no broken link.
- The gate is respected:
  - STATUS changes only the wave header;
  - the z101 WAVES entry has 7 lines;
  - FRONTIER edits are in place and tagged (z101).
- Two consistency fixes are required, both in the **note**, plus some recommended additions to the masters.

## 1. Necessity versus the conditional variable-metric power cut (main check)

The masters keep the two kinds of statement apart.

**(a) Actual necessity.** This is in WAVES line 1 and in FRONTIER §4 item 18 ("Test variable metrics too…"):
- every nonscalar Gram-LLL / `U` power cut of the z81 §2 shape needs, at each cut scalar prime `ℓ>C` with `ℓ≡1 (4)` and each
  `r∈C⁺`, a nonscalar solution of `a²+b²+r(c²+d²)=jℓ` with `j≤√(8r)`;
- it is labelled PROVED rel. z84 §§4.1, 9 and z83 `BCM_TS_LDIV` §7.1;
- this matches NONSCALAR §7 "Class-wide necessary test" verbatim in substance;
- "such ℓ" and "of this shape" inherit the correct antecedent in item 18.

**(b) Conditional construction.** This is WAVES line 3:
- "CONDITIONAL on extended stage interfaces … in a different power cut … Gram-LLL for right-stable quaternion lattices at scalar
  determinant coprime to `2αβ`. Not general rank-four LLL";
- this matches NONSCALAR §§0, 14 and 19 and the R3 table (§6);
- no master text says or implies that this cut is a `U`-model, or that meeting the necessary test supplies `U`.

No conflation found.

**Recommended (R-a).** FRONTIER now records the necessity (item 18) and the obstruction to fixed or ordinary type lists (§6, the z84 line).
It does **not** record that the variable-type escape exists **conditionally** (§§14–19). Add one clause, either at the end of the
item 18 sentence or in the §6 z101 line:

> "(z101 `NONSCALAR` §§14–19, CONDITIONAL on extended stage interfaces) a variable-type inventory `(−α,−β)`, `α,β∈C⁺`, passes this Gram-LLL
> test for right-stable lattices; not general LLL or `U`."

Without it, a FRONTIER-only reader may take "a repair must work with variable types" as an open or impossible direction.

**Recommended (R-b).** In the FRONTIER §6 z101 line, "any finite list of ordinary quaternion types leaves a further rigid type" is
correct. The note also proves that all ordinary types, with each stage finite, leave some nonstandard `r∈C` rigid. Adding this would
match the note's Triage.
- *Optional:* make the same refinement in the FRONTIER §3 z84 barrier entry, which still states only the four-square form. It is not
  required by the gate.

## 2. Label consistency between notes and masters

**Required (F1, note-side).** NONSCALAR §0, "Round 2 power cut", reads
"PROVED (rel. enlarged interfaces, not independently established in this generality …)". §14 calls those extensions "hypotheses", and
WAVES correctly labels the result **CONDITIONAL**. Under AGENTS §3 labels, a statement relative to unestablished internal extensions is
CONDITIONAL. Relabel the §0 line and the §§14 and 18 headers "CONDITIONAL on the listed extended interfaces". The master is already
right.

**Required (F2, note-side, same root cause).** The §§2–6 Hamilton queue is "PROVED rel. classical inputs and the extended interfaces"
(review 1, §8, R2-rank uses). It should also read CONDITIONAL on those named extensions.
- WAVES line 2 only says "additionally assumes extensions of earlier interfaces (§0)". That is consistent, but it carries no label;
  harmless.

Other labels checked:

| claim | label | consistent? |
|---|---|---|
| §7 (Hamilton-only scalar spheres leave `(−1,−3)` rigid) | PROVED rel. pole inventory and Brauer kernels | yes; this is independent of §§2–6, as the note now says |
| §§10–13 | PROVED rel. chart/classical inputs | yes |
| §§10–13 scope: `IOpen+¬ES(P)` ring, every ordinary r, nested line queries at the fixed modulus `1+(6T)²`, no Bézout, no `U`/`IE₁` separation | matches §§11–13 | yes |
| WAVES OBSTRUCTION §2 | EVIDENCE | conservative (exact hits) but acceptable |
| WAVES OBSTRUCTION §3 | PROVED rel. PNT, Mertens, Weil, with GRH only for the prime-interval test | matches the note |
| WAVES OBSTRUCTION §§5–7 | EVIDENCE with exact count, Python certificates, Opus replay, independent recount through `2^20` | matches 4735c9d81 (`2^24`/`2^27` author-code only) |

**Recommended (R-c).** Add "asymptotic in p, no explicit onset" to the WAVES OBSTRUCTION §3 clause. The note carries this, but the
master does not.

**Optional.** In WAVES line 2, "a separate `IOpen` countermodel" reads better as "a separate `IOpen` ring with `¬ES(P)`".

## 3. Gate, links, other files

* **STATUS.** Only the header moves to z101. All z101 notes have STATUS delta none, and triage is METHOD-CX or NULL. The z84
  four-square necessity row in STATUS §§1E/2 remains true; the refinement is checklist material (FRONTIER), so no STATUS change is
  required.
* **WAVES.**
  - The entry has 7 lines, under the cap.
  - `R` cites the four review files and this file. Their paths exist at `7a0a4ecc6`.
  - "Extended tower interfaces not replayed" is accurate.
  - "No transfer from nearby q to the fixed p" and "Not a density claim or counterexample" are correct qualifiers.
* **FRONTIER.** The header now reads z101. The item 18 insertion and the §6 merge into the z84 line are by root cause. The paths
  `notes/z101/NONSCALAR.md` §7 and `notes/z83/BCM_TS_LDIV` §7.1 resolve.
* **OPERATIONS.** "Owed (z101): none owed for promoted math" is correct: all z101 lanes (Astra) have cross-lab Opus reviews, and the
  conditional items carry their conditions. The rest of the paragraph is unchanged history.
* **No overclaims found.** There is no ES-in-ℕ, `IE₁`, `U`-model or unprovability claim, and no pooling of distinct restricted models.
  WAVES `→` says this explicitly.
