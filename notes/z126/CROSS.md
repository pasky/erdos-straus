# CROSS — changing the trace at a determinant-p crossing

## §0

Result: A two-candidate Type I test at a positive diagonal crossing works both inside a shortest symmetric return and by changing the trace at a lone unpaid inverse mark.

Label: PROVED (elementary test, §1); geometric interpretation rel. [OFFAXIS](../z124/OFFAXIS.md) §§1–4 (inverse channel, normalization, uniqueness), [TILT](../z124/TILT.md) §1 and [SEAM](../z123/SEAM.md) §1 (positive words and realization). Finite arithmetic CERTIFIED (Python and independent Opus replay, rel. OFFAXIS (4) for ranges; coverage in review), symmetric minimality rel. [GEOM_LATTICE](../z84/GEOM_LATTICE.md) §§7,12 and [THREE](../z122/THREE.md) §8.

Scope: At an arbitrary prime the *test*, not a passing crossing, is supplied. No new ES coverage is claimed. The decrease is in the minimum root, **not** in the numerical trace. No proof of ES or eventual ES.

Review: [Opus 5.5](../../data/z126/xreview/REVIEW_CROSS_OPUS.md), `85d6cc066`, ACCEPT-WITH-FIXES on §§1–3 of `b754f4897`; director applied fixes, arithmetic replayed, no new review of upstream geometry. The author session was interrupted. Only the completed, reviewed sections are retained; no infinite-family assertion.

Triage: NULL (positive transfer; scoped method control in §3)

STATUS delta: none

|Screen|Where used|
|---|---|
|F1 odd squares|The input odd return uses the nontrivial sheet. Even without one, the output requires the Type I multiplier to have negative character by GEOM_LATTICE §3; that criterion fails at odd squares.|
|F2 numerator eight|The two widths give 4; no extra even multiplier is forced. No inference at 241; 131 outside the prime class.|
|F3 composite zeros|Primality makes Q a unit against k in §1 and pins traces. No narrowing of the winding at 4545: even the all-unit winding-three pair with undoubled first list `(1,3,7,1,1,10,1241)` and its reverse (parallel MIN control) does not give a formal one.|
|F4 restricted|The output is Type I; no use of ★, `II₁` or the least nonresidue as a paying level. At 3361 general II holds but symmetric one fails. At 7681 the input is symmetric-minimal at three, **not** globally odd-minimal.|

**Screen.** This is a fixed-p operation on an actual determinant, not a surrogate average, generated subgroup, or signed-to-positive accessibility claim. The tied division remaining in §1 is of `q+uA`, with a second factor check against B. No fixed menu, generic congruence cover or near-square exemption. Compare the direct-channel matching in [CORNERS](../z125/CORNERS.md) §2 and the depletion at one inverse trace in its §4: here both the old coordinates and the old squarefree multiplier may change. The two-candidate argument is related to TILT (8), but now for an inverse exit and using a modulus on each of **different** factors.

## 1. The crossing test

Let `p≡1 (4)` be prime. Use a determinant with opposite off-diagonal signs and equal diagonal signs, recording the magnitudes as

    p = q Q + 4 A B,      q,Q odd,     q,Q,A,B > 0.                    (1)

In the original relative chart of SEAM the two diagonal geodesics really cross: the images of zero and infinity are on opposite sides of zero. Thus when found on two positive prefix lists this is an actual cut, since the two tile interiors overlap. Permuting either pair of magnitudes is allowed **arithmetically**; the given path is not conjugated into a different positive path. At a signed matrix we use only (1).

Choose an odd `u>4B/Q`. Our default is the **least** such u, so `t=uQ−4B` lies in `(0,2Q)`. For any positive `k|B` put

    c=B/k,   s=4kA−u q,      H=q+uA,       j=AQ−c q.

Consider the two fractional-linear readings

    x = (q+uA)/s,                y = (Q+u c)/t.                        (2)

If `s>0` and x,y are integers, they give a Type I solution. Indeed

    q t+Q s = 4k j,       x+y = j h,      4kxy = ph+1,
    h=(u²+4k)/(s t),       u x+1=h t A,    u y−1=h s c.               (3)

