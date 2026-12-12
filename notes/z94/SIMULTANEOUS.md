## §0
Result: Splitting one shell modulus gives a Type I donor with a quadratic cutoff; a negative 11 would force near-total splitting on two additional, linearly linked budgets. Label: PROVED (elementary, relative to `notes/z84/GEOM_LATTICE.md` Thm 1 and `notes/z91/HEIGHT.md` §10; finite lists and tests EVIDENCE, one Python engine)
Scope: Necessary restrictions at a fixed hypothetical prime failure; no conclusion of ES, even eventually.
Review: none
Triage: NULL
STATUS delta: none

## 1. Try to make the two factors cooperate

Keep p prime, 1 mod 24. The exact shell `GEOM_LATTICE` Thm 1, with positive integers e,b,d, has k=4ebd−p>0. Type II can use k|b+d, Type I can use k|4eb²+1. Try to win by splitting k between the two, not by manufacturing more negative factors. In particular allow the split to share prime powers. Put B=4eb. Suppose

    k=u v,    u | b+d,   v | 4eb²+1.

Then v is a unit mod B; u is too unless p|B, a case excluded here. Write

    z=(4eb²+1)/v,   f=(b+d)/u,    r=(p+4eb²)/u.

The latter is integral since p+4eb²=B(b+d)−uv. Then

    c=fz−b=(rz+1)/B,      t=(pc+b)/r=uc−bz,
    4ebc=rz+1,    b+c=fz,    pc+b=rt,    d=uf−b.

These are positive integer identities, using v+r=Bf (for t expand `r(uc−bz)=pc+b`). Conversely start with the first three equations in the last line; z divides 4eb²+1 since c≡−b mod z, r divides p+4eb² by multiplying pc+b by B. Multiplying z(v+r) out gives v+r=Bf, hence d=uf−b=(p+uv)/B. In particular r itself has a **Type I witness** with denominators ebf, ecf, rebc and a prescribed ordered ratio b/c≡−p mod r. No minimal-counterexample assumption. This differs from `notes/z91/AMPLIFY.md` §§5,8,9: the input is not arbitrary, and the ratio at r is imposed *before* a transfer. The converse also works if r>p. For r prime the input is smaller only when r<p.

**Simultaneous exits.** Define x=(4ec²+1)/z and w=(1+4epc²)/r, integers by the same substitutions. Then

    v x = r²+4ef²,    u w = p z²+4et²,
    u=4ebt−p z,       w=4ect−z.

Expand using rz=4ebc−1. At a failure we necessarily have all of

* z∤t and, if (r,z)=1, z∤p−1. Otherwise rz divides pc+b, giving a Type II solution at e by the exact f,b criterion (or `GEOM_LATTICE` II.b with divisor rz). In the coprime case use z|b+c.
* z≢1 mod 4eb **and** z≢1 mod 4ec. Indeed rz=4ebc−1, and r divides both p+4eb² and 1+4epc². Use II.b or II.d respectively. In particular neither v nor x equals 1.
* For **every** divisor j of u, j≢pz mod 4eb: otherwise u/j≡−1 mod 4eb, paying II.b, since u is a unit mod 4eb. For every divisor j of w, j≢z mod 4ec by the analogous II.d test. These use actual complementary factorizations, not just v- or r-local character conditions.

**Size.** With m=min(b,c), M=max(b,c), we have `4emM−1=rz≤r(m+M)`, so `4em≤2r+1/M` and `2em≤r`. As z|4em²+1 with complementary factor >1, every such mixed split at failure has

    1<z≤(r²/e+1)/3.

The odd complementary factor is even ≥5 when e=1 (−1 is square mod each prime dividing 4m²+1). Both b,c can also be taken coprime for the donor search: dividing by their gcd g and replacing e by eg² preserves rz, because g is coprime to rz and divides f,t. The reduction can be done **before** applying the tests.

## 2. First falsifier

For odd prime r a necessary sign for an aligned donor is (p/r)=−1: indeed `p≡−4eb² mod r`, `rz≡−1 mod 4e` gives `(−e/(rz))=−1` by reciprocity, and `(−e/z)=1` by z|4eb²+1. For the reciprocity step each odd prime ℓ|e has `(ℓ/(rz))=1` by `rz≡−1 mod ℓ`; if 2|e then rz≡7 mod 8. This same argument gives the Jacobi sign at composite r. The hope was to obtain the aligned donor at every negative r and then force payment of z. Even with **all** e allowed, the ordered slopes −b/c exhaust the nonsquares at 3,5,7,11,13 but miss 5,7,10,12 at 17 and 2,3,10,13 at 19. These are compatible with hard-prime classes by CRT and Dirichlet. Enumeration: for m=min(b,c) use 2em≤r, then **all** z|4em²+1 including the full product, M=(rz+1)/(4em), keeping M≥m integral, (m,M)=1 and z|m+M; use both orientations. No assumption of p failing enters this enumeration.

