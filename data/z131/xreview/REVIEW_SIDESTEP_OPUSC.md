# REVIEW_SIDESTEP_OPUSC — hostile cross-lab review of z131 SIDESTEP at `c8f7eced4`

Reviewer: Claude Opus (Anthropic), side agent `z131-rsidestepc`. The author lab is GPT Astra, so this is a cross-lab review.

Object: `notes/z131/SIDESTEP.md` at `c8f7eced4`. The diff `4a6e06976..c8f7eced4` touches only this note: it changes §0,
adds the upper-subinterval test to §1/§2, and adds the new §§5–7. It adds **no** scripts or data. §§1–4 were reviewed
earlier (`REVIEW_SIDESTEP_OPUS.md`, `REVIEW_SIDESTEP_OPUSB.md`), so I only re-checked the parts the commit touches.

Primary source: Hughes arXiv:2612.15815v1, text at `.pi/side-agents/campaign-z131/h.txt`. I read pp. 28–39:
* Theorem 28 and (U1)–(U4);
* (8.6)–(8.15);
* Lemmas 33–35.

I used the cited internal inputs only for the passages SIDESTEP leans on:
* INTERSECT §2 at `92b2e8b0c`;
* REGISTER §§2–4 at `bb6b9af85`;
* WIDE §§2.2, 2.3 and 7 at `643c46606`;
* the definition of `M_g` in MANY §1 at `889501821` and REACH §1.

I ran **no** computations, at the parent's instruction. Every check below was done by hand.

## Verdict: ACCEPT-WITH-FIXES. Triage NULL (conditional partial descent). No CLAIMED item.

* **§5 is sound relative to its stated inputs.** These are Hughes's proof internals and the internal adaptations in
  WIDE, INTERSECT and REGISTER, all of which have `Review: none` or are internally reviewed only.
* **The deduction (FR) ⇒ (H) in §7 is sound.**
* **(FR) is open and carries the entire difficulty.** The note has no proof route for it, and §4 already explains why the
  known route fails.
* Nothing here moves ES, the third decrease or STATUS. The fixes are about wording and scope, plus one sanity statement
  that should be added (F3).

## 1. §5: unmasked comparison with a very short m (priority item)

### 1a. Where the length of M enters Hughes's minor arcs
In Hughes's minor arcs, the size of M enters explicitly in one place: Lemma 35 is applied with `A=d₀YM, B=N′`, and its
error `AB S² min(A,B)^{−1/100}` uses "min(d₀YM,N′)≥x^{1/6}" (p. 34). The other `x^{1/6}` uses (Lemmas 33–34) concern N′,
or the band-prime extraction in the major arcs, which §5 replaces by WIDE §7 (7).

I checked the new requirement by hand. The transfer error `A^{−1/3000}`, times the path costs `e^{o(log A)}`, must beat
`U^{−1900R_*}`. In logs this reads

    log A = exp(w−3w^.98)   ≫   R_* log U ≈ 300 w exp(w^.86).

This holds eventually. The individual sizes:
* `log Y ≤ exp(w^.7+2.8w^.3+O(1)) ≤ exp(w^.75)`;
* `log d₀ ≪ exp(w^.8+w^.75)`;
* the joint band modulus and the path mass have logs `≤ exp(w^.86+w^.8+w^.75+O(log w)) = o(log A)`;
* `log(d₀Y)+K(J+1)w = o(R_*)`.

The cube count gives an interior error of `A^{−1/100+3/2000}` and a boundary error of `A^{−1/2000+o(1)}`, as stated. In
(8.7), `f^{−1/3}` with `f=exp(exp(w^.7))` beats every power of L. In (8.11), `(#_j)^{1/(2R)}≪1` does not depend on M.

