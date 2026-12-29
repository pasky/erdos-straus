# REVIEW_FIVE_OPUSG — hostile cross-lab audit of FIVE §5 (and §0 edits) at `df7bb0aa9`

Reviewer: Claude Opus (Pi side agent z132-rfiveg), independent of the Astra author.
Object: `git show df7bb0aa9:notes/z132/FIVE.md`; diff `19688fb61..df7bb0aa9` (only `notes/z132/FIVE.md`; there are
**no** scripts or data in the diff). Scope I was asked to cover: §0's new Extension/Label lines and all of §5 (the
only text after the original pin). §§1–4 are audited only where §5 modifies or uses them.

**Verdict: ACCEPT-WITH-FIXES (minor; no mathematical error found).** Triage NULL (as proposed) is correct; STATUS
delta none is correct. No CLAIMED proof of ES; no major flaw.

## 1. What §5 actually claims (restated so its scope is unambiguous)

Conditionally on Schinzel H (plus CRT, Dirichlet, Hensel, reciprocity), and **relative to ISLAND §§1–3 at
`0cb4014ca`**: for fixed N, j, J≥5 there are infinitely many primes p of the shape (3) such that

1. `5p+1=6ZW₀m` with Z a fixed product of 2j primes `≡11 (20)`, `W₀,m,U₀=U/(3Z)` prime; every primitive shift
   `bp+c`, `bc≤J`, other than `5p+1` has only positive-symbol divisors; no NF1 payment of either type with `ac≤J`.
2. §4's lock at the large level k survives (minimum `y≍p^{1/6}`), and (4) is a Type II lift at level e with gcd U,
   credit `5sU`, debt 1.
3. For each odd-length divisor h of Z and each `q|Z/h`, `3q<√h`, ISLAND's triple at `m=h, y=3q` is an isolated vertex
   with exact minimum 3q; all 3q divide U and (for the largest h) every `d_h`, so the debts can be ordered
   decreasingly and ended at (4): `2^{2j−1}` "strict moves".

