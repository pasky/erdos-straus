# Cross-lab hostile review R3b (Claude Opus): z103 `notes/z103/FOURIER.md` §§16–17 and edits, 59d65a0f6..4251130bf

**Reviewer:** Claude Opus 5.5. This is an audit only; I originated nothing new.

**Assigned diff:** `git diff 59d65a0f6 4251130bf`. It covers:
- §0;
- the §14 detector wording;
- the §15 provenance sentence;
- the new §§16–17;
- `scripts/z103_fourier_parity.py` and `parity.txt`.

**Limits:** STOP was absent at the start and the end. Only bounded throwaway checks were run, in `/tmp/z103e`.

## 0. Verdict

**ACCEPT. No mathematical error. No required fixes; two optional clarity items.**

**Correction to my own R3a optional item O1.** I claimed that `N^<≢0` is equivalent to infeasibility of the proper system. The (⇐)
direction is **false**: the proper tests presuppose a miss of the *whole* box, so infeasibility can come from a full-box hit with no
strict hit. The note's new §14 wording is the correct statement: equivalence with opposite columns inside a proper block, *not* with
joint proper feasibility. Its 8089/59 counterexample checks out: the replay row shows no strict hit, and §2 shows leakage
infeasibility. The R3a provenance sentence in §15 is accurate.

**Replay.** `scripts/z103_fourier_parity.py` reproduces the updated `parity.txt` byte-identically.

| item | verdict | independent check |
|---|---|---|
| §16 coupling: `D\|K`, at most two useful levels `a=−p`, `b=−1/p` mod 4D, collision modulus `≤u+v≤D+1`, `ab=1+4cD` | correct | re-derived |
| equal sign at both levels via §4 labels (also q=2 via mod 8) | correct | 0 sign mismatches in brute force |
| Vieta descent: `u²+v²−Auv=h`, `A=4mh−2δ≥2`; larger root; `v′∈[0,u)`; terminal `u=1,h=1`; `a=b=v+δu` | correct | `v>Au/2≥h` holds because `A≥4h−2≥2h` (worth one more clause, O1) |
| δ=−1 impossible (`w_i≡i mod 4`); δ=1 gives `a≡−1 mod 4m`, `a−1\|uv`, `(p+1)/(a−1)≡3 (4)` | correct | recurrences checked by hand |
| (11) and its "iff `(p+1)/2` has a prime factor 3 mod 4" | correct | **brute force over all 159 primes `p≡1 (4)` below 2200, every `D≤p+1`, every coprime split: 0 violations of (11), 0 iff failures** |
| converse construction `D=(p+1)/r`, `a=b=D+1` self-inverse, cofactors `(r+1)/4`, `(p+r)/4`, strictness for hard p (`3∤p+1`) | correct | re-derived |
| §17 `ℓ(R)=M₀`, `N_A=M₀+ℓ(R_X)`, `N_I=M₀+ℓ(R_Y)`; (12) ⇒ `N_A+N_I=M₀` | correct | re-derived (ℓ kills `(1+S)B`; lifted marginals keep ℓ, odd fibres) |
| cokernel of `1+S` = one bit per doubling orbit; axes argument; ≥3 hits, ≥1 at each level; minimal-product exclusion | correct | |
| B=0 size barrier: complementary rows/columns ⇒ `\|supp R\|≥max(\|X\|,\|Y\|)`; `\|supp R\|≤τ(D²)−1` | correct | see O2 on scope |
| sharp Frobenius minimum `Σα+Σβ+Σ(2d_if_j/l_ij)γ_ij` | correct | **exhaustive search over all symmetric tables** for X×Y = Z/3×Z/7, Z/7×Z/3, Z/5×Z/5, Z/9×Z/3, Z/7×Z/5, Z/11×Z/3, Z/3×Z/3, Z/5×Z/3. These include orbits where squaring reaches the inverse (2^k≡−1). The exact minimum support with given marginal orbit bits under (12) equals the formula in every realizable pattern (0 mismatches) |
| adverse check at 2521 and 3361 (off-line; common D; inverse levels; usable I products) | correct | **independent hit lists with products** (A via a t-loop; I via a t-loop to 40000, covering the R3a lists). Every D, a, b and usable list matches; D=58 is the only input with hits at both levels (58 at 31 and 29 at 15), i.e. 2 < 3 hits |
| §0 Result clause and Review line | accurate | |

