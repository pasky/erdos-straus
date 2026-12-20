# REVIEW_LADIC — cross-lab live hostile review of LADIC (z115)

Reviewer: RLADIC (Claude Opus 5.5). Author: LADIC (GPT Astra), branch `side-agent/z115-ladic`, worktree `…-agent-worktree-0018`.
Base `31fba10c0`. Critiques in full: `D/LADIC.review` (D = `.pi/side-agents/campaign-z115`). Replays: `D/RLADIC-scratch/`.
Status: IN PROGRESS.

## 1. Pins reviewed
| UTC | SHA | content | verdict |
|---|---|---|---|
| 23:48 | `4fff055df84599ee2cf03fad4e4e38ec3d4d6de1` | notes §§0–4 (affine symbol (1), Heisenberg/Merel compact-lift criterion, Fricke coefficient (4)), `scripts/z115_ladic_symbols.py`, `data/z115/ladic/symbols.txt` | ACCEPT-WITH-FIXES (§6.1) |

## 2. Live critiques (summary)
* #1 23:31 — Heisenberg lift: H²(Γ₀(p)/±;F_ℓ)=0 for ℓ≥5 (free product) ⇒ non-cuspidal lift always exists, ambiguous by H¹;
  only the cocycle (determinant) term is canonical; Z is homological on ker(dlog,Ψ) cover; class-2 finite quotient ⇒
  EISEN Thm 7.1 realisability (cannot obstruct ν=1); Merel identification must be sourced/normalised.
* #2 23:35 — group-ring lift C is Shapiro-homological on ±Γ₁(p) (Stevens/Busuioc–Sharifi Eisenstein class); additive
  real functionals on Θ from it are only the ψ=1 part ⇒ X₀(p) pullback ⇒ §13 cap; selector splits need a random null.
* #3 — record/zero-slack characterisation is `notes/z110/FREE.md` Records (priority); "≤1 interior zero slack" is B2 verbatim;
  normalisation of C replayed (twisted triangle/inversion exact at 13,17,29).
* #4 — pin 1 audit (below); hostile notes on the P_A(t) mod-p trace plan (weighted count, degree ≫ p, linear relations
  cannot localise record zeros).

## 3. Independent replays (RLADIC engine: pure Python/sympy, `D/RLADIC-scratch/`)
| claim | script | result |
|---|---|---|
| board collision pairs (26881: 114/21237; 15121: 1375/602) χ, HJ, A¹² | `hj.py` | reproduced |
| parity law Ψ/gcd(12,p−1) odd ⇔ χ=−1, p≡1 (8) | `eis.py` | 0 mismatches at 17,41,73,89,97,113 (all A) |
| Merel-degenerate pairs p<4000 | `merel.py` | 73 pairs incl. board 23/23 subset |
| R ≡ −4M/3 mod ℓ | `rcheck.py` | 291/291 pairs, p<1500 |
| records of Aj mod p = HJ length (FREE §1) | `rec.py` | all A at 17,41,101,409,1009 |
| twisted relations of (1) | `gring.py` | exact over ℚ[G], all x at 13,17,29 |
| §1 crossed hom via independent Schreier evaluator | `crossed.py` | 0/40 random-product failures at 13,17,29; generators recovered |
| §3 formula (4) | `coef4.py` | 0 mismatches, all (A,j), p=13,17,29,41 |
| §4 board pairs (a,b,Z) | `heis.py` | (5,4,1)/(5,4,5) at 15121; (4,4,2)/(4,4,0) at 26881 |
| pinned script | `pin1/s.py` in repo layout | REPLAY-OK (5.5 s) |

## 4. Reviewer lemmas [RLADIC, unverified by author]
(see D/LADIC.review R1.1–R1.3, R2.2–R2.3)

## 5. Verdict
Pending (final). Running: pin 1 ACCEPT-WITH-FIXES; Triage NULL agreed; no CLAIMED item.

## 6. Pin reviews
### 6.1 Pin 1 — `4fff055df`
**Claims.** (§1) C_x of (1) extends to a crossed hom Γ₀(p)→ℤ[1/6p][G] with C(T)=0 (presentation via Schreier, relations (2));
(§2) for ℓ≥5, ℓ|p−1, H=(L₀,−Ψ/12,Z) is a Heisenberg lift; its central value at the cusp γ(1)=L^p is forced =R/2=−2M/3, so a
cuspidal lift exists iff the Merel sum M≡0 (ℓ); (§3) exact formula (4) for every coefficient of C(Wγ(A)W⁻¹), slack N_A(j)≥0,
contacts = records; (§4) board-pair splits, controls. Labels PROVED / EVIDENCE.
**Audit.** All replays above independent (own word/Schreier evaluator, own Dedekind sums). §2 argument read and correct
(ℓ≥5 needed for the ×3 and ×2 divisions and to kill elliptic images). §3 final summation read; carry lemma accepted on
exhaustive numerics at 4+8 primes and structure.
**Scope findings.** (4) is an exact dictionary: zero-slack set = record set of FREE §1, so the five-slice B2 target is
unchanged ("χ(A)=−1 with ≤1 interior contact"). Board-pair splits are selector data (one extra F_ℓ coordinate splits a pair
w.p. ≈1−1/ℓ generically; 22/24 at ℓ=5,7 and 256/339 long/long controls are consistent with that). The group-ring
cocycle is linear on the ±Γ₁(p) cover (Shapiro) and its additive real shadows on Θ are only augmentation (author agrees,
§1). Nothing here forces a short loop; author's Triage NULL is right.
**Fixes.** F1 dictionary wording; F2 priority caution (Stevens, Sczech, Busuioc/Sharifi, Fukaya–Kato); F3 keep Merel as
cited-via-Lecouturier; F4 note cover-additivity. **Verdict: ACCEPT-WITH-FIXES.**
