# Hostile cross-lab review: z136 TURNSTILE, delta e3518ffcf..349d3c078 (Opus, reviewer B)

Object: `git show 349d3c078:notes/z136/TURNSTILE.md` (Astra author). The diff fe0055107..349d3c078 touches only that note
(no scripts/data). Reviewed delta e3518ffcf..349d3c078 (+16/−2 lines): §0 Label, §2 last sentence of the H={±1} step,
§2 "Sharpness and a change of face" (54049), §5 "The X prime letter at negative labels".

**Verdict: ACCEPT-WITH-FIXES** (all fixes are form/precision; no mathematical error found in the delta).
Triage BARRIER-SCOPED and STATUS delta none: agreed. No CLAIMED proof of ES; nothing here is a statement about ES.

## 1. Coverage pin
Checked line by line: every changed line of the delta. Independently replayed (scratch `mktemp -d`, uv, `ulimit -v 2e6`,
each run <45 s, one process):
* 54049 full replay: primality of p=54049, R=9103, q=3947 by trial division (√p<233); N=(p+R)/4=15788=4q;
  p≡1 (8), R≡3 (4); 256q+1=111R; p≡16q; 16p+1≡0 (mod R); ord_R(2)=4551, residues 2^(4551/r) for r=3,37,41 are
  4723, 2158, 8139 exactly as stated; R−1=2·4551.
* E₆ (m=2⁴q): all 2^i q^j, |i|≤24, |j|≤6, of class ±1 have i=8j (7 relations); dim L=1. Every t∈E₄ of class −1 uses q.
  X test passes.
* X miss: all 45 rationals with B|Z=4qp enumerated; none ≡−1. Confirmed.
* §2 sharpness, stronger than stated: brute force over **every** reserve choice (16 slot subsets), **every** subgroup pair
  P₀≤H≤G (G cyclic, all divisor orders) with −1∈H∖P₀ and H∖(−P₀) covered by reserve classes, and every partial
  permutation on every disjoint position set of the remaining slots. Only H={±1} is ever fundable; max active arrows = 2,
  attained by 1/4→p→q. So both §2's bound and its sharpness are confirmed at this label.
* S pay from the first arrow: A=1138, c=2, B=12, k=(16p+1)/R=95; pc/A≡−1, B(w)|p(R+1)/4, and
  4/p = 1/(AB)+1/(pAc)+1/(pBc) exactly. General derivation re-done by hand: R|u²p+1 (arrow), 2u|R+1 (from 4u|p+R and
  p≡1 mod 2u), k≡−1 mod 2u (u even ⇒ 2u|u²p) so B integral; (R+1)(k+1)=Rk+R+k+1 gives 4ABc=A+B+pc. Correct.
* "(3361)": the family is equivalently p=4AB−(A+B)/c; exhaustive search (finite: B(4A−2)≤p) finds **no** solution at
  3361 (solver sanity: finds (12,1138,2) at 54049). Consistent with FRONTIER II₁∪I_q at 3361.
* §5 p-letter group theory, by hand and by abstract brute force: for all composite R≡3 (4) in
  {15,35,39,51,55,63,87,91,95,111,115,119,143,195}, all P₀≤H≤(ℤ/R)^× with −1∈H∖P₀, imposing exactly the stated
  constraints (no Jacobi-positive element of order 2,3,4 in H∖(−P₀); no nontrivial subgroup of H⁺ inside H∖(−P₀)), the
  survivors are exactly H={±1},P₀={1} and the displayed H={±1,±y},P₀={1,−y}; 0 unexpected. The case is non-vacuous at
  every composite R tried (abstractly; realisability by actual slots is not claimed and not checked).
Not checked (prior pin / other reviewer): §§1,3,4 proofs, the §5 Theorem (4) and its sieve/HL proof, CIRCULATE, the
remainder of §2 (cycle paragraph), RANKS dependencies. The p-letter paragraph is accepted **relative to** Theorem (4).

## 2. Substance, line by line
* §2 "Take z=1": correct and a genuine repair of the old "no correction z is needed". With H={±1}, P₀={1}, an active
  arrow has b/a²≡−1, so the corrections have class 1 and can be dropped; t=ã²/b̃ stays in E₄ with class −1, hence an odd
  power of γ (L one-dimensional, v(γ) primitive). The following parity paragraph now applies verbatim to z=1. Checked the
  sub-case of a target holding both p and l with cancelling l-valuation (b̃=m/l): forces v_l(t)=0, contradiction, so it is
  harmless.
* Sharpness: correct (above). "Ordinary" = exact successor −a² as in CIRCULATE §2; both arrows are.
* Change of face: correct; it is a remark, rightly not claimed to force the opening arrow.
* p-letter: each step verified. (l/R)=(p/l)=(l/p)=1 for odd alphabet l|N on X (l|p+R, l∤R since l≠p). H=H⁺×⟨−1⟩ as
  χ(−1)=−1. Odd part of H⁺ misses −P₀ (π^n=−1 contradiction), so is fully represented positive, hence trivial (needs J≥3
  via the orbit argument of "Reading of (4)", or J≥ its order directly). P₀∩(−P₀)=∅ so P₀ is represented; H⁺∩P₀ trivial;
  χ|P₀ injective, |P₀|≤2; H⁺∩(−P₀)⊆{−π}. Abelian 2-group of order ≥4 has ≥2 elements of order 2 or 4 (cyclic: 3;
  non-cyclic: ≥3 involutions); one survives representation and J≥4 kills it. Prime-power R: G cyclic, unique involution −1.
  Sound.

## 3. Required fixes (by location)
1. §5 "The X prime letter…", "**not** the complementary factor": state "using no slot of N/F" (the Reading's
   complementary factor is an opaque block; here no part of it may be used). Without this a reader can take it as "not N/F
   as a block" and the claim would be false-scoped.
2. Same paragraph, "every F slot has positive sign by reciprocity": add the two missing cases in one clause — for l=2,
   2|N forces R≡−p≡7 (8) so (2/R)=1; l∤R since l|R,l|p+R ⇒ l=p. Also say "Jacobi-positive" (the note uses "sign" for
   Jacobi sign, "signed" for exponents ±1 and "modulo sign" for ±1 in G; disambiguate here). Note that the prescription
   is automatic once the alphabet lies below W (p is a unit square at every l≤W and p≡1 (8)).
3. §0 Result/Scope: unchanged by the delta. Add that the "at most two" in §2 is attained (54049) and that §5's negative-
   label X exclusion extends to dictionaries on alphabet-tag F plus the p slot, except the single H={±1,±y} shape at
   composite R. Otherwise the master-level summary under-reports the new content and omits its composite-R exception.
4. §2 "(3361)": add a pointer (FRONTIER II₁/`notes/z84/GEOM_LATTICE.md`) or write the family as p=4AB−(A+B)/c so the
   claim is replayable; I confirmed it.
Optional: (4) on X does not seem to need a hit (the X count uses only F|N); "paid X label" could be "X label". Not
required. "A nontrivial 2-group of size greater than two": "nontrivial" redundant.

## 4. Falsifiers stressed
Composite R (abstract brute force above: exception shape exists, nothing else); reserve choices at 54049 (none fund a
nontrivial H); 2 in the alphabet (handled, fix 2); target holding both p,l (harmless); 3361 slice (empty, confirmed).
