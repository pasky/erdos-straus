# Hostile independent review — `notes/z99/ENDPOINT.md` (commit de6086363, branch campaign/z99-lit)

Reviewer: Claude Opus 5.5 (a different lab from the GPT/Astra author). Covering theorem only. Time-boxed to about 20 minutes. No provider errors.

**Verdict: ACCEPT. Theorem (2) for P and Q is correct as stated, relative to (1).** I found no mathematical error. Every
identity, sign, gcd claim and exponent chain survived a line-by-line re-derivation, and the identities also survived an
exact-integer replay on real small-r hits (§3). The external input is quoted correctly (§1). I list only minor wording
fixes (§4) and label and consistency points for the export (§5). With that: per AGENTS §3 one cross-lab hostile review is
now done. A claimed new STATUS result needs the second if it is treated as a record.

## 1. External input (checked against the sources, not the note)
* I fetched `lean/ComparatorChallenges/EffectiveABC.lean` at openai/math `0a7d702ba75d` verbatim. `explicit_abc_bound
  (δ:ℝ) (hδ:0<δ) (a b c:ℕ) (0<a) (0<b) (a+b=c) (Nat.Coprime a b) : (c:ℝ) ≤ (cutoff δ:ℝ) * (radical (a*b*c):ℝ)^(1+δ)`.
  This is exactly (1), with K = `cutoff δ`. The definitions match the note: η=δ/(1+2δ), W=2^⌈64000/η⌉₊, D₀=2^(W^50),
  heightThreshold=2^(D₀^3), cutoff=3^heightThreshold. `radical` is the standard rad (`primeFactors.prod id`). K≥1, which
  (3) needs.
* Sutherland's page (math.mit.edu/~drew/abc/, last updated 2026-12-12 21:39 UTC) states that **EffectiveABC: every check
  passes**. The checks were lake comparator, standalone Comparator v4.34.0, con-leche/con-ron, nanoda, the default and
  paranoid kernels, and a per-module leanchecker plus lean4lean replay. The theorems use only the axioms
  propext/Classical.choice/Quot.sound. The two failures are lake/standalone Comparator on **MinimalFourTermException**,
  which is not used here. The note reports all of this correctly.
* Caveats the master files should carry: the challenge file itself has `sorry`, and the proof is the solution module
  `OAI.NumberTheory.ABC.Effective.Main` (569 modules). The proof is machine-checked but unrefereed and not peer-reviewed.
  Sutherland's own disclaimer that the statements may not match the papers' claims does not matter here, because the
  note uses the Lean statement directly. In effect (2) is unconditional up to trust in Lean, Mathlib and that solution.
  The label "PROVED rel. (1)" plus a pointer is the right form.

## 2. Mathematical audit (all re-derived by hand)
**(3):** C=V₀h/G≤V^10 gives C^{δ/(1+δ)}≤V^{10δ}. K^{1/(1+δ)}≤K. rad(V₀h/G)≤r·h. Positivity of X,Y holds at all five uses.
The final conversion is 500/(1−5000δ)=526.3<600. ✓

