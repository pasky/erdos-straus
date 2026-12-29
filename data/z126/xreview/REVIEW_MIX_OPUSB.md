# Cross-lab hostile review B: z126 MIX §§7–10 (`notes/z126/MIX.md` at `3e886e40e`)

Reviewer: Claude Opus (side agent z126-rmixb). Author: Astra. Scope as assigned: §§7–10, i.e. the sieve (§7), the
affine tests (§8), all three inventory exclusions of §9 (static slot §9.1, the destination inventory §9.2, the
other slots §§9.3–9.4), and the §10 power claim. §§1–6 were reviewed separately, so I only read them for notation.
The diff `c284767f2..3e886e40e` contains only the note (no scripts or data). Scratch scripts ran in
`mktemp -d /tmp/mixrev.XXXXXX` with `uv` + sympy, `ulimit -v 2 GB`, one process each, under 90 s.

**Verdict: ACCEPT-WITH-FIXES, with the Theorem's assertions 3 and 5 on HOLD.** There are two independent proof
gaps in §§8–9. Both look repairable, and I give a repair for the second. No CLAIMED proof or disproof of ES. Triage
METHOD-CX / BARRIER-SCOPED and "STATUS delta none" are appropriate.

**Overlap with Review A (`b83f83e56:data/z126/xreview/REVIEW_MIX_OPUS.md`).** I found G1 independently, before
reading A, and replayed it separately (§2). It is the same as A's F1. The following are new here:
* G2, a second gap, in §9.4;
* the exact hit condition and a Jacobi-symbol reduction of G1. These show the gap survives the construction's
  pins for exactly the assertion-3 cofactor `X_k/s`, with a toy instance;
* line checks of §9.2, §9.3, §9.4 and §10. A did not check them.

## 1. Coverage

**Checked by hand, line by line (✓ = correct as written):**
* §7.
  * (14) dimension and V. Mertens gives the η factor.
  * Band upper bound `≍b`. Central discard width; min(divisor, complement) ≤ `P^(.5−δ)`.
  * (15) small-sieve constant. (16) reduction to `A^uB^v≡d (mod j)`; here d is fixed because the primes of j lie in
    M, so p mod j is pinned.
  * Order of constants: η(n) → δ(η) → r → K → U. ✓ at plausibility/sketch level. The fundamental lemma + B–V
    inputs are standard, but I did not re-derive their error terms.
* §8.
  * Static bullet: p-slot necessity (the only non-p solutions have `(vv′−1)l=v+v′+2`, so l≤5); `v,v′≥0`; AM–GM
    giving `v=N, v′=B`. ✓
  * **The step to the first half of (18) is false: G1.** `B|N(A+N)` ✓.
  * Y bullet: (19) ✓; the exceptional count `P^(2/3+o(1))` ✓; norm form `U²−4DWV²=N²+4BW` ✓; spacing count ✓.
* §9 preliminaries. (20) ✓, both table rows ✓, (21) from assertion 2 ✓, `p∤l` ✓, (23) via width-2δ discard ✓,
  imposability count for (22) ✓.
* §9.1. Small-m count ✓; identity regime ✓.
  * Row one: `4B|N`, `4N|B` ✓. **The bounded-n deduction rests on G1.**
  * Row two: all three sub-cases ✓ (the `g=(u,h)` reduction, `U|j+1`, the c-case `4rU≡t`, the `v′=0` case).
* §9.2 row one. All four relations (24) ✓, both equality exclusions ✓, all five cases ✓. In the `d≥P^γ` case l is
  fixed because `m=abc′` is known; the text says only "fixing l".
* §9.2 row two. All six table entries and the zero exclusions ✓; count `P^(1+o(1))/M₁^(1/3)` ✓.
* §9.3. II identity and the zero case ✓. I: large b, both ranges of (23), both recovery congruences ✓. The use of
  (22) after `N|A+B` is valid here, because `N|A+B` is derived directly.
* §9.4.
  * Large e ✓; small m ✓; exceptional root (`n(v−j)=uv(jv−1)`, `n>uj²`, the c-case `4ru=t`) ✓.
  * **The large-d case is wrong as written: G2.** The remaining-d Pell/ideal count ✓.
* §10. (25), `f≡j (4d)`, `e≫l/v`, `w≡4uvd (l)`, `c′w≡−v`, `w≫l/v`, and the row-two size bound ✓. The final sum
  `P^(1−η/4+o(1))` ✓. Assertion 6 stands as a raw-multiplier bound, as scoped.
