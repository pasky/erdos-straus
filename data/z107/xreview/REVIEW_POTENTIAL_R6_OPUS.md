# Cross-lab hostile review R6 (Claude Opus): z107 `notes/z107/POTENTIAL.md` §13 and citations, 3ae85c546..29db0414e

**Reviewer:** Claude Opus 5.5. This is an audit only; I originated nothing new.

**Range:** a single commit `29db0414e`, changing the note only. It adds:
- the §0 "Last attack" line;
- a hash-free Review line;
- §13, the two-chain scale gap.

**Limits:** STOP was absent at the start and the end. Time-boxed; there is nothing to replay.

## 0. Verdict

**ACCEPT, as PROVED relative to the divisor bound (and §10's counting for the large-h half). I found no mathematical error. No required
fixes.**

**R5 citation item C1 is resolved.** The Review line now names the review files without commit hashes and records "O2 corrected on
integration". It also states accurately that R4/R5 checked structure and dominant terms.

## 1. §13 logic, re-derived

**(12).**
- `h|pS−1` is the positive sign at h.
- `j|pS+1` and `S|pj+1` come from the second chain equation `2Sjr′=p(S+j)+1`.
- `S|(ph+1)²` comes from the price (7): `S|aQ²|(aQ)²` with `aQ=ph+1`. ✔

**g, D, B.** All re-derived:
- `D|g` holds because `⌊e/2⌋≤⌈e/2⌉`;
- `g|ph+1`;
- `j≡h (mod g)` from `pj≡−1≡ph`;
- `Bh≡1 (mod g)` from `jB≡1`;
- `h≠j`, else `h|2`. ✔

**Short-factor counts.**
- At fixed (h,S,F), p lies in one class mod `ShF`. These moduli are pairwise coprime: `(h,F)` divides 2 and both are odd, and S is a
  unit modulo h and F.
- The main-term sum works because at least one of h,F is `≥√g`: the case `F≡h`, `F≠h` and the case `Fh≡1`, `Fh>1` both rule out two
  small values.
- This gives `X log X(S^{−5/4}+log X·S^{−3/2})` per S, and `O(X(log X)²U^{−1/4})` in total. ✔
- Rounding errors: for `g≤X^.4`, `O(√X)` choices of F per (h,g,D) gives `X^{.95+o(1)}`. For `g>X^.4`, the short case
  `min(n,l)≤X^.9/g` also gives `X^{.95+o(1)}`. ✔

**Overflow quotient (13).** Multiply `(h+gn)(1+gl)=h(pS+1)` and use `ph=gm−1`, `S=gD`. This gives `hl+n+D=g(mD−nl)`. ✔
- `l≡−m (D)` follows from `B≡−p (mod S)`, itself from `jB≡1` and `pj≡−1` mod S.
- `n≡−hl (D)` follows from `D|g`.
- Hence `D|hm²−b`.
- **Non-vanishing.** If `D>hm`, then `n≥hm` and `l≥D−m`, so `nl≥hm(D−m)≥mD` (because `D>hm≥hm/(h−1)`), contradicting `b>0`. Hence `D≤hm`
  and `0<hm²−b`. The argument needs only h≥2. ✔
- **Sizes.** `max(n,l)≪X^.1hD`, `b≪X^.1h²` and `m≪X^.6h`. The divisor-bound counts give `X^{.9+o(1)}` in total. ✔

**Large h, modest S.** §10's first-column count works at any integer S (powers of 2 are not needed), using `h>2S`. It gives
`X^{.97+o(1)}` summed over `S≤X^.01`. For `h>X^.7` the cost is `X^{.6+o(1)}S³`. ✔

**Coverage.** The two excluded regions, `h≤X^.05` with `S≥U` and `h>X^.05` with `S≤X^.01`, are exactly the complement of the stated
dichotomy. The quantifier ("all but (11) primes; for each, **every** paying pair") is justified, because the count bounds the projection
to p of all configurations. ✔

## 2. Final sections and scope

* `U=(log X)^16` gives `O(X/(log X)²)=o(X/log X)` exceptions. With `U=exp(t³)` the loss on the §12 thin set is negligible against its
  `X·exp(−O(t²))/log X` size. ✔
* **§13 "Final scope"** is stated correctly:
  - this is a restriction on *where* a payment can occur, not a pointwise or all-level obstruction;
  - it does not cover S synthesized without a second row;
  - no supply of a new pair and no successful descent is established;
  - no ES conclusion.
* **§0 "Last attack"** ("PROVED (rel. divisor bound) outside a sparse exceptional set …; not an all-level or pointwise obstruction")
  matches §13. *Optional:* add "and §10's counting" to that label, since the large-h half reuses §10.

**Triage.** METHOD-CX, STATUS delta none: agree. With R1–R6, every section of POTENTIAL (§§1–13) now has a cross-model review.
