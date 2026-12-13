# Opus hostile review — z98 INDEX R2 (§§12–13 supplement)

**Assigned range:** `229abe7ee..0778bd397`, a single commit `0778bd397`.
- `notes/z98/INDEX.md`: §0, the Q1 edit in §11, and new §§12–13.
- `scripts/z98_index_unsigned.py`: new.

**Reviewer:** Claude Opus (cross-lab), 2026-12-13. This supplements the R1a, R1b and R1c reviews in the same directory.
**Dependencies relied on:**
- The §8 bridge (verified in R1b).
- Elementary arithmetic in (ℤ/15)^×.
- Citations I did not audit: `notes/z84/BUDGET_MULTI.md` §§2,6 and `notes/z92/ADVERSE.md` §1. They are cited as context only and nothing depends on them.

**Verdict:**
- Earlier scope is correctly carried: Q1 and the tuple order are fixed, and the §0 Result now says "Type I squared slot only".
- The §12 mod-15 exit criterion is correct on p≡1 (16), and the note correctly does not claim it for p≡9 (16).
- §13 is correct throughout:
  - the unsigned-split setup and uniqueness of I;
  - the positive-orientation payment;
  - the unconditional start at k=p−2;
  - the wrong-sign identities (C | g, I≥2, Iz<k, p<k²+k³/12);
  - the positive-wrap bounds (Iz<k, 4g | k+z, p<2k²+k³);
  - the I=0 decoder (X | d²).
- The negative examples at 1201 and the controls at 285121 replay exactly. I used a brute-force engine that does **not** use the note's bounds or decoder, and it agrees with the author's enumeration on every k at three primes.
- No errors and no required fixes.
- NULL triage for §§12–13 and no STATUS delta: agreed.
- No candidate ES proof or disproof is involved.

## 1. Earlier scope
- §0 Review cites R1c, and Q1 is addressed. §11 now states "squared slot only; the linear slot … is untested" and the replay tuple order (A,B,u,U,Y,V). This matches the script's (a,b,u,x,y,z) with x=U.
- The §0 Result accurately lists the §13 bound, the 2521 miss and the 285121 miss with their scopes. The labels are unchanged and appropriate.

## 2. §12 — releasing the ends; the mod-15 exits

**Seed.** p=4DAB−EY with Y≡3 (mod 4) forces E≡1 (mod 4). The seed Y=3, A=1, B=2, u=1, D=(p+15)/8 gives E=5 and needs p≡1 (8). The Type I seed is D=(15p+1)/8. So min E∈{1,5}, and E=1 is the §8 payment at level Y because A,B | M=DAB and A+B≡0 (mod Y). **Correct.**

**Exit criterion.**
- gcd(M,15)=1, because a common prime would divide p.
- (ℤ/15)^× has order 8, and ⟨2⟩={1,2,4,8} is an index-2 subgroup with −⟨2⟩={7,11,13,14}.
- If a prime l | M is not in ⟨2⟩, then l·2^t≡−1 for some t∈[−2,2].
  - For t≥0, take (u,v)=(l·2^t,1).
  - For t<0, take (u,v)=(l,2^{|t|}).
  - Both use only 4 | M, which holds exactly when p≡1 (16).
- Conversely, if every factor is in ⟨2⟩, no two divisors are opposite, since −1∉⟨2⟩. **Correct.**

**Replay** (`factorint`-based divisors; the direct opposite-residue test compared with the subgroup criterion):

| prime class | result |
|---|---|
| p≡1 (16), p<4·10⁵ | 8426 inventories (both M); criterion and direct test agree in **all 8426**; 5072 pay |
| p≡9 (16) | 319 of 8382 disagree, confirming the note's caveat |
| 285121 | M=71284=2²·71·251; 71≡11; u=284, v=1, r=251, t=19; the triple (71284, 386166741916, 1359742049) sums to 4/p exactly ✓ |
| 1201 | the two inventories are 2⁴·19 and 2³·563; 19≡4 and 563≡8 are both in ⟨2⟩, so there is no exit at 15 ✓ |

## 3. §13 — the minimum mixed arc

**Setup.**
- k/d=4−p/d∈(0,2) for 3≤k<p, so |p/(4e)−I|<1/2 and I is unique.
- A positive sign gives 4(I+1)=p/d+p/e+1/n, i.e. 4/p=1/((I+1)d)+1/((I+1)e)+1/((I+1)pn). **Correct.**

**Unconditional start.**
- All six hard classes mod 840 are ≡1 (24).
- k=p−2≡3 (4), d=(p−1)/2, e=(p−1)/6, n=(p−1)/4, I=2.
- k/d=2−2/(p−1); |p/e−8|=2−6/(p−1); the difference is 4/(p−1)=1/n. **Correct**, and wrong-sign.

**Wrong-sign identities.**
- C=kE−zD=p(D−E)−4(I−1)gDE: direct substitution of k=4gD−p and z=4IgE−p.
- gcd(C,D)=gcd(pE,D)=1 and gcd(C,E)=gcd(pD,E)=1, because p∤d (d<p) and p∤e. With C | gDE this gives C | g.
- I=1 would give p | C | g | d, which is impossible.
- (k−Iz)p=(I−1)kz+4IgC: multiply ke−zd=gC by 4I.
- d−Ie=(k−z)/4 is a multiple of g.
- Since z≥3, I<k/3. So 4IgC≤4Ig²<Ik²/4<k³/12, and p<k²+k³/12 (strictly). **Correct.**

