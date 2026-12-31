# Hostile review of `notes/z136/WRAP.md` at cf77e81d4 (Opus, cross-lab for Astra work)

Focus as instructed: the new §6 deformation (diff 95626ddb2..cf77e81d4), every revised claim (§0 label, the
(1)/direct-slot paragraph), the §1 Application to RECUR hypotheses, and §1's E=1 and "orientation" paragraphs.
§§2–5 (the proof of (2)) were reviewed only by spot checks (listed below); they are unchanged in this diff.

**Verdict: ACCEPT-WITH-FIXES** (wording and scope only; no mathematical error found).
**Triage:** BARRIER-SCOPED for the note, as proposed. §6 by itself is NULL-level: it shows that (2) needs its
exceptional set, nothing about ES. STATUS delta: none (agree). No CLAIMED proof, no major flaw.

## 1. What was checked, line by line

**Direct slot paragraph after (1) (revised).** With 4C=s+1, V=4T, p+V=sD: 4(pC+T)/s = p+(p+V)/s = p+D, so
(pC+T)/s=(p+D)/4. ✓. Integrality: T|C² gives num·den of w=pC/T dividing pC (exponentwise |c−t|≤c). w≡−1 mod s
(4pC≡p≡−4T) and (T,s)=1 (since (C,s)=1), so s divides num+den. Both denominators are integral. ✓. D<p from
(p+(s+1)²/4)/s<p for 3≤s<p. ✓. This was replayed exactly in the toy instance (§2): y,z integral, z=(p+D)/4, sum =4/p.

**§6 algebra.** u=16v+H, s=16uv−1, C=4uv (so 4C=s+1). E=1+Hu gives T=4(s+E)=4u(16v+H)=4u²|C². ✓.
p+16E=sm and p+16u²=sD are equivalent (m=D−16), because E=u²−s. ✓. RECUR (8) with G=1, u′=2u, v′=2v, j=4, h₁=2H gives
a=4H²+4(16Hv+1)=4E ✓. The side condition jGh₁²<a²/s reduces to 16v<u ✓.
Type II (3): G=4g², a=u/g, c=v/g, k=D, b=cD−a. Then a+b=kc and 4Gab=16uvD−16u²=p+D. r=4Gac−1=s, and
rk=sD=p+4Ga² ✓. (a,b)=(a,D)=1, since a common prime would divide sD−16u²=p. (a,c)=(b,c)=1 ✓. Hence w=Gab has
4w−p=D and violates (2) maximally. ✓

**Genuine wrap (first representative fails).** e is prime, so a₀=4E∤C²=16u²v² ⇔ e∤uv. (e,u)=1 since E≡1 mod u.
e|v would give e|E−16Hv=1+H², but e>H²+1 because n≥N≥h^10 makes 1680Hhn>H²+1 (H≪h⁴). ✓. This is the j=4 nonlinear
branch of RECUR §3. The linear alternative a(s+1) needs 4a|C, which is already excluded. ✓

