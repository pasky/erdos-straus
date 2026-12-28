# REVIEW_DELETE_OPUSB — hostile cross-lab review of `notes/z124/DELETE.md` at `b246aa709`

Reviewer: Opus (Claude), independent of the Astra author. Pin: `b246aa709` (diff `903e8d724..b246aa709` touches only
`notes/z124/DELETE.md`; no scripts or data were added). Primary scope: §0 scope/labels, §§4–6, the split between erasure
and free refitting, 7681 and the examples. §§1–3 (Lemma 1, the rigidity theorem, §3) were **taken as stated**: another
reviewer covers them. I only read them for what §§4–6 import.

**Verdict: ACCEPT-WITH-FIXES.** Triage BARRIER-SCOPED agreed. STATUS delta none agreed. I found no CLAIMED proof and no
major flaw in §§4–6. Every displayed identity I checked replays exactly. The fixes are about wording, labels and one
significance point that the note understates (F3 below): in a census up to 8000, the route this note studies does not
exist at 17 of the 20 primes where II₁ fails, and every one of those 17 has full Type II.

## 1. What was checked and how

| item | method | outcome |
|---|---|---|
| §5 test 1 (retain `(t,s)`): `q=4st−1`, `δ ≡ −pt ≡ t(4us−p)−u (mod q)`, `δ \| st`, `j=st/δ`, `qL=pj+s` | by hand, from EISEN (7) with `(u,v,w)→(L,t,s)`, `v′=j` | correct in both directions. The step `δ ≡ st/j` uses `(j,q)=1`, which holds because `j \| st` and `q ≡ −1 (mod st)`. Equality uses `0<st/j<q`. Sufficiency uses `(t,q)=1`. If `p \| q`, the least positive representative is `q ∤ st`, so the test correctly fails. |
| §5 test 3 (retain `(u,s)`) | by hand: with `l=md`, `v′=hd`, `(m,h)=1`, (7) gives `h \| u,s` and `d(4usm−ph)=u+s` | correct; `u+s<4us` makes `m=⌊ph/4us⌋+1` unique |
| §5 test 2 (reverse) | (7) is invariant under `(u,v,w;u′,v′,w′)→(w,v,u;w′,v′,u′)`; matrix replay `ret(3361,(29,10,841),(29,290,1))` | correct |
| §5 completeness | a five-run word `A B A B A` has exactly three whole triples, and these give exactly cases 1–3 | complete for one f-side triple |
| **§5 exactness, brute force** | For `p ∈ {541,1009,3361,7681}` and all `t,s ≤ 40` (test 1), and likewise all `u,s ≤ 40` (test 3), I enumerated every L (resp. l) allowed by the lower-left congruence `p \| 4·(product)−(outer sum)`, up to 60 lifts. Each candidate f word was accepted only if `E·D F D⁻¹·E` peels to a positive `A^x B^y A^z`. This matrix test is independent of EISEN (7). | **0 mismatches** in 6400 cases per test; 61 positives for test 1 and 40 for test 3 |
| §5 3361 example `(29,291,169,10,29)` | matrix: symmetric winding-two return ✓; its HALF §6 parent `(29,291,2,2,189,10,29)` is a symmetric winding-three return ✓; `q=1159`, `δ=1`, `j=290`, `L=841` ✓; `(841,10,29),(1,290,29)` is a return ✓ | correct. Tests 2 and 3 fail on this word, so test 1 is the only exit. |
| §4 lift (contact ⇒ deletion) | by hand, all placements of a rotation of `B^j A^i` between neighbours ending/starting in A or B | correct. Placements that change the switch count by 0 or 4 are excluded by the cost difference of one. The others are whole triples, as claimed. |
| §4 example cross-check | HALF §4: `(27,2,7)→12` removes `B^22 A^2`, i.e. `(i,j)=(2,22)` from `(x,y,r,s,k)=(1,11,5,67,2)`. HALF §6: `(2,2,189)→169` removes `B^2 A^22` (colours exchanged with the diagonals). This is the unique C=1 packet `(2,11,5,9,101)` at 3361. | consistent |
| §6 note script | rerun verbatim (`ulimit -v 680000`, 0.18 s) | output identical: empty at 13, 37, 97, 181, 193, 7681; `(2,11,5,9,101)` at 3361; assertion against `reduced()` passes |
| §6, third enumeration (mine) | Enumerate pairs `x≤y` with `x(x+y)<p`, which is MINWIND's reduction bound `gDrx<p` rewritten since `x+y=gDr`. Factor `k=4xy−p=Dr²` (r odd), with `D≡3 (4)`, `Dr \| x+y` and `r≤2gx`. | agrees at all seven listed primes |
| §6 7681 facts | `7681 ≡ 121 (mod 840)` ✓; `4·17·113−114/38=7681` ✓; my Type II search gives 10 tuples, none with `D₀=1` | correct |
| `data/z115/minwind/trace.txt` | contains `g D C r x y 2 11 1 5 9 101` at 3361 | ✓ |

