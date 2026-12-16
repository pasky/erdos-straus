# RAW — changing both ends of a square-root descent at one prime

## §0

Result: From a split starting label, moves retaining one integral coordinate at a time reach a common prime window for any finite list of eligible factor pairs, but with uncontrolled roots.
Label: PROVED (relative to primes in ray classes, §2); Assessment on the missing descent.
Scope: Ordinary primes p ≡ 1 mod 4, unrestricted-height auxiliary labels for Type II at numerator four. The required root is 1, not established here. No proof or disproof of ordinary ES.
Review: internal hostile Astra, data/z112/xreview/REVIEW_RAW.md, same model, cross-lab review owed.
Triage: NULL
STATUS delta: none

The aim is the positive integral equation `4/p=1/x+1/y+1/z`. A solution at any prime divisor of n scales to n, but conversely a solution at a multiple need not descend. The prime 2 has `(1,2,2)`, and `p≡3 mod 4` has `((p+1)/4,p(p+1)/2,p(p+1)/2)`. The real target is the hard primes in `STATUS.md`. We work on Type II only: failure to get this stronger target would not disprove ES.

## 1. Three possible moves

Use positive integers throughout. A label at p satisfies

```
  4ebtf = pf + b + t h².                                           (1)
  x = ebt,   Y = eft,    k = 4x−p,   A = 4Y−1,   S = 4ebf−h².
  kf = b+t h²,     Ab = pf+t h²,     St = pf+b,
  kA = p+4et²h²,   kS = p h²+4eb²,   AS = h²+4ep f².
```

The last two lines follow by multiplication. In particular k,A,S are positive. The corresponding equation is

```
  4/p = 1/x + 1/(pY) + h²/(pebf).
```

A **paid** label means `h=1`. This is the Type II equation of [z84 GEOM_LATTICE §2](../z84/GEOM_LATTICE.md), there `d=t`. A label need not be normalized and h need not be the exact root of a reduced denominator. The moves allow *all* changes retaining x, retaining Y, or retaining the ray `x:Y=b:f`. In particular they are not restricted to the two conic exchanges of [z84 CAP_TO_ZERO §1](../z84/CAP_TO_ZERO.md) or to a fixed quadratic field. For the first two moves the exact tests on a proposed resplitting are respectively

```
  x=ebt,   k | b+t h²;           Y=eft,   A | pf+t h².
```

Use these divisibilities, **not** just the multiplied test on kA when cancellation might fail. For the third, at a *primitive* ray `a:c` the paid test is

```
  some S | pc+a has S ≡ −1 mod 4ac.                                 (2)
```

Indeed `b=ja, f=jc` gives `St=j(pc+a)`; at payment `S=4ej²ac−1` is prime to j. Conversely use `j=1, t=(pc+a)/S, e=(S+1)/(4ac)`. For general h the multiplier j cannot just be cancelled.

Call `e=t=1` a split label. For example take a prime `k≡3 mod 4` with `(p/k)=−1`, let `x=(p+k)/4=b`, choose `h²≡−p/4 mod k` and put `Y=f=(b+h²)/k`. Such k exist by Dirichlet and reciprocity. This is just an initial state. At a paid split label `p+4h²=p+4`, whereas even allowing **all t** at `e=1` misses e.g. 3361 (`GEOM_LATTICE` §§7,12).

**Sign and cut.** If `p∤bt`, (1) forces `(bt/p)=−1`. Indeed k is prime to bt, `−bt≡(th)² mod k`, and

```
     1 = (−bt/k) = (−bt/−p) = −(bt/p)
```

with Kronecker symbols: `k≡−p mod 4bt` (including modulus 8 if bt is even), and `p≡1 mod 4`. Every paid label has `p∤x`: otherwise all three denominators would be multiples of p. Thus in particular it passes the sign test. For a fixed eligible b,t, payment requires `k≤b+t≤bt+1<4bt`: of all windows `k≡−p mod 4bt` **only the least positive one** can work. Moreover it has to divide `b+t`.

## 2. Steering without a height bound

**Proposition (relative to the prime ideal theorem in ray classes).** Start at any split label. For any positive M prime to p, moves retaining either x or Y alone, staying split, reach arbitrarily large prime k′ with `k′≡−p mod 4M`. At that *same* `x′=(p+k′)/4` every pair b,t with `bt|M` and `(bt/p)=−1` can be used as the next pair of a label. The outgoing labels need not have the same h. Intermediates are auxiliary labels (no p-unit condition imposed).

**Proof.** With signed h, the split data are the matrices

```
    G = [ k   2h ]    k,A ≡ 3 mod 4,     det G = p,
        [ 2h   A ]    G positive definite.
```

Conversely set `b=(p+k)/4, f=(A+1)/4`: then `kf=b+h²`. Adding `2j` times column one to column two in the basis (simultaneous row operation on G) sends `h→h+j k` and preserves x; the reverse shear sends `h→h+j A` and preserves Y. Both retain the diagonal classes. A zero h would write the prime p as a product of two integers ≥3. Hence absolute values give legal labels throughout. These operations generate the action of `Γ(2)`: on the primitive first column `(u,v)` of parity `(1,0)`, subtract the nearest even multiple of the smaller entry from the larger. The new absolute value is strictly less than the smaller one by opposite parities. At `(±1,0)` there is just an even shear and possibly `−I`, which acts trivially.

