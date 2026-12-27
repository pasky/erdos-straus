# Reciprocity at the Hardy exit

## 0. Checkpoint

Result: The two-cusp product on the exact Hardy lifts has disjoint polar directions: the integer measuring their coincidence is an **odd, nonzero** multiple of the prescribed prime. Label: PROVED (§1, relative to LADIC §6 and WINDSEMI §§5,7); strategy beyond §1 under investigation.
Scope: A signed identity and an upper bound; not a positive score, a proof of ES or a lower bound for its solution count.
Review: none
Triage: NULL (checkpoint)
STATUS delta: none

`W` = `notes/z116/WINDSEMI.md`, `L` = `notes/z115/LADIC.md`. Isaacson = arXiv:2612.36235v2, Theorem A, Corollary B/Table 1 and Theorem C (unrefereed). Below I derive the specific kernels needed, without assuming the preprint.

| Screen | Where it enters |
|---|---|
| F1 odd squares | W (5) makes the gate H=−1 impossible at unit indices. No implication about scaled solutions. |
| F2 8/131, 8/241 | 131 is outside the 1 mod 8 hypothesis. The 4 in the inverse map and W §18's decode do not supply the extra even multiplier for 8 at 241. |
| F3 composites | The inverse labels and the variable changes in the spectral sum use a field. In particular at 4545 the I peak at 41 does not pay II (W §18). |
| F4 restricted | W §18 allows both types; no reliance on (★), the López Type A line, or II₁. |

## 1. Two cusps, one sign problem

Fix a prime p≡1 (8). For 1≤y<p set x=(4y)⁻¹ in the same interval, a=2y in the field, j=J_y(p), k=J_x(p), H=H_p(y)=H_p(x), and

    b(a)=1−j−y/p,   b(1/a)=1−k−x/p,   C(a)=H−1.

Write P(r)=((r/p)), f(r)=(−1)^r on least positive representatives, f(0)=0. Thus f=2P−4P(·/2) including zero. With c(r)=cot(πr/p), t(r)=tan(πr/p), c(0)=0, the sawtooth and cotangent forms are

    b(a)=Σ_r f(r)P(ar)     = (1/(2p)) Σ_r c(r)t(ar),
    C(a)=(1/2)Σ_r f(r)f(ar) = (1/(2p)) Σ_r t(r)t(ar).

Indeed the first sawtooth equation is L (8), the second W §§5,7,11. For the cotangent versions the additive transforms with negative exponential of P and f away from zero are i c/2 and i t respectively (geometric series, or c(z)−2c(2z)=t(z)); both have mean zero. Apply Parseval. In particular C(a)=b(a)−2b(a/2), and C is invariant under inversion. These signs matter: neither b nor C has a nonzero first moment twisted by the even character χ=(·/p), by negation. Isaacson's class-number example (Corollaries 5.7–8) uses an **odd** character.

For any multiplicative ψ (including 1 or χ) the mixed second moment is exactly

    Σ_a ψ(a)b(a)b(1/a)
      = (1/(4p²)) Σ ψ(r/(2u)) c(u)c(v) cot(πr/(2p)) cot(πs/(2p)),

where a runs over units, u,v are nonzero centered representatives, r,s run over odd integers of absolute value <p with rs≡4uv mod p. Indeed choose r≡2au, s≡2v/a; each tangent is **minus** the corresponding cotangent. There is no diagonal rs=4uv: the discrepancy is an odd multiple of p. In particular simply retaining a positive rational diagonal cannot work, even before imposing the H gate.

One gets Σ_a |b(a)b(1/a)| ≪ p^{1+o(1)}. Bound each cotangent by O(p) over the absolute index. For dyadic |uv|∼U, |rs|∼V, max(U,V)≫p. With signs fixed there are O(UV/p) possible pairs of products by counting in a residue class on the larger side, each with p^{o(1)} splittings by the divisor bound. Summing proves the claim. Likewise Σ_a |b(a)|≪p log²p by the single kernel. The cross bound therefore holds for Σ_y |jk| too. This is not small enough to handle W §18 and says nothing about the sign of a contribution after the gate.

## 2. Next test (in progress)

Try to separate the two positive inverse readings from payment **even on H=−1**. On a threshold hit the W §18 core gives j=u+w−1, k=t+v−1 and min(u,w)≤3. A giant digit forces one of four small arithmetic periods by freeing that digit in the K4 polynomial. I am testing a construction in which every small period fails while long cores with both readings positive survive at exceptionally large readings. A real moment obstruction would need to control the *sum* of the paying contributions, not just one large miss.