**P.** I checked the following, together with their integrality:
* MH=qB+J and eS=pB+J (r∤e).
* (4).
* The M>T⁴ step: e≤2TU, J≤T³, e≥U/(2q), S≤T³, and RHS(4)≤T¹³<U against LHS≥U.
* Z: M(paS+qH)=B(rSJ+Dq) and gcd(M,B)=1. The identity eZ=rHJ−Dpa comes from bJ=paB+eH.
* (6). For ma²≥U/T², use qe≤qT³a<ma²/T (M>T⁴).
* The contact mt²+4ue=N(rmH²−4u), with t≡2pa (mod r).
* gcd ≤ 4u·gcd(t,e)² and gcd(t,e)|p+q (t≡(p+q)a mod e, gcd(a,e)=1). The coefficient in (7) is 32u²(p+q)³rKV^{10δ}≤T⁶.
* (8). Both identities in (9). I≤T¹³ (the note's T¹⁶ is looser).
* a≤T¹² max(H,J), and min≤T¹⁵ via HJ≤T³a.
* Both branches give a²≤T⁴¹U.
* Δ: UΔ=r(paJ+qeH) via bJ=paB+eH, and Δ≤T⁴⁹.
* (10) and its forced signs. H or J ≤T⁶⁷. a≤T⁸⁰. U≤T¹⁵⁴.

**Q.** I checked the following:
* ef=ma²+1, bf=Fa+c and ff*=F²+mc²; 0<f≤F+2 and mac≤3F; f≤f* (a≤b).
* The three divisibilities. pf+qf*=F(mcH−p−q), and t≡2pf is an r-unit.
* Totals ≤F^10 (mc²≤3F²).
* First contact: G≤q, c≤3T⁴.
* Second contact: gcd(f,mc) divides F, hence is 1. This gives F≤T⁹mf, a≤T¹⁵f, e≤T¹⁶F, b≤T²¹F and H≤T²³.
* Third contact: t≡DF (mod mc), so gcd(t²,4umc²)≤4uD², and **D≠0 is used exactly here**. Then |t|≤(p+q)(F²+mc²)/f,
  f≤T¹⁴m and a²≤T³¹F.
* L=Hf−qa=(paf+qc)/F>0, L≤T³⁴.
* a | qc+Lf, from L(mac−f)=paf+qc. Then a | qcH+L² via fH=L+qa, so a≤T⁷⁰ and f≤qa+L≤T⁷¹ (the note says T⁹⁴).
* m(acR−qc²)=fR+pf². Then m≤T¹⁸⁹ and F<mac≤T²⁶⁶. ✓

**Hypotheses and orientation.**
* The box conditions match SE §3.1 and z77 R17_F3 §2: P has 4abd=N+e, N=r^(2L−1)=UB, and centre −a/b mod U=r^L. Q has
  4abd=eF+1, with centre −a/b mod F.
* A hit at x=q/p means pa+qb≡0. The inverse box −b/a is the same test with (p,q) swapped, and the theorem holds for every
  ordered positive pair with p≠q, so both orientations are covered.
* a≤b is used only for e≤2b, |t|≤(p+q)b, c≤2b and f≤f*. All of these hold.
* r∤abcde is used for the unit and gcd steps.
* Nonsquareness of x is **not used**. The theorem also bounds hits at square rational endpoints. That is harmless, since
  the note scopes the application to nonsquare cells, and no known structure contradicts it.
* T depends on V through V^{10δ}. The circularity is handled correctly: every "≤V^10" total is bounded without circular
  bounds (for P, mt²≤2(p+q)²N³ and N<U²).

## 3. Replay (EVIDENCE)
I wrote an exact-integer script (appendix) that enumerates all P hits (U=r^L) and Q hits (F=r^k) for r∈{3,5,7,11,13,17},
small levels and r∤abcde. It covers every weight pair 1≤p,q<40 with p≠q, r∤pq and pa+qb≡0. On each instance it checks:
* (4), (5), (8), (9), Δ and (10), including the strict positivity of both (10) coefficients, I, Δ, Z, J, S and H;
* the P contact identity and its gcd claims;
* the Q identities, the three divisibilities, gcd(f,mc)=1, t≡DF (mod mc), L, a | qc+Lf, a | qcH+L², and the R identity.

**Result: 3969 P and 3606 Q instances, 0 failures.** The run includes the note's r=13 Q example (2,9,1,2,11). The size
bounds can only bite at V>T^500, so they cannot be tested numerically. They are covered by §2 only.

## 4. Required or recommended wording fixes (minor; none affects the theorem)
1. §3, "R ≤ T¹³ by mac≤3F": the pf²/F term also needs f≤T⁹⁴ and F>T⁵⁰⁰ (so pf²/F<1). Say so.
2. §3, "G≤4u|D|⁴ at the third": the true bound is 4uD². The stated bound is valid but loose. Optional.
3. §2: "I≤T¹⁶" and the Q "f≤T⁹⁴" are valid but loose (T¹³ and T⁷¹). Optional.
4. §1: say explicitly that nonsquareness of x is not used, and that the theorem holds at every positive rational p/q≠1
   with r∤pq. This prevents misreading the F1 screen.

## 5. Label and export points (for the orchestrator)
* **Label:** "PROVED rel. `explicit_abc_bound` (openai/math 0a7d702, EffectiveABC; Lean, machine-checked, unrefereed;
  Comparator/kernel checks by Sutherland 2026-12-12)". The note's paper deduction has no Lean replay. Formalising §§1–3
  is feasible (elementary integer inequalities on top of the imported theorem) and is recommended per AGENTS §1 before
  this is called anything stronger than paper-PROVED.
* **Triage:** the result is a real upgrade of STATUS §2 item 5. It replaces both the "Subspace finiteness per square
  class" clause and the "CONDITIONAL on abc, de≤N^θ" clause with a uniform effective ceiling for P and Q. It decides no
  endpoint. K is a tower, so the result has no practical effect on depth searches. RECORD/TARGET-update fits better than
  HEADLINE.
* **Consistency (AGENTS §5):** once abc-type inputs are accepted as Lean-checked, other "CONDITIONAL on abc" items in
  the master files need relabelling in the same export. Examples are `notes/z78/R17_ENDPOINT.md` §4 and the STATUS §2.5
  clause, and there may be others (`git grep -n -i 'abc'`). Otherwise STATUS will carry two inconsistent statuses for
  the same input.
* **Priority:** none claimed. I did not search for prior "abc ⇒ finitely many deep box hits" literature.

