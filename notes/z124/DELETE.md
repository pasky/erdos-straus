# DELETE — independent triple deletions cannot break symmetry at three

## §0

Result: At a prime `p≡1 (4)` missing `II₁`, on **any shortest approach to a specified negative Fricke midpoint of doubled winding three**, replacing one triple independently on each tape to reach winding two still gives a symmetric word. It is shortest at its own positive midpoint. A second such step cannot reach full II. At 7681 even the first step fails throughout this class. With a *free* partner instead, §5 gives the joint divisor tests remaining at **every** first drop, covering both ends and the middle.

Label: PROVED rel. [EISEN](../z114/EISEN.md) §§5,6,8,10, [MINWIND](../z115/MINWIND.md) §§5–7, [THREE](../z122/THREE.md) §8, [LOAN](../z122/LOAN.md) §2 and [HALF](../z123/HALF.md) §§1–5. Exact small finite checks §6 (one new engine, compared with the earlier MINWIND engine).

Scope: Two successive deletions of one unit of winding. Not a general prohibition on replacing one tape and refitting the other, deleting a larger piece, or changing the midpoint first. No supply of cost three, an unbased turn or a winning factor at general p. No ES or eventual ES claim.

Review: none

Triage: BARRIER-SCOPED

STATUS delta: none

|Screen|Application|
|---|---|
|F1 odd squares|The starting odd return uses the nonsquare sheet (EISEN (5)); a negative reduced midpoint also has `−p` square modulo its `3 mod 4` unit diagonal.|
|F2 numerator eight|Two width-two shears give 4 in §5. No even ET multiplier required; no 8-payment inferred at 241; 131 outside the prime class.|
|F3 composite zeros|The center/period geometry and primitive axis realization are used at prime level only; no rebasing inference at 4545.|
|F4 restricted|The rigidity result applies **when** `II₁` fails, including 3361, not when full Type II fails only. The §5 partner refit allows all multipliers; it is not restricted to ★ or the López lines.|

Screening: fixed p, no averaging or parity-to-class inference. The new obstruction is to an operation on shortest words, not to short words in general. The remaining exact divisor test is explicit below, not an assertion that the existence of an approach supplies its own exit.

## 1. Erasure and the midpoint

Use `A=[1,0;2,1]`, `B=[1,−2;0,1]`, `D=diag(p,1)`, `o(X)=E X E` with `E=[0,1;1,0]`. Both normalized tapes start and end A on any nontrivial directed O-return; `o` restores original g coordinates. Write `rev` for reversal in letters, without inversion. Star reverses the traversal and interchanges the normalized words. Start with a symmetric return `P=J J*` with tapes `T,rev T`, of cost n, so each tape has n B-runs. The Fricke midpoint M of J is an actual reduced cell. Assume `n=L(M)` as in HALF §1: the **least doubled winding at M**, not the global odd minimum or even the minimum over negative midpoints. A triple replacement takes three consecutive whole runs `C^i H^j C^k` to `C^l`, where `C,H` are different letters and all powers are positive. Choose the triple and l **independently** on each tape, requiring the resulting words to be an O-return.

**Lemma 1.** Such a replacement pair is the erasure of an actual directed winding-one loop in some retiming of P. Conversely, for `n≥2`, erasing such a loop has this triple form **if the loss on each tape is two switches**.

Indeed the replacement drops winding by one by the switch formula. On either normalized tape the quotient old times new inverse is conjugate to `C^(i+k−l) H^j`. Both traces agree, giving the same `j(i+k−l)` on both tapes. This is positive. Otherwise the homogeneous values of `Φ+2e` in EISEN (5) are zero on both images: for zero difference use a pure power; for a negative difference use cyclic permutation and possibly inversion to obtain a product of positive powers of `L=[1,0;1,1]` and `R=Lᵀ`, where `Φ=#R−#L+3` on powers and the exponent term cancels the linear part. Homogenization does not change the period, a homomorphism, and removes bounded conjugation errors. This would give winding zero for the quotient. Thus on each tape the replacement simply deletes a contiguous subword, splitting `i+k−l` letters between its two flanks.