These follow by expansion. In particular j is positive. If `p|j`, then `x+y=jh≥ph=4kxy−1>x+y` for positive integers x,y. So the `p∤j` guard is automatic. Since both `j h` and `p h` are integral, h is integral, with `h≡3 (4)`. The three denominators are

    k j x,      k j y,       p k x y.                                 (4)

Indeed `4kxy=ph+1` proves `p∤kxy`; (3) gives the identity by addition. The trace is `k(x+y)²`. Geometrically, (2) comes from splitting the two complementary norms

    (q²+4kA²)(Q²+4kc²)=p²+4k j²,
    4k j x−p=(q²+4kA²)t/s,      4k j y−p=(Q²+4kc²)s/t.

These identities also follow by multiplication. The shared parameter u makes the split ratios explicit.

**No factorization needed in a short range.** Discard `(u,tA)>1` by `ux+1=h t A`. Let v,w be the least **positive** residues

    v ≡ (3tA−1)/u  mod 4tA,            w ≡ −u q  mod 4A.               (5)

Test `x s=H`, `x≡v (4tA)`, `s≡w (4A)`, `k=(s+u q)/(4A)` dividing B, and the guard `p∤j`. These tests are necessary by (3). They suffice: `h=(ux+1)/(A t)` is a positive integer and `h s t=u²+4k`. As `t=uQ−4B`, `(t,4k)=1` by `(u,t)=1`, `k|B` and `(Q,B)=1` from (1). Thus

    4k(Q+u c) = (4k+u²)Q−u t

forces `t|Q+u c`. Apply (2)–(4). If

    H < 16 t A²,                                                     (6)

one of the two factors must be its first representative, so try only `x=v` or `s=w` and divide to recover the other. Even outside (6) those two tests are sufficient when they pass. This is not a two-choice bound for the whole graph: (1), the ordering and u matter. A useful way to generate (1) is to note `QH=p+At`, but in the applications below all four entries are already known before testing (5).

## 2. Two sources of (1)

**Inverse recenter.** Write a supplied OFFAXIS (1) packet as

    4K a b=ph₀+r²,    a+b=n h₀ r,   (h₀,r)=1,    N=K(n h₀)².        (7)

We allow a nonsquarefree K: if `K=K₀ l²`, replace `K,a,b,n` by `K₀,l a,l b,l n` to normalize. This keeps the trace, integral coordinates and root exchanges. Use the small end a as the *bottom-row* choice (so exchange the two ends in OFFAXIS (5)). Take any

    0<Q<p/r,      Q≡p/r mod 4a.                                      (8)

Here `(r,4a)=1` and `p h₀≡−r² mod 4a`. Thus with `B=(p−rQ)/(4a)` and `τ=(−Q h₀−r)/(4a)` the matrix in OFFAXIS (5) is precisely

    M = [−Q,−2B; 2a,−r],        K b+τ r=B h₀.                        (9)

Changing Q by `4a` changes τ by `−h₀`; this is the allowed change of parabolic frame, not a new paid donor. The formula and conjugacy by multiplication apply also before normalization. Use `q=r,A=a` in (1). In particular try the first positive Q. This much supply is automatic at a reduced packet of a hard prime: by OFFAXIS (4), `p≥2K n a r(1−1/N)>4a r`, since the normalized kernel is a nonresidue and at least 11. No positive access to M at a specified price follows.

**On a positive path.** For example take normalized positive prefixes `(U),(w,v)` in *undoubled* powers. In the original chart the matrix is

    [−Q,−2w; 2B,−q],    q=4wv−1,    Q=4Uw−p,   B=U−vQ.

When `Q,B>0` this gives (1) with `A=w`. Negating the off-diagonals of its transpose gives (9) exactly if an inverse packet at `a=w,r=q` is available. The arithmetic crossing test does **not** require one. More generally on any TILT rectangle one may stop partway through either next power and test an actual crossing (1) in the original chart. This only uses the two prefixes. In particular at a hypothetical global odd minimum with no ES, every such crossing must fail (5) on both first representatives and every ordering, whether or not (6) holds. This is a Type I test, not the shallower `1+1` Type II splice.

