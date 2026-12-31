# Hostile cross-lab review: z135 OFFSET (commit 332125421, `notes/z135/OFFSET.md`)

Reviewer: Claude Opus (side agent z135-roffset). Author lab: GPT/Astra. Diff f5a0ead89..332125421 touches only
`notes/z135/OFFSET.md` (121 lines). There are no scripts or data to replay.

**Verdict: ACCEPT-WITH-FIXES.** All the fixes are expository or scoping. I found no mathematical gap.
Triage BARRIER-SCOPED agreed. STATUS delta none agreed. No CLAIMED proof of ES, no major flaw.

## 1. Coverage (checked by hand, line by line)
* **§1 payment.** σ=−1 gives r/s≡−1. σ=+1 gives rs≡σr²≡−M, so rs/M≡−1. U,V | ad,bc (resp. acf,bde) gives UV|N.
  Then 1/(AUz)+1/(AVz)=R/N and R/N+1/(pN)=4/p. 4AUz=p+k with k=(4AU²+1)/R. U<V gives k≤p and AUz≤p/2<p.
  p∤A,V (both divide N) and z<p, so p∤AVz. R|4AU²+1 holds because V≡−U.
* **Escape.** a=V/2,b=c=1,d=2,e=N/V,f=h=1 gives product N, all variables units, r²≡s²≡1/4≡N≡−M, and V/2≠1/2.
  (jR−1)(kR−1)=4N, so p=jkR−j−k. The parities are j odd and k≡3 (4), and conversely.
  The k | p+1 example: R=1+(p+1)/k≡3 (4) since (p+1)/k≡2 (4). A numerical spot check by hand: p=89, k=3, R=31, N=690, V=30.
  The density illustration is correct: p≡1 (840) forbids k=3,5,7, the CRT proportion is ∏(1−1/(k−1)), and Σ1/k diverges over k≡3 (4).
* **Theorem bookkeeping.** R≤p²+1, so log Q≪log P and there are O(log⁶) boxes. The smallest saving is Q^{1+ρ−o(1)}, giving
  P Q^{−.0004+o(1)} ≤ P Q^{−.0002}. Summing dyads with Q≥(log P)^{40000} gives P(log P)^{6−8} = o(π(P;840,1)). The
  constants are uniform in P because every divisor-bound use is on poly(Q) integers, as the note asserts. I verified that
  this holds at each use.
* **(3) and the table.** All 8 symmetry orbits of pairs are listed: ab, ac, ad, ae, af, ef, eh, ah. Each entry is
  re-derived and none contains the missing pair. The (a,e) exception works out as follows. σ=−1 and h=w². c|d with
  gcd(c,d)=1, so c=1 and d=2wfb. Then ad≡−b gives R|2wfa+1, and N/V=w²b²ef, so V=2wfa is an even divisor: an escape.
* **Two-column / three-column elimination.** The 7 points are distinct, so every pair is independent. A bounded minor
  gives O(1)^{ω(R)} roots, using cyclic unit groups at odd prime powers. I enumerated the collinear triples by script:
  exactly abh, acf, bde, cdh, efh, and no 4 points are collinear. The omitting entries are ab→fc²+ed², cd→fa²+eb²,
  ef→ad−σbc, ac→4h(ebd)²+σ, bd→4h(fac)²+σ. The ≫Q^{1/3} second-largest argument is correct. The case split (two large
  with the other five ≤Q / three-plus large, noncollinear / collinear) is exhaustive.
* **§3.**
  * Every variable is ≤Q^{.67}, because .67+.3304 < 1+ρ against Q^{1/3}.
  * ad≥Q/2 after the swap. t>0.
  * The identities (5) were verified symbolically for both σ.
  * Large cross product:
    * l=gcd(a,c) | tR and l is coprime to R, so l | t.
    * The fraction spacing is ≥ R l²/(4C²), giving 1+ac/(l²Q) choices.
    * f<R, so f is unique.
    * The cost is Q^{ρ}–Q^{2ρ} against fac≥Q^{1+5ρ}.
    * Inversion maps t to −σt, so |t| is the right quantity.
  * Saving b/c:
    * The j² reduction and the W identity were verified symbolically.
    * The u=0 case forces σ=−1, which keeps W>0.
    * The swap∘inversion map a↔d, b↔c, e↔f preserves ad, |t| and |u|.
    * Count/P ≪ Q^{6ρ+o(1)}/c (resp. /b).
  * Saving h:
    * u≠0: a and d come from (5).
    * u=0: gcd(eb,fc) ≤ gcd(b,f)·gcd(eb,c) ≤ bc, so there are ≤ √(Q^{1+ρ}bc/ef) pairs (a,d).
    * Count/P ≪ Q^{1.5ρ}(bc)^{1.5}/√h ≤ Q^{−.0064}.