To see that the deletions can be simultaneous, let c be the pair of lengths of the shorter words minus the two longest common suffix lengths, and d the pair of deleted lengths. Then c is a cut on the shorter path and `c+d` a cut on P, at the same downstairs cell by the suffix median of LOAN §2. On each tape c is at most the common prefix length, since there is a contiguous deletion. Thus c is also feasible on P, at that cell, and the two ordered cuts are realizable together. The intervening loop has winding one. Conversely such a loop reads one cyclic A-run and one cyclic B-run on each tape by MINWIND §6. Its erasure leaves another positive return. A contiguous deletion of this cyclic shape losing two switches is a whole-triple replacement, by the run argument in §4. In what follows we assume **two switches lost on each tape**, not zero on one and four on the other.

Every feasible cut of P is comparable coordinatewise with its distinguished midpoint cut by THREE (15). For positive M the same proof applies: the fixed half-turn interchanges the trees, paired private slits are disjoint, and the two midpoint coordinates sum to the common length. We use nonportal reduced M (`z≠0` below), so both prefix lengths are nonzero: the same extreme-cut exclusion by strict continuant dominance as in THREE §8 applies at either sign. An erased loop cannot lie entirely before the midpoint since removing it shortens the approach, nor after it by star. Thus we can retime the loop through M. Write it as

    X → M : V,       M → X : W,
    F = W_f V_f,     G = W_g V_g.                                  (1)

Both V and W are nonempty, though one tape can be empty on a piece. The loop rooted at M has normalized words F,G, satisfying

    M F = o(G) M,      M = [U,z;z,K],   UK−z²=p,   0<|z|<min(U,K).    (2)

Here use the **positive definite representative**, multiplying the actual lift by `σ=(−1)^n` if needed. The diagonals are odd, z even, and `U,K<p` by reduction. The original signed lift is `σ M`. At M the continuations on the two tapes of P are the reversals of the opposite prefixes. In particular `W_f` and `rev V_g` are prefix-comparable, as are `W_g` and `rev V_f`.

## 2. Rigidity at winding three and two

**Theorem.** Suppose `II₁` is absent, `n=2` or `3` and M is nonportal. Then every (1) losing two switches on each tape satisfies `G=rev F`. The erased return is symmetric.

At least one compared pair of words at the end of §1 is nonempty on both sides, since V and W and both full loop tapes are nonempty. By exchanging tapes if necessary let it be `W_f,rev V_g`. Thus the first letter of F equals the last of G. Each of F,G has two or three runs. For local computations simultaneous conjugation by `[0,−1;1,0]` exchanges A and B on both tapes, replacing `(U,z,K)` by `(K,−z,U)` and the initial D by `diag(1,p)` if used. It preserves the quadrangle and swaps the two letters and their sides. In particular this exchange is **not** supposed to fix O.

The skew part of `M F` gives a rational λ with

    o(G) = Fᵀ + 2λ [z,−U;K,−z].                                    (3)

Indeed `M F−Fᵀ M` is skew; multiply by `M⁻¹`. We need `λ=0`, equivalent to the claimed reversal. If both words have two runs, they have opposite initial letters; one common diagonal position is 1, proving this at once.

### 2.1. Unequal run counts

By star if necessary (`F,G` become `rev G,rev F`), and the local color exchange, take

    F=B^b A^a,      G=B^h A^e B^k.

The comparison `W_f,rev V_g` is still nonempty. By trace and (3),

    ab=e(h+k),      λ z=2eh,      a−e=λ U,
    λ p=a K+b U−2ab z.

So z and λ are positive (negative z would make the last right hand side positive). Consequently

    k=b−h+2bhU/z > b,       K=2zk−bU/e = 4Ubh+2z(b−h)−bU/e.          (4)

In particular `z/2 | bh` by coprimality with U. Here `z/2>1` at negative centers: otherwise `K≡3 mod 4` gives the symmetric one-turn solution `p=4s−(1+s)/t`, `t=(K+1)/4, s=Ut−1`. At either sign we have

    K > (2b+1)U + 2bz.                                              (5)