* The end of §9: the negative divisors with no private prime are exactly `{s,3s,2s}` (`χ(3)=χ(2)=χ(r)=+1`) ✓.

**Replays (scratch):**
* `chk.py`: the §8 counterexample family and the row-one static census.
* `chk2.py`: the §9.4 v-size census and the G2 repair identity.
* `chk3.py`: the toy instance of G1 at `X_k/s` with the structural pins.

**Not checked:**
* the sieve error terms in (14)–(16) beyond plausibility, and the uniformity of the B–V weight claim;
* the §5 union bound and §§4–6;
* whether the actual pins at 2, at primes ≤B_*, and at r and the s's kill every G1 family. They kill some, but not
  the one in §2.3.

## 2. G1 — §8 (18), first half, and §9.1 row one, bounded n (REQUIRED FIX)

### 2.1 The false step
The identity case gives `4BD=N(l+1)`, `4ND′=B(l+1)`, i.e. the hit holds **iff** `4B|N(l+1)` and `4N|B(l+1)`.
Multiplying `N|B(l+1)` by A gives `N|B(Bp+N+A)`, i.e. **`N|B(Bp+A)`**, not `N|B(A+B)`. The two agree only when
`p≡1 mod N/(N,B)`.

Replay: `(A,B,N)=(2,1,5)`, so `5∤B(A+B)=3`. For `p≡33 (40)`, `l=(p+5)/2≡3 (4)`, there are 144 prime p<20000 with a
`pS_l` hit. For example p=73, l=39, `D=50|S_l²=100`, `4D+p=273=7·39`.

### 2.2 Exact form on row one
Row one has `A=jn, B=u, N=n+ju` and `l+1=4(um+S_j)/j`, with `(j,uN)=1`. The two conditions become exactly:
* **`u | n S_j`**; and
* **`N | u(um+S_j)`**.

Since `4n(um+S_j)=up+N+nj` and `n≡−ju (N)`, the second is (up to the gcd with u and the 2-part)
**`p ≡ j² (mod N/(N,u))`**. The author's chain `N|u²(j²−1) ⇒ N|n²(j²−1)` is the special case p≡1. So (22) forbids
the wrong classes.

Census (`chk.py`, j∈{7,…,47}, p<3·10⁵, n≤30, l>2000): 1037 identity-regime static hits; (22) holds in 1036, and
`N|u²(j²−1)` in only 1. An example is j=7, p=7549, n=1, u=2, l=2159, `D=4050`, with period 840 in p.

### 2.3 Does it survive the pins? Partly, and yes for `X_k/s`
At j=k, every prime of `S_k` has Jacobi +1 at k (as §5 states), `(3/k)=+1` and `(s/k)=−1`. Also u is odd and
`s∤u`. The class condition `up≡−n (k)` from (22)'s derivation requires `(−nu/k)=+1`. Hence:
* **n=1, 3 are killed by the symbol.** For example, the n=1, u=2 family fails on 2-adic grounds as well.
* **n = s, 3s survive.** For n=s (m=`X_k/s`, a cofactor of (7)), take u|S_k containing a prime of w (so (21)
  holds) with `u≡−s (4)`. The 2-adic condition reduces to `ν₂(s+u)≥2`, because `ν₂(k−1)=1`. Then `N=s+ku<T₀`, and
  `p≡k² mod N_odd` is a nonzero square class that the written construction does not exclude, wherever N's odd
  primes lie in `(B_*,T₀]`.

`chk3.py` is a toy instance with the structural pins at the chosen small k (r is omitted):
* k=83 (≡3 mod 16, ≡2 mod 9), `S_k=3·7`, u=7.
* Primes s≡1 (4) with `(s/k)=−1`, p by CRT: `p≡−k (4s)`, `up≡−s (k)`, `p≡k² (N_odd)`, `p≡1 (16)`.
* Six s values out of six tried give a prime p with a **`pS_l` hit at the first Y-launch of `X_k/s`**, with (21)
  and (22) both satisfied and (p/k)=+1. For example, s=10093, p=71534379649, l=597743.

So assertion 3 (for `X_k/s`, and by the same mechanism `X_c/r`) and assertion 5 (row one) are **not proved by the
written argument**. An adversarial but admissible choice of the free digits defeats them on a whole residue class.