## 3. Finite transfers and control

**32089.** At the hard prime `p=32089`, take `(K,n,h₀,a,b,r)=(65,6,19,7,335,3)`. This is reduced. The sole orbit at `N=844740` has least root three; a direct test of the reduced pairs with `K n a r<p` gives only this one, using OFFAXIS §3 to pin `K,n,h₀`. Even `p h₀+1` gives no payment at this h₀: `(p h₀+1)/4=152423` is prime and its two divisors are not opposite mod 19. All three pivots of [ESCAPE](../z121/ESCAPE.md) §2 there miss.

Neither integral coordinate **anywhere in this orbit** can occur in an ES triple. Any p-unit denominator is `<2p²`: the least denominator `L≤3p/4` is a p-unit; for any other p-unit W, `E=4L−p` gives the positive p-unit `EW−pL` dividing `(pL)²`, hence `W≤pL+L²` (SEED §5). By OFFAXIS §1 the orbit coordinates W are p-units; every such W has `4W>p` by positivity of the other terms, so `gcd(4W−p,pW)=1`. At the initial coordinates `8190,391950` and the only further coordinate under the bound `566412210`, the divisors of `pW` have respectively `92,144,256` residues mod `4W−p`, with no opposites. This rules out a split by ESCAPE §2. To see the list is exhaustive, start a root change at either small or large end d. It gives `R=4K n h₀ d−r`, and coordinates `K n R d,K n R(n h₀ R−d)`. The second exceeds the bound on both sides, the first also at `d=335`; the next root on the outward chain strictly increases with that larger end retained, and so on by OFFAXIS §1.

Nevertheless the **first** Q in (8) gives

    Q=19, B=1144, τ=−13, u=241, t=3, H=1690<2352, v=2,w=5.

The two first representatives give the candidates `x=338,s=5` or `x=2,s=845` to try; the former works, with `k=26, y=3541, h=3879, j=1`. Thus the root drops to one at `N′=391212666`; (4) is `8788,92066,998555385412`. Both p-units and the squarefree multiplier have changed. No preselection of a paying shift is needed to run (8)–(5) on this input.

**7681.** At this hard prime the positive words `F,rev F` with

    F=(2219,11,44,1,2,2,1)

satisfy the paired equation. The price is three and is least among symmetric odd returns by the `II₁` miss. The global odd minimum is one. All three pivots at the initial offset `4·2219−7681=1195` fail; no f turn (hence by reversal no normalized g turn) has a positive private I gap admitting even an unrestricted partner in [SWITCH](../z121/SWITCH.md) §2. Cut instead at `(1962),(1,2)`. The matrix in §2 is `[−167,−2;3256,−7]`, an actual crossing, so no search for a different shortest approach. It gives

    q=7, Q=167, A=1, B=1628, u=39, t=1, H=46, v=2.

Here (6) fails but `x=v` works, `s=23,k=74,y=1025,h=79,j=13`. The same matrix after the stated transpose/reflection is an inverse mark: (7) with `K=23,n=12,h₀=3,a=1,b=251,r=7`, `τ=−127`. This can be found with the minimum possible h₀ by splitting `(3p+7²)/4=23·251`, `251+1=12·3·7`. It is reduced and alone at its trace by the same bounded check. This inverse interpretation is optional, not evidence that an arbitrary minimum must carry a packet. In particular the cut choice was found by search. Also `167|p+1` already gives ★: this particular crossing cannot be the whole recipe at a failure of II.

**Control.** At `753001` both reduced marks of CORNERS §4 miss the entire test in the orientation (9), even allowing **every** Q in (8), every k dividing B and every integer u in the positive range `4B/Q<u<4kA/q`. This does not address other orientations, further word changes or a general choice of trace. The director's direct `h′=3` exit here uses `11|(3p+1)/4`, `11≡−1 mod 3`, hence both opposite divisors 1,11, not (9).

Replay the examples from the root (one author engine; verifies arithmetic, not the upstream geometry, `II₁` exclusion or orbit theory):

```sh
(ulimit -v 680000; timeout 12 uv run --offline --no-project python -B scripts/z126_cross.py)
```
