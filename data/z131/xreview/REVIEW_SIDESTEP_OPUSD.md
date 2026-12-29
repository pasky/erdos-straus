# Hostile cross-lab review D: z131 SIDESTEP §§5–7 at `c8f7eced4` (Opus)

Object: `notes/z131/SIDESTEP.md` at `c8f7eced4` (174 lines). The range `4a6e06976..c8f7eced4` touches only this note: §0
label/result, a new upper-subinterval condition in §1/§2, and new §§5–7. There are **no** lane scripts or data in the range.
Dependencies were read with `git show <hash>:<path>`: REACH `8db1013c0` (§1 (B),(3),(4) and §4), INTERSECT `92b2e8b0c`
(§§1–2), REGISTER `bb6b9af85` (§§1–3), and the local Hughes `h.txt` (SHA of the PDF as in WIDE §0): Lemma 31, Lemma 34,
Lemma 35, Theorem 28, (8.1)–(8.15). Prior SIDESTEP reviews (A, B, at `4a6e06976`) were not read beyond their verdict
lines, so this review is independent of them.

**Verdict: ACCEPT-WITH-FIXES, triage NULL (conditional partial descent).** No CLAIMED proof of ES or of any listed
relaxation, and no major flaw. The formal implication (FR) ⇒ (H) ⇒ (1) ⇒ REACH (B) holds line by line once (FR) is
stated with its quantifiers (F1). §5 is plausible relative to Hughes's proof internals, and its new rough-term argument is
correct. Its length extension rests on unaudited "unchanged" claims (§2 below). The note's own labels are honest: §§6–7 are
CONDITIONAL on (FR), and the third decrease is not claimed. The main critique is about substance, not logic. **(FR) is the whole
remaining difficulty.** It is equivalent to an *uncentered* bound on the observed Cauchy square. It is strictly stronger
than (H), and it contains the very path-cost obstruction that §4 itself identified. The note should say this plainly.

## 1. Main deductions checked line by line

**Algebra of §§6–7 (hand-checked and replayed).** With `t=mk=u n_s` one has `t+ν=s n_u`, `ν=u−s`, and
`c=(t+u)/(4su)`. The c-hit class is `t≡−u`. An F-hit at `t≡0` or `t≡−ν` forces `r | 1+64pg s²` or `1+64pg u²`,
both excluded in §1 (every `s≤L`). Thus C avoids `0,−ν`, as stated. W = `{r∈𝓜 : r|n_u}` = the medium support of `h′/s`,
because band primes and `s<r` do not meet 𝓜. On the s side, `m=uP` with `k` Z-rough gives the unique factorization. It
automatically enforces `I_s`, exponent one and "no other hits". The class `m≡−u k̄ (mod 4su)` gives integral c and `u|m`
(k is a unit mod 4su by roughness). The twist splits as `χ(n_s)=χ(m/u)χ(k)` and `χ(n_u)=χ(a)χ(h′/s)`, placed in α, β, ξ and γ as
stated. The length window: `log m ≤ log L+O(wL e^{−w^.98}) ≤ L e^{−.5w^.98}`, and `m ≥ exp(L e^{−2w^.98}) ≥ A`. Both are correct.

**Bookkeeping.** Cauchy in `h′ ≪ x/Y` together with (FR) gives `(x/Y)^{1/2}·∏V_i·(xY L^{−1000})^{1/2} = x L^{−500+o(1)}`
(`∏V_i=e^{O(w^.3)}=L^{o(1)}`). The external factors, Perron (`O(log x)`, sharp-cut error `O(x^{−2}L^{O(1)})`), classes
`φ(4su)≤L^{1.4}`, dyads, `R²≤L^{1.25}` and `x/|V|≪L^{1.36}` fit in `L^{30}`, giving `|𝔼1_Φ E_sE_u| ≪ L^{−100}`. Summed over
`S²≤L^{1.36}` pairs this is `≪L^{−98}`, which is inside the `O(L^{−10})` of (H). Jensen gives `Q^mean ≤ sup_{C,W} Q_Y(α(C),ξ(C,W))`.
For fixed C,W the coefficients are 1-bounded functions of m and of a alone, so (4) applies. Correct.

**(1) and the REACH interface (replayed).** `min_v[𝒟(v)+min(.9,v)ℓ]=.5` at `v=.5`. The saving beyond I is
`.5−(ℓ−.68)−.07=.41685>.405`, which matches REACH (3)→(2) at `8db1013c0`. The reciprocity step `(−pe/n_s)=−χ(n_s)` (p≡1 mod 8,
odd squarefree `e|c`, `n_s=4cs−1`) checked 6000/6000 random instances. The Chebyshev step in §3 is correct: `A_s+E_s≥0`
pointwise, and `Sa ≥ L^{−.013}`. The new upper-subinterval test in §2 is sound. It has mass `w^.98` (single sign `w^.98/2`), and
the probability that it is missed is `exp(−(1+o(1))w^.98)`. The `O(w^.4)` deletions of `M_g` cannot remove it.

