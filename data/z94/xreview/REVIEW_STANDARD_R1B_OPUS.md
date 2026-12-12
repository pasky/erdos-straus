# Cross-lab hostile review R1b (Opus) — z94 STANDARD `290d51193..c2f2f2e0d`

Reviewer: Claude Opus (cross-lab; author Astra). Range: one commit `c2f2f2e0d` (`notes/z94/STANDARD.md` +52/−7,
new `scripts/z94_standard_endpoint.py`). Audited at that commit. Prior review: `REVIEW_STANDARD_OPUS.md` (§§1–5 at `290d51193`).
Dependencies: elementary divisor bound; Fermat two squares (§7); `sympy` (author's script and my replays).

**Verdict: ACCEPT. Triage NULL / STATUS delta none is still correct. No errors found in §§6–7. R1 and R2 are fixed.**
Two optional clarity points (O1, O2). Nothing CLAIMED, and the note claims no positive source.

## 1. R1/R2 fixes
* **R1** ✓: the §0 label now names Dirichlet GRH (Lean-checked, unrefereed) for the §3 window density and says the qualitative transfer is
  unconditional. The new explicit cutoff `Q≤9p⁸/m` follows from `B≤pxy<3p⁴` (`x<p`, `y<3p²`) ✓.
* **R2** ✓: §5 is now titled "Q ≪ p³" and says the construction reaches some exceptions above the §2 cutoff.

## 2. §6 two-slot non-deletion bound ("per-output rigidity", PROVED) — verified
Setting: an input four-term expansion of `T=4/p+1/(mQ)` keeps two output denominators and has a pair `z,l` with
`1/z+1/l=1/w+1/(mQ)`, where `w` is the third output denominator and `{z,l}≠{w,mQ}`.
* `w≪p⁴`: for an ES triple `x≤y≤z`, `x<3p/4`, `y≤2px`, `z≤pxy` ✓.
* Q dividing `mw` is set aside (`p^{o(1)}` primes). Two-Q case = §2 with `A=1, B=w` ✓.
* One-Q case: `h=m+kQ`, `k≠0`, and **k may be negative** (Q may be `≤m`). Then `D=w−z` is signed, `g=gcd(|D|,wz)`, and
  `c=m²/gcd(k,m²)>0`. From `D/(wz)=k/(m(m+kQ))` with `m+kQ=h>0` we get `wz=mQD+cg`, and `w²−cg=D(w+mQ)` ✓. The vanishing case forces
  `D=0`, i.e. `z=w`, the literal deletion ✓ (the note's `(w+mQ)(z−w)=0` is the same identity up to sign). `g|w²` ✓.
  So there are `p^{o(1)}` choices of `(g,c,±D)` per `w`, each fixing `z` and Q. With 3 choices of `w`, an output triple has `p^{o(1)}` primes ✓.
* Scope: the note explicitly excludes one-slot retention and general mixed transfers ✓.

**Replay (independent brute force):** p = 13 and 17, every ES triple, every `w`, `m ∈ {1, 2, p}`, all primes `Q ≤ 3000` (p=13) and
`Q ≤ 1500` (p=17), small Q included. I solved `1/w+1/(mQ)` completely by divisors of `M²` and flagged every representation other than
`{w,mQ}`. In every case the flagged Q lie in the signed `(g,c,D)` / `(a,b,d)` enumeration or divide `mw` (0 misses). The maximum per `w`
is 44 (p=13, m=13), as expected since `p^{o(1)}` is asymptotic.

## 3. §6 cheap single-split donor and the 11929129 / 241 stress
* At `Q=(p−1)/4`, `m=p`: `T=1/Q` ✓. The endpoints of a first split are `Q+h` with `h|Q²` ✓.
* Tree claim ✓. If the root-to-mark path has length 1, the sibling is `4/p`, not a unit fraction. Length 2 gives a binary
  representation of `4/p`, impossible for `p≡1 (4)`. Length 3 forces four leaves with the first sibling retained. So the endpoint test
  covers every 4-leaf binary splitting tree through the literal `pQ`.
* **`11929129`:** it is prime, `≡289 (840)`, `Q=2·3·497047` (497047 prime), `τ(Q²)=27`. My own exact completion test (all divisors of
  `M²` after reducing `4/p−1/x`, with no coprimality assumption) gives **27/27 endpoints with no completion**, for endpoints from
  2982283 to 8.9·10¹². This agrees with the author's script, using a separate implementation (both use `sympy` divisors).
* **241, numerator 8:** 27/27 fail, as stated. But this is **vacuous**: 8/241 has no three-term representation at all (rechecked; FRONTIER
  l. 128). The note's own framing ("the cheap source supplies all endpoints even on a known failure") is correct. **O1 (optional):** say
  explicitly that the 241 row is a control, not a test.
* **Numerator change:** the criterion holds. `d=ax−Q=(a(4x−p)+1)/4`, `(d,a)=1` since `4Q≡−1 (a)`, and `d|Qx ⇔ d|ax² ⇔ d|x²` ✓.
  At `x=2982290`: `4x−p=31`, `a=962029`, `d=7455725=25·298229 | x²` ✓. The donor identity `a/Q=1/x+1/(Qx/d)=4/p+1/(pQ)` holds exactly ✓.
  `x` has 4 genuine completions, including the displayed paid pair ✓, and `x` is not an endpoint for `(p−1)/4` (`x−Q₀=8∤Q₀²`) ✓.
  The "signed" claim checks out. The donor divisor `x²/d ≡ px ≡ 5 (mod 31)` (since `4d≡1`), while payment needs the class
  `−px ≡ 26`. So a free choice of `a` lands in the wrong residue class, as stated ✓.

## 4. §7 five-coordinate support move (PROVED rel. Fermat) — verified, and the scope is correct
* Parity setup ✓. In an ES triple the maximal 2-valuation occurs exactly twice and is ≥1, so the triple is either two even + one odd or
  all even. Norms `4x−p` are `7 (8)` for even x and `3 (8)` for odd x when `p≡1 (8)`.
* **Support lemma** ✓. In Z⁴ the odd support has size 3, and the odd pairwise intersections force identical supports. `h=(u−w)/2` has
  norm `x_u+x_w` (odd) and `h·u=2x_u`, so `h_j` is even for some `j∈S`. With `T` = the four ones off `j` (it uses the 5th coordinate),
  `v·T` is even for all columns, the reflection is an integral isometry, and `h·T ≡ |h|²−h_j` is odd, so `u` and `w` separate.
  In the rank-two case, the Gram kernel `(1/x_i)` reduced mod 2 forces the two even columns to share support ✓.
* **Boundary dichotomy** ✓. `a+b=2^j n` with `n` odd, `zb(u−v)=−2^j(znv+abw)`, and `2^{j+1}|u−v ⇔ v≡w (2)`.
* **Interior orbit** ✓, all identities checked symbolically and numerically: `w²=H²=3p`, `t²=11p`, `w·t=−p`, `w·H=0`, `t·H=4D`. This
  gives denominators `(6p−4D, 6p+4D, p)`, `p<D<√2p`, `2p²−D²=(A²−B²−2AB)²`, and defect `48p(2p²−D²)>0`. The worked case p=73 has
  `(A,B,D)=(8,3,103)` and `x=26≤3p/4`.
* **Replay 1:** every `p≡1 (8)` below 2·10⁵ (4466 primes). I checked all identities, the defect, `j=1`, the common odd support of size 3
  and `4|u−v`. Then for **every** admissible `j`: the reflection preserves the Gram matrix, `u` and `v` stay paired, `w` separates,
  `H·T` is odd, and `u'−v'` is ≡2 but not ≡0 mod 4 — 0 failures.
* **Replay 2 (lemma on genuine rank-two frames):** p ∈ {17, 41, 73, 89, 97, 113}. I took all 16 ES triples of shape two-even/one-odd with
  both relevant norms ≤ 700, enumerated Z⁴ vectors for `w` and `u`, and built `v` from the kernel relation. This gave 312 integral
  rank-two frames, and every one satisfies common support, existence of `j`, separation of `w`, and `u ≡ v`.
* Scope: the note asserts only that the parity move cannot separate boundary from interior without more input (METHOD-CX), not a
  near-solution family or a full-rank obstruction ✓. **O2 (optional):** "rank" means two things here: frame rank (rank of the Gram
  matrix, two at the ES boundary) and ambient rank (Z⁴ versus Z⁵). Say "Z⁴ frame" and "Gram-rank-two frame". Prior work: z90
  `JOINT` §§7–13 counts I₄ frames with parity cuts; the five-coordinate norm-4 reflection here is a different move. I did not audit overlap
  beyond the section headings.

## 5. Not checked
External literature or priority. Whether every ES triple of this parity shape has a Z⁴ frame (not claimed). Lean. Replays use small p
except the single-prime endpoint check. Scratch scripts are in `/tmp/opusrev/` (not committed, per brief); all runs took ≤ 90 s under
`ulimit -v ≤ 3·10⁶`.

## 6. Promotion
§6 rigidity: PROVED, accept. The §6 endpoint kill at 11929129 is CERTIFIED, now with two implementations. §7: PROVED rel. Fermat, accept
as METHOD-CX. Triage NULL, STATUS none; at most FRONTIER §6 one-liners, merged with the STANDARD line suggested in the first review.
