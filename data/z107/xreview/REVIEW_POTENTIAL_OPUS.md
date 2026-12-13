# Cross-lab hostile review (Claude Opus): z107 `notes/z107/POTENTIAL.md` at 03f9e83ef

**Reviewer:** Claude Opus 5.5. This is an audit only; I originated nothing new.

**Material:**
- `notes/z107/POTENTIAL.md`;
- `scripts/z107_potential_bank.py`;
- `scripts/z93_direct_donors.cpp`;
- `data/z107/potential/bank.txt`.

All were extracted with `git archive 03f9e83ef`.

**Limits:**
- STOP was absent at the start and the end.
- Runs were bounded under `timeout` and `ulimit -v`.
- One optional brute force (below) hit its 900 s limit. Per instruction it was **not** enlarged or rerun.

## 0. Verdict

**ACCEPT, with one link fix. No mathematical error.**

**Decisive finite claims, independently confirmed:**
- **59929:** minimum single-donor price 2, the best two-donor ratio 54, overlap 2.
- **2521:** overlap 1, and all 9 target lcms divide the global bank.

| item | verdict | check |
|---|---|---|
| bank M even and divisible by p; `H=4M/p`; a pair state gives `1/(M/A)+1/(M/B)+C/M=4/p`; cost `e(C)=C/gcd(C,M)`; e=1 ⇔ ES triple | correct | re-derived |
| scaling the bank preserves cost (not a strict move) | correct | |
| bottom-layer lemma, existence: a donor `(u;v,w)` gives `(2M/v,2M/w,2M/u)`, of cost 2 | correct | re-derived; **checked numerically for every donor at all seven primes 73…59929** |
| bottom-layer lemma, converse: cost 2 ⇒ `C=2d`, `M/d=u` odd ⇒ `(u,2M/A,2M/B)` is a donor (`2M/A` is always even since `A\|M`); in the maximal bank this forces A, B even, i.e. an initialization; in a partial bank an odd A or B gives a donor with one more factor 2 | correct | re-derived. The brute-force check of *all* cost-2 states at 73 and 193 **timed out (900 s), so it gives no independent coverage**; the converse rests on the proof only |
| "reverse transfer works iff some target lcm divides M" | correct | three divisors of M summing to H ⇔ a target with denominators dividing M |
| 2/p parity: exactly two or three odd entries is impossible; all-even triples halved = all ES targets | correct | parity of `p(xy+yz+zx)` |
| enumeration completeness: `p/2<x≤3p/2`, `(ky−N)(kz−N)=N²`, `ky−N∈[1,N]` for `y≤z`; divisors of `x²·{1,p,p²}`; deduplication at x=p | correct | C++ loops read; bounds fit in 64/128-bit |
| finite table `bank.txt` (10 primes) | reproduced | author-engine replay byte-identical (this run and the main replay) |
| independent engine (Python/SymPy factorization of `N=px`, all divisors of `N²` up to N; **not** the z93 C++) at 73, 193, 409, 577, 2521, 3361, 59929 | matches | rows (one-odd/all-even), lcm counts, price, overlap, global and the 59929 pair ratio all agree. **Not independently replayed:** 120121, 285121, 876481 (author-engine replay only) |
| 59929 named pair: halved slots `15022=30044/2`, `24242539009=48485078018/2`, the third slot recomputed | correct | arithmetic checked |

## 1. Classification and arithmetic links

* The donor class (one-odd 2/p triples) and the target class (all-even, halved) are exactly the two parity types that occur. The
  bijection between all-even 2/p triples and 4/p triples is the halving.
* The cost-2 layer of the **maximal** bank is exactly the set of donor initializations, up to swapping A and B. In partial banks it
  can also contain states that certify new donors.
* The §0 phrase "the whole nonterminal bottom layer is known" should therefore be read for the maximal bank. §1 states this
  precisely; the §0 sentence does not. This is optional wording (O1).

## 2. Status of the old donors and the citations

* **Relation to the earlier donor work.** z93 `DIRECT` §§6–8 tested *chord* interpolation of two one-odd donors and closed with "I
  retire the donor approach" (line 137 there). POTENTIAL reopens the same donor population under a different move: arbitrary
  three-slot jumps in the divisor lattice of the bank, with no chord, ratio or midpoint condition.
  - The note states this distinction.
  - It reuses the z93 enumeration engine, as declared.
  - The 2521 overlap result is consistent with z92 `COVER` §§9–10, where one-odd representations at 2521 fail the opposition test.
  - Neither earlier result is contradicted.
* **Required link fix (L1).** `notes/z99/RECORDS.md` and `notes/z102/RECORD.md` are **absent** at 03f9e83ef. They exist only on
  `campaign/z107`, as the note discloses. Before merge, either pin them as `campaign/z107:path` (or a hash), or make sure the merged
  tree contains them.
  - The other citations (`EXTREMAL_ES.md`, `notes/z85/DESCENT.md`, `notes/z92/COVER.md`, `notes/z93/DIRECT.md`, `notes/z105/CLOSURE.md`
    §§19–25) resolve at this hash.

## 3. Scope

* §0 correctly says "a proposed descent at a fixed ordinary prime, not a proof of ES or an induction result" and that the bank is a
  restricted search.
* **Prices.** The single-bank failure at 59929 and the two-donor success are diagnostic prices that **use targets**. They are not
  initializers, as §2 says.
* **Label.** "CERTIFIED (… no independent replay yet)" is now partially superseded. The six primes up to 3361 and the decisive 59929
  are independently replayed here; 120121, 285121 and 876481 are not. Update the label to say exactly that (O2).
* **Screens.** The F1–F4 and B1–6 rows are appropriate. Halving once is indeed the only 2-adic step, and nothing about 8/p is
  claimed.

## 4. Fixes

* **Required:**
  - **L1:** pin or provide the z99/z102 citations.
* **Optional:**
  - **O1:** in §0, write "the whole nonterminal bottom layer of the maximal bank".
  - **O2:** update the CERTIFIED label with the independent-coverage statement above.

**Triage.** METHOD-CX, STATUS delta none: agree.

## Appendix (throwaway, `/tmp/z107p`, not committed)

- **`indep.py`:** independent SymPy enumeration plus all `bank.txt` statistics for the seven primes up to 59929, and the
  donor-initialization check. Ran in 8 s.
- **`bottom.py`:** exhaustive cost-2 state check at 73 and 193. **Timed out at 900 s; no result used.**