## Appendix: replay script (run as `ulimit -v 4000000; timeout 900 uv run --offline --no-project python -B endpoint_replay.py`)
```python
from math import gcd
PMAX=40; cntP=cntQ=0; bad=[]
def chk(c,msg,ctx):
    if not c: bad.append((msg,ctx))
for r in [3,5,7,11,13,17]:
  for L in range(1,5 if r<=7 else 3):
    U=r**L; B=U//r; N=U*B; d=1
    while 4*d<=N+1:
      a=1
      while 4*a*a*d-N <= 2*a:
        lo=N//(4*a*d)+1; hi=(N+a)//(4*a*d-1) if 4*a*d>1 else N+a
        for b in range(max(lo,a),hi+1):
          e=4*a*b*d-N
          if e<1 or (a+b)%e: continue
          c=(a+b)//e
          if any(x%r==0 for x in (a,b,c,d,e)): continue
          m=4*d;M=m*a
          for p in range(1,PMAX):
            for q in range(1,PMAX):
              if p==q or p%r==0 or q%r==0 or (p*a+q*b)%U: continue
              cntP+=1; ctx=('P',r,L,a,b,c,d,e,p,q); D=q-p;u=p*q; H=(p*a+q*b)//U
              chk((p*M*a+q*e)%U==0 and (p*M*c+D)%U==0,'JS int',ctx)
              J=(p*M*a+q*e)//U; S=(p*M*c+D)//U
              chk(M*H==q*B+J and e*S==p*B+J and J>0 and S>0 and H>0,'MH/eS',ctx)
              chk(U*(r*J*S-u)==r*(p*M*a*S+q*J),'(4)',ctx)
              chk((r*S*J+D*q)%M==0,'Z int',ctx); Z=(r*S*J+D*q)//M
              chk(B*Z==p*a*S+q*H and e*Z==r*H*J-D*p*a and Z>0,'(5)',ctx)
              t=p*a-q*b; chk(t%r!=0,'t unit',ctx)
              chk(m*t*t+4*u*e==N*(r*m*H*H-4*u),'contact',ctx)
              chk(gcd(m*t*t,4*u*e)<=4*u*(p+q)**2 and (p+q)%gcd(t,e)==0,'gcd P',ctx)
              chk((D*D+r*m*H*H)%e==0,'(8)',ctx)
              I=m*H*Z-u*S
              chk(I*a==J*Z+q*q*H and U*I==p*M*Z+r*q*m*H*H-D*u and I>0,'(9)',ctx)
              Dl=r*H*J-u*a; chk(U*Dl==r*(p*a*J+q*e*H) and Dl>0,'Delta',ctx)
              chk((r*I*J-u*q*q)*H==I*Dl+u*J*Z and (r*I*H-u*Z)*J==I*Dl+u*q*q*H,'(10)',ctx)
              chk(r*I*J-u*q*q>0 and r*I*H-u*Z>0,'(10) signs',ctx)
              chk(H<=2*(p+q)*U/(r*M) and b*M<=2*N,'H bound',ctx)
        a+=1
      d+=1
  for k in range(1,5 if r<=7 else 3):
    F=r**k
    for a in range(1,3*F):
      for d in range(1,3*F//(4*a)+2):
        for e in range(1,40*F):
          num=e*F+1
          if num%(4*a*d): continue
          b=num//(4*a*d)
          if b<a or (a+b)%e: continue
          c=(a+b)//e
          if any(x%r==0 for x in (a,b,c,d,e)): continue
          m=4*d;M=m*a
          for p in range(1,PMAX):
            for q in range(1,PMAX):
              if p==q or p%r==0 or q%r==0 or (p*a+q*b)%F: continue
              cntQ+=1; ctx=('Q',r,k,a,b,c,d,e,p,q); D=q-p;u=p*q;H=(p*a+q*b)//F
              f=m*a*c-F; fs=m*b*c-F
              chk(e*f==m*a*a+1 and b*f==F*a+c and f*fs==F*F+m*c*c,'Q ids',ctx)
              chk(0<f<=F+2 and m*a*c<=3*F and f<=fs,'Q sizes',ctx)
              chk((p*m*a*a+q)%F==0 and (p*f*f+q*m*c*c)%F==0,'Q div',ctx)
              t=p*f-q*fs; chk((t*t+4*u*m*c*c)%(F*F)==0 and t%r!=0,'Q F2',ctx)
              chk(gcd(f,m*c)==1 and D%gcd(t,m*c)==0 and (t-D*F)%(m*c)==0,'Q gcd',ctx)
              chk((p*a*f+q*c)%F==0,'L int',ctx); Lq=(p*a*f+q*c)//F
              chk(Lq==H*f-q*a and Lq>0,'L',ctx)
              chk((q*c+Lq*f)%a==0 and (q*c*H+Lq*Lq)%a==0,'a|',ctx)
              R=(p*f*f+q*m*c*c)//F; chk(m*(a*c*R-q*c*c)==f*R+p*f*f,'R',ctx)
print('P checks',cntP,'Q checks',cntQ,'failures',len(bad))
```
Output: `P checks 3969 Q checks 3606 failures 0`.
