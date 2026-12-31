# Hostile cross-lab review — z135 WEDGE (Astra) at e3fccb8d7

Reviewer: Claude Opus (side agent z135-rwedge). Object: `notes/z135/WEDGE.md` at e3fccb8d7 (diff f5a0ead89..e3fccb8d7
adds only notes; no scripts/data). **Not reviewed:** `notes/z135/OFFSET.md`, QUOTIENT/VEER definitions of "funded/overrun"
beyond the checks below.

**Verdict: ACCEPT-WITH-FIXES (minor, wording/labels).** No proof of ES claimed or implied; scope honest. Triage NULL agreed;
STATUS delta none agreed.

## Hand-checked (line by line)
* **§1 Y root.** 4/p = R/N + 1/(pN), R/N = 1/(Dfrt) + r/(Det); overrun of fr²/e on N is fr²e/gcd(fr²e,Defr)=r using (r,D)=1. ✓
* **§1 transfer.** pe+t = fr(4Det−pr) = fru, u odd (pr odd). fu(4Let−u) = pfru−(p²−1)e = pt+e ✓ ⇒ v,L>0.
  p∤N ⇒ p∤Defr; (2) ⇒ p∤t. (u,e)|pr, (u,t)|pr with (r,et)=1 (q|r,t ⇒ q|e via Rt=e+fr²) ⇒ (u,et)=1. g odd, (g,et)=1,
  g|4Let ⇒ g|L. (4): a+b=4Bet, hab=pt+e, (a,b)=(h,e)=(ab,4Bet)=1 ✓. a=b ⇒ a+b=2, impossible ✓.
* **Direct range.** 4xt = ha(a+b) = ha²+pt+e ⇒ kt = e+ha² ✓; (k−p)t = 2e−ha(b−a) ≤ (a+b)/2−a(b−a) ≤ 1−a with b=a+2m ✓;
  equality case forces p=2 ✓. So 0<k<p. Unit claims: q|k with q|e,h or a contradicts (ha²,e)=1 via kt=e+ha² ✓; p∤a since
  p∤pt+e ✓. (3) ✓ by k/(px) = 1/(pBhta)+a/(pBet). **Payment at a=1** = genuine ES triple (Bhe, pBht, pBet) ✓.
* **HPARITY relation.** (2.1) TCD=A+B, UAB=C+pD, 4|UT with (A,B,C,D,U,T)=(a,b,e,t,h,4B) matches (4) exactly ✓.
* **§2 orientation.** fu | e²−t² ✓ (pt≡−e, p²≡1 mod fu). x²−y²=H(4Bxy−a), fg|H ✓ (u=gb). Vieta: x and −z are the roots of
  X²−4BHyX−(y²+σHa); (y,z) satisfies the reversed-sign equation ✓; gcd preserved ✓; formula for z ✓. z>−1 needs
  4By(y²+x) > a(x+1), true since a<4B and y(y²+x) ≥ x+1 ✓; z<y since (x−y)(4By²−σa)>0, again using a<4B when σ=+1 ✓.
  Termination (1,0) gives 1 = −σHa ⇒ H=a=1 (or contradiction) ⇒ f=g=1, v=1. Sum mod 4 invariant (z ≡ x mod 4) ⇒ e+t≡1;
  u=b≡−1 mod 4 but pt+e≡e+t mod 4 (p≡1 mod 4) — contradiction ✓. e=t=1: v=r=(p+1)/(fu), r|u ⇒ r|4D contra (r,D)=1 ✓;
  side payment q≡3 (4), q|p+1, p=4cj−1−j, triple (cj,pc,pcj) ✓. "a=1 ⇔ u|v" ✓.
* **§3 size exclusion.** Type I: p|4Y−1 (p∤x₀z₀), 4Y−1≡3 (4) ⇒ ≥3p; x₀ ≤ p/2+1/6 ⇒ x₀<p/2; 4x₀−p ≡ 3 (4) ⇒ ≥3;
  1/z₀ > 6/p² − 4/(3p²) ⇒ z₀ < 3p²/14 ✓. Type II: 1/Y+1/Z ≤ 2 ⇒ x₀ ≤ p/2 ✓. pN as Type I Y=N: R/N reduced
  ((R,pR+1)=1) ⇒ x₀+z₀=λR ⇒ R < p/2+p²/4 ✓; as Type II impossible (1/x₀+1/(pZ) has p in reduced denominator) ✓.
* **§4.** Ce = pt+fu², Cr = pu+4Dt², C+1 = 4Lftu ✓. Converse: D integral iff C≡−p²≡−1 mod 4ftu ✓; fu | pe+t from
  Ce≡pt, C≡−1 ✓; 4Det = (Ce+p²e)/(fu) = pr+u ✓; t | e+fr² by cancelling p ✓ (does not even need (t,fu)=1);
  pR+1 = 4Defr ✓; R≡3 (4) uses p≡1 (4). u|v ⇒ u|L ⇒ 4ftu²|C+1 ✓.
* **F1 screen.** At odd square s²: q|N ⇒ (−R/q)=1 ⇒ (q/R)=1 for R≡3 (4); 2|N ⇒ R≡7 (8); (1) gives e≡−fr² mod R ⇒
  (ef/R)=−1. Consistent ✓.

## Independent replay (one process, <1 GB, <5 s; `uv run --offline --no-project`, ulimit -v 1e6, mktemp -d)
All three §3 tuples: (1), R≡3 (4), p≡1 (8), primality of p,r, u,v,g,L,B,k,x and all table columns, (2) values 120/48/20,
identity (3), the ES triple at a=1 (rows 1–2), 0<k<p, p∤Dfrt, Dfrt>p²/4, R>p/2+p²/4, fu|e²−t², §4 identities — all ✓.
12601 control: (W,k) pairs reproduced from (3) and its a↔b variant (x=3210, 15p, 1645446, 7689p), divisor counts 32/8/64/16,
no completion — reproduced ✓. Necessity of the i,j criterion re-derived (needs gcd(k,pW)=1, asserted in the code) ✓.
12601 soluble: 1/3288+1/(6p)+1/(1096p)=4/p ✓.

## Required fixes (minor)
1. §1/§2: state that p≡1 (mod 4) is forced by (1) (R≡3 (4), 4|pR+1) and is used in the §2 final mod-4 contradiction
   and §3/§4; currently only implicit in "Missing step first".
2. §2 descent: say explicitly that a<4B is what makes z>−1 and (for σ=+1) z<y hold.
3. §0 Result "an example with prime root <p": only row 1 (r=121577<140281); row 2 has r=279173>p. Say "row 1".
4. §0 Label/Review: the §3 12601 control now has an independent exact replay (this file) — upgrade EVIDENCE to CERTIFIED
   (Python exact enumeration, author + Opus replay) and cite this review.
5. Optional: give the explicit 12601 triple instead of the bare "p=4·3·548·2−3−548".

## Critique / assessment
The transfer is correct but, as the note itself says, it is the HPARITY 4|T wing reached from a Y input; the only new
content is the gcd-switch bookkeeping and the orientation lemma (a clean Vieta descent). §4 shows the u|v branch is
equivalent to already having a static Type II divisor, so as a supply route it is circular — the note says so. No falsifier
issue: nothing is asserted at 8/131, 8/241, 4545, ★ zeros. Triage NULL is right; nothing for STATUS or FRONTIER beyond
possibly a one-line §6 merge ("Y→X gcd switch pays only when u|v; backward construction = static Type II divisor").
