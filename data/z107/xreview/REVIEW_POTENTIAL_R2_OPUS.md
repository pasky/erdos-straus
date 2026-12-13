# Cross-lab hostile review R2 (Claude Opus): z107 `notes/z107/POTENTIAL.md` §§3–5 and fixes, 03f9e83ef..f36f7b496

**Reviewer:** Claude Opus 5.5. This is an audit only; I originated nothing new.

**Range:** two commits.
- `5ae132c49`: the fixes requested in R1.
- `f36f7b496`: §§3–5, `scripts/z107_potential_shift.py`, `scripts/z107_potential_single.cpp`, `data/z107/potential/{shift,single}.txt`.

**Limits:** STOP was absent at the start and the end. I ran no large optional scans, only author replays under limits and small
independent spot checks.

## 0. Verdict

**ACCEPT. No mathematical error; no required fixes.**

**R1 fixes are applied and accurate:**
- the z99/z102 sources are pinned to `bc95f0818`, and both paths resolve;
- §0 says "of the maximal bank";
- the CERTIFIED label and the §2 paragraph state the coverage correctly: all ten replayed, seven independently enumerated, and the
  timed-out cost-2 check noted as unused.

**Author replays.** All three are byte-identical under the stated limits: `bank.txt`, `shift.txt` (17 primes) and `single.txt`
(39,391 hard primes through 2·10⁷).

| item | verdict | check |
|---|---|---|
| §3 normalization `v=ga`, `w=gb`: a, b odd, `ν₂(a+b)=ν₂(g)`, `ab\|pu` | correct | re-derived from `gab(2u−p)=pu(a+b)` (2u−p odd) |
| jump (J) | correct | **SymPy identity** from the donor equation |
| payment criterion (P): `4\|g`, `a\|p`, `b\|u`; output `(v/2, u(a+b)/(2b), p(a+b)/(4a))`; debt product `ab/((a,p)(b,u))` | correct | re-derived via coprimality and `ν₂(a+b)=ν₂(g)≥2` |
| §4 mod-4 classification: five singly marked sorted residue rows, and the six others with mark counts 2,0,0,2,0,2 | correct | **brute force over all residues mod 4** reproduces the list exactly |
| table rows satisfy (6) `agz=ph(a+b)` with the listed z values; 4\|g; a, b odd coprime | correct | **SymPy** checks (6) and z for all five rows with `p=kXY−X−Y`; 4\|g by hand per row (and asserted in the script) |
| converse case analysis (a=1 or p; p dividing b, h or neither; `p²` never divides a 2/p denominator) | correct | re-derived; the a=1, p\|h case correctly uses `2bH−1>b+1` to force `p\|2bH−1` |
| bijection: oriented paying donors ↔ singly marked words up to `X↔Y` | correct | author cross-check at 17 primes (equal counts and image set, so injective). **Independent spot check:** at 73, 2521, 3361 and 59929, paying oriented donors from my own SymPy enumeration of 2/p triples equal a brute-force count of singly marked words (3, 2, 4, 6), matching `shift.txt` |
| double payments (middle, endpoint and A/B marks) | correct | **SymPy identities**; distinctness at (0,0,3), (3,0,3), (3,3,3) re-derived (X=Y would need X\|p) |
| word enumeration completeness (`k=1` via `(X−1)(Y−1)=p+1`; for k≥2 the smallest letter is ≤`(3p+2)^{1/3}`; `(kX−1)(kY−1)=kp+1`) | correct | |
| `single.cpp` ray sieve: rays fix (k,u) and v mod 24, keep `p≡1 (24)` and mark count; any survivor gets exhaustive word search | correct | logic read; every ray point is a genuine positive word, and v≡ const mod 24 preserves the marks |
| no-extrapolation remark (finite rays fail on `p≡1` modulo all periods, by evaluation at 1) | correct, standard | |

## 1. Implications for ES and scope

* **§5 Decision.** Single marks give the (J) exits; double marks give the two-solution exits. By `DEDEKIND_ES.md` Thm 4.5, the union is
  the old marked-word menu, including the boundary. So the dyadic jump re-expresses known supply and provides no new forcing. The
  note says exactly this, and does not claim ES or a supply theorem.
* **Single-mark screen through 2·10⁷.** This is correctly EVIDENCE. Every such prime is already known to satisfy ES, so it is a
  falsifier search for "some hard prime has no single mark", not support for a proof.
* **Old screens.** F1–F4 and B1–6 are unchanged and still apply. The 4-specific marks and the increasing parameter are as in F1/F2.
  No numerator-8, composite or (★) claim is made.
* **Triage.** METHOD-CX, STATUS delta none: agree.

## 2. Optional

* **§5 and §0 provenance.** "EVIDENCE, one author" for `shift.txt` can now add: "bijection counts independently spot-checked at
  73, 2521, 3361, 59929 (Opus R2)". `single.txt` remains single-engine; its sieve was replayed by me, not reimplemented.
* **§4.** One sentence noting that `4|g` in each table row comes from the indicated mod-4 residues would save readers the per-row
  check.

## Appendix (throwaway, `/tmp/z107q`)

- **`chk.py`:**
  - SymPy for (J), (6) and z per row, and the three double-payment identities;
  - brute-force mod-4 table;
  - independent bijection spot check (reusing my R1 SymPy enumerator, not the z93 C++ engine).

  Ran in 16 s.
- **Author replays:** run under `ulimit -v 1800000` and the stated timeouts.
