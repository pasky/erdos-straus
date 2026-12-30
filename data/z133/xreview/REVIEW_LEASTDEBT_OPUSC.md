# Review C (Opus, cross-lab hostile) — z133 LEASTDEBT §5 at `798652812`

Reviewed: `git show 798652812:notes/z133/LEASTDEBT.md`. The diff `04882f632..798652812` touches only the note: the
§0 Result gets one sentence, the closing paragraph of §4 is moved, and §5 is new. There are no lane scripts or data. §§1–4
were reviewed at `04882f632` in `REVIEW_LEASTDEBT_OPUS.md` and `REVIEW_LEASTDEBT_OPUSB.md`. Here I re-derived only
the inputs §5 uses: (1), (2), the cost list (3), the arc lemma (4) and the §4 static rows. I audited §5 line by line.

**Verdict: ACCEPT-WITH-FIXES.** §5 is correct as stated, and I found no gap in any deduction. The two inequalities
(8) and (9) are also **sharp** as modular statements (equality cases below). The fixes concern form and scope.
**Triage NULL agreed**: these are necessary conditions at a hypothetical counterexample minimum and force nothing.
STATUS delta none agreed. No CLAIMED proof, no major flaw, no service issue.

## 1. Inputs re-derived

* **Identity (2).** Take X:II, X=Gab and qc=b+ah². Then
  `pGabc·(1/(Gab)+1/(pGac)+h²/(pGbc)) = pc+b+ah² = c(p+q)`, so the sum is `4/p`. X:I is the same with `p·ah²`.
  Y:I follows from `4/p−1/(pY)=q/Y`. ✓
* **Costs (3).** Take `r²≡−d` with `d|N`. At X:
  * `(b,a)=(d,1)` gives `h≡r`.
  * `(1,d)` gives `h²≡−1/d=(1/r)²`.
  * X:I with `(X/d,1)` gives `h²≡−1/(4d)`, so `h≡t`.

  At Y, `(c,a)=(1,Y/d)` gives `h²≡−4d`, so `h≡2r`. Thus `t` and `2t=1/r` are costs at both X and Y, and `r` and `2r`
  are costs at Y. ✓
* **Arc (4).** If `u=|t|_q` with `J≤u` and `|2u|_q≥J`, then `u≤(q−J)/2` and `3u−q∈[−Δ,Δ/2]`. ✓
* **Static rows used by (9).** Use the general form `C=Gac`, `b=(pc+ah²)/q`, `k=(p+4Ga²h²)/q`. Derivation:
  `k=4Gab−p`, `kc=b+ah²` and `4C−1=q`.
  * `(a,c)=(1,j²)` gives `h²≡−p j²≡(js)²`.
  * `(a,c)=(C/j²,1)` gives `h²≡s²j²/C≡(2js)²`, since `C≡1/4`.
  * In both cases `Ga²≤C²`. Then `4C²h²≤(q+1)²q²/16<(q−1)p` under `q³≤p`, so `0<k<p`, and `k≡−p≡3 mod 4`. ✓
* **X side of (9).** `X/j²` activates with root `s/(2j)`, so `t_j=j/s` (X:I, `b=j²`, `G=X/j²`) and `2t_j=2j/s`
  (X:II, `(b,a)=(1,X/j²)`, `G=j²`). ✓
* **Coprimality.** `(X,q)|p` with `q<p` (or `p∤q`), `(Y,q)=1` from `4Y=pq+1`, and `(C,q)=1`. So every edge weight
  l is a unit. ✓

## 2. Line-by-line check of §5

* **Setup.** `L_t=|3t|_q`. The arc lemma gives `L_t∈[0,Δ]`, and `L_t≠0` because `q|3t` with t a unit forces `q|3`,
  which is excluded by `q>9`. `L_t` is well defined up to the sign of t. ✓ `Δ>0`: `Δ=0` gives `u=q/3`, so again
  `q|3t`. ✓ `Δ<q/4` is just `q<4J`. It is a hypothesis, not a consequence of the arc lemma: the note's "so … by §2's
  elementary arc argument" only gives `Δ>0` (wording, fix 5).
