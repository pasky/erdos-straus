# Hostile cross-lab review (Opus): z136 CLIMB §7 at `b5395ff98`

Reviewed: `git show b5395ff98:notes/z136/CLIMB.md`. The diff `fe0055107..b5395ff98` touches only this note (no scripts or data). Scope as assigned: **§7, the finite falsifier at p=2521, and its consequences**, plus the §1 valuation dictionary and the §3 numbers that §7 relies on. **Not reviewed:** §§4–6 (density theorem, BV/PNT bookkeeping, (6)–(9)), §2 beyond a consistency check, the §0 screens, the HELIX/ALLOY/OFFSET interfaces, priority.

**Verdict: ACCEPT-WITH-FIXES** for §7. The finite claim is true; my independent exhaustive replay confirms it. The hand argument is correct in substance but has two small unstated hypotheses and one false side remark. §0 does not record §7 at all. No ES claim; nothing to alert.

## 1. Independent replay (own code, scratch `mktemp -d`, uv, one process, under 5 s each)

1. **Type I census at 2521.** Two independent enumerations: (i) the note's x-parametrisation over `631≤x≤1260`; (ii) a direct search over `x≤y`, `x∈(p/4,3p/4]` with `4/p−1/x−1/y=1/z`, `p|z`, `p∤xy`. Both give exactly the six rows `(53,3,329,4), (29,2,163,11), (326,1,29,2), (47,7,159,2), (11,17,91,4), (19,27,43,2)`. Each satisfies (1), with `R=83,15,15,83,27,35` and `K=23,31,87,111,471,1583`. I also checked the note's range claim by hand: `KH=p²+4At²` and `t<p` give `K<p` except when `a=b=1`, which needs `p≡3 (4)`. So the census is complete.
2. **Full search of (2), not via (3) or (4).** For each row and each slot Y, X(K), XH(H) I checked `gcd(L,Z)=1`, `L|u+v` and `uv|Z`. I then enumerated all pairs `(ν_q(g), ν_q(M))` with `|m|+max(|ν r|,|ν s|)≤ν_q(Z)` at every prime of Z. This set is finite and complete, because primes outside Z cannot occur. I tested `r²≡−M (L)` and classified each solution by overrun `B(M)B(r)B(s)∤Z`, by `B(M)|A`, by unit root and by `M≡−1`. Results:
   * **Y:** solution counts 0,4,4,0,2,2, and **no overrun** in any row. Unit roots and reserves `≡−1` were allowed; they do occur, for example on rows 2 and 3.
   * **X:** solutions occur only on row 1 (4, two with overrun) and row 3 (2, none with overrun). **No overrun with `B(M)|A`.** Row 1 has the overrun pairs `(3/2, 2/p, 53/2)`, which is the note's example, and `(p/2, 2/3, 2/53)`.
   * **XH:** **zero solutions of (2) at all**, in all six rows, even without the residual or overrun qualifiers.

   So every §7 assertion holds. The XH result is stronger than stated: there is no opposite pair at all, and no residual qualifier is needed there.
3. **§1 dictionary.** I brute-forced local valuations for `α,n≤3` and both placements of the letter (in u or in v). This confirms that (2) ⇔ `|m|+|h|≤α+min(k,n−k)` under the stated normalisation, that overrun ⇔ `|m|+2|h|>α`, and the j-range table row by row (0 mismatches).
4. **Printed residues.** The §3 products `18,4,37,65,74 / 16,78,82,90,4 / 15751,26013,29975,5102,19342` and the §7 H-row products `21979,…,35850` (in lexicographic `(i,j)` order) all reproduce. I also confirmed `163≡−1/8` mod 5 and mod 29, and `K=87` on the A=326 row. The §3 conclusion for `(47,7,159,2)`, that no solution of (2) exists on any slot, is independently confirmed by item 2.
5. **Example check.** `B(r)B(M)=636 | 636p`, `B(s)B(M)=212p | 636p`, the product `1272p∤636p`, `B(r/s)=12p∤6p`. Correct.