* **§4.**
  * Bounds: 1≤g≪Q^{.0744}, ef≫Q^{.926}, and e,f>Q^{.256}.
  * J is integral, because gR≡−σ (mod f) gives j≡−σgeb² (mod f). |J|≪Q^{.34} uses e≤f and a≤Q^{.67}.
  * **Balanced corner J=0:**
    * σ=−1 and j=geb², so e|u² and therefore u=0 (this needs |u|≪Q^{.002}<e^{1/2}; not stated, see Fix 3).
    * Then fac=ebd and t=gbc. Hence ad=4hef b³c³ and d²=4hf²b²c⁴, the vanishing (a,e) entry, i.e. an escape.
    * Sanity check: the escape tuple, after the f≥e normalization (a,b,c,d,e,f)=(2,1,1,V/2,1,N/V), has j=g=k, so J=0.
      It lands exactly in this corner.
  * J≠0: J·jk = Ju² + et²·j + σge²b²t², so j | Ju²+σge²b²t². This is nonzero since Q^{.344} < Q^{.5}.
    The chain j→f→R→a→d is valid. Count/P ≪ Q^{.4184}/f ≤ Q^{−.044}.
* **Screens.**
  * F1 (p=m²): every q|N has (q/R)=+1, including q=2 since R≡7 (8). So (−M/R)=−1, contradicting r²≡−M.
    The escape is excluded likewise. Correct.
  * F2–F4: no overclaim found.

**Replay.** One sympy run (<45 s, ulimit −v 2 GB, in a mktemp dir) covered (5), the j² and W reductions, the J
divisibility identity, and the collinear-triple enumeration. All of them passed.

**Not checked.**
* Consistency with VEER §§6–7 and the ALLOY X calculation, which the note cites as comparisons.
* The meaning of "Y" and "reciprocal shift", which are defined elsewhere.
* The F2 claim about 8/131 and 8/241.
* No brute-force census of non-escape solutions was run.

## 2. Required fixes (all minor)
1. **§0 Result (scope).** The sentence reads as deterministic. Add "for all but ≪P(log 2P)⁶Q^{−.0002} primes p∈(P,2P] per dyad
   of R". Define Y and the "reciprocal shift", or point to VEER.
2. **Notation clashes.**
   * j,k are used in the §1 escape, k again in §2's R≪P² argument, and j,k again in (4).
   * A is both N/(UV) and a generic size letter.
   * Rename one of each.
3. **§4 J=0.** State explicitly: "|u|≪Q^{5ρ} and e>Q^{.25}, so e|u² forces u=0".
4. **§3 "Saving b or c".** "Replace its cost" is ambiguous. State the actual bound: fixing b saves (a,c,d), giving count ≪
   P Q^{6ρ+o(1)}/c. The swapped frame gives /b.
5. **§2 exception.** Note that the escape condition depends only on (N,R), which the symmetries preserve. That is why the
   vanishing of the entries for ce, bf and df also yields an escape.
6. **F1 wording.** Replace "(1) requires a negative sign" by "(−M/R)=−1 (Jacobi), contradicting r²≡−M".
7. **Optional.** In §3 the cost Q^{2ρ} can be Q^{ρ}. In the Theorem, say the implied constant is absolute and that bounded Q
   is trivial.

## 3. Triage
BARRIER-SCOPED. Proposed one FRONTIER §6 line: "a global-sign funded rational pair at R ≥ (log P)^{40000} ⇒ an even V|N with
R|V+1, off o(1) of p (z135 OFFSET)". STATUS delta: none. Labels "PROVED elementary rel. divisor bound" and "Review: pending"
are appropriate. After the fixes, record this review.