* **Edge equality.** `b·3t′≡±a·3t`, so `bL_{t′}≡±aL_t`. Both sides lie in `[1,(a+b)Δ)`, so their sum is `<q` and
  their difference is `<max(a,b)Δ<q`. Hence `bL_{t′}=aL_t` over ℤ. ✓ The reverse edge follows by symmetry.
* **Part 1.** `L_end=V·L_start`, so a closed walk has product 1, and the reduced `V=L_end/L_start` has numerator and
  denominator at most Δ. ✓ This is mild: a nontrivial closed walk at a single unit would need `a≡±b`, hence `a=b`.
* **Part 2(i).** `2tu≡±1` gives `2L_tL_u≡±9`. `2L_tL_u∓9` is odd and divisible by q, hence `2L_tL_u≥q−9`. With
  `VL_t≤Δ` and `WL_u≤Δ`, this yields (8). ✓ The inequality holds for every V and W, but it is informative only when
  `V,W≥1`.
* **Part 2(ii).** The edge `t/2→t` has weight 2 and needs `3Δ<q`, which `Δ<q/4` gives. So `L_t=2L_{t/2}` is even,
  `L_tL_u∓9` is odd and nonzero, and `VW(q−9)≤Δ²`. ✓ This generalises the `A=2A′` step of §4 exactly.
* **Reciprocal application.** The vertices are `jr` for the prefix products j of m. Here `j²d|Y` (from `m²|Y/d`)
  activates with root `jr`. Both `|jr|` (`(c,a)=(j²d,1)`) and `|2jr|` (`(c,a)=(1,Y/(j²d))`) are Y:I costs. The other
  walk starts at `u=1/(2r)`, using `|1/(2r)|` and `|1/r|`, and `2·r·u=1`. So (8) gives `m(q−9)≤2Δ²`. ✓
  * Variant `m₁²|d`: start at `d/m₁²` with root `r/m₁`, `u=m₁/(2r)`, and walk to `m₂r`. Every intermediate
    `j²d/m₁²` divides Y. ✓ The per-prime condition `(l+1)Δ<q` must hold for the primes of m₁ as well (fix 1).
  * Squarefree variant: `d·e₁⋯e_i` activates with root `r·l₁⋯l_i`, and the edge weight is the integer `l_i`. ✓ This
    needs `d·∏_{i≤v}e_i | Y`, i.e. the **product** of the `e_i` divides `Y/d` (fix 1). The example "prime `≡4 mod q`
    doubles m" needs `3Δ<q`, which holds. ✓
* **(9).** The X walk goes `1/s→m/s` (W=m), and the C walk goes `s→ws` (V=w). `t=s` and `u=1/s` give `tu=1`, and
  `t/2=s/2` is the `d=X` root cost, with `|s|` from the first static row. Part 2(ii) then gives `mw(q−9)≤Δ²`. ✓
  * The coupling between the walks is only `s·(1/s)=1`. Each walk spends the square factors of its own integer (X or
    C), as the note says. ✓
  * `m=w=1` recovers (7), and m=1 in the reciprocal case recovers §2 part 2. Under `q<4D`, every hypothesis the proof
    uses is explicit: `3Δ<q`, `(l+1)Δ<q`, `Δ>0` and `q>9`.
* **"Choice order and gap".** Correct. If J is a candidate's cost and a conclusion fails under the hypotheses, then
  some used row has debt `<J`. That is a variational test, not a descent. ✓ The note says at `J=2` only q=7 is in the
  window. It should add that §5 is **vacuous** there, since it assumes `q>9` and (8)/(9) are void at q=7 (fix 4).
  The first q to which §5 can apply is `q=11` at `J=3`.

## 3. Independent replays (`/tmp/ldopusc.B8ch`, uv, `ulimit -v 2e6`, one process each, all under 15 s)

