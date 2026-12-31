# Hostile review: z136 JUNCTION (`notes/z136/JUNCTION.md` at `5be3f9a26`)

Reviewer: Opus 5.5 (Claude), independent of the Astra author. Pin: `5be3f9a26` (that commit adds only the note; no
scripts or data in `fe0055107..5be3f9a26` belong to JUNCTION).

**Verdict: ACCEPT-WITH-FIXES** (form and domain fixes only; no mathematical error found).
**Triage:** BARRIER-SCOPED agreed. STATUS delta none. One FRONTIER §6 line, best merged with the numerator-blindness
line ((J)41/(J)86), since the content is "a numerator-uniform argument cannot even give one-sided Y price 1".
No CLAIMED proof of ES; nothing here is a statement about 4/p.

## 1. What was checked, line by line

**Setup / "Actual exit".** Payment identity `m/p = 1/(pN) + R/(N(1+w)) + Rw/(N(1+w))` checked by hand; integrality of
both small arguments ⇔ `U|N` and `V|N` ⇔ both overspends 1. Correct.

**(1) decomposition.** Per prime: with `σ=max(0,v(U)−v(N))`, `v(e)=2v(N)−v(U)≥0` (uses `UV|N²`), `(U,N)=es`, and
`v(e)+v(s)=v(N)` at primes of s, so `(s,D)=1`; similarly r. `(t,efrs)=1` because `t|U+V`, `(U,V)=1`. Correct. The
ordering `s≤r` is never used in §3: the theorem holds for **either** overspend (harmless; the minimum is the strong form).

**Reciprocity in §2.** `R≡3 (4)` from `pR≡−1 (4)`. For odd `l|N`: `(l/R)=(−1)^{(l−1)/2}(R/l)=(−R/l)=(p/l)=(l/p)`;
for `2|N`, `8|mN` gives `R≡−p (8)` and `(2/R)=(2/p)` in both classes `p≡1,5 (8)`. Then `−ef` is a square mod every prime
of R, `(−1/R)=−1`, so `(ef/p)=(ef/R)=−1`; `p|Rt` would give `(ef/p)=+1`. Correct (p∤N since `mN≡1 (p)`).

**§2 recurrence (nonemptiness).** q by CRT+Dirichlet, `q≡−p²≡3 (4)`, `(p/q)=(q/p)=−1`, `i=(q−1)/2·odd`. Vieta step:
`x'=mBJy−x=(p²By²+p^k)/(Ax)`, `p²|x'` since `p∤Ax`, `p∤z` since `p∤By²` (`p∤K`), equation transfers after dividing
by p²; the k=1 step and the final word (`(Az²,By²)=1` from `(N,R)=1`) are correct.

**(2),(3).** Re-derived by hand; (3) uses `mT≡p²s (C)` and `(C,p)=1` (from `p∤T`). Correct.

**§3 theorem, every step.** I re-derived all of: case `mI≤2ps` (`I≤4as`, `fr²≤I²`, `es≪H³`, bracket ≪H⁵); case
`mJ≤2p` (`q|p²es²+fu²`, multiply by `(J−a)²`, ≪H⁷ vs `q≫p/H`); the "otherwise" absorption (both uses need only
`mN>6`); (4); `aC=pL−bW`, `C=mL−b²s`, hence `L≥1`; `C≍pL/a` (needs `b²s≪p/H`, fine); (5) both forms (second uses
`T≪pH`); (6),(7),(8); (9) (second line via `W≤2HL` and the first form of (5)); the small/small case
(`DfjhL≪H⁴`, `es≪H¹⁰`, `t<esL`, `p≪H²⁵`); large u (`Dft≪H³`, `esL≪pH³`, `p≤bN+a≪H⁸e²` — the note's `H⁹e²` is
loose but harmless, `aW<p/2` needs only `p≫H¹⁹`, `p≪H⁷e`, `L≪H¹⁰`, final test ≪H³⁶); large t (`h≪H³`, both
displays, `t≪H⁸+H³e+H⁴L`, branch `L≫p/H⁶` ⇒ `e≪H⁸, j≪H¹⁰, L≪H¹²`; branch `e≫p/H⁵` ⇒ final test ≪H²⁷). The
constant in (9) is absolute and c is chosen after it, so the 1/c losses later are absolute. All brackets claimed
positive are positive integers because the opposite sides are positive. **Largest exponent actually needed: 37**
(large-u final test, `C≫p/H`); 40 has slack. The theorem is **correct as stated**.

**Corollary.** `a=⌈p^{1/160}⌉`, `m=4⌊(p−1)/(4a)⌋`: `b=1+((p−1) mod 4a)∈[1,4a]`, `0<m<p` so `(m,p)=1`,
`H≤4a²s`, hence `s≫p^{1/40}/a²≫p^{1/80}`, `m≍p^{159/160}`. Correct.