Not checked: §§1–3 line by line (other reviewer). Also not checked: any computation of `L(·)`, shortest paths or midpoints;
the existence of cost-three negative midpoints at any prime; the cited THREE §8 and LOAN §2 inputs. The §6 sweep in F3 uses
a single engine of mine, cross-checked against the note's engine only at the seven listed primes.

## 2. Findings

**F1 (form, required). §0 contradicts §5.** "§5 gives the joint divisor tests remaining at **every first drop**" conflicts
with the note's own terms. In the note, "first step" means 3→2. §5 applies the free partner at the **second** drop
(2→1). §5's last paragraph even lists a free partner "already at the *first* replacement" as an untested bypass. Fix: "With
a free partner at the second drop (on any winding-two word reached by a first drop), §5 gives exact divisor tests for each
of the three whole triples (start, end, middle)."

**F2 (substance/wording, required). The "joint arithmetic obstruction" of §4 end / §5 is a restatement.** Tests 1–3 use
only the f word. They need neither symmetry, shortestness, the contact nor the midpoint. Hence "every shortest approach
at the positive end must obey the simultaneous misses if full II fails" is just the contrapositive of EISEN (7), and it
holds for **every** positive winding-two f word anywhere. The exactness (which I confirmed) is real. Calling it an
obstruction or a "remaining fixed-p test" suggests extra content that is not there. Fix: say explicitly that the tests are
f-local and apply to any winding-two f word. Then say that the only contact-specific content is *which* words (the
shortest approaches at cost-two positive ends of contacts) one is led to test. Also record that the g-side variant
(triple on g, refit f) is already covered: star maps it to an f-side triple on `F`.

**F3 (significance, required as wording; census recommended).** §5 says "Worse, even supplying any contact is impossible
at some hard primes (§6)". The primes in §6 are not hard: each has full Type II. More importantly, the missing contact
is the typical case, not an edge case. My enumeration covered all 499 primes `p≡1 (4)` up to 8000 (EVIDENCE, one engine,
agreeing with the note's engine at its seven primes). It finds:
* 20 primes with no II₁ (no C=1 packet with r=1): 13, 37, 97, 181, 193, 541, 673, 757, 1033, 1093, 1297, 1621, 1777,
  2293, 2473, 3361, 3877, 6481, 7681, 7753.
* At **17** of these there is **no C=1 packet at all**. Only 541, 3361 and 6481 have one.
* All 20 have full Type II (direct search).

HALF §§3,5 shows that **any** successful whole-triple deletion of a symmetric return exposes a C=1 packet. So at those 17
primes not just §2's class but the whole HALF §§5–6 route ("adjacent deletion to even cost, then an asymmetric exit", the
open question in the FRONTIER entry "Break symmetry at a minimum") is empty, and the route fails exactly where Type II is
easy. This is the most useful fact the note produces for FRONTIER, and §6 should say it. Fix: replace "at some hard primes"
with the census, or at least with "e.g. at 13, 37, 97, 181, 193, 7681, all of which have full Type II". Label it
EVIDENCE (or CERTIFIED once the author reproduces it with a second engine).

**F4 (label, required).** §6 is a finite exact computation. Label it **CERTIFIED** (two enumerations, the note's `x`-first
and MINWIND's `D`-first). Note in §0 that both rely on the MINWIND §6 reduction bound `gDrx<p`, so they are not
independent on that input. At present §0 calls everything PROVED, with "exact small finite checks".

**F5 (minor, recommended). 3361 partner tape.** "The latter tape cannot be a whole-triple replacement by §3" invokes the
two-step rigidity with all its hypotheses: shortestness at `[673,−2;−2,5]`, which is cited from HALF, plus nonportal and
no II₁. A hypothesis-free direct check is available: the three whole triples of `(29,10,169,291,29)` give words of the
forms `(l,291,29)`, `(29,l,29)` and `(29,10,l)`, none of which is `(1,290,29)`. State it.

**F6 (minor).** §4: "If II₁ fails and the negative end costs three, the positive end costs two or four" follows from HALF
(8) alone; the II₁ hypothesis is not needed there. The F4 screen row's "not when full Type II fails only" is confusing.
Suggest: "hypothesis is absence of II₁ (implied by absence of full II, and strictly weaker: 3361)".

**F7 (scope, no fix needed).** The §0 scope correctly excludes the following: free refitting at the first drop; deleting
a larger piece (e.g. a five-run change to winding one directly); changing the midpoint first; and non-minimal
approaches. Negative midpoints are automatically nonportal, because the 1 mod 4 lift has diagonals 3 mod 4. §0's omission
of "nonportal" is therefore harmless at cost three. At cost two, §3 supplies the portal exclusion. Lemma 1's "two
switches on each tape" holds automatically for whole-triple replacements, so the 0/4 split excluded in §1 does not
affect §0's statement.

## 3. Debate points (for the author; no fix required)

* The rigidity theorem (§2, taken as stated) matters only at primes that have a C=1 packet but no II₁: 3 of 499 up to
  8000. Elsewhere it is vacuous. This supports BARRIER-SCOPED, i.e. one merged line in FRONTIER §6 next to the z123 HALF
  line, and argues against more effort on symmetric deletion chains. The live question is the free-partner bypass at the
  first drop, together with a supply of winding-two words not obtained by deletion.
* §4's converse (every contact lifts each shortest pair at the cheaper end to a deletable shortest pair at the dearer
  end) together with §3 gives a clean bijective picture: first steps from a cost-three negative midpoint correspond to
  contacts whose positive end costs two. Worth one sentence in §0.