## 2. Line-by-line on the §7 hand proof

* "For prime A, if B(M)|A then overrun requires c to use A (at all other primes h=0)". This is correct. With the normalisation, `h≠0` only at `k∈{0,n}`, where `min(k,n−k)=0`, so at α=0 primes `h=0`, even when `n≥2`. I first suspected a gap at the X rows with `t=4`; it is closed by this fact.
  **But the step "thus M=1" silently needs A∤uv.** If `A|uv`, the bound at A becomes `|m|+|h|≤1+min(k,n−k)`. Then `h=±1, m=±1` (that is, `M=A^{±1}`) is allowed, and the conclusion fails. The hypothesis holds for all five prime-A rows on all slots: A divides none of a, b or t, by inspection. It matters in general. At p=409, the row `(7,3,112,5)` has prime `A=7 | b` and *does* have Y overrun (my side run). **Fix:** state `A∤uv`, checked on every row.
* "On the A=326 row all three budgets are squarefree": **false.** `Z_X=Apat` and `Z_XH=Apbt` contain `2²` (both `A` and `t=2` are even). The inference still goes through, because what it needs is `uv` squarefree, which makes `gcd(d,uv/d)=1`: `uv=2p` and `29·2p`. **Fix:** replace this with "uv is squarefree on all three slots".
* Last row on Y, "to escape one must use 3 in M". This is correct once normalisation forces `h=0` at 3 (`n=3`, so the interior k have h=0 and the endpoints have min 0). The mod-5 step works because `ab≡1 (5)`, −1 and 19 are squares and 3 is not. The text writes `C d²≡−a² (35)`, which is equivalent to (3).
* The A=326 case analysis, `C=2^i163^j` with `|ij|=2`, is complete: c uses one prime with m=0 there, and M is nontrivial at the other, since M=1 is killed by `L≡3 (4)`. `L≡3 (4)` holds on every slot, because `R≡3 (4)` from `pR+1≡0 (4)`, and `K≡H≡R (4)`.
* Consistency with §2: there is no Type I row at 2521 with `4|A` (the A=326 row has `2∥A`). This agrees with the §2 identity branch being unavailable, so it is a good internal cross-check.

## 3. Scope, labels and form (required fixes)

1. **§0 omits §7 entirely.** The Result, Label and Scope lines describe §§1–6 only. **Fix:** add one Scope sentence, e.g. "§7: at p=2521, no Type I triple is recovered by an overrunning opposite pair on Y (unit roots and paying reserves allowed), nor on X or XH with `B(M)|A`." Label it as a finite exact check: CERTIFIED, with the engine being the author's hand argument plus this independent exhaustive replay. Update Review to point here.
2. **State which positives remain** so that 2521 is not read as a failure of the opposite-pair method there. Y does have disjoint (non-overrun) opposite pairs on rows 2, 3, 5 and 6, and X has overrun pairs without the residual qualifier. The note already says "no claim against disjoint pairs"; it should add that such pairs *exist* at 2521.
3. **Optional strengthening:** on XH there is no solution of (2) at all for any of the six rows.
4. Fix the two hand-proof points in §2 of this review (A∤uv; "budgets squarefree" → "uv squarefree").
5. Context, not a fix: the phenomenon is prime-specific. At 409 and 3361 several rows have Y overrun, for example `(52,2,117,1)` at 409 with `4|A`. This is consistent with §2, and §7 correctly claims nothing beyond 2521.

**Triage:** §7 is a scoped METHOD-CX/DATA item inside the note's BARRIER-SCOPED/METHOD-CX class. STATUS delta none: agreed. No claimed proof, no major flaw, no service issue.

**Coverage pinned:** six-row census (two methods); exhaustive (2) search on all 18 row×slot presentations; §1 local dictionary for α,n≤3; all printed residues in §3 and §7; the example. Not covered: §§4–6, §2 identities beyond the 4|A consistency check, §0 screens F1–F4, cited z135 notes.