Preflight: `Z62_INVERSE` §§2–3, `Z62_INVERSEF` §§2–3, `Z68_U7F` §6, `Z68_U7O` §4 and `notes/z81/S_U7_FORCE.md` §§3–4 rule out inferring a class from signs, bounded shift information or a class-field menu. `notes/z89/OBSTRUCT.md` §§1–2,9,11 and `notes/z90/JOINT.md` §1 already link several levels and count aliases; the new split is **inside the modulus**. `notes/z91/HEIGHT.md` §§5,10, `notes/z92/COVER.md` §§1–2, `notes/z93/CRITICAL.md` §§6–13 and `notes/z93/DIRECT.md` §10 warn against relying on small-level charges, counts or interpolation alone.

## 3. Force both complementary factorizations when 11 is negative

Assume ES fails at p with `(p/11)=−1`. Use `notes/z91/HEIGHT.md` §10 Five, Eleven, Cascade: testing the full two families forces `p≡1 mod 5` and `p≡2 or 6 mod 11`. The aligned slope in §2 for either residue uses the same z=13, e=1. In fact (b,c)=(4,9) for 2, (9,4) for 6: `4bc=11·13+1` and `11|pc+b`. Thus **p≢1 mod 13**. Define

    p mod 11     A                D                  relation
       2         (p+64)/55        (324p+1)/55        D=324A−377
       6         (64p+1)/55       (p+324)/55         A=64D−377.

Both numerators are divisible by 11 and 5, and are exactly ru and rw from §1, in one order or the other. The gcd of A,D divides 29: it divides 377=13·29 and 13 would force p≡1 mod 13.

**Restrictions at every prime factor (PROVED).** All but at most two prime occurrences of A are 1 or 7 mod 16. In particular apart from these two they all split in ℚ(√2). All but at most four prime occurrences of D are 1 mod 9, so split completely in ℚ(ζ₉). Moreover in the first row p≡1 mod 16, in the second p≢25 mod 36. These are restrictions on the entire integers, not on small factors only.

Indeed the divisors of 55A cannot be −1 mod 16, and those of 55D cannot be −1 mod 36, by II.b, II.d at b,c. Reserving 55, no subproduct of A may be in `{15,3,13,9}` mod 16; none of D may be in `{35,7,13,17}` mod 36 (negate the inverses of divisors of 55). In particular A≡7 mod 16 since in the first row p≡9 mod 16 would give A≡15, and D≡19 or 31 mod 36 since in the second row p≡25 mod 36 would give D≡7. Outside 1,7 the only allowed residues on A are 5,11, and neither can repeat. For D the only possible residues outside 1,19 are 5,11,23,25,29,31. Their respective maximum individual multiplicities are 2,1,2,1,1,3 by powering into the forbidden set. Among 5,23,25 at most one **kind** can occur (pair products 7,17,35 mod 36). Without 31 this gives at most two of that kind plus one each of 11 and 29. A 31 excludes both 11 and 29 by multiplication. With just one 31 the bound is thus three; with two or more, `31²≡25` excludes 5 and 23, so at most three copies of 31 and one of 25. This proves four without computation. For the finer lists the script starts at S={1}, extends by each allowed a in nondecreasing order with `S←S∪aS`, deleting a branch if it meets the forbidden set. Track the total product separately and at the end optionally append one 19 (even pairs may be deleted); require total 19 or 31. The lists only record multiplicity of 19 modulo two: not every reinstatement of pairs is permissible.

**Pressure.** At 5212561 the first numerator has divisor 223≡−1 mod 16; at 963481 it has divisor 17519. In contrast 3361 passes both tests and the p≢1 mod 13 test. Thus even the two entire restrictions do not give a contradiction. This is neither a failure of ES at 3361 nor a test of every consequence of `HEIGHT`.

## 4. Replay and scope

`ulimit -v 2000000; timeout 30 uv run --offline --no-project python scripts/z94_simultaneous.py` (from repository root, exact integer loops, single engine). Screen profile for the last tests only: n≡1 mod 120, n≡2 or 6 mod 11. Source panels `data/z58/screens/`.

|Screen|Check|
|---|---|
|F1 odd squares|No aligned donor by the Jacobi sign of §2 on units. This is about the split of the strict shell, not all solutions at composite squares.|
|F2 numerator 8|The 4 in `4bc=144` is used with e=1, not an even normalized level. No 8/p claim (131,241); none of the 12 R₈ controls in profile.|
|F3 composites|Of the 285 controls, four in profile; 539281 passes the §3 tests. No prime-type exhaustion at composites.|
|F4 restricted primes|Of the 14 star and 38 G-star zeros, one and two in profile, respectively, all caught by the two displayed divisors. No implication from a line miss to a full miss.|

**Assessment.** B1–6: no fixed finite collection of donors can be assumed to suffice; the exact tie `r|pc+b, rz=4ebc−1, z|b+c` still requires an aligned donor, then a genuine exit. No count-to-pigeonhole, averaged lower bound, sign-to-class move, or growth extrapolation. §3 uses the failure of both types through `HEIGHT`; (only) the new two complementary exits there are Type II. The projected supply failed in §2 and each individual donor is a fixed congruence test, so enlarging the small-prime cascade does not look like the next attack.
