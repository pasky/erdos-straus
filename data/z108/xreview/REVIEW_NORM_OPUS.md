# z108 hostile cross-lab review: NORM R1 (Opus)

**Reviewed:** `c43b877a3:notes/z108/NORM.md` and `c43b877a3:scripts/z108_norm.py`, extracted with `git archive`. This
review also uses `notes/z102/ROTATE.md` §§1,11–13 and the upstream ScaledFrame/PairedNorm text in `D/news/ct8`, `ct1`.
**Reviewer:** Claude Opus (author lab: GPT). This is first pass R1 only.

## Verdict

**ACCEPT as CONDITIONAL (Schinzel H, Dirichlet, QR) BARRIER-SCOPED.** I found no mathematical gap in the main Theorem.
The proof survives a line-by-line attack on H compatibility, irreducibility, the "all j/all s/all v" quantifiers and the
order of quantifiers (θ, then K, then S, then B, then the polynomial list, then the late-payment prime a, then F, then t).
I have no MUST fixes. The SHOULD items below concern wording and evidence scope. Triage BARRIER-SCOPED with STATUS delta
none is correct. NORM is the "ℓ fixed first" counterpart of z102 §§8–10, so at export it should **merge into the existing
FRONTIER §6 ROTATE line (FRONTIER.md:1558)** rather than get a new line.

This is not a CLAIMED proof or disproof of ES. Nothing in the note asserts one.

## Verdicts by claim