**Consistency test (mine).** If M were bounded, the minor-arc bound for arbitrary rough β would be **false**. With m=1,
take β(k) = 1[k rough]·1[k+ν has a divisor in 𝒜∩[Y,4Y]]. Then the raw square exceeds the major-arc model by a factor of
about `δ_div^{−2}`, where `δ_div≍(log 2)^K≪1`. The note's bookkeeping correctly predicts this failure: with M=1,
`log(d₀Y)≈exp(w^.8)` is smaller than `R_* log U`, so Lemma 35 does not pay. The adversarial gain decays roughly like
`1/(M∏V_i)`, which is harmless once M is well above `L^{5000}`. So the floor `M≥A` sits where the method says it should,
not at an arbitrary point.

**Scale constraints.** These are consistent with §1. I used `M_g⊂[L^C,exp(L/e^{w^.98})]`, from `L^{1−η}` with
`η=w^{−.02}`:
* `m ≥ exp(L/e^{2w^.98}) ≥ A`;
* `log m ≤ w·L/e^{w^.98}+O(K e^{w^.75})+log L < L/e^{.5w^.98}`;
* hence N′ = x^{1−o(1)}, and M ⊂ (S, Z] since `e^{w^.98} > 20w²`.

**Onset.** The key inequality needs `w^.02>3`, i.e. `w ≳ 3^{50}≈7·10^{23}`. This is consistent with "No effective onset",
but it is worth one explicit sentence (F5).

### 1b. Major arcs
I checked the prime-minus-rough argument line by line.
* **Exceptional set.** The set where `|B_λ|>L^{−H′}` has measure `exp(log Y+O(j(H′w+K log j)))=x^{o(1)}`. The `(j!)^K`
  multiplicity does not use multiplicativity, so arbitrary ξ is fine. Here `j≈2log x/log Y` and `log Y≥exp(w^.7)≫w^{1.3}`.
  WIDE §7's original condition `log Y≫l^.05` is **not** met by these bands, but the condition actually needed is the one
  SIDESTEP restates, and that one holds.
* **Expansion of Λ_Z.** `Λ_Z=c_Z∑_{e|k,P⁺(e)≤Z}μ(e)` is exact. Expanding after the character decomposition is legitimate,
  because Λ_Z and ψ both vanish off the units.
* **Rankin tail.** `x^{−.01/log Z}≈exp(−.01w²)` and `∏(1−r^{−1+1/log Z})^{−1}≪log Z≈e^w`. The counted set is correct for
  every `H₀`. The coefficient bound `τ(j)²/x` is right: Hughes's (8.14) already uses `τ(n/s₀)`, so there is no `τ(s₀)`
  loss. Cauchy with `∑τ^8≪H₀(log)^{255}` and the mean value theorem give `L^{O(1)}exp(−c′w²)/s₀`.
* **Main terms.** `c_Z(φ(d)/d)∑_{(e,d)=1,P⁺(e)≤Z}μ(e)/e = c_Z∏_{r≤Z}(1−1/r) = 1`, because `d≤UT·L^{10}` has all its prime
  factors below Z. The truncation mismatch is `≪exp(2w−.01w²)`, times the bound `(1+|t+τ|)^{−1}`.
* **Error terms.** The prime error `N′^{.75}L^{O(1)}` and the multiples error `∑_{e≤x^{.01}}(N′/e)^{.75}x^{o(1)}` both
  normalise to `≪x^{−.1}`.
* **Coprimality.** Medium primes `≥L^{10⁹}` and band primes `>f` exceed q, so `s₀` only absorbs primes of u.

**Verdict on §5:** I found no gap, relative to the inputs as stated.

### 1c. Label scope of §5
"PROVED relative to … INTERSECT §2, REGISTER §2, WIDE §§2,7, CORREL §§2,6" is a chain of internal notes. INTERSECT,
REGISTER and CORREL carry `Review: none` in their §0, and REGISTER §0 cites different hashes for WIDE and INTERSECT
(`a772426e7`, `23d29bcd8`). See F1.

## 2. A sanity consequence the note should state (not a refutation)