**§5 rough term (hand-checked).** Rankin: `x^{−.01/log Z} = e^{−(.0098+o(1))w²}` and `∏(1−r^{η−1})^{−1} ≤ e^{(e+o(1))w}`.
This gives `H₀e^{−cw²}`, and `c>0` holds once `w≳280`. The coefficient bound `τ(j)²/x`, `∑τ^8≪H₀L^{255}` and the MVT with
`T₀=2xTU³=xL^{O(1)}` together give `L^{O(1)}e^{−c′w²}/s₀`. The principal-coefficient identity
`c_Z(φ(d)/d)∑_{(e,d)=1,P⁺(e)≤Z}μ(e)/e=1` holds because every prime of `d=[q,d₀′]` (`q≤UT=L^{300300}`, `d₀′≤L^{10}`) is `<Z`.
Importantly, the truncation mismatch is integrated **globally** using the `(1+|t+τ|)^{−1}` decay, not on the exceptional set.
That is necessary, because the exceptional measure `x^{o(1)}` is not known to be `≤e^{cw²}`. The argument does this correctly.

**§5 lengths versus Hughes (partly checked).** Hughes Theorem 28 assumes `M,N′≥x^{1/6}` and **admissible** α, i.e.
Möbius on the rough part. Its saving on the exceptional set uses Lemma 29 on α. The lane's adaptation instead takes
arbitrary α and gets the major-arc saving from β. That is consistent with how §5 argues: χ-twisted primes give `N_β≪x^{−.1}`
pointwise under GRH, and the rough term is handled as above. In Hughes the length `M` enters the minor arcs through Lemma 35
(error `ABS²min(A,B)^{−1/100}`, with `A=d₀YM`), through (U3) `log S=o(L)`, and through the boundary counts `e^{o(L)}`. Lemma
34 needs only `N′≥x^{1/6}`, which still holds here. §5's replacement of the cube side by `A^{−1/2000}`, the interior error
`A^{−1/100+3/2000}` and the boundary error `A^{−1/2000}` are arithmetically right. They need `log S`, the path mass and the
boundary counts to be `o(log A)`. The note's explicit bound is `exp(O(w^.86))`, and `log A=exp(w−3w^.98)`, so the
requirement is met.

**Not verified:** the claims that "model moment estimates, single-edge bad-state bound and passage from trace to pairing
are unchanged" at length A, and that no other step of Hughes §§4–8, or of the WIDE/INTERSECT adaptations, uses
`M ≥ x^{1/(2w²)}`. These are plausible, but they are asserted, not shown.

## 2. Critique of substance

**(a) The centering in (FR) is cosmetic.** We have `0 ≤ Q^mean ≪ xY L^{−5000}`. So (FR) holds **iff**
`Q^obs ≪ xY L^{−1000}`, an uncentered masked Cauchy-square bound. The synthetic law and §6's freezing calculation matter
only for a *proof route* (edge-level centering, as in REGISTER (2) or REACH §4 (8)). They do not affect the content of the
hypothesis or the deduction. As written, the reader may think (FR) is a "small transfer error", when it is in fact the full
bilinear estimate with register-dependent coefficients.

**(b) (FR) is stronger than (H) and is the known hard core.** Compared with the closest proved statement, REGISTER (1)
`bb6b9af85`, (FR) adds two things:
* (i) `M` far below that note's floor `x^{1/(2w²)}`;
* (ii) α depending **jointly** on m and C.

The s-side individual tests `(−pe/r)`, `r|m`, expand as `2^{−n}∑_{D|P}(−p/D)(e/D)`. This needs `(D/ρ)` for divisors
`D|m` and selected `ρ|c`. REGISTER's hit observations give only `(m,k,a,h) mod ρ`, which yields `(m/ρ)` but not `(D/ρ)`,
and they exclude the class `C=0`. Point (i) combined with any masked transfer runs into the obstruction stated in §4 bullet
2. The extra primes along a path cost `O(B log max M)` with `B≈10⁸R_*w`, which is `≫ log A`, while freezing addresses only
the single-edge law. §6 does say that "the exceptional coincidences and passage through paths are part of (FR)". But §0 and
§7 never say that this is exactly where the earlier route failed. A strong reader should be told: (H) has been replaced by a
stronger statement that contains the old obstruction.

**(c) Plausibility and falsifiers.** I find no reason to expect (FR) to be false. Locally, prime-minus-rough and
χ-twisted primes have the same unit-equidistribution modulo every prime `≤Z`, so register data (residues of k modulo hit
primes) cannot correlate with them. Through reciprocity, the D=P term of the s-side test produces `(pe/k)P₁(k)` with
`(e/k)` fixed by `(m,e)`, so the ramification at p survives. Adversarial ξ cannot see `h′` beyond residues modulo hit primes.
But there is **no accessible numerical falsifier**. The parameter hierarchy is consistent only when `w−3w^.98>w^.86`, i.e.
`w≳10^{24}` (replayed). "No effective onset" is accurate, but toy-scale tests of (FR) would test a different statement.

