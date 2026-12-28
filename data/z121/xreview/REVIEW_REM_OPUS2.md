# Hostile cross-lab review of z121 REM §§4–6 (Opus 5.5)

* **Under review:** `notes/z121/REM.md` at author pin `b774e1d91` (2026-12-28 02:45 +0100). The new text is §§4–6
  (`git diff a9ee07be0 b774e1d91`: 81 insertions, §0 untouched). §§1–3 are audited separately; here their statements are
  treated as inputs, and only their interface with §§4–6 is checked.
* **Reviewer:** Claude Opus 5.5, side agent z121-rrem2, 2026-12-28. Hostile; the author is Astra (other lab).
* **Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §§4–6. All the fixes are about form or scope: §0 is
  stale, some notation collides, and two scope sentences are misleading (F2, F3 below). Nothing here is a claim about ES,
  eventual ES or Type II at any prime.

## 1. Exact scope I accept

* **§4 (PROVED rel. UNWIND §9, EISEN (7); the launch is also rel. Burgess, or Vinogradov's bound on the least nonresidue).**
  Assume (11): `p>16r²` with `r=qQ−4vtp>0` and all of u,s,v,t positive. Then:
  * both first pairs can be realized together;
  * the least third P run is `⌈w/r⌉`, and it is attained with a further B when r>1;
  * when r=1 the least third run is attained only terminally, and that return is a Type II payment;
  * given the three P runs at the minimum, `(s,t)` is compulsory;
  * if also `p>16w²`, then `(u,v)` alone compels `(s,t)`.

  At `p≡1 (8)` the launch from the least nonresidue gives `χ(q)=−1` and `1≤r<8n`, for all sufficiently large p.
* **§5 (PROVED, elementary).** The three-row list (12) is exhaustive under `m>rb(r+bR)`; every row is sufficient
  unconditionally. Criterion (13) is exact at `m=Q` under the stated hypotheses. The "first row gives a drop" clause holds
  when `4t|u` and `gcd(r,vt)≥5`.
* **§6 (PROVED rel. §§2,4,5, the UNWIND §12.2 short twist bound, van der Corput and Erdős–Turán).** Take every
  sufficiently large prime `p≡1 (4)` with `χ(7)=1` (this covers every large Mordell-hard prime) and a prescribed dyadic
  bottom t. Then there is one further signed active site at a new diagonal `m∈{Q,QD}` whose defect is `R<4r/v<r`.
  * All four exponents change, and so do q and z.
  * The site is activated, and `(S,T)` is compulsory given `(I,B)`.
  * It is **one step only**. It is a *fresh* return at the same p, not a continuation of the chain's word. There is no
    iteration and no endpoint.

## 2. What I checked independently

**By hand (all derivations in §§4–6):**
* **§4.**
  * The chart: `G(z)=pz/[q(q−2sz)]` and `G′=p/(q−2sz)²` (the UNWIND §9 form with `ρ=2s/q<1`).
  * `Z=2d/(qC)` from `wC−aq=ar−w`, the hull length `L=1/[C(C−2v)]≤3/C²`, and `q=rC−4vd`.
  * The new margin: `q²B≤3r²` (`q²Z<2dr≤2r²`, `q²L<3r²`), so `p>q²B` gives j=1 and `p≥4q²B` gives `M≤2B`.
  * The gap bound: `M²q²/p≤4Z²q²/p=16d²/(C²p)<1/C²<L` when `p>16d²`, and `4Lq²<p` when B=L. This is a genuine weakening
    of UNWIND (25): it uses `Z²q²=4d²/C²` and does not need `p>200v²q²`.
  * Interior overlap of `[0,M]` and `[Z−L,Z]`, and `gcd(w,r)=gcd(w,q)=1` from `p∤r` (since `r<√p/4`).
  * Compulsion: `|x−2t/q|≤B/p<3/(16q²)<1/(2q²)`; the left gap `1/[q(q+2s)]` and the right hull `1/[q(q−2s)]`.
  * The two `(u,v)`-only bounds `<8w²` and `<2rw`. Note `4rw<p/4` follows from `p>16r²` and `p>16w²`.
  * The r=1 payment through EISEN (7): `vw=st`, `t|vu`, `pt=4uvw−u−w`.
  * The launch identities (`q≡3 (4)` needs n odd, which is where `p≡1 (8)` is used), and `r=5` at w=2.
* **§5.**
  * `4bz≡r`, `4rz*≡bR (mod m)`, the identity `(ij−rb)m=rb(R+1)−bRi−rj`, both size exclusions, and `(i−r)(Ri−r)=0`.
  * The three rows, including `4z+p=m(r+n)/b` for row 1. This makes "m|4z+p ⇔ b|r+n" unconditional.
  * `t|w⇔t|u`, `4t|u`, `r|v²u` at R=1, and the drop `R<4r/g≤4r/5`.
* **§6.**
  * The 2-adic root (`−1/7≡1 mod 8`) and `q≡−1 mod 4Mt`. Also `χ(q)=χ(D)`, which needs exactly `χ(7)=1`.
  * The fractional part `{−p/(4q)}`: multiplying by 4t does not wrap, which gives `4t|u` and hence `t|w`, `J₀=w/t` and
    `h<J₀ ⇐ 8v²t<p^ρ`.
  * `v|r`; the integrality of `W,I,S`; `mI=pT+W`; `z=rU/b`; and `1≤R<4W<r` (v≥7).
  * Q and QD are prime to p, since both are `<p`.
  * The exponent changes, and that (11) and `p>16W²` hold at the new site.
  * Margins:
    * step `≤1792M⁸≪p^{8ε}`;
    * Taylor exponent `.001+1+3(.29+8ε)−1.96=−.0888<−.08`;
    * van der Corput terms `≈p^{−.234}` and `p^{−.255}`;
    * Erdős–Turán: `1/H=p^{−.001}` and `p^{−.00015}log p`, both `o(p^{−ρ−ε})` since `ρ+ε=.00011<.00015`;
    * block count `Z/L≥p^{.49−8ε}≫N=p^{.29}`.
  * "Why not repeat": `z/U=W/T` holds for every split; W is odd, T is dyadic and `T≥8`; `T∤W⇔T∤I`; R=1 holds iff
    `W|(m+1)/4`.

**By computation (Python under `uv`, `ulimit -v 1e6`, one process; my own code, separate from the author's).** The
scripts were scratch files in `/tmp`; the decisive one is reproduced in §4.
1. **The §6 example, replayed in full.** Everything quoted matches:
   * `p≡1 (840)`, so p is a hard residue, and `χ(7)=1`.
   * `p−1` factors as stated, and both large factors are prime by trial division. Lucas/Pocklington with base 29 passes,
     so p is prime; Miller–Rabin agrees.
   * `q=831775`, `u=16302820800`, `w=30238`, `r=14889`, `p−200v²q²=12809319881`, chain `135841→14889`, `χ(q)=χ(D)=−1`,
     and `χ(Q)=+1`, so `δ=D`.
   * `m=44278461292703` with `χ(m)=−1`, and `I,T,W,B,R=1225,8,2127,5204332545,157`. The literal excess is 14429 and its
     complement is 460.
   * The identities `mI=pT+W` and `m(4IB−1)−4BTp=R` hold, and `(2)` holds at both sites.
   * At the bottom `1<h=3722<J₀=15119`, and `T∤W`, `T∤I`.
2. **The (12) classification, brute-forced.**
   * 1500 random sites at primes `p≡1 (4)` with `p>16r²` and r≤60, covering every `m≡3 (4)` dividing qQ with
     `m>rb(r+bR)` and every R in 1..49 congruent to 1 mod 4: 2991 `(m,R)` pairs in all.
   * For each pair I took the full set of divisors z of UV with `m|4z+p`. It equals the predicted rows every time. Rows
     1, 2 and 3 were hit 32, 27 and 190 times, so every row was exercised.
   * (13) agreed in all 451 applicable `m=Q` cases. An early "mismatch" was a bug in my own test (I had `vt∤r` where
     `r∤vt` was meant); it disappeared once fixed.
3. **The sign rule (2) in the §4 regime** (w allowed to exceed q): 3000 random sites, no failures.
4. **The §4 linking claim outside UNWIND's (25)/(2w<q) regime.** I searched for the linked-hull intersection
   `G(K)∩(Z−(φ_vφ_a(K)−2a/C))` by exact-rational DFS to depth 60, with `a=⌊w/r⌋+1`.
   * 60 random sites with `p>16r²`: each has a surviving interior-overlap chain.
   * 4 negative controls at `a−1`: none link.

   This is EVIDENCE for the real-variable step only. The surface completion (EISEN §8 / UNWIND §9) was not replayed.
5. **The launch:** 3612 primes `p≡1 (8)` in `[10⁶,1.2·10⁶]`. The identities and `χ(q)=−1` hold at all of them; (11)
   fails at one small p. That is consistent with "sufficiently large".

**Not checked independently:**
* the UNWIND §9 inputs: the linked-hull lemma, the monotonicity of initial gaps, the ray and surface completion, and parity;
* the UNWIND §12.2 Burgess-shift moment calculation;
* §2's supply theorem and §§1–3 generally, beyond the interface items listed above.

## 3. Attempts to break the strongest claim (§6), and where they failed

* *The sign:* `χ(q)` might depend on v or a. It does not: `q=7v²a²D`, so `χ(q)=χ(7)χ(D)`. If χ(Q)=0, the choice of δ
  would fail, but `0<Q<p`.
* *Activation at the new site:* §4 only needs (11) at `(I,B,S,T,W,R)`. Here `R<4W`, `W≍qp^{−ρ}≪p^{.49}`, and both are
  positive. The huge B is exactly why UNWIND §12 could not be used and §4 was needed. This is consistent.
* *Hidden wrap or ceiling issues:* `W=mI−pT∈(0,m)`, so `I=⌈pT/m⌉`. `4tφ<1`.
* *Margins:* all are strict, the tightest being `ρ+ε=.00011` against `.00015`. The omitted Erdős–Turán `1/H` term is
  harmless.
* *Whether the drop is real progress:* the drop is real, but it is only a factor of at least v/4 ≈ 5M/12. The new site
  sits at the (3)-floor and the row-1 obstruction (`T∤I`). As the note itself says, this is not an iteration.

## 4. Required fixes (by location)

**F1 — §0 is stale (form; required).** The Result, Label and Scope lines and the screen table describe only §§2–3.
* Add one sentence each on §4 (activation needs only `p>16r²`), §5 (the three-row classification) and §6 (one forced
  signed reset at large `p≡1 (4)` with `χ(7)=1`).
* Add Burgess or Vinogradov to the Label for §4's launch. Add the UNWIND §12.2 twist bound and the classical second
  derivative estimate for §6, and §5 as an internal input.
* Extend the Scope with: "§6 is a single further step at a fresh return; no iteration, no endpoint."
* Add screen rows:
  * F1: §§4,6 require `χ=−1`, impossible at squares.
  * F3: Burgess, Weil and Euler's criterion are used at prime level. §5 is pure divisor arithmetic, valid at composite
    level, but it pays nothing by itself.
  * F4: §6 asserts nothing at 409, 577 and the other small (★) controls ("sufficiently large").

  Keep Triage BARRIER-SCOPED (§3, §6 "Why not repeat"); §§4–6 otherwise warrant a WAVES line only. STATUS delta: none
  (agreed).

**F2 — §5 and §6: the size regime of (12)/(13) (scope; required).**
* In §2/§6 sampling, `r≍vqp^{−ρ}` and `Q≍vtp/Z`. So `rb(r+bR)≍p^{.98−O(ρ)}≫Q≍p^{.51}`, and the exhaustive part of (12)
  and the necessity in (13) do **not** apply at `m=Q`. They apply at `m=QD≈4tp/c`.
* At the new site in "Why not repeat it?", the opposite diagonal `Q′=4IB−1` is also far below `R b′(R+b′R)`. In the
  example, `Q′≈2.55·10¹³` against about `6.8·10²⁶`.
* So "(13)'s first condition fails" correctly shows only that **row 1** is unavailable. The sentence "the exceptional rows
  of (12), different factors or unrelated diagonals can still matter" undersells this: at `m=Q′` the list (12) is not
  exhaustive, so **arbitrary** other divisors z remain possible.
* Please state this explicitly. Otherwise a reader may take (12)/(13) as governing the §2/§6 sites.

**F3 — §6 first paragraph (scope; required).** State, as §2 does, that the reset site is a fresh active return at the same
p, not a continuation of the chain's word. "Descent" refers to the defect parameter only.

**F4 — §6 hypothesis (minor).** `p≡1 (8)` is not used in §6: the 2-adic root concerns 7, not p, and only `χ(7)=1` enters.
Either drop it (stating p≡1 (4) and χ(7)=1) or say that it is kept only to match hard primes. In §4's launch it **is**
needed, to make n odd.

**F5 — notation collisions (form; required for readability).**
* In §4, `M=G(1/(2j−1))`, `B=max(Z,L)`, `Z=2d/(qC)` and `L` (hull length) clash with §2/§6's `M=4^J`, the B exponent,
  `Z=p^{.49}` and the step L.
* In §6, `a` (the 2-adic root) clashes with the third run a of §4.
* In §5, `n=qQ/m` clashes with the least nonresidue n of §4, and `b=4vt` with §3's b.
* §6's sentence "By §4, W≍qp^{−ρ} gives…" is where this bites. Rename the §4 auxiliaries, e.g. `M→Γ`, `B→β`, `Z→ζ`,
  `L→λ`, and §6's `a→α`.

**F6 — §4 small completeness items (minor).**
* Spell out that `M≤2B` uses `p≥4q²B` (true, since `12r²<p`).
* Cite EISEN §6 (7) for the r=1 payment alongside §1.
* §6's "EVIDENCE, one engine" example now has a second independent replay (this review).

## 5. Reproduction of the decisive replay

The §6 example (output as summarised in §2.1):

```
p=6780139385444881; M,t,v,a,D=4,2,7,5,97; c=7*v*a*a; q=v*c*D
u=-(-p*t//q); w=q*u-p*t; r=4*v*w-q; Q=4*u*v-1; b=4*v*t
chi=lambda x: pow(x%p,(p-1)//2,p)   # 1 or p-1
delta = 1 if chi(Q)==p-1 else D; m=Q*delta
W=r//v; I=q//(v*delta); T=4*t; S=(m+1)//(16*t); B=-(-m//(4*W)); R=4*B*W-m
assert m*I==p*T+W and 4*S*T-1==m and S*W*b==r*(m+1)//4 and 1<=R<4*W<r
```

(run with `ulimit -v 1000000; timeout 300 uv run --offline --no-project python …`).
