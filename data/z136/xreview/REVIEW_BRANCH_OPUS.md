# Hostile cross-lab review — z136 BRANCH (Astra) at 6832dccd9

Reviewer: Claude Opus (side agent z136-rbranch). Object: `git show 6832dccd9:notes/z136/BRANCH.md`, `scripts/z136_branch.py`
(no data files in the diff for this lane). Master-file edits in fe0055107..6832dccd9 were **not** reviewed.

**Verdict: ACCEPT-WITH-FIXES** (all fixes are presentation and small proof gaps; no mathematical error found).
**Triage:** agree BARRIER-SCOPED / METHOD-CX, STATUS delta none. §4 has the same root cause as the
POINTWISE_SIZE Thm C fixed-menu χ-sign obstruction: merge into that FRONTIER §6 line rather than adding a new one.
§5 is a one-donor finite cut (DATA/METHOD-CX level). No CLAIMED proof or disproof of ES; none is asserted.

## 1. What was checked and how

| item | method | result |
|---|---|---|
| §1 classification: every non-scaled solution of 4/p² is (1), valuations (2,1,0) | hand (Jacobi at C: primes of T give +1 since `C≡−p² mod q`, `C≡3 (4)`, `C≡7 (8)` if T even; `(UV/C)=(−1/C)=−1`, so `v_p(UV)=1`) + brute force: all solutions of 4/p² by smallest denominator vs the (1)-enumeration (bounded by `min(C,F)≤2p^{3/2}`) at p=17,41,73,89,97,113 | sets equal (23,42,67,76,65,69 donors) |
| (2), (3) | hand: `r=(b+pc)/a`, `F=(a+p²c)/b`, `c=(a+pb)/C`; `χ(TZ)=χ(T)=χ(C)=(p/C)=−1` | correct |
| (2) identities, `rCF=C+pF+2p²+p³r`, (4), `R b=c+ar²`, `N=Ar`, `4Dbc−pr=1`, `(r,Dbc)=1`, the one-pivot triple `Z/r, pAr, rT` sums to 4/p | exact replay on (8,207,145,960) and (17,4,91,23366) at 2521 | all hold; `(C,r,F,R,B)=(3599,45719,4451879,80781719,290728947239)` confirmed |
| §2 as WEDGE input | specialization `(e,f,t)=(c,a,b)` in WEDGE (1): `N=Dcar=Ar`, `Rb=c+ar²`, `u=4Dcb−pr=1`; (2) becomes `4ab|p²−1` | consistent; "u=1 is the ab exit" correct |
| §3 Proposition, all six binary grades | hand, each case: (0,1,0)→`4(D−d)ab=p²−1`; (1,0,1)→`4bc(pd−D)=p²−1`, `d=(p+r)/(4bc)`; (0,1,1)→`4ab|p−1`; (0,0,1)→`4(D−d)bc=(p−1)r`, r odd coprime to bc ⇒ `4bc|p−1`; (1,j,0)→`a|p^{1+j}−1`, `c|p^{2−j}−1` ⇒ `ac|p²−1`, and a χ-negative prime of `p²−1` must divide p+1 and be 3 mod 4; ★ identity expanded | correct, list exhaustive |
| 2521 dual-exit example | exact: `P₂=1588860`, `P₂ mod 68=40`, `364|P₂`, `d=11`, `4/p=1/4004+1/(17·91·11p)+1/748` | correct |
| WEDGE u\|v ⇒ funded pair | WEDGE (4) with a=1: `h+hb=h+pt+e=4Bhet`, `h=fu²`, `ht=fu²t | (4ftu)² | (p²−1)²`; symmetric case `4ftu²|C+1`, `ab|T` ⇒ `4ab|p²−1` | correct (BILATERAL `k/T` mapping not re-derived) |
| "mere pivots never pay" inequality | hand: `b<(r−1)pc` for r≥3 ⇒ `a<pc` ⇒ `4Dabc−p(a+b+c)=(p−1)(pc−a)>0` | inequality correct; HSUPPLY §7 (9) itself not reopened |
| §4 theorem | line by line by hand (below) | correct modulo fixes F1–F3 |
| §4 sign lemma and (6) | numeric falsifier: all 906 ES solutions at the 30 primes p≡1 (8), p<3400 with p+1 free of primes 3 mod 4 | 0 equal-grade pairs with χ≠−1; every pair with product dividing `(p²−1)²` is mixed-grade, both letters χ-positive, third letter χ(m)=−1 — exactly (6) |
| §5 finite cut at 2521 | author script replayed (1.5 s, exit 0); **independent re-implementation** (sympy divisors; payments via `δ|h², δ≡−h mod g`, a different parametrization; own veto, ray and card code; grades e=(0,1,2)) | 198 donors, 9 payments, 0 card hits, 0 ray hits, 17 dyadic slot matches, 0 unvetoed; source bases v2 = (6,9,9), payment p-free parts v2 ≤ 2; 191/198 donors miss both tests (5) |
| §5 invariant (HSUPPLY §7 (8)) | hand: pivot gives `u_i'=p^{2s−e_i}a_iL_i'²`, `Σ'=p^{s+h−e_i}4Da₀a₁a₂L_i'L_jL_k`, `L_i'` odd and coprime to `Da_ja_kL_jL_k`; slot denominator `p^{1+h−e_i}Da_ja_kL_jL_k/L_i` already in lowest terms; veto via `u_i+u_k≡0 mod ℓ` when `ℓ|L_j` | correct; parity of `e_i+e_j` invariant |
| F2 numerator-eight donors | exact: 8/131 (1,2,1,1089), 8/241 (1,23,88,316) | hold |

Scratch: `mktemp -d` (/tmp/z136brag6l), `ulimit -v ≤1.5 GB`, one process, each run < 10 s.