**Positive wrap.**
- C=4(I+1)gDE−p(D+E) | g, by the same reduction.
- (k−Iz)p=(I+1)kz+4IgC.
- k+z=4(d−Ie), so 4g | k+z.
- Hence p<2k²+k³. **Correct.**

**I=0 decoder.**
- Write X=ke−pd=gC. Then gcd(k,D)=1, because gcd(k,d) | gcd(k,p)=1.
- So C | g and X | g² | d². The author's divisor enumeration over d² is therefore complete. **Correct.**

### Independent replay (own brute force, `/tmp/xr_arc.py`, not committed; every run ≤ 6.3 s except as noted)

My engine enumerates splits by brute force over e, independently of the note:
- **Wraps:** all e≤p/2, with I∈{⌊p/4e⌋, ⌊p/4e⌋+1}.
- **I=0:** either e∈(pd/k, 2pd/k] or n≤2d/k. This bound comes from the larger of the two remaining unit fractions, with no X | d² assumption.

Every split is verified in exact rationals. Every split is then asserted to satisfy the note's identities:
- wrong sign: I≥2, z≡3 (4), C | g, the displayed C formula, the (k−Iz)p identity, Iz<k, p<k²+k³/12;
- positive wrap: Iz<k, 4g | k+z, p<2k²+k³;
- I=0: X | d².

| check | result |
|---|---|
| author's script (0.4 s) | output as stated in the note |
| bounds sweep, all k, all 86 primes p≡1 (8) ≤ 2600 (I=0 for k≤60) | 1053 I=0, 950 wrong-sign and 679 positive-wrap splits; **every identity and bound holds** |
| author decoder vs my brute force, **all k** at 1201, 1657, 2017 | the split sets are identical for every k (30, 48 and 62 splits) |
| 1201: least k | 23, with two I=0 splits including (d,e,n)=(306,15980,143820). **No split of any orientation for k≤19** ✓ |
| 1201: start k=1199 | wrong-sign only: (z,I,e,n)=(399,2,200,300), (239,3,120,150), (47,13,24,25) ✓ |
| 1201: k=399 | only (79,4,80,100), wrong-sign; k=79 has no split ✓ |
| 1201: full z-descent tree from 1199 | visits {1199, 399, 239, 47, 79}; **no positive split anywhere**; 239 and 47 also have no split. The note's claim holds for every branch, not just the 399 path. |
| 285121: k=3 I=0 triple (d,pn,e) | exact ✓ |
| 285121: k=2159 split | z=31, I=67, e=1064, n=1080, exact; outside the cut (p<k²+k³/12) ✓ |
| 285121: wraps for all k≤143 (the whole cut) | none, using an independently justified e≤(p+2k)/4 (|z|<ke/d<2k) ✓ |

## 4. Findings

**No errors.** Optional items:

- **R1 (tautology of the proposed step).** The "falsifiable sufficient descent step" (a wrong-only k has a split at some smaller k′) is equivalent to "the least split has a positive orientation". The note says this ("would need the **least** split to pay"). It could say plainly that the step is a restatement, not a reduction.
  - EVIDENCE: I checked it on all 1491 primes p≡1 (8) below 6·10⁴, using the author's decoder, which I validated above. The least split **always** has a positive orientation, and the least k is ≤31: k=3: 1105, 7: 305, 11: 54, 15: 4, 19: 10, 23: 12, 31: 1.
  - So the minimum is decided entirely in the small-k window. There, as the note says, supply is the ordinary small-level Type I question and wraps play no role. This confirms NULL.
- **R2 (strength of the 1201 example).** The descent statement can be strengthened to "every z-branch from the start dies" (§3 table).
- **R3 (cosmetic).** The bounds are strict: p<k²+k³/12 and p<2k²+k³.

## 5. Per-result verdicts

| result | verdict |
|---|---|
| §§0/11 scope edits (Q1) | correct |
| §12 seed and min E∈{1,5} | PROVED, correct |
| §12 mod-15 exit ⟺ a factor outside ⟨2⟩ (p≡1 mod 16) | PROVED, correct; replayed on 8426 inventories; caveat for p≡9 confirmed |
| §12 285121 exit and 1201 inventories | exact ✓ |
| §13 uniqueness of I, positive-orientation payment, unconditional start | PROVED, correct |
| §13 wrong-sign: C \| g, I≥2, Iz<k, p<k²+k³/12 | PROVED, correct; replayed on 950 splits |
| §13 positive wrap: Iz<k, 4g \| k+z, p<2k²+k³ | PROVED, correct; replayed on 679 splits |
| §13 I=0 decoder X \| d² | PROVED, correct; the decoder equals brute force at three primes |
| §13 1201 / 285121 controls | EVIDENCE, independently replayed exactly |
| Triage NULL for §§12–13, no STATUS delta | agree |

## 6. Not checked
- I did not audit priority or context against `notes/z84/BUDGET_MULTI.md` and `notes/z92/ADVERSE.md`.
- The I=0 brute force in the bounds sweep was limited to k≤60; the decoder equivalence covers all k at three primes.
- The least-split statistic (R1) uses the author's decoder, which I validated, not my own brute force.
- I did not use Lean.