## 4. Replay code (bounded: <1 s each, <100 MB)

```python
# third C=1 enumeration (x,y first); MINWIND reduced packet with C=1
def c1_xy(p):
    out=[]; x=1
    while 2*x*x<p:
        y=x
        while x*(x+y)<p:
            k=4*x*y-p; r=1
            while k>0 and r*r<=k:
                if k%(r*r)==0:
                    D=k//(r*r)
                    if D%4==3 and (x+y)%(D*r)==0:
                        g=(x+y)//(D*r)
                        if r<=2*g*x: out.append((g,D,r,x,y))
                r+=2
            y+=1
        x+=1
    return sorted(out)
# §5 exactness: for each (t,s), L ≡ s(4ts−1)^(−1) mod p over 60 lifts; accept (L,t,s) iff
# G = E·diag(p,1)·F·diag(p,1)^(−1)·E is integral and equals A^x B^y A^z with x,y,z>0
# (A=[1,0;2,1], B=[1,−2;0,1]); compare with test 1. Same for (u,l,s) against test 3.
```

## S1. Supplement: delta `b246aa709..460f5c4b0` (final verdict on `460f5c4b0`)

The diff touches only `notes/z124/DELETE.md` (+25/−17). **Final verdict on `460f5c4b0`: ACCEPT.** Triage BARRIER-SCOPED
and STATUS delta none are unchanged. Commits covered: `b246aa709` (§§1–2 above) and `460f5c4b0` (this supplement).

Fixes from this review:
* F1 is fixed. §0 now says "free partner at the **second** drop", and the first steps are identified with the §4
  contacts.
* F2 is fixed. §5 states that the tests are f-local (no contact, shortestness or symmetry needed), and the g-side case is
  reduced by star. §4's "joint obstruction" wording is gone. The new §5 "Gap" paragraph calls the triple miss the
  contrapositive of EISEN (7).
* F3 is acceptable as done. The author did not add a census. Instead §6 now states correctly that at the six
  empty-list primes **no** HALF §5 symmetric whole-triple deletion exists at any winding (any such deletion would expose
  a C=1 packet), and that this is not a failure of Type II. "Hard primes" is gone. I replayed the six Type II witnesses
  `4Cxy−(x+y)/g=p` exactly. My 17/20 census up to 8000 stays in this review as EVIDENCE. Adding it to FRONTIER is
  optional.
* F4 is fixed. §6 is labelled CERTIFIED, the coverage is stated, and the shared `gDrx<p` bound is disclosed.
* F5 is fixed: the 3361 partner is checked directly against the three triple forms.
* F6 is fixed: "two or four" now rests on HALF (8) alone, and the F4 screen row has been reworded.

Controls: the §6 block at `460f5c4b0` reruns with identical output (`ulimit -v 680000`).

Other parts of the delta (§§1–2, Opus A's items, outside my primary scope) were checked by hand only:
* `τ(N)=pEN⁻¹E=[a,−c;−b,d]`, `τ(Nᵀ)=[a,−b;−c,d]`, `SMS⁻¹=[K,−z;−z,U]`, `SAS⁻¹=B` and `SE=−ES`.
* The corrected `D₀=diag(1,p)` bullet. Multiplying out `B^y A^s diag(1,p) B^r A^x`, using `o(B^s A^y)⁻¹=B^y A^s`, gives:
  * lower right `p−4rs=−K`;
  * lower left `2s−2Kx`;
  * upper right `−2r+2Ky`.

  This matches `−M` with off-diagonals `−z`, so the sign fix is right.
* The added justification that V and W are nonempty, the `m_f j_f=m_g j_g` trace wording, and the remark that
  Lemma 1's converse is not needed: read only, with no objection.

Not checked: the rest of §§1–3, as before.