## 2. §4 (CONDITIONAL on Dickson), line by line

* **Sign lemma.** In the two equal-grade cases, `U+V=tL` with `4dUV=p+L` or `pL+1`. Then `L≡3 (4)`, and `L≡7 (8)` when UV is even. For an odd
  prime q|UV, `(q/L)=(L/q)(−1/q)=(p/q)`. Coprimality gives `(UV/L)=(−U²/L)=−1`. Correct; numerically confirmed (table).
* **(6).** Both cases (m pairs with u, δ=1; m pairs with v, δ=p) are correct. So is `χ(fm)=χ(u)=+1`.
* **Inventory signs.** The `z_ℓ` are unit squares for ℓ≤M (and p≡1 (8)), so `χ(n)=+1` for every `0<|n|≤M`. From `h_iQ_i≡b_i mod p`, `χ(Q_i)=+1`. Correct.
* **Large letters.** `Q_i|f+δ` follows from `f+δ=4duv`. For δ=p, `Q_i|a_if−b_i`, and `a_if=b_i` would make f a small positive constant, which is χ-positive. Then
  `f≫p` and `m≪p`. Next `m≡H_i mod Q_i` with `j` bounded, which gives `B_ih_im≡A_ih_i+jb_i mod p` with a bounded nonzero right side, so χ(m)=+1, a contradiction.
  Correct. The constants depend only on the prefix data, so the choice is not circular. **Gap (F2):** `H_i≠0` is asserted without proof. It holds because only one of the coprime u,v
  contains Q_i, and `Q_j(−b_i/a_i)=(a_ib_j−a_jb_i)/(a_ih_j)≠0` for distinct primitive forms.
* **Small letters.** The residual of `u+pv` is a χ-positive prime and its fixed part is supported on primes ≤ M, so no χ-negative f exists. Correct.
* **Witnesses.** Checked (1) for `C=Q, a=A, b=1, c=(p+A)/Q, D=(p²+Q)/(4A)`, including `4A|p²+Q` and all coprimalities.
  `(p/Q)=−(A/Q)=−1` automatically, so this is consistent with §1. ★ expands correctly.
  **Consistency check the note omits (F3):** the ★ payment has letters `(1,K,y)` with `y=(p+K)/q`. Since `q≡−1 mod 4K`, `(K/q)=1`, hence `χ(q)=−1` and `χ(y)=−χ(K)=−1`. So ★ has no funded pair, as the conclusion requires.
  The condition "`u−Kv≠0` on the small list" is exactly `K∤W` (in particular K≠1). Say so.
* **Admissibility.** This is fine for primes dividing the modulus (frozen valuations, fresh A, Q, q) and for primes ℓ>M (one class per form, the number of forms < ℓ, slopes < M).
  **Gap (F1):** "avoid all roots … possible since (ℓ−1)/2 exceeds their number for large ℓ" needs the prefix to contain *every* ℓ where this fails, and the primes of the slopes.
  Otherwise h_i is not supported on the prefix as claimed. State the prefix as "all ℓ ≤ ℓ₀" with ℓ₀ explicit in terms of the number of forms and the slopes.
* **Conclusion for G=(p²−1)².** Each of the six regradings needs a pair product dividing `p²−1` (§3 proof), and the q|p+1 exception would give ★ with letters (1,1).
  So no regrading of any donor works, and no paying WEDGE switch exists *at these p*. Correct.

**Challenge / context (no fix required).** The small-p table shows funded mixed-grade pairs at every tested prime even when p+1 has no prime 3 mod 4: typically `(2,1)` or `(1,2)` with a small χ-negative third letter.
So the large-least-nonresidue requirement and the primality of the residuals are genuinely load-bearing, and the theorem is sharp in that sense.
For G=(p²−1)² the equal-grade half needs only "p+1 has no prime 3 mod 4". Whether the mixed-grade half can be made unconditional (sieve plus Linnik-type p+1=x²+y²) is an open sub-question the note could list.

## 3. Required fixes (by location)

* **F1 (§4, "The affine factors").** Define the prefix explicitly as all primes ≤ ℓ₀, where ℓ₀ covers 2,3,5,7, the primes of the constant and of the slopes, and every ℓ with (ℓ−1)/2 ≤ the number of forms. (The same applies after adding the small forms.)
* **F2 (§4, "Large letters").** Prove `H_i≠0` (one sentence, as above) and note that Q_i is coprime to `a_i,B_i` and to the denominators for large p.
* **F3 (§4, "Planting").** State that `u−Kv≠0` means `K∤W, K≠1`. Add the χ(y)=−1 consistency remark for the ★ payment. Define ★ inline in the theorem.
* **F4 (§0 Scope).** Change "§4 excludes even the paying u|v switch … on **any** of its eligible Y inputs" to "… at the constructed primes".
* **F5 (form).** In §2, delete the provenance chatter "(communication from JUNCTION and the director)". In §1, clarify or delete "p cannot be replaced here by an odd square with unit data".
* **F6 (§0 Label).** §5 may be upgraded from EVIDENCE to **CERTIFIED**: author engine plus an independent reviewer engine (this file). The invariant is hand-checked; coverage is the single source donor at 2521 against all 198 donors and 9 payments.

## 4. Not checked
HSUPPLY §7 (8)/(9) as written in that note (I re-derived the invariant and inequality independently); BILATERAL (1)/(3) beyond consistency with WEDGE (1);
JUNCTION; novelty relative to POINTWISE_SIZE Thm C and the literature (Mordell/Yamamoto-type χ obstructions); the rationale for the label choice `rT, rA` in the §5 card (the cut is only as strong as this bespoke transition model, which the note scopes honestly); the master-file edits in the diff.
