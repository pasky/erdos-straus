# Hostile cross-lab review: z135 LADDER (Astra) — reviewer Opus 5.5

Object: `notes/z135/LADDER.md` at 8ca826dc3 (diff f5a0ead89..8ca826dc3 touches only that note; no scripts/data).
Scope of ES claim: none. The note bounds the label R for *funded two-root inputs* (1) at a fixed prime; this is BARRIER-SCOPED.

**Verdict: ACCEPT-WITH-FIXES (minor; no mathematical error found).** Triage BARRIER-SCOPED, STATUS delta none: agreed.
Nothing about ES itself is claimed; no CLAIMED proof.

## What I checked line by line (by hand unless noted)
* §1: m,n,i,l, 4N=4THmn=4Til; congruences m≡σn, i≡−σl; WLOG m≥n, i≥l (invert first, then swap); integrality,
  positivity and oddness of t,u,f,g; (3) both forms; (4) for both σ, including 0<k<p via 4GU(V−U)>2 and V≠U from R|U+V;
  the identity 4/p=1/(GUv)+1/(pGUV)+1/(GVv) (so (4) is a genuine ES solution, independent of VEER); k|pU+v; R≪p²/(Gv²k).
  For σ=+1, i=l is impossible (R|2i), so rs≠M only matters for σ=−1. Consistent with §3.
* §2 (Theorem (5)): f,g≤p/10 at R≥100p; both squared forms of (3); (6) incl. the exact formula for 4TRD (verified by
  subtraction) and D≍F²/(pW) (S·2p dominates 4T(A+B)≪p²/R); the R-elimination quartic; identity (7) U²−Z²=SD(SD−16TAB)
  (verified via fg(A+B)²−(Bg−Af)(Bf−Ag)=AB(f+g)²); S|(U−|Z|)²; (8); both nonzero-gap cases (10/7 with T^{-1}; 7/5 with
  T^{-3/5}); zero-gap: invariance of D and the equations under (A,f,σ)↔(B,g,−σ), B(16TA²−Dg)=D(Ag−σD), impossibility of
  both factors vanishing (g²=16TA vs g odd), and both sub-cases (13/9 with T^{-7/9}; 4/3 with T^{-2/3}). The stated
  T^{-3/5} is the weakest exponent of the four and is valid. **Correct.**
* §2 example p=233,R=343,r=37,s=10/9,M=3,T=2: all of N=19980=2·9990, t=u=1, f=7, g=17, A=3,B=1, S=24, D=4, SD=96=16TAB,
  and both forms of (3) replayed.
* §3: reducedness of ac/(bd) after cancelling x=(a,d), y=(b,c); H=AB, m=Ax², n=By², N=T(Hxy)²; all of (9) including the
  quartic identity; "R>p forces x>1" (gives R≤2A/t≤2At<p); repeated Y pair x,x with reserve n/A (note 𝔅(n/A) may be a
  proper divisor of nA since a,c need not be coprime — divisibility still holds); R>Cp^{3/2} ⇒ f≪√p and y>1; X-pair
  y,y with M′=t/(pB): f|pBy²+t, budget divisibility, f≡3 (4), units at f (gcd(f,t)=1 because f|pBy²+t, f<p, f⟂By).
  Siegel step: four distinct y-roots (t≠0, f²≠16THt² by oddness), genus one, distinct p give distinct y. **Correct**
  (ineffective, as the note says).
* §4: CRT compatibility (gcd(840,44·13²)=4, both ≡1 mod 4), U≡2 (3), R≡3 (4), 44UV=pR+1, (U,V)=1, 13²≡−M, budget UV|11UV,
  R∼p²/132. Replayed numerically at p=2669521 (uv, <1 s).
* §5 (CONDITIONAL on V): plane point, X+Y−Z=Afx², four lines in general position (checked the three vertex points),
  K+D=O(1), height (2+o(1))log p, radical ≤ 4THtfxy ⇒ (3/2+o(1))log p, contradiction at ε=1/10 off Z; reduction to a
  fixed curve; q=XY/Z²=4THt²/f² constant by height comparison; v=p/f, v+1 and v(v+1)+q formulas (verified:
  v(v+1)+q=4THt(pBy²+t)/f² and pBy²+t=Afx²); boundary reduced (q>0, q≠1/4). **Correct as a deduction from (V).**