Indeed after subtraction the difference is `(4bh−2b−1−b/e)U−2hz`. For `h≥2` the coefficient is at least `4h−4≥2h`. For `h=1,b≥3` it is at least `b−1≥2`; for `h=1,b=2` odd K requires `e≥2`, again giving at least 2. For `h=b=1`, z must be 2, hence the center is positive. Then `U,K≡1 mod 4`, `e|U`, and `K=4U−U/e` implies `e≡3 mod 4`. Necessarily `U≥9` (neither 1 nor 5 has such a divisor), so `(1−1/e)U>4`.

Since the last letter of F differs from the first of G, either `V_f` or `W_g` is empty. In the first case `W_f=F` and `V_g=B^r`, `1≤r≤b`, by prefix comparison and `k>b`. The repeated cell X is `A^(−r) M`. **Its only possible directed continuation, all the way to M, is the r g letters B.** Indeed write

    A^(−r) M = [U,z; z−2rU,K−2rz].

The images of the f-A exit endpoints `0,1` are both in `(0,1)` by (5); those of the f-B exit `∞,−1` are both in `(−1,0)`. Under the inverse matrix the original g exit `∞,1` (normalized A) has images both greater than 1. The endpoint test is just that an edge with both endpoints on the same closed outer arc misses the other open quadrangle (EISEN §8; [VERIFY](../z123/VERIFY.md) §4). The remaining exit exists because V realizes it. Iterate for smaller r. Hence after W the path must revisit M, impossible on a shortest half or its star. It cannot terminate early at O: none of these intermediate matrices is diagonal. In the other case `V_g=G` and `W_f=B^r`, `1≤r≤b`; the repeated matrix is `M B^r`, the transpose of `A^(−r) M`. By star the approach before V must likewise have visited M earlier. This excludes the unequal case at any n under these hypotheses.

### 2.2. Both words have three runs

Exchange colors locally if necessary so that

    F=A^i B^j A^k,       G=A^e B^h A^l.

Equation (3) gives `j−h=λK`, `jk−eh=λz/2`, `ji−hl=−λz/2`. If `j=h` we are done. Otherwise `k≠e` and `i≠l` since `|z|<K`. The distinguished cut is inside an A-run of T: `W_f` begins A and `V_g` ends A, and the other compared pair, if nonempty on either side, also has letter A at the seam. If it is empty on both sides, all of F is after M and all of G before M, forcing `i=l` by prefix comparison. This too is impossible.

The B block of F on T and that of G on `rev T`, read back on T, must lie on **opposite** sides of this central A-run. To detail the possible cyclic splits, `V_f` ends with A if nonempty and `W_f` begins A; the B block is therefore either wholly before the midpoint on f or wholly after it, except if the cut between W and V splits the B block. In that last case both parts contain a B, so the lengths of A from the midpoint to the nearest B on *both* sides of T are `k,i` respectively. The other projection must have a B on at least one of these sides, giving `k=e` or `i=l`. The same argument applies to a split g block. Without splits, B on the same side in T would again give one of these equalities. Thus, reversing both tapes if necessary, both B blocks are before M on their respective projections. Reversal exchanges the pieces and signs of z, and preserves the two inequalities of exponents just used.

Now V ends in `B^j A^k` and `B^h A^l`; W has words `A^u,A^v` (zero allowed). In particular `u≤l, v≤k`. Write X,Y for the normalized prefixes before V. **Each of the two indicated B blocks is a complete run in its projection of P** in the triple-replacement case. In fact if V starts in B on f then `i=u≤l`, strictly since `i≠l`; after deletion there are still `l−u` A letters up to the following B. If X ended in B too the deletion would remove no switches on f, contrary to a triple replacement. Similarly on g.

With `D₀=D` or `diag(1,p)` according to the color exchange, the matrix at the two occurrences of the repeated cell gives

    o(Y)⁻¹ D₀ X = σ B^v M A^u,
    σ M = o(Y A^(−v))⁻¹ D₀ (X A^(−u)).                              (6)