Put `d=4M`. The form `Q(u,v)=k u²+4huv+A v²` takes the unit value `−p mod d` on a vector of parity `(1,0)`. At each odd prime dividing d it is nonsingular and represents every nonzero class (split binary form or finite-field norm); a nonzero partial derivative gives all lifts. At 2 take u odd, v equal to 0 or 2 mod 4, switching the value by 4 mod 8. For `j≥3`, adding `2^(j−1)` to u flips the next bit, modulo `2^(j+1)`. Combine by CRT.

To realize this vector class with prime value, take `O=ℤ[√−p]`, the full ring, and `I=(k,2h+√−p)`. It has norm k, with the displayed generators a ℤ-basis, by the congruence `(2h)²≡−p mod k`. For a representative `(u₀,v₀)` of the class put `α=ku₀+(2h+√−p)v₀`. Then `J₀=(α)I⁻¹` is integral of norm `Q(u₀,v₀)` and is prime to d even if I is not. Choose a prime ideal J of degree one and arbitrarily large norm k′ in its ray class modulo dO (prime ideal theorem in ray classes; degree ≥2 contributes only `O(√X)` up to norm X). Write `J/J₀=(λ)` with `λ≡1` locally modulo dO. Now `λα∈I` and `λα−α∈dI` by localization at each prime, so `λα=ku+(2h+√−p)v` for a vector in the prescribed class. Its Q-value is k′, hence it is primitive. Extend it to a determinant-one basis, adding the first column to the second if needed to get the identity modulo 2. The shears therefore reach k′.

Finally, for each listed b,t take `e=x′/(bt)`. The sign calculation now gives `(−bt/k′)=1`, which at a *prime* gives a root of `t h²≡−b mod k′`; take `f=(b+t h²)/k′`. This proves the proposition. ∎

Thus any prescribed finite set of eligible products, even one chosen after seeing p, is simultaneously accessible. But for `k′>M+1` **none** of those outgoing pairs can be paid. This does not exclude other pairs using new factors of x′. In particular the proposition is not a reduction from the height-restricted target to a local existence theorem.

## 3. An actual descent and its limitation

Here is the reviewer's initial one-step trap at 3361 and a path out. Rows are `(x,Y; h; e,b,t,f)`.

```
  917   3     2      1 917  1 3
  924   3     3      1 308  3 1
  924  84     9     21  11  4 1
  990  90    14     30  11  3 1
  990 198     3      3   5 66 1
  850 170     1      5   5 34 1
```

These six substitutions in (1), and the sequence `Y,x,ray,x,ray` of retained data, suffice to replay it by hand. At the first state `k=307`, possible `b+t` with `bt|917` are `2,8,132,138,918`, missing multiples of k; at `A=11`, `pf+t` for `ft|3` misses 0 mod 11. The primitive ray has `pc+a=11000<4ac−1=11003`. Thus even the three full one-step tests fail. The final row gives `(850,170p,25p)`. This is a path to a known solution, not proof of a global descent.

## 4. Screens and references

|Screen|Check|
|---|---|
|F1 odd squares|The sign calculation for p-unit products would require a negative Jacobi symbol at a square. The split launch prime is unavailable. This does not exclude scaled solutions of the original equation.|
|F2 numerator eight|The data use diagonal classes 3 mod 4 and shifts by even shears, not classes fixed mod 8. Payment at 4 does not impose even normalized level `e gcd(b,t)²` as needed for the Type II doubling test (`GEOM_LATTICE` §4). At 131 and 241, `(e,b,t,f,h)=(1,44,1,1,1)` and `(1,69,1,2,1)` respectively pay at four with odd normalized level; neither supplies eight. The steering theorem itself assumes `p≡1 mod 4`.|
|F3 composite zeros|The proof uses primality, including in the p-unit check and the discriminant. No Type II conclusion at 4545, nor at the composites in `data/z58/screens/`.|
|F4 restricted zeros|No assertion of payment at `e=1`, `f=1` (the star line), `b=1`, or even middle letter. Thus neither the 14 star zeros nor 193,2521,66529 nor the R₈ zeros in `data/z58/screens/` or `FRONTIER.md` §4 contradict the statements. The 3361 example tests a real failure of the fixed field.|

Inputs: [z84 GEOM_LATTICE](../z84/GEOM_LATTICE.md) §§2,4,7,12 for comparison; [LATTICE_MEETING](../../LATTICE_MEETING.md) §§1.1–1.4 for the fixed-field obstruction; [FRONTIER](../../FRONTIER.md) §§2–4,7 for the screens and the distinction from a fixed-level hit. The ray-class prime input is the classical Dirichlet theorem for ray classes in its prime-counting form (equivalently Chebotarev in the ray class field). The proof does not average p, pool factors between unrelated shifts, use a signed ES solution, or infer a point from Brauer nonemptiness. The missing step is the exact moving class at the permitted height (B2), not the quadratic sign or the ability to specify many local conditions (B1/B4). No novelty claim.