Every prime in the family is **ES-paid by the identity (4)**, which holds for all parameters (§2). The chain and
isolation statements are graph bookkeeping on primes that are already solved; the divisibility `3Z|U` that makes all
the small debts "credited" by (4) is *engineered* by the CRT prescription (§5 "At 3", "At each prime r|Z"), not
derived from the debt-3 levels. The note mostly says this ("two different links into (4)"; §4's last paragraph),
but §0's Extension reads stronger than this (Fix F4).

## 2. Line-by-line checks (by hand unless marked "replayed")

**Changing §3 — the list (8) and inactivity.**
* N enlarged to contain 840, all integers ≤2J and all 4bc: then `p≡1` mod every prime ≤2J and mod 8, so all of
  `2,…,2J` are QRs mod p; `b+c≤J+1≤2J` divides `p−1`, hence `bp+c=b(p−1)+(b+c)` and (8) is integral. ✓
* `((bp+c)/p)=(c/p)=+1`, the factors of `b+c` are positive, so the prime cofactor is positive: no negative divisor. ✓
* NF1 (TRYHARD §2): with `p≡1 (4bc)` both classes are `Q≡−1 (4bc)`; then `(p/Q)=(−bc/Q)=−1` (checked: `(−1/Q)=−1`,
  `(ℓ/Q)=+1` for odd `ℓ|bc` by reciprocity with `Q≡−1 (ℓ)`, `(2/Q)=+1` for `Q≡7 (8)`), contradiction with the positive
  symbols; `p∤Q` since `Q|bp+c<p²`, `c<p`. ✓ For `(5,1)` and its multiples: `f≡−1 (20t²)` forces `f|5p+1`,
  `f≡4 (5)`, impossible since `5p+1=6·(1 mod 5 primes)`. ✓ At J=5 the list (8) coincides with old (5). ✓
* Local values. **At 3** (`s=1,z=3,d=6v`): the bracket is `≡−1 (3)` identically, derivative of `v·f(v)−1` is
  `≡−1`, simple root `v≡−1` ✓; `md=6` so `p=1` ✓; `a(1+3a)=(y²−1)/12=M` for `y≡1 (3)` ✓; `3|M,d` ⇒ `5U≡3 (9)` ⇒
  `3‖U` ✓; `3‖d` ✓. **At r|Z** (`s=1,z=a=r` mod r²): `M≡r`, `d≡r`, `d−z≡0`, `5U≡r (r²)` ⇒ `r‖d, r‖U` ✓;
  `m≡4r−1≡−1`, `p≡−1/5 (r)` ✓; `5c−b≠0`, `|5c−b|<r` for `r>5J` ✓. 2- and 5-adic values unchanged; `W₀≡W/Z≡W (20)`
  since `Z≡1 (20)` ✓.
* Irreducibility for general J: monic-after-scaling cubic `(Y+P)(Y²+TY+1)+κRQ`, `κ=5c/b−1∈[5/J−1,5J−1]`,
  `|κ|≥1/J`. Endpoint magnitudes at radius `1/(2J)`: ≈`P(Q+1)/(2J)`, `(Q+1)(T/(2J)−1)`, `P(T/(2J)−1)`, each
  `>5J·RQ` iff essentially `Q>10J²`, true as `Q=4sz²>4000J³` ✓. Rational roots have denominator dividing b≤J, so
  within `1/(2J)` of an integer they are that integer ✓; centre values `κRQ`, `Q+1+κRQ`, `(5c/b)RQ−1` nonzero ✓.
  Negative real conjugate ⇒ Y non-square ⇒ sextic in y irreducible ✓.
* Theorem's stated bound "all greater than `max(J,11)`" is weaker than what the proof uses (Fix F2).

**Changing §4.** `x=sUd=18sZ²W₀U₀` ✓. New constant `(6Z)^{b−f}(3Z)^{c−g}` ✓ (from `W₀=D/(6Z)`, `U₀=U/(3Z)`).
H-multiple cases: II forces `b=1,f=c=g=0`, multiplier `6Zv₀/a₀`, all valuations ≥−1 so not a rational square <1 ✓;
I forces `b=f=c=0,g=1`, multiplier `v₀/(12sZa₀)`, `v₂≤1−2<0` ✓. `(G,y)=1` from `y≡1 (3Zs)` and `U₀>y` ✓.
`m/U₀→60sZ` ✓. The clearing step `k|B₀(h²−l(d))` needs only `A(4sdU)^δ` to be a unit mod k, which holds as
`(k,x)=(p,x)=1` (I checked this because `(k,z)` can be >1; the argument never divides by z mod k) ✓.

**Links.** `5|d−z` from `5U=Md+z`, `M≡−1 (5)` ✓; `U+(d−z)/5=ed` ✓; Type II at e with `F=5s,A=U,V=(d−z)/5`,
gcd exactly U, second denominator `p·5s·U·d=5px` ✓. Item 3: `y=3q`, `q≡±1 (10)` so `y²≡9 (20)`, `(y,h)=1`,
`(y,5G_h)=1`, `W_h=d_h/6≡11 (20)` ✓; ISLAND (2) at `U=p^{.24}`: `h⁵p^{.96}≤9q²p/10⁴` eventually ✓; levels distinct
by squarefreeness of h ✓, all `≍p`, above `k≍p^{2/3}` and `e≍p^{1/3}` ✓; count `2^{2j−1}` of odd-length divisors ✓;
for the largest prime h, `h>(3Z/h)²` allows all `2^{2j−1}` q ✓; `3q|6Z/h|d_h` and `3q|3Z|U` ✓.

## 3. Independent replays (new numeric examples)

Scratch `mktemp -d` (`/tmp/tmp.3BvgpMJPhr`), `uv run --offline --no-project --with sympy`, `ulimit -v 4000000`,
one process, each run <5 min. Scripts are reproduced in the appendix.

**R1 — the §5 recipe at J=5, j=1, N₀=1 (replayed).** N=5040, D\*=64, prepared primes ≤100, `Z=131·154571`
(154571 the first prime `≡11 (20)` above `393²`). CRT gave a prime s (62 digits), z (62 digits), a-progression
modulus 62 digits; for a in the first three members of the progression (p has 800 digits, y 185, k 616, e 246,
m 555, d 247) **all** of the following hold exactly: `e∈ℤ`; `5p+1=md`; `p≡1 (5040)`; `6Z|d`, `3Z|U`;
`W₀,U₀,m,p` and all eight (8) cofactors are units at every prepared prime and at 131, 154571; `m,W₀≡11 (20)`;
`y≡±3 (10)`; `Y<m`; `y≡1 (3Zs)`; `(G,y)=1`; identity (1); the II lift `F=G,u=dy` at k; identity (4); `4x′−p=e`;
the Type II link at e with gcd exactly U; `x=18sZ²W₀U₀`; ISLAND triple identities at `(h,q)=(131,1),(154571,1),
(154571,131)`; `3q|d_h,U`; levels distinct and above k,e. **0 failed checks.** No fixed prime divisor of the H-list
at primes in (100,600). Exact sign-change check of all nine cubics (p and the eight (8) entries) at the three
centres: no issues. Irreducibility independently: the eight (8) sextics and `Rd` are irreducible mod some prime
<400; the p-sextic is irreducible over ℚ by sympy (its cubic has norm 1, so its Galois group can avoid 6-cycles,
which is why no mod-ℓ witness was found); the two quartics `y⁴+by²+1` (`b=RQ−2`, `T`) are irreducible since
`±2−b` are not squares (they are negative) — again no mod-ℓ witness is expected. §4 H-multiplier enumeration over
all 1944 `(a₀,v₀)` with `a₀v₀|18sZ²`: 0 violations.

**R2 — NF1 price of (4) on the R1 instance.** Writing (4) as `pc+a+b=4abcd` (pairwise coprime a,b,c verified)
gives a minimum orientation price `ac` with 477 digits (`≈p^{0.6}`): (4) is a large-price payment, consistent with
item 1 (no exit at price ≤J). Only one instance; not a general bound.

**R3 — ISLAND consequences used in item 3, on actual primes (replayed, brute force).** For
`(h,y)=(11,3)` at p=15000015241, 15000079921; `(31,3)` at p=2700000011521, 2700000297961; `(131,3)` at
p=3600000001146361, 3600000002246761; and `(h,y)=(1091,33)` (q=11, `3q|d_h` checked) at p=17000000000000013549841,
all with `p≡1 (840)` and ISLAND (2) satisfied: the unrestricted minimum over **all** factorizations `x=Fav`, both
types, is exactly y; `k/(px)` and `n/(5px)` have **no** two-unit split (exhaustive coprime divisor pairs). These are
not primes of the (3) family (those have ≥800 digits); they test the ISLAND statement FIVE imports.

## 4. Critique, challenges and required fixes (by location)

* **F1 (§0 Label/Review; §5 intro).** Item 3 (isolation, exact minima at the h-levels, "no ES solution retains
  either integral denominator") is imported from ISLAND §§1–3, which has `Review: none` at `0cb4014ca` and no
  `REVIEW_ISLAND*` report exists at HEAD. State "§5 item 3 relative to ISLAND §§1–3 (unreviewed)" until ISLAND is
  cross-reviewed. My R3 is a spot check, not a review of ISLAND's proof (rational slot not replayed).
* **F2 (§5 Theorem, first sentence).** "all greater than `max(J,11)`" understates the construction: the proof needs
  Z's primes to exceed `max(100,D_*,5J)`, avoid N, and the largest to exceed `(3·Z/h)²`; `s>max(supporting primes,
  1000J³)`. Either state these or say "suitably large". Also state `D_*=6·#(8)+16` (=64 at J=5, matching §3).
* **F3 (§0 Extension).** "For any fixed count" — the counts are exactly `2^{2j−1}`; say "at least any prescribed
  count". "That many isolated, exact debt-three starts" means one per odd-length divisor h (q=1); say so.
* **F4 (§0 Extension; §5 after the theorem).** Add one sentence: every prime of the family is ES-paid by (4)
  independently of the chain; the crediting of all `3q` (including the 3→1 move) is arranged by the CRT
  prescription `3Z|U`, so it is not a descent mechanism from debt three and gives no ES coverage beyond (4).
  "It credits all the selected small debts at once" should be tagged "by construction".
* **F5 (links/pins).** At `df7bb0aa9` the tree contains neither `notes/z132/PUSH.md` nor `ISLAND.md`; the links
  resolve only after integration with main. Also PUSH has since changed (`3aa5beb8f`): its §0 now says the
  §§5.2–3 tower populations are already ES-paid and never reach the WILD residual. That **strengthens** FIVE §5's
  point (its tower sits inside the price-≤J residual) and should be cited with the current pin.
* **F6 (minor, "Links").** "`h⁵p^.96=o(p)`" should be the actual ISLAND (2) inequality
  `h⁵p^{.96}≤9q²p/10⁴` (true eventually); harmless.

Challenges I pressed that **did not** produce errors: (i) whether `(k,z)>1` breaks §4's reduction (it does not;
only `A(4sdU)^δ` must be invertible); (ii) whether rational roots with denominator b can sit inside the radius
`1/(2J)` (no); (iii) whether `3∤y` is compatible with `3|U` at 3 (yes, y≡1); (iv) whether composite h satisfies
ISLAND (yes, ISLAND needs no primality of m); (v) whether nonprimitive NF1 pairs reopen an exit (no);
(vi) whether the large-level lock at k is isolated (no, and the note correctly says it is not).

