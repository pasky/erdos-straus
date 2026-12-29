# Hostile review: `notes/z127/SIGNED.md` at c62b19046 (§4 extension)

Reviewer: Opus (Claude), independent of the Astra author. Object: `git show c62b19046:notes/z127/SIGNED.md`; the diff
`ae0af1a75..c62b19046` touches only this note (no scripts or data). I did not read the other z127 reviews.

**Verdict: ACCEPT-WITH-FIXES.** I found no mathematical error in §4. The §4 Theorem (properties 1 and 2), the
counting in §4.1, the transfer lemma (10) with its proof that the whole window misses, the reverse rule, and the
density argument in §4.2 all hold up when checked line by line. The fixes are about wording, quantifiers and one
unstated gcd step. **No CLAIMED proof of ES.** Nothing here bears on ES pointwise.

**Triage:** I agree with BARRIER-SCOPED, and with STATUS delta none. It belongs in one FRONTIER §6 clause, merged into
the existing z124–z126 transfer/packet line (OFFAXIS/UNROLL/TWINS/SEED), as follows:

> on positive lower relative density in each hard class, no square-launch slot pays under an owner change of height
> ≤ f^{1/6−δ}. On density one, there are J such slots that are paid by both types through expensive fresh owners, with
> Type I markers coming from wholly failed windows.

I did not do a priority audit against TWINS/SEED/UNROLL.

## 1. What was checked by hand (line by line)

**§4 setup.** I re-derived (1) for an arbitrary `W|n²`: I ⇔ `f|4W+1`, and II ⇔ `f|4W+p`. With `W=uN/v` or `W=uT/v`
in lowest terms, I re-derived (8):
* (a) I from N;
* (b) I from T, using `4T=AB`;
* (c) II from N, via `4W+p ≡ 4gL(ug+vR)`;
* II from T with u and v exchanged.

`uv` is coprime to f because `u|W|n²`, `v|N` or `v|T`, and `(n,f)=1`.

**χ(L)=−1 on (6).** `(A,B)=1` gives `(x,f)=1`. So `−CD ≡ (Dr/2x)²` mod f, and `f≡3 (4)` gives `(L/f)=−1`. The
congruence `p≡−f mod 4L` passes this to χ(L) at odd l via reciprocity, and at l=2 because `−f mod 8` preserves
`(2/·)`. With `p` a QR at every odd prime `≤H` and `p≡1 (8)` (true for all six hard classes), L has a prime `>H`, so
`f>H`. ✓

**Large band, F > X^{1/8}.**
* The missing variable is `≫F^{1/3}`, so the remaining 4-tuple has product `≪X/F^{1/3}`. ✓
* Each eliminated congruence holds:
  * (a): `x²(4ug²L+v) ≡ −(ug²D²r²−vx²)` and `r²(4ug²L+v) ≡ −(16ug²C²x²−vr²)`;
  * (b): `uAB+v ≡ −(uA²−v) ≡ −(uB²−v)`;
  * (c): `D u²g²+4Cv²x⁴` and `4Cu²g²+Dv²r⁴`.
* Each one is non-vanishing: vanishing would give `W=B/(4A)` or `A/(4B)`. Both are non-integers, because A is odd,
  `(A,B)=1` and `A,B>1`.
* So f is a divisor of a fixed integer, and f fixes the missing variable and hence p.
* Total: `X^{1+o(1)}F^{−1/3}F^{2θ} = X^{1−δ/4+o(1)}` with `2θ−1/3=−2δ`. ✓

**Small band.** `(M,f)=1` follows from `(A,B)=1`, so `p mod Mf` is fixed by `g mod f`. There are ≤`2^{ω(f)}` square
roots, since f is odd. `M=2√(LAB) ≤ AB ≤ f²/4`.
* I re-derived (9) as `#pop_Q·2^{ω}/φ((Q,m)) · X/(φ([Q,m])log X)` divided by `#pop_Q·X/(φ(Q)log X)`, using
  `φ([Q,m])φ((Q,m))=φ(Q)φ(m)`. The constant comes from BT plus an absolute factor at 2, 3, 5, 7, so it is independent
  of H. ✓
* (a) and (c) give `F^{−1+ε}·log⁴`. ✓
* (b) gives `M ≥ dz√(2F)` from `L≥d` and `max(A,B)≥F/2`, and `uS²−v≠0` by the same B/(4A) argument. That yields
  `F^{−1/2+2ε}`. Multiplied by `(2F)^{2θ}` and summed over `F≥H/2`, this gives (7) when `2ε<δ`. ✓
* Combining: lower density(P_H ∩ prop 1) ≥ c_H(1−O_δ(H^{−1/6−δ})) > 0 for a fixed large H depending only on δ. Since
  property 2 has density one, the intersection keeps this bound, which does not depend on J. ✓

**§4.2 construction.**
* `3∥p+4C` holds in both branches.
* `(p+4C)/D ≡ −9 mod 12C`:
  * C=2: mod 8, `1·7⁻¹≡7`; mod 3, `3|Q`.
  * C=5: mod 4, `≡3`; mod 5, `≡1`; mod 3, `≡0`.
* `3∤g`, because `3∥Q` gives `3∥24g` (resp. `60g`).
* The packet is reduced (`3≤2gC`), `f=9D+4C≡7 (8)`, n is even, `f<3p`.
* II: `l|n` with `l≡−1 mod f` gives `4n/l+p ≡ 0`. ✓
* The fresh I owner `W=4l` differs from N and T, and its height is ≥ l > f²/16 because `m>4B₀` forces `e>f`. This is
  consistent with property 1.