**(d) The freezing logic in §6 (checked algebraically and replayed).** With Hughes Lemma 31, `g=(u c; v d)` and
`(gEz)₁=uτ(z)`. Adding `j·`(upper row) to the second row stays in SL₂, and shifts `t` by `j·D a m m′` and `t′` by the same
amount scaled by `b/a`. This preserves `b(t+ν)=a(t′+ν)`, and the claimed coefficient of j is right. The single-edge `O(1/r²)`
variation claim is right away from the `b(C₁+ν)=a(C₂+ν)` coincidences. Two caveats:
* "At a nonunit upper coordinate one of `t,t′` is zero" holds only if `r∤D` (for `r|D` both are fixed but nonzero). This is
  presumably fine because D is built from list/band primes, but it is not stated.
* Along a path all positions share one `j mod r`. Hit events at different positions are therefore deterministic functions of
  one residue, not nearly independent, so the path law is not the product law. The note correctly puts this into (FR).

## 3. Required fixes (by location)

1. **§6, the statement of (FR).** Give the quantifiers: for which (α,ξ) it is assumed (all 1-bounded `α_m(C)`,
   `ξ_a(C,W)`, or only the §7 family) and uniformly in which data (`s,u,ν,M,N′,Y`, `σ,τ` with `|τ|≤x⁵`, the class mod
   `d₀′`, the m-class mod `4su`, the cell Φ and the indices). Add one sentence: since `0≤Q^mean≪xYL^{−5000}`, (FR) is
   equivalent to `Q^obs≪xYL^{−1000}`; the centered form only indicates the intended proof.
2. **§6 or §0.** State what (FR) adds beyond REGISTER (1) and INTERSECT (1): the length below `x^{1/(2w²)}`, and the joint
   `(m,C)` dependence through `(D/ρ)` for `D|m`. State explicitly that the §4 path-cost obstruction (`B log max M ≫ log A`) is
   unresolved and lies inside (FR). Optionally mention REACH §4 (8) as the intended edge-level tool and its δ-input.
3. **§5, "Here is the change…".** Replace "`=exp(o(w))`" by "`=exp(O(w^.86))`". `exp(o(w))` does **not** imply
   `o(log A)`, since `log A=exp(w−3w^.98)`; the explicit bound does.
4. **§6, "At a nonunit upper coordinate…".** Add `r∤D` with a reason, or treat `r|D` (both fixed, not zero).
5. **§0 Label/Scope.** §5 also uses SIEVE §2.1 (4) (both Perron estimates) and Hughes Lemmas 31/35 and §8 specifically; §7
   uses CORREL §3. List these. In Scope, change "No claim of a third decrease without (H)" to "…without (FR) (or (H))". Mark
   §6's local law as heuristic (not used in §7).
6. **§4 bullet 2.** Annotate that §5 now removes the *unmasked* length obstruction, so only the masked transfer cost remains,
   now inside (FR). Otherwise §4 and §5 read as contradictory.
7. **Integration.** At `c8f7eced4` the tree contains none of REACH, MANY, WIDE, MESH, INTERSECT, REGISTER or SIEVE, so all
   relative links are dangling. Integrate only after (or together with) those lanes; the hashes are pinned, which is good.

Non-blocking: say in §0 that the asymptotics need `w≳10^{24}` before the parameter windows are nonempty.

## 4. Coverage

Checked:
* §§5–7 line by line, including the bookkeeping;
* the §1/§2 diff (upper-subinterval test);
* (1) against REACH (2),(3) at `8db1013c0`;
* REACH §4 (8) for relevance only;
* INTERSECT (1),(2) and REGISTER (1)–(3) statements;
* Hughes Thm 28 hypotheses, Lemmas 31/34/35, and (8.1), (8.9), (8.13)–(8.15) structure.

Replays (scratch dir from `mktemp -d`, uv, `ulimit -v 2000000`, `timeout 90`, single process, under 1 GB, under 10 s; scripts
not committed):
* reciprocity, 6000 instances;
* identities `t+ν=s n_u` and integrality of c, 1000 instances;
* class avoidance mod r∈[200,600], 1260 instances;
* the freezing identities, 500 instances;
* the exponent minimum `.5` and margin `.41685`;
* the Rankin sign onset;
* the parameter-consistency onset.

Not checked:
* Hughes §§4–7 internals at length A (model moments, bad states, trace→pairing, boundary-count derivation);
* WIDE §§2,7, CORREL §§2–3, SIEVE §2.1 (4) and MANY/MESH as sources;
* §§1–3 beyond the diff and (1) (they were reviewed at `4a6e06976`);
* the anchor convention;
* any proof of (FR).

**Triage:** NULL (conditional partial descent); STATUS delta none. (FR) could be a TARGET candidate only if restated
uncentered with quantifiers (F1–F2) and screened against FRONTIER §4.