Combine §5 (4) with Cauchy in h′ and an arbitrary γ(h′). Take γ to be the prime indicator of the u-side cofactor, and
`α≡1` on (M,2M]. Then GRH and §5 would give an asymptotic, with relative error `L^{−2000}`, for prime pairs `(k,h″)`
linked by `mk+ν=a·ℓ·h″`. Here m ranges over (M,2M] with `M∈[A,x^{o(1)}]`, a ranges over 𝒜∩[Y,4Y], and ℓ is a short
factor.

That is a Hardy–Littlewood-type correlation averaged only over dilation families of size `x^{o(1)}`. It is the same kind
of input that `REVIEW_SIDESTEP_OPUSB` §B1 identified inside (H). For comparison:
* the classical results for averaged Λ-correlations need families of power size;
* for families of size `x^{o(1)}`, Λ-correlations are usually regarded as parity-hard.

This does not refute anything. Hughes's determinant method claims parity-type results (non-logarithmic two-point Chowla),
and with long variables the same consequence is already implicit in SIEVE §2.1. But §5 is the campaign's first
**sub-power** prime-minus-rough bilinear bound. If it is right, it is a remarkable statement in its own right. The note
should say so explicitly, so that any later doubt about Hughes's minor arcs at short lengths is propagated here (F3).

## 3. §6: (FR)

* **(FR) is equivalent to the uncentred bound.** Since `Q^mean≪xYL^{−5000}` (by Jensen and (4), which I checked), (FR) is
  equivalent to `Q^obs≪xYL^{−1000}`. The centring does no analytic work. It only makes the hypothesis *read* like a
  transfer lemma. The note says "Only an upper bound is needed" but never states the equivalence (F2).
* **Why the known route fails.** In `Q^obs`, the coefficient `α_m(C(mk))` depends on t=mk, not on m alone. Given h′, the
  hit list C fixes a modulo the product `Q_C` of the hit primes, and k modulo `Q_C` once m is given. So the form is not
  bilinear, and (4) does not apply. The only known route is the trace-level masked transfer of REGISTER §4 / INTERSECT §5.
  It puts the marked medium primes into Lemma 35's modulus, with `log S ≈ 10⁸R_*w·L/e^{w^.98}`. That exceeds
  `log m ≤ wL/e^{w^.98}` by a factor of about `10⁸e^{w^.86}`. So the failure is not marginal: it is the same root cause as
  §4's second bullet.
* **Plausibility.** I tried to falsify (FR) through its uniformity over arbitrary `α(C),ξ(C,W)`. Information from C about
  k (residues of k modulo `Q_C`, and the classes it avoids modulo every r∈𝓜) is seen equally by primes and by Z-rough
  integers. Both are units at every r≤Z and equidistribute modulo `Q_C≤p^{o(1)}`, under GRH and the fundamental lemma. I
  found no counterexample. Heuristically (FR) is plausible, and proving it is the whole problem.
* **The local paragraph.** The "frozen upper row" paragraph is a heuristic explanation and is correctly flagged as not
  bounding the coincidences or the paths. I checked the class exclusions:
  * C avoids t≡0, because −u≢0 and `1+64pgs²≢0`;
  * C avoids t≡−ν, because c≡1/(4u)≢0 and `1+64pgu²≢0`;
  * the nonunit cost is `O(L·L^{−10⁹})`.
* **Uniformity.** (FR) must hold uniformly in s≠u, ν, the cell, both indices, Y, (M,N′), the classes modulo 4su, σ, the
  Perron height τ (`α_m(C)m^{iτ}`), and all 1-bounded `α(·)`, `ξ(·,·)`. This is implicit in the note and should be
  explicit (F4).

## 4. §7: (FR) ⇒ (H), single convention

I checked this line by line and found it sound.
* **Identities.** `t=mk=u n_s` and `t+ν=s n_u`, so `mk+ν=ah′` with `h′=s·n_u/a`.
* **Integrality.** The class condition `mk≡−u (4su)` with `m=uP` is equivalent to `n_s≡−1 (4s)`. Here k is a unit mod
  4su, since it is Z-rough with `S<Z`.
* **Unique factorisations.** On each side the Z-smooth part is fixed. Z-roughness of k gives the "no other hits", the
  "exponent one" condition and `I_s`.