**Transfer lemma (10).**
* All five identities hold: `p=8lz−f`, `2p+z=fq`, `p=4B₀q−k`, `ek=mq+1`, `pe=8lq−1`.
* `q=b`, and `q/2<k<q` (since `(e−1)z>2`), so this is the least lift.
* χ(q):
  * `(2/p)=1`;
  * `(p/q′)=(q′/e)`, via `pe≡−1 mod q′` and `e≡3 (4)`;
  * `(2/e)=1`;
  * so χ(q) = (−2/e) = −1. ✓
* `k>f` gives `V<0`. `k=mz−1` gives `z>17B₀²m³`, so the discriminant is negative. q divides `Lcb` and `pLab`. ✓

**Miss proof.**
* The coprime-pair criterion `ij|X`, `k|i+j` or `k|pi+j`, needs `(k,pX)=1`. This holds, but the note does not say so:
  * `(k,q)=1` by `ek=mq+1`;
  * `(k,B₀)` divides p and `k,B₀<p`;
  * `p∤X`.
* Multiplying by m (with `(m,k)=1`) gives the coefficient pair `(−4B₀,m)`.
* `s∤q`, since `e≡−1 mod s` and `p≢1 mod s`.
* The case analysis is valid only once the **exchanged** pair `(m,−4B₀)` is included (it arises when j is the large
  divisor). That case is the source of the `mB₀` term. The bounds are:
  * `4B₀²+16B₀²m⁴` (unexchanged);
  * `mB₀+64B₀³m³` (exchanged);
  * `B₀+16B₀²m³` (case 1);
  * every one is `<17B₀²m⁴<k`, and each value is nonzero. ✓

**Reverse rule.** The decoding identities hold: `z|q+2`, `2(p+f)=(ef−1)z`, and `16|ef−1` for odd z. I did not check
the OBSTRUCT §§1–2 equivalence.

**Density argument.** The ingredients are all present:
* CRT independence for distinct primes outside the modulus;
* divergent reciprocal sums by PNT in APs;
* Chebyshev on a fixed finite list;
* per-D budgets for both s and the l-lists, summed by a union bound over the finite D-list;
* the k bound holding eventually;
* l ≠ D and l ∤ f.

## 2. Independent replay

Scratch directory `/tmp/tmp.5La1idbMuR` (scripts r1–r4). Python stdlib only, under `uv run --offline --no-project`.
Each run was ≤90 s, single-process, well under 1 GB.

* **The p=18663409 example (r1).** The p- and q-values, k, V=−411692 and the n- and II-values all match. p is
  289 mod 840, k>17·20⁴, and both the I and II triples are exact. The window at X=q fails under the *general*
  divisor-sum criterion, which makes no coprimality assumption.
* **Lemma (10) (r2).** I generated 74 admissible (f,l,e,m,s) and took 36 primes p meeting **all** hypotheses (f∈{7,23,…},
  B₀ up to 3). All identities held, as did the least lift, V<0, χ(q)=−1 and the I triple, and the window failed in 36/36.
  In a control at small z, with the size hypothesis off, the window pays in 589 of 5271 cases. So the size condition
  really is load-bearing, as the note says.
* **Reverse rule (r2, r4).** 1914 decodings for p∈[10⁵,1.4·10⁵], q<400, all exact I triples with n<p. In **955/1914**
  of them l is even (see fix 3).
* **(8) vs (1) and χ(L) (r3).** 300 random prime (6)-packets gave χ(L)=−1 in 300/300. Over 300,796 (W, base) pairs,
  the I/II verdicts of (1) agreed exactly with (a), (b), (c) and the u↔v II test.
* **§3 table and the 49037 example (r3, r4).** Each row passes exactly the stated test and no other of the three, with
  `3∤g`. At 49037 the denominators are 12441 and 170648589351240, and the triple is exact.
* **§4.2 construction (r3).** The asserts on D, g, f and n passed on the hard primes in [10⁶,1.2·10⁶]. That window had no
  instance with l≡−1 mod f; the II algebra is covered by the 1259 example.

## 3. Required fixes

1. **§0 Result 2 and the Theorem preamble: quantifiers.** "Arbitrarily many … arbitrarily many" should read "for each
   fixed J". The density-one set and the both-properties set depend on J (and δ); only the density *lower bound* is
   uniform in J. As written, it can be read as one density-one set with unboundedly many slots, which the note does not
   prove (a diagonal argument would be needed).
2. **§4.2, "Why the old slot fails".**
   * State `(k,pX)=1` with its two-line proof. The coprime criterion borrowed from MIX §1 depends on it.
   * Replace "exchange terms as necessary so it is i" with an explicit statement that the exchanged pair `(m,−4B₀)` is
     included, and that it is the source of `mB₀`.
   * "Opposite signs" should read "α, β of opposite sign, so both summands have the same sign".
3. **F2 screen and "Using the rule from a failed source".**
   * Here "l" may be even, as well as composite (955/1914 sampled). The screen line "the I multiplier l is odd" applies
     only to (10) proper.
   * "Giving I as in (10)" should be limited to the payment and to χ(q)=−1, which still holds since `e≡7 (8)`. Negative
     carry (`k>f`) and the window miss are not automatic there: for small q, f≈2p/q can exceed k.
4. **Label (optional).** Add Dirichlet/PNT for the D- and l-lists and the second-moment (Chebyshev) step to the §4
   inputs.

The Review field should be updated at export.

## 4. Not checked

* §§1–3 beyond the numerical table, the 49037 example and the χ(L) argument.
* The MINWIND §§6–7 and WILD4 §§7–8 inputs.
* The OBSTRUCT §§1–2 identification.
* Priority relative to TWINS, SEED and UNROLL.
* Any numerical realization of the asymptotic §4.1/§4.2 densities, or an effective onset.
* An exhaustive replay of property 1 at a specific p.