**§1 projections.** `G=N²w`: `G|N⁴`, `q=(1+m²G)/R` integral (`w≡−1 (R)`), `q≡−p (m)`, `RX=N+mG`, `(R,G)=1`,
`(X,G)=(N,G)` ⇒ `G|X⁴` and `G/(G,X³)=G/(G,N³)=U/(U,N)`; converse direction; `s⁴g` representation and exactness prime
by prime; payment ⇔ additionally `N|G`. F-projection: `F|N³`, `RB=1+mF`, payment ⇔ `F|x²`. All correct.
"Limit on switching": exponent `j(A−d)+k(B−2A)`; `j=0` ⇒ `|·|≥2A−B>d`; `j=1,k≤0` ⇒ `≥A−d>d`; `k≥2` ⇒
`≤2B−3A−d<−d`. Correct as an exponent statement.

## 2. Independent replays (scratch `mktemp -d`, uv, `ulimit -v ≤3 GB`, each <2 min, one process)

* **Symbolic (sympy):** eliminating `p=t(mDefrs−1)/(fr²+es²)` and `b=p−am`, all 19 identities — Y relation, u, both
  C identities, both case-1 and case-2 identities, `aC=pL−bW`, `C=mL−b²s`, (6) both, (7) both, (8), the large-u identity,
  both large-t displays, `bN+a=p(N−aR)` — reduce to 0 as rational-function identities. All True.
* **Brute force on actual words:** p ∈ {13,17,29,37,41,53,61,73,89,97,101,109,113}, every `m≡0 (4)`, `m<4p`, `p∤m`,
  all N<4000 with `N≡m⁻¹ (p)`, all coprime `U,V` with `UV|N²`, `R|U+V`: **5014 words, both orientations**. Zero failures
  of: (1) shape and gcds, `R≡3 (4)`, `p∤Rt`, `(ef/p)=−1`, `u,C>0`, `p∤uC`, both divisibilities (3), positivity of
  `L, j, h` and of the four brackets in (8)/large-u/large-t (when a≥1), (4) and its two halves whenever `mI>2ps, mJ>2p`,
  `I>as`/`J>a` in the edge cases, and the §1 G-projection (`q,X` integral, `N=RX−mG`, `G|X⁴`, price = s).
* **§2 recurrence:** 72 chains (p ∈ {13,…,53}, m ∈ {4,…,24}, two q each) — every step integral, positive, `p∤z`, final
  word valid.
* **§1 examples (m=8):** `(131,5,17,17³,1)` and `(241,7,31,31³,31³)`: X, both `q|1+mF`, `q|1+m²G`, cubic hits and
  `F∤X²` verified. (131 also yields an s=1 word: R=13, N=213, U=1.)
* **F1 screen:** odd squares n², n∈{3,…,13}, all admissible m<4n², N<3000: **0 words**, as the note's reciprocity
  argument predicts.

**Not checked:** the asymptotic inequality itself numerically (implied constants unspecified; a global minimum over
unbounded R is not computable); content of CONE §6, PORCH, CUBE beyond what the note re-proves; priority; F3–4 screen
claims beyond their (negative, non-predictive) wording.

## 3. Critique and required fixes

1. **§1, examples — domain.** `131≡3 (4)`, outside the note's standing `p≡1 (4)` ("Fix p as above"). The §1 identities
   do not use reciprocity, so the example is mathematically fine, but say so: "§1 holds for any odd prime `p∤m`; 131 is
   outside the §3 domain." (241 is inside.)
2. **§1, link.** `[CUBE](CUBE.md)` is broken: CUBE is `notes/z128/CUBE.md` → `../z128/CUBE.md`. (PORCH/CONE links do
   not resolve at `5be3f9a26` itself but do on main; fine.)
3. **§1, "limit on switching" — wording.** "cannot pay on X by any Laurent monomial" is undefined; what is proved is
   that the reduced numerator×denominator of the monomial does not divide `pX` (at a prime `l|X`, `l≠p`). State the
   proved statement, and say that "take `p∤q`" means `p∤X`. Keep "other residue relations are not excluded".
4. **§0 Scope jargon.** "labels, fields, reserves and grades" are not defined in the note; add a pointer (PORCH/CONE §0)
   or replace by "no restriction on R, U, V beyond the stated divisibilities".
5. **Optional precision.** Note that s≤r is unused (bound holds for either overspend), that the proof needs only
   `p≫H³⁷`, and `p≤bN+a≪H⁸e²`.
6. **Review line** should cite this report.

## 4. Assessment of significance (debate)

The barrier is genuine but narrow. Numerator blindness (8/131, 8/241; FRONTIER §1, §4 item 2) already forbids
numerator-uniform *payment* arguments; JUNCTION's increment is that even the **one-sided** relaxation (smaller price 1)
fails uniformly, pointwise at every large prime, along `m/p→0` (`m≍p^{159/160}`), and with an explicit polynomial rate.
It uses the near-reciprocal structure `p=am+b` with small a,b essentially (vacuous at m=4, as the note says), so it says
nothing about 4/p and does not block a 4-specific mechanism. The note's own Screens paragraph states this correctly. It
should not be promoted beyond a FRONTIER §6 line.
