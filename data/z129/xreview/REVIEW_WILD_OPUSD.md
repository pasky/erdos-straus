# Hostile cross-lab review: z129 WILD §5 (commit 7c1edaca6)

Reviewer: Claude Opus (smart), independent of the Astra author. Scope: **only the final supplement**, i.e. the §0 line
"Result (§5)" and §5 of `notes/z129/WILD.md` as of `7c1edaca6` (diff `bb68117c0..7c1edaca6`; the diff touches only that note,
with no scripts or data). §§1–4 and the NF1 equivalence (4) ⇔ Type I/II from z113 TRYHARD were **not** re-reviewed.

**Verdict: ACCEPT-WITH-FIXES** (form only; the mathematics of §5 is correct and the label is, if anything, too modest).
Triage: METHOD-CX (a counterexample at one prime to a proposed descent step). It goes to the WAVES line, or is merged into
an existing FRONTIER §6 line. STATUS delta: none (agreed). No CLAIMED proof or disproof of ES is involved.

## 1. Line-by-line check

| claim in §5 | check | result |
|---|---|---|
| p=3049 is in a Mordell class | 3049 ≡ 529 = 23² (mod 840) | ✓ |
| the first signed level is 11 | (3/p)=(p/3)=(1/3)=1, (7/p)=(p/7)=(4/7)=1; p≡2 (mod 11) and (2/11)=−1; also checked by Euler's criterion for m∈{3,7,11} | ✓ (ℓ=11, m=ℓ≡3 (4), as in §1) |
| the only minimizing trial is direction 1 at (h,a,c)=(3,3,1) | C=3, so (a,c)∈{(1,1),(1,3),(3,1)}. The prices of direction 1 are 9,5,3; those of direction 2 are 5,9,4. Checked by hand and by machine | ✓ the minimum 3 is unique |
| b=278=2·139 | (3049+9)/11=278 | ✓ |
| every r is odd | 4dxy=r+L with L odd gives r≡−L≡3 (mod 4) for both L (p≡1 (4)). **The note does not give this reason** | ✓ |
| v=(py+x)/r gives 4dxv=p+(x+Lv)/y | from (4dxy−L)v=py+x | ✓ |
| x(4d−1)≤2p | **Not derived in the note.** For L=1: v≥1 and y≥1 give v(4dx−1)≤p+x, so x(4d−1)≤p+1. For L=p with y=1: v(4dx−p)=p+x, so x(4d−1)≤2p. For L=p with y≥2: either 4dx≤p/2, or x(8d−1)≤3p; both give x(4d−1)<3p/2 | ✓ (my derivation) |
| r ∣ 4dx²+pL | multiply py+x≡0 by 4dx and use 4dxy≡L (mod r) | ✓ |
| the script decides the question | It loops over all (d,x) in range and keeps only 139∣N. It writes r=139s with s ranging over **all** divisors of N/139 (so powers of 139 are included), imposes 4dx∣r+L, and asserts r∤py+x. Not imposing (x,y)=1 only enlarges the tested set. y≥1 is automatic | ✓ complete for r>0 |
| (4) at L=p, r=11, x=5, y=3, d=51 | 4·51·5·3=3060=11+3049; 3·3049+5=9152=11·832; gcd(5,3)=1 | ✓ |
| counts (99,400), (77,454) | replayed exactly, in the order L=1, then L=p | ✓ |

So §5 turns the infinite question ("is there any r with 139∣r?") into an exhaustive finite one by a proved reduction. The
answer "No" refutes the universal proposal from the old §4 "Remaining question" at a single prime, as claimed. Both
payment types (L=1, L=p) are covered, and so is the whole minimizer set (one trial).

## 2. Independent replay

I used a fresh `mktemp -d` scratch directory, `ulimit -v 900000`, `uv run --offline --no-project`, one process, <10 s.

* **The note's heredoc replays verbatim:** `99 400` / `77 454`, exit 0.
* **My own engine is structurally different.** It recomputes all local prices at m=11. It then enumerates **every** (4)
  solution at p=3049 for both L, with no 139 prefilter: it factors N=4dx²+pL by trial division, takes all divisors r with
  4dx∣r+L, and tests r∣py+x.
  * It finds 58 tuples (L=1: 22, L=p: 36), of which 50 have (x,y)=1.
  * No r is divisible by 2 or 139. Eight tuples have 11∣r, including the note's (p,11,51,5,3) and the L=1 tuples r=55
    and r=99.
* **The bound x(4d−1)≤2p was cross-checked against brute force.** I enumerated all (d,x,y) with 0<r=4dxy−L≤3·10⁵ for both
  L without using the bound. Every solution found was already in the bounded enumeration.
* **Negative r** (L=p, 4dxy<p) is not excluded by (4) as written. No such tuple has 139∣r and |r|∣py+x.
* **Stress tests beyond the note:**
  * The direction-2 minimizer (h,a,c)=(4,3,1) has cofactor 1109, which is prime. It is also never retained. So the
    counterexample survives the reading in which "minimizing" means per direction.
  * The cofactors of non-minimizing trials (1386=2·3²·7·11, 832=2⁶·13) do have retained primes (3, 7, 13, 11 all occur
    in coprime r). The refutation therefore depends on restricting to minimizers. That is how the proposal was posed,
    but it is worth one sentence.

Not checked:
* the NF1 equivalence (4) ⇔ ES Type I/II solutions (an upstream result);
* §§1–4;
* any prime other than 3049;
* the "Remaining question" (open, not claimed).

## 3. Required fixes (all form)

1. **§0 "Result (§5)", label.** "EVIDENCE (finite integer check, one engine)" understates the result. The finiteness
   reduction is proved in §5 and the check is exhaustive, so this is **CERTIFIED** (Python inline heredoc). The independent
   engine is this review, §2. Add to the Result line the scope "the unique minimizer; both types; positive r". Update
   `Review:` to point to this file.
2. **§5, display after "Indeed for any (4)".** Add the one-line derivation of x(4d−1)≤2p (§1 above). Also add the reason
   that r is odd (r≡−L≡3 mod 4).
3. **(4) in §4.1 / §5.** State r>0 explicitly. The script assumes it, and negative r with L=p is otherwise formally allowed
   (empty for 139 here).
4. **§5, counts sentence.** Say which pair belongs to which L ("L=1: (99,400); L=p: (77,454)").
5. **§5, "Remaining question".** The phrases "least signed level with local minimum >1" and "meaning that the *first*
   signed level already has minimum >1" describe different selections. Pick one. Also note that at 3049 gcd(r,bm)>1
   already holds via r=11, so 3049 is not a falsifier of the new question.
6. Optional: drop "hard" before "prime p=3049", or cite where it is defined. Mention that the per-direction minimizer
   cofactor 1109 is not retained either.

## 4. Assessment

This is a correct, honest and modestly labelled negative result about one proposed descent step. It makes no claim about
ES, and the scope sentence in §0 ("No disproof or proof of ordinary ES") remains accurate. It is not a barrier of broad
type: the falsifier is a single prime, and the reformulated question is left open.