## 1. §16 details

**Coupling.**
* `D|K_A ⟺ t≡−p (mod 4D)` and `D|K_I ⟺ t≡−p⁻¹ (mod 4D)`. Both least residues are ≡3 (mod 4).
* A collision `u≡±v (t)` with `u<v` forces `t≤v±u≤uv+1≤D+1`. So each chart has at most one useful level, namely its least residue.

**Signs.**
* By §4, each prime `q|D` has `(q/a)=(q/b)=(q/p)`.
* Hence the coincidence sign `ε=(u/t)(v/t)` is the same at both levels: `t≡3 (4)` gives `(−1/t)=−1`.
* I found no hidden assumption here, provided both levels are rows at which every prime of D divides K. They are, by `D|K`.

**Descent.**
* `m=(ab−1)/(4uv)∈ℤ_{≥1}` and `h=(v+δu)²/(ab)∈ℤ_{≥1}`, from `a,b|v+δu`.
* The quadratic is negative at `v=u` because `A≥2` and `h≥1`, so `v` is the larger root.
* `v′=(u²−h)/v` with `v>h` gives `v′≥0`, and coprimality descends.
* The endpoint forces `h=1`, hence `ab=(v+δu)²`, hence `a=b=v+δu`.

All the mod-4 and mod-4m congruences check.

## 2. §17 details

**Quantifiers and filters.**
* Same mask on both levels.
* P-coordinates equalized at each level.
* Negative label only.
* Products strict at both levels.
* Off the p+1 line, so no assignment sits at (1,1).

**Logic of the trigger.** (12) is a *hypothesis* whose consequence is a hit. The note does not claim (12) is forced. Its "price"
statements are necessary conditions for this route to beat the separate one-chart Frobenius tests. ✔

**Three-hit argument.**
* Restricting (12) to the axes shows that every nonzero marginal orbit bit needs an axis entry, i.e. an actual hit at the *other*
  level.
* When neither one-chart test already holds, both bit sets are nonempty.
* With `M₀=1` their total is odd, so the total is at least 3.

✔

**Minimal-product clause.** "Minimal" is defined as: no hit on a proper divisor at these levels. With the Sylow fibres fixed, two
distinct hits of one product at one level share the unique candidate fixed class (§11), and cancelling gives a smaller hit. ✔

## 3. Optional items

* **O1.** In §16, add "since `A≥4h−2≥2h`" after `v>Au/2≥h`.
* **O2.** The B=0 size barrier uses `|X|≥a/3` and `|Y|≥b/3`, valid at prime levels, together with `max(a,b)>2√D`. Say explicitly that
  the level attaining `max(a,b)` must be prime, or treat composite levels via `|X|≥φ(a)/2^{ω(a)}`. As written, "for prime levels"
  qualifies the bound, but the conclusion "for all sufficiently large D" reads as unconditional.

## 4. Scope

* §16 recovers the classical `p+1` (u=1) subfamily; it is not new coverage, as the note says.
* §17 is a scoped barrier for common-alphabet mixed cancellation. It is not a statement about different private alphabets.
* The adverse checks use the complete strict lists.
* No claim reaches 8/p, composite n, or a fixed-p proof.
* Triage METHOD-CX and STATUS delta none: agree.

## Appendix (throwaway, `/tmp/z103e`, not committed)

- **`indep.py`:**
  - (11) brute force over primes `p≡1 (4)` below 2200 and all `D≤p+1`;
  - independent strict A/I hit lists with products at 2521 and 3361;
  - the reciprocal-level table.
- **`orbits.py`:** exhaustive minimum-support search for (12) on eight small odd group pairs, compared with the §17 formula.

All ran in a few seconds.