| claim | verdict | notes |
|---|---|---|
| §2 counts I `≪m^{2/3+ε}`, II `≪m^{2/5+ε}` | **verified by hand** | I checked all three divisor identities for I and all three for II (`k(4fxh−1)=m+4fx²`, `4fhx−1 \| mh+x`, `(4fhx−1)(4fhy−1)=4fh²m+1`), and the size reductions `dxj≤2m/3` and `fxhk≤m` for `x≤y`. The Haar sum is `o(1)`; the even-a II terms are ℓ^{a(−1/10+ε)}. |
| §2 θ exists, nonsquare, irrational | verified | The forbidden set has measure `o(1)` against `(1−1/ℓ)/2`. Rationals are a null set. |
| §3 Claim (C,N class −p; A class −1/−p; B′ class −1) | **verified, plus independent constructive replay** | ℓ∤d: χ_{−4d} is odd, all prime factors of C and N have χ=+1, and p≡1 mod 4d. ℓ\|d: a is odd and `h₀=4fhℓ^{(a+1)/2}`, which gives II with `s₀=s`. N reduces to C because `C\|p²−1` and the target is preserved under complementation. A/B′: targets are closed under complementation, `ℓ∤n` is forced when the ℓ-part is nontrivial, and `u=C/t` gives I with `θ≡−4dj²` or `−1/(4dj²)`. |
| §3 ⇒ no reflected mark with `min(ρ,σ)≤B`; at ℓ, `r,v>K` | verified | `n=dj²\|X²` ⇒ `dj\|X` ⇒ `s≡−p mod h₀`. With ρ the test is `s\|C`; with σ it is `s\|N` (from `4σ≡−p²`). |
| §4 (3) for all `s≤S` and `b=0,1,2` | **verified, plus constructive replay** | Complementation sends b to 2−b. The Π-free case reduces to §3 (needs `B≥max D_s²`). The Π¹ case: `UV\|D_s`; for ℓ∤s, `U+V≤c+1<s` or II with `y=U₀k−V>0`; for ℓ\|s, I with `(j,y)=(U,V)` in either order. |
| §4 scaled extension, `\|b\|,\|t\|≤K` | verified | `3p+b²=(12Aa−t²)D`. If `D\|H_b`, then s is bounded and is excluded by (3) with `R=a²D`. Otherwise `D≫p` gives `t=2ab`, then `b²\|3`, then `(3p+1)/4=aD(3A−a)`, which is impossible. This matches ScaledFrame's `b²+dt²=Ls`, `pL+b²=qd`, `q+t²=4AaL` (D/news/ct8). The ℓ-part of `3p+b²` is a unit because `(−3/ℓ)=1` and θ is a nonsquare. |
| §5 H list: irreducible, positive, no fixed prime divisor | **verified** | Affine/positive multiples of `p=(V²+20ℓ²)/F` are positive definite quadratics. For N, the even quartic `(V²+c)²+4nF²` would need either a factorization in V² (discriminant −16nF²<0) or a square constant; the latter is excluded by `z≡±c mod F²` and `z=O(F)`. The label discriminant `(bF−8ℓ)²−(64+80b²)ℓ²` lies strictly between consecutive squares for large F. Fixed divisors: at T every value is a unit; at F, p is affine in t with slope `2V₀J≢0`; outside T∪{F}, leading coefficients are units and the primes exceed the total degree. Contents are 1 because there is no fixed divisor. Duplicates (e.g. `3p+1` with `H₁=4` and `(3p+1)/4`) are dropped. |
| §5 local data: least nonresidue ℓ, p≡1 mod 840, p≡θ mod ℓ^K, roots primitive | verified | All primes below ℓ are in T with P=1, and p≡1 mod 8. `(p+3)/4` is prime because θ≢−3 (−3 is a square mod ℓ). |
| §5 late payment at ℓ | verified | `(−4ℓ/s_*)=(s_*/ℓ)=(−θ/ℓ)=+1` for `ℓ≡3 mod 4`. `a>` all numerators at `(p,V)=(−s_*,0)`, so no prescribed part changes. `4ℓa\|p+s_*` and `s_*\|4ℓa²+1`. |
| §5/§6 removed label parts bounded in ℓ alone; `q≫_ℓ p`; Q exhausted | verified | At T∖{2,5,ℓ,a} the label is ≡(4ℓ+b)/2 (primes ≤4ℓ+3 are in T). At 2 and 5 it is 2ℓ or 2ℓ+b. It is a unit at ℓ and at a. The identity `(2+bα+h)²=2(2+h)(2+bα)` checks, and 10 and 18 are squares. The removed primes have χ=+1. |
| §6 one-sided exclusion at `p/4<X≤p`, `q\|X` | verified | The i=0/1 lists match. s has a nonzero V-linear term while the list quadratics are even in V (irreducible because positive definite) and the quartic is irreducible, so coprimality and polynomial Bézout apply. The finitely many `(J₀,R₀)` are fixed before F (`q/p→\|b\|/(2e)`, e depends on ℓ only). |
| §6 swap to the smaller of a,z, any s | **verified, plus brute force** | `s′e=4z²D+1`, `g\|A`, `p∤h`, `h\|u+w`, `4g²hDu≤2p+2`, and the equality case is excluded mod 8. So every (1) at a large q yields a short X′ with `q\|X′` and the result above applies: q never pays, at any s. |
| §6 z102 §12 rows at large q, all j | verified | A: `(x,y,k)=(j,uv−j,v)`. B′: `(u,v,(u+v)/j)`. This gives (3) at `s=k`, `b=1`, with `X=qxy≤p/2`. N gives an actual payment, which is excluded. |
| §6 paired split, `q=ℓ` scaled exclusion | verified | `XY=3M²+p`, `\|D₀\|<M` (p is not a square), D₀ even (M even since p≡1 mod 8). `b²≡−3p mod ℓ` is a nonsquare. |
| §7 controls, F1–F4 table | replayed (EVIDENCE) | The author script is green. The F-screen asserts are only character identities, which matches the stated scope. |

## Independent replay (reviewer files in this directory)

Command: `(ulimit -v 3000000; timeout 600 uv run --offline --no-project python -B data/z108/xreview/norm_opus_replay_constructive.py)`. Each script takes about 16 s.

