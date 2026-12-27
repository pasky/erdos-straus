# z120 LIULIFT — simultaneous twists and the return problem

## §0

Result: Liu II's one-prime-square lifting argument checks out; a private prime in each offset can also decorrelate the twist signs.  Label: Assessment (checkpoint; analytic argument below in progress)
Scope: Clean exact Type I gcds on the square orbit of a *fixed* prime; the integral return to that prime remains open.
Review: none
Triage: METHOD-CX (provisional)
STATUS delta: none

| Screen | Here |
|---|---|
| F1 odd squares | The inert sign of the gcd is necessary; a square has no negative Jacobi sign on units. This does not exclude scaling. |
| F2 numerator eight | No transfer; at 241 even gcds can be inert on the 4-side but no even full gcd occurs at 241, since one could divide denominators by 2. At 131 the prime is outside our range. |
| F3 composites | The twist input is composite, with one prime to odd valuation. No Type II conclusion at 4545 or ★-zero composites. |
| F4 restricted primes | No assumption on ★, Type II or the least gcd at p (not even 3361). |

## 1. Direct checks

Use [Lijia Liu II](https://doi.org/10.5281/zenodo.25677214) §§2,6 in the Dec 27 snapshot (`25677214.md`), unrefereed. For odd n, a clean I triple of gcd g is

    (gAC, gBC, ngAB),   4gABC=n(A+B)+C,   (gABC,n)=1,

with A,B,C pairwise coprime. In fact remove g and the factor n on the multiple. The three resulting integers have gcd 1. In the cleared equation each divides the product of the other two, so each prime power occurs to matching valuation on exactly two. This yields the displayed labels. Put f=4gAC−n, h=4gAB−1 divided by n. Then fB=nA+C, hC=A+B, fh=4gA²+1. Conversely take positive g,A,f with

    f | 4gA²+1,  C=(n+f)/(4gA) integral,  (A,C)=1,  (4gAf,n)=1.     (1)

Then B=(nA+C)/f is integral on multiplying by 4gA modulo f, and coprimality follows at once. If f<n, the first denominator is strictly smallest. For n=p or ps², p≡1 (4), s a different odd prime, necessarily (−g/p)=−1: the primitive quadratic character χ of Q(√−g) has conductor dividing 4g, and χ(f)=1=χ(−n)=−χ(p). This is precisely the embedding criterion by Albert–Brauer–Hasse–Noether (neither p nor infinity splits), not an integral sufficiency statement at p.

Conversely suppose χ(p)=−1. For given M choose different primes f₁,f₂≡−p mod 4g; use 1 mod f₁ too for the second. Both split and are 3 mod 4. Choose roots rᵢ of 4g rᵢ²=−1 at fᵢ with opposite Legendre signs (change one sign if necessary). Take a prime A≡rᵢ mod fᵢ and 1 mod 4g, also 1 modulo a power of 2 just exceeding max(M,f₁,f₂), so A is larger and not p. By reciprocity (f₁f₂/A)=−1, so precisely one f=fᵢ gives p s²≡−f mod A soluble. Choose s in that root class avoiding the single bad lift mod A² and 1 mod lcm(4g,M,f). All these primes s are distinct from p and satisfy (1) at n=ps², with full gcd g. Linnik successively costs only a polynomial in 2gM. This rederives Theorem 6.1 without using any statistical assertions. For p=17,g=6 the only possible first denominators 6,12 at p give f=7,31, respectively, and fail (1) at A=1 and A=1,2, respectively. At s=13, (A,f,C,B)=(3,7,40,1237) works as in §6.6.

## 2. Checkpoint: simultaneous-selector idea

Adapt §6.3 with n=ps² and A=aℓ, ℓ a large prime. In the CRT average over s, ℓ∥ps²+t has weight (1+(−pt/ℓ))(1/ℓ−1/ℓ²); the unknown (p/ℓ) is adversarial because p has no size bound. Use offsets t=dr with r prime 3 mod 4, d≡1 mod 4, d<a, a²<r. For fixed small s-digits impose 4ga|ps²+t and coprimality as in (1). Over ℓ in the root classes of 4g a²ℓ²≡−1 mod t, the discrepancy has a square-mean expansion. At different r,r′ its sign (−t/ℓ)=(ℓ/t) cancels by flipping the root mod r alone. At a shared r, compatible classes force a=a′ by a²<r, then d=d′ by d<a and the common small-digit condition. Thus only the diagonal survives complete averaging. Aim: prove almost every prime s at scale S works *simultaneously* for all eligible g≤(log S)^{2−ε} uniformly in p. This would not supply s=1.