* §6: Q(a,b)=−d; Δ>0 (else Q positive definite); H non-square (R≡3 (4)); v_ℓ(Δ)=v_ℓ(H) odd at odd-valuation ℓ (also ℓ=2;
  p∤H); J²=ΔI; det(zI+wJ)=z²−Δw²; automorph property (M_Q=ΩJ, M_QJ antisymmetric, JᵀM_QJ=−ΔM_Q); positivity via the
  cosh/sinh path and Q<0 on axes-free branch; R′ integral, ≡R mod CR, ≡3 (4) (automatic, independent of C); funding
  ja′²+hb′²=dR′ and budget SHa′b′=N′; valuation-freezing gives new primes. Second-root bound R′≤(h+j)S² correct.
  "No Y payment at late labels" is just the O(p²) ceiling of (4) — true, and correctly labelled as such.
  Example p=2521,R=71,r=4,M=339,S=33,d=5: N=2²3²·11·113 and the 29 centered divisor residues mod 71 replayed exactly;
  no opposite pair (this excludes payment at R=71 since any payment needs divisors U,V with U≡−V). One Pell step replayed
  (invariant, primitivity, positivity, R′≡3 (4)); Δ=10360402401 non-square, fundamental unit ≈35.8k bits, order of the
  automorph mod pR is 504 — the exact congruent power (~18M bits) was **not** computed.

## Required / recommended fixes
1. **§5, second half (recommended; removes the conjugate-zero issue).** Once q=4THt²/f² is constant, it is a reduced
   fraction (f odd; f⟂TH from fR=4THB²y⁴+1; f⟂t as in §3), so f and THt² are fixed, hence T,H,A,B,t,f bounded on the
   subsequence; then R≍p² there and §3's Siegel argument already gives the contradiction. The v-line Vojta step is
   redundant; replace it by this, so (V) is used once (P², four lines). If the v-line step is kept: say explicitly that
   {v²+v+q=0} is ℚ-irreducible with conjugate (for q>1/4 complex) points, that (V) is applied with D defined over ℚ
   (standard; or base-change to ℚ(√(1−4q)) and renormalise), and that the bad primes include those of 1−4q and of q.
2. **§5, statement of (V).** Name it: this is Vojta's truncated (N^{(1)}) "more general abc" conjecture; on P² minus four
   lines it is a 4-term abc with exceptional curves (which are genuinely needed, cf. Browkin–Brzeziński-type families).
   Keep CONDITIONAL; δ ineffective/unspecified — already stated.
3. **§3 "Repeat on Y".** Add that 𝔅(n/A) may be a proper divisor of nA (a,c not necessarily coprime); claim unaffected.
4. **§0 Result.** Make explicit that 13/9 comes only from the zero-gap branch (nonzero gap gives 10/7), and that the
   Siegel o(p²) is ineffective. Update `Review:` to point at this file.
5. **§6.** State that R′≡3 (4) holds for every C (R′−R=4SH(a′b′−ab)/p), and that the climb gives no prime R′ (already
   said) — fine as is.

## Falsifiers / failure points stressed
* Hidden coprimality assumptions (U,V not coprime; a,c not coprime): none break the argument.
* Sign bookkeeping across the (A,f,σ)↔(B,g,−σ) swap: checked consistent.
* Could (5) hide a counterexample at small T? Constant absolute; T≥1 used only through exponents. Not numerically swept.
* Exception branch legitimately reaches R≫p^{3/2} only through repetitions; §4 shows ≍p² is attained with repetitions,
  so the distinct/repeated split is necessary — correctly scoped.

## Not checked
VEER §§4,6 (F1 screen, the "pays by VEER §6" wording — I verified payment directly from (4)); VEER's X-label
conventions beyond the divisibilities above; VOJTAINV's exact formulation and Lean; no numerical test of (5) asymptotics
or of the constant; exact congruent Pell power in the §6 example. Replays: one uv/sympy script, <1 GB, <45 s, mktemp dir.