* **Author script** `scripts/z108_norm.py` @c43b877a3 is green. Output: `finite fixed parts only: 103 3 2048 63`, the involution trap row, and screens 9/14, 20/38, 4/12, 0/285.
* `norm_opus_replay.py` A: across **8282** Type I data with `X≤p` (p<3000), the swap identities and the "smaller first
  denominator < p/2" lemma hold.
* `norm_opus_replay_constructive.py` (strongest check): this is my own fixed-part search, written independently of the
  author's code, run for ℓ=19,31,43 at **every** nonsquare θ mod ℓ², with `B=ℓ²−1` and `S=4ℓ`. This range includes
  ℓ|s, ℓ|d and depth ≥2, which the author's (103,3) control does not reach. For ℓ=103 it runs every nonsquare θ<103.
  **Every one of 1715/4872/5496/126 hits** is converted by the note's own recipe into an explicit I or II solution, with
  θ in the claimed forbidden class to the claimed depth. There is no character-case violation and no "U+V" case.
* `norm_opus_replay.py` C / `_deep.py`: an independent enumeration of the I/II forbidden lists. At ℓ=103 the forbidden
  measure is 0.311 at a=1 and 0.008 at a=2. θ=3 is not forbidden for a≤2, which agrees with the author's direct test.
  The ℓ=19 hits that looked unexplained at depth 2 are explained by II at a=3. The deep script prints the ℓ=31 and ℓ=43
  cases (needed depth 4) as "beyond depth"; the constructive replay above covers them.

## SHOULD (wording/evidence; none changes a label)

1. **Theorem item 1 / §0:** say "every payment **at ℓ** has s,r,v>K (the only payable element of Q)". As written,
   "every payment" relies on the reader combining it with the preceding sentence.
2. **Theorem item 2:** "divisible by a non-ℓ label" should read "divisible by the large prime q∈Q∖{ℓ} of a label". The
   labels themselves carry removed fixed factors.
3. **§2:** II has **no** solutions for even a. With `m=ℓ^{2b}`, every prime factor of `4fh²m+1=4f(hℓ^b)²+1` has
   `χ_{−4f}=+1`, while both factors are −1 mod 4f. So the ceil(a/2) term matters only for odd a, consistent with §3
   (a odd). This is optional, but it explains the replay's 0 II classes at ℓ=103, a=2.
4. **§7 evidence scope:** the (103,3) control never reaches ℓ|s (S=63<ℓ) or depth ≥2 (B<ℓ²). Cite this review's
   constructive replay for those branches, or extend S and B.
5. **Measure at small ℓ:** at ℓ=103 the a=1 forbidden density (0.31) is a sizable fraction of the nonsquare units
   (≈0.495). "Sufficiently large ℓ" is therefore doing real work. The note already disclaims effectivity, so add nothing
   beyond keeping the (103,3) row labelled finite-depth EVIDENCE.
6. **Export:** merge the result into FRONTIER.md:1558 (ROTATE). The quantifier contrast is "ℓ fixed before K (z108)" vs
   "K,n,J fixed before ℓ (z102 §8)". Use a WAVES `−` line. No STATUS change.

## Coverage and non-covered dependencies

The review covers the whole of NORM.md §§0–7 at c43b877a3 and the whole of z108_norm.py. It does not cover:
* re-review of z102 §12 itself, which was already cross-reviewed (only NORM's use of it is checked);
* the correctness of upstream ScaledFrame/PairedNorm Lean files beyond the equations NORM quotes;
* the asymptotic constants in the §2 counts (only their form is checked);
* Schinzel H itself, which is the only conjectural input. Dirichlet, QR and CRT are standard.

There is no priority problem for a BARRIER-SCOPED internal note. ScaledFrame's "Paper theorem" (D/news/ct8) is a related
H/CRT "unbounded" construction, but for a different object (unscaled representation length of one triple).

No STOP present at any checkpoint. No provider errors.
