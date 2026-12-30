# Hostile cross-lab review B of z133 CROSS at `232c9e589` (Opus)

Reviewer: Claude Opus (side agent z133-rcrossb), independent of the Astra author. Object: `notes/z133/CROSS.md` at
`232c9e589` (whole note: §0, §§1–2 from `537222aa2`, new §§3–4). The diff `537222aa2..232c9e589` touches only this note.
No scripts or data were committed with the lane.

**Verdict: ACCEPT-WITH-FIXES** (form only; no mathematical error found). Triage BARRIER-SCOPED is right; §§3–4 add
that the §2 exponents are **tight under Bunyakovsky**, which should be recorded in the same FRONTIER §6 line.
No CLAIMED ES proof, no major flaw.

## 1. What was checked, and how

| item | method | result |
|---|---|---|
| §1 identities (1), (2), z=1 ES identity, direct-orientation converse (`4D=pL+1`, `X≤p/2+1/(2L)`, `ij∣D`, `(L,F)=1⇒L∣i+j`, `qL=4Fi²+1`) | hand, line by line | correct |
| §2: `A∣hq−S`, `hq≠S` from `(q,y)=1`,`(h,y)=1`; branch `hq<S`; `Fb²qL≤2p²z²`; `R∣Fi`; integrality of `I,Z`; elimination (4); `rFBZ≤U`; `U≥S`; final chain | hand, line by line (re-derived (4) from `hq=S+rA`, `qL=1+4Fi²z²`, `SL−h=RZ`) | correct; one implicit step (see F4) |
| §2 Application exponents `.86, 2/3`; `.90,.70` at `z≤y`; HUB second lift has `G=g`, `d=H/g`, `y=b`, `n=m=4H−1⇒h=1`, `S=p^.15`, `v=p^.95` | hand | correct (third lift of HUB §5 not checked) |
| §3 backward test (5): `p+4y⁴=nk`, credit/debt `y`, the 4/p identity, `X=IA=FiB`, `4X=p+q`, `qL=4Fi²+1`, `qj=pi+B`, `r=1`, exact overlaps via `(I,V)=1`; (6) = CHARGE §3 (2) at `g=1,R=y⁴,U=y²,D=y,W=y,t=n` | hand + exact replay | correct |
| §3 example | exact integer replay (sympy, <1 s) | all numbers reproduced: `I=267,Z=1,B=12601,A=97225636508,p=103739754154009≡169 (840)`, `k,q`, `i,j`, the three denominators sum to `4/p` exactly; `p` prime (BPSW, deterministic `<2^64`), `⌊√p⌋=10185271`; (6) holds (1621 and 3.06·10⁸ `<k`); `(v,X)=A`, `(v,b)=B`, `r=1`; both (3) bounds hold |
| §3 lock at the example, **independently of CHARGE §3** | brute force over all `G∣x`, `d∣x/G`, debt `h≤3`, both types (x fully factored) | the only lift with debt ≤3 is `(II, G=1, u=9)`, credit 3, debt 3; the ES divisor test finds **no** completion of x. So the unrestricted minimum is exactly 3, as claimed |
| §4 formula reductions to (5) (`B` in (a), (b)), degrees in t (a: p 100, A 86, B 43; b: p 60, A=B 40), sizes `y,v,S` | sympy symbolic + hand | correct; exponents `.05,.95,.86` (a) and `.05,.95,2/3` (b) |
| §4 irreducibility | (i) hand check of the Galois argument; (ii) sympy `factor_list` over ℚ of `F·p(y,T)` (a: total degree 21) and `FL·p(y,T)` (b: degree 9) | both irreducible over ℚ; discriminant identity verified, `=16F I²(4I+F−1)`; norm `1/[4I²(4I²+F)]` and the simple pole in (b) correct; content argument at `y=0,1/4` correct |
| §4 congruences with the **actual** `M=(839∏_{ℓ≤100}ℓ)³` | exact big-integer evaluation at t=1,2 with CRT-chosen `c,c′` (a: `c≡0 mod ∏ℓ³`, `c≡1 mod 839`, `I≡1/2 mod 839`; b: `c≡1 mod 839²`, `i≡` Hensel lift of 177 mod 839²) | integrality of `B,i`; `p≡1 mod 840`; no prime `≤100` or 839 divides p; `(v,y)=1`; `p≡−1/F` (a), `−1/L` (b) mod y; `p≡−1 mod 839` (a), `p≡602≢0 mod 839` (b); `p≡7 mod 11` (nonresidue) in both; `L≡3 mod 4`; `k,q<p`; (6); `qL`, `qj` identities: all true (p has 11 788 / 7 070 digits) |
| `44·177²+1=1378477=839·1643` | hand + replay | correct |
| leading coefficients / fixed divisors | hand: (a) `2¹⁶M¹⁰⁰/839`, (b) `2¹⁰M⁶⁰/(11·839)`; primes `>deg` not dividing it cannot be fixed divisors; primes `≤100` and 839 handled via constant term mod M | correct |