Also note the case r=7. There `1/4≡k²≡16 (mod 7)`, so the pinned residue `p≡1/4 (7)` satisfies the bad
condition at 7 automatically. If `7|N` the exclusion must use another prime of N.

### 2.4 Required fix (same as Review A's F1, sharpened)
* (i) In §8, replace the first half of (18) by `N|B(Bp+A)`, or state the exact pair `4B|N(l+1)`, `4N|B(l+1)`.
* (ii) In §9.1 row one, for `z≤n≪P^.01`, count via `N|u(um+S_j)`: m lies in O(1) classes mod ≍n, giving
  `O(P/n²+1)` per n, as on row two.
* (iii) For bounded n|m₀S_j and u<Lj with `u|nS_j`, add a §5 exclusion `p≢j² mod N/(N,u)`, in exact form. Then
  check it against the pins:
  * the prime 2 (use the ν₂ condition above);
  * primes ≤B_* (reduces to (22) when N is B_*-smooth);
  * r (the r=7 coincidence above);
  * the s's.

  The cost is `j^(−1+o(1))`, since `u|nS_j` leaves `j^o(1)` values of u. I cannot rule out cases where all primes
  of N are pinned. In those, the condition must be decided outright.
* (iv) Label assertions 3 and 5 not PROVED until (i)–(iii) are written.

## 3. G2 — §9.4, the large-d case (REQUIRED FIX; repair supplied)

The text says "for `d>P^(.5+δ/4)` use `v≪a/e+1≪P^(.5−δ/4)`". This is false. From `4dea=p+v` and `vl=4da²+1` one
gets the exact identity **`v b = a p + e`**. Hence `v ≥ (a/e)(p/l)`, and on row two `p/l ≍ n/u`. The bound copied
from §8, where l≍p, loses the factor n≍P/m, which grows up to `P^(.5−δ/2)`. Replay (`chk2.py`, j=7): `ve/a` grows
linearly with n (n=23→≈7, n=93→≈27, n=191→≈55). Then "fix n,v" costs `≫P^(1+…)` and saves no power.

**Repair (checked).** Put `w=uve−na`, so that (19) reads `4daw=uv²−hv+n`, which is nonzero off the root. Then
`ue²(uv²−hv+n) ≡ n(na²−hea+ue²) =: Q (mod w)`, so **`w|Q`**.
* Enumerate (n,a,e). Since `ae≪P/d<P^(.5−δ/4)` and `n≪P^(.5−δ/2)`, there are `P^(1−3δ/4+o(1))` choices.
* Q gives divisor-many w, and then v, d and p follow.
* `Q=0` means `e/a` is a root of `uy²−hy+n`. Then the factorization gives `4dae=v−e/a`, i.e. `p=−e/a<0`, which is
  impossible.

I verified `4daw=RHS`, `vb=ap+e` and `w|Q` on all 42 replayed hits. Replace the sentence by this argument.

## 4. Minor (form)

* §9.2 row one, `d≥P^γ`: say "m=abc′ is known, fixing l".
* §9.3: the large-b case is stated as "b≥P^γ". Say it is within the I sub-case, and that b<P^γ forces `da≫P^(1−γ)`.
* §9.1: separate the regimes "n bounded" and "`z≤n≪P^.01`" explicitly (A's F6).
* §8: state that the A,B,N there are fixed, so that l≍p. The §9 reuse with growing A is where G2 came from.
* §10: fine as scoped ("lower bound on the raw multiplier, not on its unpaid part"). The "Remaining gap" paragraph
  is honest.

## 5. Label, scope, triage

* **Label:** "PROVED" overall is premature. Use "PROVED for §2 and assertions 1, 2, 4, 6 (sketch-level §7 sieve);
  assertions 3, 5: proof gaps §9.1 (G1) and §9.4 (G2), see reviews".
* **Scope:** correct as stated. It is a selection-rule obstruction, not an ES claim.
* **Triage:** METHOD-CX / BARRIER-SCOPED is agreed. One merged FRONTIER §6 line, after the fixes, and STATUS delta
  none.

## 6. Addendum: pin `1f11db4f0`
The parent reports that `1f11db4f0` proposes a repair of (18), (22) and §9.1 (G1), and that Review A is rechecking
it. I did not re-review G1 at that pin. **G2 is unchanged at `1f11db4f0`**: line 379 still reads
"`v≪a/e+1≪P^(.5−δ/4)` … Fix n,v". The §3 repair is still required.