## 5. Coverage

Checked: §0 new lines; §5 entirely (statement, Changing §3, Changing §4, Links), by hand and by R1–R3. Interfaces
to §§1–4 (formulas (1)–(4), §3 local data, §4 multiplier logic) re-derived where §5 changes them.
Not checked: §§1–4 independently in full (in particular §4's conjugate-ratio inequalities and the fresh-prime
nonsquare step only read); Schinzel H inputs beyond the J=5 replay; ISLAND §§2–3 proofs (only R3 toys);
general-J fixed-divisor absence beyond the argument (replayed only at J=5, primes <600); priority/literature.

## Appendix — scripts (scratch copies; not committed separately)

`five5.py` (R1): builds the pair list, N, D\*, Z; solves the local prescriptions (2: `s(3−4s)=1`, odd √; 3: Hensel
root v, `y≡1 (3)`; 5: `2s(31−20s)=1`, `s≡3 (5)`; ℓ≥7: `s=1/72,z=0,a=6`; r|Z: `s=1,z=a=r` mod r²); CRTs s,z,a,
takes the first prime s in its class above `max(r₂,1000J³)`; checks every property listed in R1 for three a;
fixed-divisor scan for primes in (100,600); exact Fraction sign tests of the nine cubics; mod-ℓ factorisation;
§4 multiplier enumeration. `nf1.py` (R2) decomposes (4) as `pc+a+b=4abcd`. `island_toy.py`/`island_q.py` (R3):

```python
def run(h, y, p):   # p prime, p≡1 (840), h|5p+1, h≡11 (20), y²≡9 (20), (y,h)=1, y²<h
    d=(5*p+1)//h; G=(h+y*y)//20; k=(p*y*y+4*G)//h; x=G*d; assert 4*x-p==k and 0<k<p
    best=min((z for F in divisors(x) for A in divisors(x//F) for z in range(1,y+1)
              for T in (1,p) if (T+4*F*A*A*z*z)%k==0), default=None)
    c1=sum(1 for r in divisors(p*x) for t in divisors(p*x//r) if r<=t and gcd(r,t)==1 and (r+t)%k==0)
    c2=sum(1 for r in divisors(5*p*x) for t in divisors(5*p*x//r) if r<=t and gcd(r,t)==1 and (r+t)%(20*x-1)==0)
    return best, c1, c2      # observed (y, 0, 0) in all 7 cases
```
