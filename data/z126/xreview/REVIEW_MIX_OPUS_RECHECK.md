# Recheck: z126 MIX repair (`1f11db4f0`) of the Opus review (`b83f83e56`)

Reviewer: Claude Opus (side agent z126-rmix). Scope: the diff `3e886e40e..1f11db4f0` of `notes/z126/MIX.md`,
i.e. the F1 repair (§8 (18), the new (22), and the §9.1 rewrite) and fixes F2–F6. Every other place that used (18)
or (22) was traced (`grep`). Everything else in the note is unchanged since the first review and was not re-audited
beyond the earlier coverage.

**Verdict: ACCEPT. The HOLD on assertions 3 and 5 is lifted.** One cosmetic label suggestion remains (R1). I found
no new error.

## 1. The F1 repair, line by line

* **§8 (18).**
  * New `N|B(A+Bp)`. It follows from `N|B(l+1)` times A, with `Al=Bp+N`. ✓
  * `B|N(A+N)` (Bp vanishes mod B). ✓
  * The correction text quotes the 409 instance exactly: `(A,B,N)=(7,2,15)`, `S_l=30`, `D=225`, `D′=4`,
    `4D+p=1309=11·119`. ✓
* **§9.1 regimes.** The split is complete, and it uses only valid relations:
  * m ≤ P^.99: direct count (unchanged).
  * m > P^.99 and n ≪ P^.01:
    * the identity forces `v=N, v′=B`;
    * `v=0` gives `4u|N`, hence `u|n`, contradicting (21) on both rows (row two via `u|jh=n+u`);
    * `v′=0` is impossible on row one (`N>B`); on row two it forces `4h|u`, so n is bounded and the case goes to
      the old row-two `v′=0` paragraph.
* **Growing cofactor, z ≤ n ≪ P^.01.**
  * Multiplying `N|u(l+1)` by j and using (20) gives `N|u(4um+j+1)`. ✓
  * This is a linear congruence on m mod N with at most `gcd(N,4u²)` solutions. Combined with `m≪P/n`,
    `N≥n` (row one) and `N=h≍n/j` (row two), each n costs `O(P/n²+1)`. Summing gives `O(P/z+P^.01)`, a power saving. ✓
  * Given n and m, p is fixed by `p=4mn−j` or `p=(4mn−1)/j`. ✓
  * Nothing replaces p by 1.
* **Bounded cofactor, row one (n<z).**
  * Roughness gives `n|Dλ|m₀S_j`.
  * `B|N(A+N)` gives `u|(n+ju)(jn+n+ju)`. Reducing mod u gives `u|n²(j+1)`. ✓
* **The new (22) is well posed.**
  * Since `gcd(m₀S_j, j)=1`, each forbidden `p≡−n/u (mod j)` is one unit class mod j.
  * It is imposed for `u<Lj` (this covers the first L lifts `u₀+ij`) with `(u,j)=1`.
  * The count `τ(m₀S_j)τ(m₀²S_j²)(τ(j²−1)+τ(j+1))=j^{o(1)}` is right.
  * It is an exclusion on p mod j only, so it needs no pins mod N.
  * At c, the small part of c (where p≡1 is pinned) is bounded by §4, so the union bound on `j₀` still has room.
  * u=1 always satisfies `u|n²(j+1)`. It forbids `p≡−n (mod j)`; this is harmless and is automatic at prime
    `k≡3 (4)` for n=1.
* **§9.3 (first exclusion).**
  * `N|A+B` comes from the exact equality (integrality of `(jn+u)/(n+ju)`). ✓
  * Subtracting jN gives `N|u(j²−1)`, so n is bounded and `n<z`, hence `n|m₀S_j`.
  * Since `ju≡−n (mod N)`, this gives `N|n(j²−1)|n²(j²−1)`, contradicting the first exclusion of (22). ✓
* **Row two.** It does not use (18)'s first relation. The `(U,V,H)` argument uses only `u|h(l+1)` (valid). I
  re-traced `UV|r(j+1)` (from lcm, coprime), "smaller ≤ 2r+1", and the larger dividing `r(small+H)`. ✓
* **Other uses.** `grep` finds no remaining use of `N|B(A+B)` or of p≡1 mod N. The (19) uses in §9.2 and §9.4 have
  fixed or root-identity coefficients and are unaffected.

**Replay (attempt to break).** I re-ran the same row-one search as in the first review (primes `p≡1 (8)`,
`p<40000`, `j≤59`, `n≤20`, first lift), using `uv`, a `mktemp -d` scratch, under 30 s. It found 53,771 launches and
1216 static hits of the `v=N, v′=B` form. Every hit satisfies all three corrected necessary conditions:
`u|n²(j+1)` (0 violations), `B|N(A+N)` (0) and `N|B(A+Bp)` (0). Hence each such hit falls in a class that the new
(22) excludes. The repaired chain is therefore not only consistent but tight on this data. The 425 old
counterexamples, including 409, all satisfy `u|n²(j+1)`.

## 2. F2–F6

* **F2 (label).** Split as requested: §§1–2 are PROVED; the Theorem has an "internal proof subject to cross-review
  of the repair and sieve bookkeeping". Acceptable.
* **R1 (cosmetic, optional).** Use a standard label word for the Theorem, e.g. "PROVED (internal; cross-review of
  the §§7–10 sieve bookkeeping owed)". The Review line should cite this recheck.
* **F3.** The Proposition now says "gives ES: either p+1 supplies ★ or the edge pays by (6)". ✓
* **F4.** Paid edges are covered via `χ(H)=−1` directly: some negative prime divides H, and below T₀ the only
  negative primes are the s's. ✓ This is simpler than my suggestion.
* **F5.** `4rU/(2K)<c<(8rU+1)/K` with `K>9r` and `U>K²/r` gives `c<U<s` and `k<c`. ✓
* **F6.** Resolved by the new regime headings.

## 3. Numerical companion (my earlier optional challenge, now run)

At the natural equality instances p = 1801, 4561, 12889 and 15649 (`(k,c)=(3,103)`, `H=77=B(p)q₀`), I ran the
three tests (1) (criterion `D|N²`, `D≡−N (mod j)`):
* labels 103 and q miss all three;
* label 3 pays: on `pX₃` at 1801 and 12889, on `Y₃` at 4561 and 15649.

So equality in the price test occurs naturally, but the minimal component is not isolated at small k. This
supports the note's need for large `k_i` in the construction. It is consistent with the theorem, not a
counterexample. I suggest one sentence in §2 or §3 saying so; this is optional.

## 4. Triage and coverage

* Triage METHOD-CX / BARRIER-SCOPED and STATUS delta none: unchanged and agreed.
* Not checked (as in the first review):
  * the sieve inputs (14)–(16) and the §7 bands;
  * §9.2 beyond (24); §9.3's range split; the §9.4 ideal and unit count; §10 beyond `f≡j (4d)`;
  * assertions 4 and 6 in full;
  * §6 at S_q and Y_q.
* No replay of the asymptotic construction, no priority search, no Lean.