All replays: one process, `ulimit -v 2–3 GB`, `timeout 45`, scratch `mktemp -d` (`/tmp/crossrev.*`), each <5 s.

**Not checked:** the third HUB lift (§5 of HUB) at the stated ranges; CHARGE §3 itself beyond its hypotheses (but the
example's lock was confirmed by brute force); the claim that Hilbert sets meet the required cosets (standard, not
re-proved); any priority search; no asymptotic numerics (the example is far from the sharp scale: `log_p A≈.78`,
`log_p B≈.29`). The commissioning brief mentions "fixes for initial misprints": the reviewed diff changes only §0 and
adds §§3–4; §§1–2 are unchanged since `537222aa2`, and I found no misprint there that affects a statement (F4 below
is a missing step, not an error).

## 2. Debate and stress points

* **Is "sharp" honest?** Yes, as scoped. The §2 bounds are worst-case over inputs with `h=1,S=p^.15,v=p^.95,z=1`;
  the families sit at exactly those scales with `G=1,d=y` (HUB has `G=g>1`, but G does not enter (3)). Constants also
  behave: (a) has `A⁵/(8S²p⁴)→1/(128F)`, (b) `B³/(2p²)→1/(8FL)`. The two maxima are attained on **different** families
  (in (a) `B=p^.43`, in (b) `A=p^{2/3}`); no simultaneous claim is made, correctly.
* **Hidden degeneracy at T=0?** At `T=0`, `X=x` and `q=k`, so the payment would be a Type I debt-one lift at the old
  level, contradicting the lock — consistent only because (6) then fails. Since T has positive degree in §4, no issue;
  the note's remark on the slot change is correct.
* **Is HIT/Schinzel the minimal input?** Only one polynomial is needed: the hypothesis is **Bunyakovsky** (the
  one-polynomial case of Schinzel H). I see no unconditional route: with `y` fixed, p is cubic in T in (b) and of degree
  ≥5 in (a); no free parameter enters p linearly at these scales. HIT could be replaced by an explicit irreducibility
  check of one specialization, but the HIT route is sound.
* **Fixed divisors:** the argument is complete (constant term controls all primes dividing M; other primes exceed the
  degree and miss the leading coefficient). The cubes in `c≡0 mod ∏ℓ³` are unnecessary but harmless.
* **Scope:** "§4 engineers p from a payment, not a way of forcing the payment at a prescribed input" is the correct and
  necessary caveat; nothing here bears on ES at a given p.

## 3. Required fixes (by location)

* **F1 (§0, Result 2, first sentence).** "Both exponents are sharp …" reads as unconditional before the qualifier.
  Write "Under Bunyakovsky's conjecture (the one-polynomial case of Schinzel H) both exponents are attained …".
* **F2 (§0 Label and §4 Claim/end).** Name the input as Bunyakovsky / one-polynomial Schinzel H; HIT, Hensel, CRT are
  theorems — say "uses" rather than "relative to" for them.
* **F3 (§3 Example; Label).** No script or data was committed. Label the example CERTIFIED with an engine, and commit
  a replay script (`scripts/`) or cite this review's replay (sympy exact arithmetic, BPSW deterministic below 2⁶⁴, plus
  the brute-force lock check above).
* **F4 (§2, final chain).** `h r F B² ≤ hU²` needs `B≤U`; state it: `B≤rFBZ≤U`.
* **F5 (§3, "nonintegral (p>y)").** Replace the parenthetical by "since `(v,y)=1`, `y>1`, `p∤y`".
* **Optional:** note in §4 that `c≡0 mod ℓ` suffices (cubes not needed); note `p≡7 mod 11` in (a) too.
* **Review line:** update "Review: none" on integration.

## 4. Triage

BARRIER-SCOPED, merged into one FRONTIER §6 line: direct Type II→I switches at HUB scales keep `≤p^{.86}` of `v` in
X and `≤p^{2/3}` in b (PROVED elementary), both tight under Bunyakovsky on engineered families (§4), one unconditional
inverse example (§3). STATUS delta: none.