1. **Exact row identities.** I took 60 random primes `p≡1 mod 8` in `[10⁸,10⁹]` and every split `q≡3 mod 4` with
   `q³≤p`. For `j≤39` with `j²|C`, I built both C static rows. For `j²|X`, I built the X:I row and the X:II row. For
   each row I asserted:
   * integrality, `0<k<p`, `k≡3 mod 4`, `X_k=Gab` and `kc=b+ah²`;
   * the exact `Fraction` identity `4/p=…` from (2).

   26 326 rows passed, with 0 failures.
2. **Brute force of (9) and of the reciprocal (8), as pure modular statements.** I used the **minimal** cost sets, so
   J is as large as possible and the test is as hostile as possible:
   * for (9): `|s/2|,|s|,|2s|,|1/s|,|2/s|`, plus `|j/s|,|2j/s|` and `|js|,|2js|` along the chains;
   * for (8): `|r|,|2r|,|1/r|,|1/(2r)|` and `|jr|,|2jr|`.

   The range was all odd `q∈[11,259]`, all units, and prime chains from `{2,…,13}` of total length ≤3. I imposed
   `q<4J` and `(l+1)Δ<q`. Results:
   * (9): 1092 cases, 676 of them with `mw>1`.
   * (8): 1564 cases, 720 of them with `m>1`.
   * 0 violations.
   * The maximum of LHS/RHS is exactly 1, so both bounds are **sharp**, e.g. (9) at `q=41`, `s=15`, `w=2`, J=11 and
     (8) at `q=73`, `m=8`, J=19. Equality with `mw>1` occurred only for chains of 2s.
3. **Generic edge lemma, Part 2(i).** I ran 200k random trials (2038 met the hypotheses, 526 with nonempty walks).
   They used rational weights `a/b`, `a,b≤6`, including the non-prime integers 4 and 6 relevant to the squarefree
   variant. The edge equalities `bL_{t′}=aL_t` and (8) had 0 failures.

**Not checked.** I did not re-audit §§1–4 beyond the inputs listed in §1 (see reviews OPUS and OPUSB), nor the z127
asymptotic comparison. I did not check the Part 2(ii) generic lemma beyond its (9) instance. Composite and non-prime
`l_i` were covered only through the generic test. I did not test with real p beyond the row identities, because H and D
are not computable here.

## 4. Required fixes (all form or scope)

1. **§5 Reciprocal application, squarefree and `m₁m₂` variants.** Write `e₁⋯e_v | Y/d` explicitly as the product
   (with multiplicity). State that `(l+1)Δ<q` is required for every prime of `m₁` too. The same applies to "a product
   of actual factors … dividing X" and to C in (9).
2. **§5 notation.** The edge weights `a,b` clash with the slot letters `a,b` of (1), which are used in the same
   section in the (9) proof (`(a,c)=(1,j²)`). Rename them, e.g. to `α/β`. Also, `j` is a walk prefix while J is the
   minimum.
3. **§5 setup.** "with debt no larger than that integer" is ambiguous. Say: a row of debt at most `|t|_q` (resp.
   `|2t|_q`) in the space over which J is a lower bound.
4. **§0 Result and "Choice order and gap".**
   * Scope the new sentence: the multiplication of gains holds only in the window `3J<q<4J`, with `q>9` and per-prime
     `(l+1)Δ<q`.
   * State that (9) needs `q³≤p` and `J=D`, and that the reciprocal bound needs `J=H`.
   * Say that §5 is vacuous at `J=2`.
   * Optionally record that (8) and (9) are sharp as modular statements.
5. **§5 setup wording.** `Δ<q/4` is the hypothesis `q<4J`. Only `Δ>0` comes from the arc argument.
6. **§0 Review.** Update `none` to cite REVIEW_LEASTDEBT_OPUS/OPUSB/OPUSC at the export (orchestrator).

**Falsifier screens.** §5 adds no claim at odd squares, at numerator 8, at composites or for restricted families.
The F1–F4 table stays accurate. Label PROVED elementary is fine for §5, which uses no analytic input.