The two possibly signed terminal powers in (6) are the key. We count the B-runs remaining in X,Y; deleting `A^u,A^v` does not change their number even formally. When `D₀=D` their total is `n−2`; when `D₀=diag(1,p)` it is `n−1`, since the whole first word then starts and ends B and has `n+1` B-runs, with the midpoint inside A. The following exhausts the possibilities for `n=2,3`.

* `D₀=D`, no B left: `σK=1` from the lower right, impossible. With one B left (`n=3`) exchange tapes so the signed prefixes are `A^x B^y A^w,A^s`, x,y positive. Then `K=4xy−1`, `z=2wK−2x`, so `w=0` by reduction and `2x<K`. The top left gives `4sx=p+U`, hence `s>0`. This is a genuine positive one-turn approach after all, contradicting minimality.
* `D₀=diag(1,p)`: if either prefix has no B, exchange so this is the second. Then `p|K` by the lower row, impossible. Thus `n=3` and both signed prefixes have the form `B^r A^x,B^s A^y`, r,s positive. Now `−K=p−4rs`, `z=2s−2Kx=−2r+2Ky`. Both x,y are nonnegative by reduction, and not both zero. Undo the color exchange: these positive words give an approach of doubled cost one, again impossible.

All positive approaches here are genuine: they satisfy the matrix equation to the same reduced cell, so generic geodesics read the two positive itineraries, as in HALF §1. The shorter approach need not be a subpath.

Finally if `G=rev F`, the two deletion intervals read back on T both have length `|F|` and meet the midpoint. Their union agrees with the periodic repetition of F, placing a period boundary at that midpoint: on one interval this is (1), and on the other it follows by reversal. Removing either interval therefore leaves exactly the same word. This proves symmetry of the output. ∎

## 3. What rigidity excludes

For the whole-triple operation the first output is not just symmetric. Its f replacement satisfies HALF §5 (take the appropriate orientation and merge the quotient with the other neighbor). Thus the output realizes the minimum through its own center, and the change is an actual unbased `C=1` contact between the centers. This even center is not O, of minimum zero. Nor can it be the opposite portal `diag(1,p)`: the inserted unbased turn of HALF §5 passes through the new center, and simultaneous color swap would give a based winding-one return with identical cyclic A and B counts on the two normalized tapes, exchanged in order by reversal. Such a return is `II₁` by EISEN (7) (equal middle powers). Indeed a `C=1` contact made by symmetric insertion has equal cyclic A counts and equal cyclic B counts on the two normalized tapes; swapping both colors preserves that property. Hence the even center is nonportal. Apply §2 again at two. A second independent whole-triple replacement paying Type II would again be symmetric, contrary to the absence of `II₁`.

## 4. Which sign changes actually give shortest deletions?

Conversely **every** contact of HALF §4, including one defined by unreduced matrices, lifts **each** shortest word pair at the cheaper end to a shortest word pair at the dearer end admitting a whole-triple deletion recovering the first word pair (except for the trivial `1→0` case). Indeed the costs differ by one. Insert the contact `V V*` at the cheaper midpoint on the shorter word; the new approach appending V is shortest at the dearer midpoint. Its f insertion is a cyclic permutation of `B^j A^i`. Removing this substring loses exactly two switches, since both words are symmetric and costs differ by one. If it is in three runs, delete the middle run and merge what remains of the flanks. In two runs, at least one complete run must be removed, since otherwise both runs survive and no switch disappears. Merge with the other neighbor, which exists since a nonempty output still starts and ends A. This is the claimed triple operation. The g word follows by reversal.

This also describes a joint arithmetic obstruction, rather than a prediction from the number of paths. Write a contact as in HALF (5)–(7):

    p = D₁ r (4kg−r) − 4g²,    D₁=xy≡3 (4),
    M₊=[xr,2g;2g,y(4kg−r)],     M₋=[−x(4kg−r),2g;2g,−yr],

with the lift congruences there. Use their reductions. If `II₁` fails and the negative end costs three, the positive end costs **two or four**. Only the former permits deletion to two. In that case *every* shortest approach at the positive end must obey the following simultaneous misses if full II also fails. No choice of a particular donor is assumed.