**Aligned square / prime residual / smooth P.** H²≡h²−1 mod h³ is solvable: h²−1≡−1, a nonzero square mod 5, and
Hensel applies at odd p. This gives h²|1+H² and (1+H²)/h²≡1 mod h, so E=h²e exactly ✓. The CRT moduli
256·3·7·P and 5^{3i} are coprime (5∉P since P's primes are >7) ✓.
16·105h³n≡1 mod P is solvable ((1680h³,P)=1) ✓. Then u≡1 and s≡0 mod P ✓. n₀ is a nonzero multiple of N mod NP,
so N≤n₀≤NP−N ✓. 256h²|s+1, because h³|v and 16|n (N≥16) ✓. E≡1 mod 256 ✓.
P<h: log P≤θ(i)<1.02i<i·log 5. **Chebyshev suffices**; PNT is needed only for τ(P)≥exp(c log p/log log p), via
π(i;4,1)≫i/log i ✓. Primes of P are ≤i=O(log p) ✓. For ℓ|P: (p/ℓ)=(−16u²/ℓ)=(−1/ℓ)=+1, and (ℓ/p)=(p/ℓ) since ℓ≡1 (4) ✓.
F1 consistency: (p/s)=(−1/s)=−1 ✓ (Jacobi), matching the §0 screen.

**Linnik step for e.** Along n≡n₀ mod NP, e(n)=A+Bn with A=(1+H²)/h², B=1680Hh and modulus BNP. Every prime of the
modulus is 5 or divides H (2,3,7, the primes of P; N is a 2-power). At each of them A+Bn₀≡A, a unit ✓. 0<A+Bn₀<BNP
since A<BN ✓. So a prime in the class is r₀+BNP·k with k≥0, giving n≥n₀≥N>0 and n=h^{O(L)} ✓.

**Linnik step for p and hypotheses of (2).** (s,840u)=1 (s≡−1 mod 3,5,7 since 105|v; s odd; s≡−1 mod u) ✓, and N′ is
a 2-power. p≡1 mod 840N′ with p>1 gives p>s^10. Linnik with modulus ≤1680s^{11} gives p≤s^{12L} for large s ✓.
At X=2p/3: X<p≤2X ✓, p≡1 (8) ✓, s≤X^{1/8} because (2/3)^{1/8}s^{1.25}>s ✓, 16|s+1 ✓, q=2≤X^{ρ/100} ✓.
E/s≈H/(16v)≤1144h^{−1/3}·s^{−1/3}, so E/s≪s^{−1/3}≤s^{−0.24}≤X^{−ρ} at ρ=1/(50L) ✓. E≥2, 4E<s ✓.
h,P=p^{Θ_L(1)}: h≤p^{1/260} and h≥p^{c/L²} ✓. R=ED<p and R∤m+4q²=D since E>1 ✓.

**§1 Application.** E/s≤P·T₀^{−α}/q²≤p^{−7δ₀α/8}<X^{−ρ} at ρ=δ₀α/2 ✓. q≤T₀^{α/4000}≤X^{ρ/100} ✓. s≤24T₀≤X^δ
for δ>δ₀ ✓. q⁴|s+1 from W=16q^b, b≥4 ✓.
E=1 paragraph: X/P+1≤2X/P because P≤X, and Rankin at 2θ<1/B makes the Euler product X^{o(1)}, so the smooth-P part
costs ≪X^{1−cθ/2}; the large-q part is ≪X^{1−3cθ/2}log X ✓. The ★ example 11u−1=p is correct.
Orientation paragraph: a₀=Gh₁u+j, s<4Guv, so h₁<4ηv, and Σ1/(Gjv)≪log³X ✓. η=X^{−.98ρ} follows from q²≤X^{ρ/50} ✓.

**§§2–5 spot checks only:** (4) identities kr=4Ga²+1 and kk′=p²+4Gc² ✓; (7) e=klc−na ⇔ 4Gac=p+k ✓; the spacing
integer, each term divisible separately (v(4Ga²+1)/u, u(4Gb²+1)/v), positivity and the resulting gap ≫1/(U√G) ✓.
The sum estimates in §§3–5 (exponent bookkeeping, the (8)/(9) balance, the final X^.625S^1.5 bound) were **not**
re-derived in this pass.

## 2. Replay (exact, toy sizes)
Scratch `mktemp -d`, one process, ulimit -v 1 GB, <45 s, pure Python with a Miller–Rabin probable-prime test.
The test used i=13 (h=5^13, P=13) and N the 2-power ≥h^10, but **N′=8 instead of ≥s^10**, so the toy p (~250 digits)
illustrates the algebra only and not the size hypotheses of (2), which were checked by hand above.
It asserted all of the following:
* the Hensel/CRT choice of H and the n₀ range;
* a reduced progression for e, with a prime e found at k=136 (138 digits);
* E=h²e, e>H²+1, e∤uv, 4E∤C², T=4u²|C², 4E<s;
* 256h²|s+1, E≡1 (256), P|s, and E/s·s^{1/3}≈5·10^{−11};
* p≡−16u² (s) and p≡1 (8); p+16E=sm;
* the Type II triple, coprime and summing to 4/p, with 4Gab−p=D;
* the static-slot completion (pC, y, z) integral and summing to 4/p;
* R<p and R∤D.
All passed.

## 3. Critique and debate
* **Substance of §6 is elementary.** Every prime p≡−16u² mod 16uv−1 already has the Type II solution above, which is
  the classical polynomial family p=(16uv−1)D−16u². §6 dresses this family with a prime e, an aligned h² and a smooth P,
  so that it resembles RECUR's marks. This is a correct and useful sanity check: (2)'s exceptional set is nonempty
  even on RECUR-like data, and the "orientation" count (≪ηX log³X) is consistent with that sparse family. It is not new
  supply, and it does not reach a prescribed p. The note says the latter itself ("Neither choice gives supply at a
  prescribed prime").
* **Not a RECUR instance.** In this family h,P are about p^{Θ(1)}, beyond RECUR §1/§4's windows
  (P≤T^{α/8}, q^b h≤T^{α/1000}). s/P is not a product of three primes, and s is not in [6T₀/P,24T₀]. The scope
  sentence covers this only implicitly.

## 4. Required fixes (by location)
1. **§0 Result, last sentence:** "after a change of scales (§6)" is stale; the scale-change version was replaced. Say
   instead: "§6 realizes such wraps on the (nonempty) exceptional set of (2), with p constructed after the geometry,
   at δ=1/8, ρ=1/(50L)."
2. **§6, first paragraph, "cannot be removed":** quantify it. Exceptional primes exist at infinitely many scales for
   δ=1/8 and every ρ≤1/(50L). Taking N′≈s^K with K>1/δ gives the same for every δ, with ρ≪1/(KL). This is no lower
   bound on the size of the exceptional set and nothing for ρ close to δ.
3. **§6, scope sentence:** add explicitly that h and P exceed RECUR's admissible sizes, and that the family is the
   classical Type II progression p≡−16u² mod 16uv−1. Without this a reader may take §6 for a RECUR exit.
4. **§0 Label (optional):** "fixed-progression PNT" for §6 can be weakened to Chebyshev (for P<h) plus π(i;4,1)≫i/log i.
5. **§0 Review:** orchestrator to point to this file at export, and to keep "cross-review owed" for the §§3–5 sum
   estimates if no other review covers them.

## 5. Not checked
* The exponent bookkeeping of §§3–5: the cost sums, the dyadic/divisor X^{o(1)} accounting, the (8)/(9) geometric-mean
  balance, and the final saving claim.
* Priority.
* Whether the X^{1−β} exception count is sharp.
* No computation was done at the true §6 sizes (N′≥s^10).