* **Medium support of n_u.** W equals the medium support of n_u, because a has only band primes and `r∤s`.
* **Labels.** e and f are functions of C.
* **Character splitting.** `χ(n_s)=χ(m/u)χ(k)` and `χ(n_u)=χ(a)χ(h′/s)`. The u-side prime or rough weight sits in γ(h′),
  which needs no register.
* **Size.** Using `|γ|≪w²`, Cauchy gives `x L^{−500+o(1)}` per box. The remaining factors are:
  * `x/|V|≪L²`;
  * `L/c_Z≈w²`;
  * Perron `O(L)`;
  * dyads and classes `L^{O(1)}`;
  * `R²≤L^{1.25}`;
  * `S²≤L^{1.36}` pairs.

  This leaves `≪L^{−100}` per pair, well inside (H).

## 5. §1/§2 change (upper-subinterval test)

This is fine.
* The single-sign mass on `(exp(L/e^{2w^.98}),exp(L/e^{w^.98})]` is `(1/2+o(1))w^.98`. The GRH error is negligible at that
  height, and the deletions of mass `≤w^.4` from `M_g` cannot remove it.
* Missing it has relative weight `(1−w^{−.02})^{w}≈e^{−w^.98}`.
* The upper bounds in (2) and (3) drop the condition, and the §2 transfer allows arbitrary functions of the hits. So (1)
  and its spare `.4168` are unchanged. I re-derived `𝒟(v)+min(v,.9)ℓ≥.5` (minimum at v=1/2) and `ℓ−.68=.0131`.

## 6. Required fixes, by location

* **F1 (§0 Label):** after the §5 input list, add "(internal adaptations, unreviewed except as recorded; REGISTER §2 cites
  WIDE `a772426e7`/INTERSECT `23d29bcd8`)". Alternatively, pin the hashes actually used for the unmasked passages.
* **F2 (§6, after (FR)):** state "Since `Q^mean≪xYL^{−5000}`, (FR) is equivalent to `Q^obs≪xYL^{−1000}`." Add one
  sentence quantifying why REGISTER §4 / INTERSECT §5 fails here: `log S≈10⁸R_*w·L/e^{w^.98} ≫ log m`.
* **F3 (§5 end, or §0 Result):** add the sanity consequence of §2 above. GRH and (4) give an averaged Hardy–Littlewood
  asymptotic over dilation families of size `x^{o(1)}`. Flag it as the main reason §5 needs a second hostile check of
  Hughes's minor arcs at `log M≈L^{1−o(1)}`.
* **F4 (§6):** make the uniformity of (FR) explicit, including the Perron twist `m^{iτ}` and all coefficient functions.
* **F5 (§5):** add one sentence saying the asymptotic inequalities need `w^.02>3` (`w≳7·10^{23}`), so there is no
  effective onset.
* **F6 (§0 Scope):** "No claim of a third decrease without (H)" should read "without (FR) (equivalently, the masked bound
  `Q^obs≪xYL^{−1000}`)", to match the Label.

## 7. Coverage and what I did not check

**Checked by hand:**
* all new arithmetic in §5 (parameter inequalities, Rankin, main-term identity, Perron/GRH error budgets, the
  exceptional-set measure);
* the §6 class exclusions and the Jensen bound;
* every step of §7;
* the §1/§2 change;
* exponent (1).

**Not checked:**
* the correctness of Hughes's minor arcs themselves (Theorem 24, the model moment, Lemmas 25–27, 31);
* the internal WIDE, INTERSECT and REGISTER adaptations beyond the passages quoted;
* GRH-Lindelöf details of the twisted Perron step beyond their orders of magnitude;
* the anchor convention (§§5–7 do not treat it);
* REACH (A) and the rest of the descent.

I ran no numerical replay. There are no new scripts or data to replay.

**Triage:** NULL, as the note proposes. STATUS delta none. A FRONTIER §6 line can be merged into SIDESTEP/INTERSECT's existing
"masked transfer with a short variable" root cause.