## 5. The operation that really can break symmetry

Allow **one** triple replacement on the cost-two f word, discarding the other tape and refitting it arbitrarily to a winding-one return. Write the five positive powers of f as `(u,v,w,t,s)` from A. These are exact alternatives, not only sufficient tests:

1. To retain `(t,s)`, put `q=4st−1` and let δ be the least positive representative of `−pt mod q`, equivalently of `t(4us−p)−u`. Then `δ | st`.
2. To retain `(u,v)`, reverse the word and use the same test.
3. To retain `(u,s)`, there is some `h | gcd(u,s)` with `m=⌊ph/(4us)⌋+1`, `(h,m)=1` and `4usm−ph | u+s`.

More precisely the listed condition in each case is necessary and sufficient. In 1 the new f word is `(L,t,s)` and its partner has middle j. EISEN (7) requires `j|st` and `qL=pj+s`. Conversely these suffice since `j|tL` follows modulo j using `q≡−1 mod j`. Multiplying by t modulo q yields `δ≡st/j mod q`, and `st<q` gives equality. Conversely take `j=st/δ` and use `(q,t)=1` to recover L. This allows wrap before testing the divisor; HALF (11) has the unreduced difference already dividing st. In 3 write the two middle powers as `md,hd`, with m,h coprime. Then `h|u,s` and `d(4usm−ph)=u+s` by EISEN (7); these also suffice, and `u+s<4us` gives the stated unique m.

For example at 3361 the HALF §6 input gives `(29,291,169,10,29)`. Here `q=1159, δ=1`, producing `(841,10,29),(1,290,29)`. The latter tape cannot be a whole-triple replacement by §3. The known difficulty at this prime was not the absence of a full Type II solution.

**Remaining fixed-p test.** To contradict a joint failure by this method, it would suffice to find an incident cost-three negative end such that its positive end is cheaper and some shortest approach there fails the simultaneous avoidance of 1–3. One cannot infer this merely from a sign change: the orientation matters, as do the residues on the actual outer runs. Worse, even supplying any contact is impossible at some hard primes (§6). A bypass could try a free partner already at the *first* replacement, where neither a repeated cell nor the symmetric contact is necessary. No such supply theorem is given here.

## 6. No first contact at 7681

By MINWIND §§6–7 any `C=1` unbased turn admits a reduced packet of that form with `g D r x<p`, `D≡3 mod 4`, r odd, `x≤y`, `r≤2gx`, `x+y=gDr`, `4xy=p+Dr²`. This condition includes the HALF §5 contacts and all `II₁` solutions. The new check below enumerates x first and recovers D exactly; the existing MINWIND engine enumerates D first and takes a quadratic discriminant. Its published `data/z115/minwind/trace.txt` already includes the 3361 row. At 13,37,97,181,193,7681 the list is empty; at 3361 the sole entry `(g,D,r,x,y)` is `(2,11,5,9,101)`. In particular 7681 is in `𝔐` (`121 mod 840`), and has full II via `7681=4·17·1·113−(1+113)/38`. The empty lists do not refute an eventual target.

```sh
ulimit -v 680000; timeout 12 uv run --offline --no-project python -B - <<'PY'
import sys
from math import isqrt
sys.path.insert(0,'scripts')
from z115_minwind_trace import reduced
for p in (13,37,97,181,193,3361,7681):
    assert p%4==1 and all(p%q for q in range(2,isqrt(p)+1))
    rows=[]
    for x in range(1,(p-1)//3+1):
        for g in range(1,(p-1)//(3*x)+1):
            for r in range(1,min(2*g*x,(p-1)//(3*g*x))+1,2):
                D,rem=divmod(p+4*x*x,r*(4*g*x-r))
                y=g*D*r-x
                if not rem and D%4==3 and x<=y:
                    rows.append((g,D,r,x,y))
    assert sorted(rows)==sorted((g,D,r,x,y) for g,D,C,r,x,y in reduced(p) if C==1)
    print(p,rows)
PY
```
