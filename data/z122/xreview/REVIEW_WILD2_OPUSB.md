# REVIEW_WILD2_OPUSB — hostile cross-model review of `notes/z122/WILD2.md` R2, §§8–11 analytic part

Reviewer: Claude Opus (z122 side agent z122-rwild2b). Author: Astra. Commits reviewed: **`413afc695`** (R2, §§7–10) and
**`95a0f4913`** (adds §11 and edits §0 for R2). The final verdict applies to **`95a0f4913`**.
Scope as assigned: a specialist audit of the **analytic** part of §§8–11: Bourgain–Garaev Theorem 8 and its uniformity in
the growing parameters, the other sieve inputs, exponent margins and sign selection. The §7 arithmetic and the identities
(6)–(8) belong to a separate reviewer; I did only the cheap symbolic replay listed in §4.

**Verdict: ACCEPT-WITH-FIXES** (fixes to form, framing and labels; no fix to correctness). I found no input that fails as
used and no gap in the analytic deductions. There is no claimed proof of ES. Triage: agree with WAVES only. I suggest
reframing as METHOD-CX / BARRIER-SCOPED (see F1).

## 1. Bourgain–Garaev Theorem 8: the text, and the note's use of it

Source: `sources/lit2026/arxiv-1211.4184-bour-gar-reciprocals.pdf`, p. 7 (statement, which I read from the rendered page
because the .txt garbles it) and §10.2 (proof).
* **Statement.** Let $I_j=[1,N_j]$. Uniformly over **all** positive integers $k_1,k_2$, all $\gcd(a,p)=1$ and **arbitrary**
  $|\alpha_j|\le1$,
  $|\sum\sum\alpha_1\alpha_2e_p(ax_1^*x_2^*)|<(2k_1)^{45k_1^2/k_2}(2k_2)^{45k_2^2/k_1}(\log p)^{2(k_1/k_2+k_2/k_1)}
  \prod_j(N_j^{k_j-1}p^{-1/2}+p^{1/2}N_j^{-k_j})^{1/(2k_1k_2)}N_1N_2$.
  No implied constants. The proof is Hölder twice plus Cauchy, giving (41), followed by Theorem 5. Theorem 5 is in turn
  explicit in $k$ via Karatsuba's Lemma 4, $(2k)^{80k^3}(\log N)^{4k^2}N^k$. Unlike Theorem 1, it carries no "fixed $k$"
  hypothesis, so **growing $h$ is legitimate**. I rechecked the reduction from (41) and Theorem 5 to the displayed
  parenthesis.
* **Specialisation** $k_1=k_2=h$, $N_1=N_2=n$ gives $(2h)^{90h}(\log p)^4(\cdot)^{1/h^2}n^2$, exactly as in §10.
  Restricting the factors to $[n/2,n]$, to classes modulo $W_0$ (or $W_0q$) and to character values, and to primes in the
  GRH version, is all covered by the arbitrary weights $\alpha_j$ (indicators, $\le1$). The frequency is $4f$ with
  $f\not\equiv0$. ✔
* **Margins.** With $n=\lfloor p^{1/(2h-1)}\rfloor$ we get $n^{h-1}/\sqrt p\le e^{-l/(4h-2)}$ and
  $\sqrt p/n^h\le(1+o(1))e^{-l/(4h-2)}$, so the parenthesis is $\le3e^{-l/(4h-2)}$, and the log-saving is
  $\ge l/(4h^3)$. ✔
  * $h=2$: the saving is $p^{-1/24}$ against the prefactor $4^{180}\log^4p$. ✔
  * GRH, $h=\lfloor(l/b)^{1/4}/10\rfloor$: the saving is $l/(4h^3)\ge250\,l^{1/4}b^{3/4}$. The prefactor is
    $90h\log 2h\le2.25\,l^{1/4}b^{3/4}$, and $4b+l^{.24}=o(l^{1/4})$. ✔ (The margin is large, about 110×.)
* **Fourier completion.** The target is an integer progression of step $W_0$ (or $W_0q$) and length $<p$ inside
  $[p/(8N),p/(4N)]$, viewed in $\mathbb Z/p$. Its Fourier $L^1$ norm is $O(\log p)$ by the geometric sum. Using the
  integer representative $Z_0=[4/X]_p$ is legitimate. ✔

**Uniformity.** Every input is explicit or uniform in the modulus: BG (explicit), Burgess (constant depending on $\varepsilon$
only), GRH ($\sqrt x\log^2(qx)$ uniform in $q$), Linnik (absolute $L$), the fixed-AP PNT (modulus 4). The growing objects
$h,J,Y,Z,N,W_0,M$ enter only through the displayed sizes. The §10 error-to-main ratio is
$\ll Z^2NW_0^3(\log p)^3e^{-l^{.24}}$, and $\log(Z^2NW_0^3)=2l^{.2}+O(l^{.14})=o(l^{.24})$. ✔ With §11's markers,
$\log M=2(J+1)^2l^{.1}+O(J)\le l^{.1}b^2=o(l^{.14})$. ✔

## 2. The other inputs, line by line

* **Burgess (§10, integer version).** The count is over $a\equiv c\pmod{W_0}$, $a\in[n/2,n]$, $\chi(a)=\mp1$. Writing
  $a=c+W_0j$ turns $\chi(a)$ into $\chi(W_0)\chi(j+cW_0^{-1})$, a translate of an interval of length $H\asymp p^{1/3}/W_0$.
  With $r=4$ the error is $H^{3/4}p^{5/64+\varepsilon}$, so the relative error is $p^{-1/12+5/64+\varepsilon}W_0^{1/4}
  =p^{-1/192+\varepsilon+o(1)}$. **Valid but thin:** it needs $1/3>5/16$. ✔ (Fix F4: state the margin.)
* **GRH (prime version, markers, $m$).** The twist $\chi\psi$ is nonprincipal of conductor dividing $pW_0$, so the
  error is $\sqrt n\log^2p$ per character after averaging over $\varphi(W_0)$ characters. This needs
  $\varphi(W_0)\log n\log^2p\ll\sqrt n$: $\log W_0=O(l^{.14})$ against $\log n\approx5l^{3/4}b^{1/4}$. ✔ Converting from
  von Mangoldt weights to prime indicators is standard. For markers in $(H,2H)$ with $H\ge e^{l^{.1}}$, the error
  $\sqrt H\log^2p$ is negligible. ✔
* **Sign selection.** I checked that $\chi(m)$, $\chi(a_i)$ and $\chi(b_i)$ are not constrained by the construction.
  * The only marker congruences are unit classes modulo $a_i^2$, solvable for either value of $(p/a_i)$.
  * Units: $-p^2\equiv4^{i+1}$ is impossible because $-1$ is a nonsquare modulo a prime $\equiv3\pmod4$. That is the
    role of "$3\bmod4$". ✔
  * $\chi(a)$ depends only on $(p,a)$, and no reciprocity identity in (5)/(7) forces it.

  The independent prescription "for each pattern there is a chain" (not one chain for all patterns) is correctly scoped.
  ✔
* **Linnik / template growth.** Each menu has $\lceil5b\rceil+2$ primes. The lifts are distinct via
  $\lceil\log_2(\cdot)\rceil$ extra binary digits, each class is reduced, and so the per-menu growth factor of
  $\log(\text{modulus})$ is $1+O(Lb)$. Then
  $(Cb)^{J+1}=\exp((J+1)(\log C+j))=l^{.01+o(1)}$, so $\log N\le l^{.11+o(1)}$ (and $l^{.11+o(1)}$ with §11's
  $(J+1)^2$ factor). ✔ The point masses are $2^{-\lceil5b\rceil}\le l^{-3.46}$, since distinct subsets give distinct
  products. ✔
* **§9, large primes $q>Z$.** At each checked state the opposite coordinate consists of complete earlier menus, so it is
  deterministic. I checked both events and both side orientations:
  * $q\mid(A,u)$ forces the fixed integer $p+tX$ to be divisible by $q$, and then excludes at most one $s<N<Z$.
    The case $q\mid\lambda$ would give $q\mid X$, hence $q\mid p$.
  * $q\mid(B,v)$ forces $q$ to divide the fixed $B$, and then pins at most one $s$.

  The loss is $O(l\cdot l^{-3})$ per state, hence $O(Jl^{-2})$ in total. ✔ $S,T,W_0$ do not depend on the random subsets,
  so the "fixed pair, random template" order is coherent. ✔
* **§10, small primes $Y<q\le Z$.** Each event pins **both** $X$ and $Z_0$ modulo $q$ ($q\nmid X$ by $tX\equiv-p$, or by
  $sZ_0\equiv-p$). That gives $O(q)$ factor-class pairs, each with density $1/q^2\cdot1/q$. So the main loss is
  $\sum_{q>Y}q^{-2}=O(1/(Y\log Y))$ per state (sharper than the note's $O(1/Y)$), and $(J+1)/Y=o(1)$ at $Y=b^2$. ✔
  Pinning both residues is essential, since $\sum1/q$ alone would diverge. ✔ The product-experiment union bound (§9
  uniform in pairs, §10 uniform in templates, and the good-pair set $G$ independent of the template) is sound. ✔
* **Completeness of the prime cover.**
  * Primes $\le Y$ and primes of $ST$ give $q\mid\lambda$, hence $4A\equiv X$ and $4B\equiv Z_0$, both units. ✔
  * $2\nmid uv$ ✔ (but see F2).
  * Primes of $W_0$ in $(Y,Z]$ are menu primes or markers, handled by the congruences. ✔
  * Primes outside $W_0$ in $(Y,Z]$ go to §10 and primes $>Z$ to §9; $p$ itself is impossible. ✔
* **Sizes.**
  * $E=tX\le p/2$ and $W=sZ_0<p/4$.
  * The ceilings hold because $(s-1)E,(t-1)W<p$, and $v=[1/(4u)]_p$ because $16stuv\equiv4st$.
  * $\chi(u)=\chi(X)=-1$ since $s,t$ are squares.
  * $XZ_0>4$, $X<p/(2N)$ and $X>Z^{O(1)}$. ✔
* **§8 single marker $m$.** Modulo $m^2$, $\lambda\equiv p-m(1+4/p^2)$. At $s=1$, $t\equiv1$ this gives
  $4A\equiv-4m/p^2$ and $p+tX\equiv m$, so $m\parallel(A,u)$. At later states $4A\equiv3p$ and $4B\equiv-4/p$. ✔
* **§11 markers.** I rechecked $(s,t)\equiv(4^{j'},1)\pmod{M_A^2}$ and $(1,4^{j'})\pmod{M_B^2}$ by counting full and
  partial menus by parity of $j'$; the exception for menu 0's mandatory prime gives $t\equiv1$ at $j'=0$. ✔ Modulo $a_i^2$:
  * $4A\equiv p(4^{j'-i}-1)\pmod{a_i}$, which vanishes only at $j'=i$ because $4^J<H_J<a_i$;
  * at $j'=i$, $4A\equiv-4^{i+1}a_i/p^2\pmod{a_i^2}$ and $p+tX\equiv a_i$, so $a_i\parallel(A,u)$;
  * $4B\equiv-4/p$.

  The $b_i$ case is symmetric. ✔ The intervals $(H_i,2H_i)$ and $(2H_i,4H_i)$ are disjoint. $a_{i-1}/a_i>\tfrac12e^{2l^{.1}}$,
  and the raw numerators decrease. So both reduced costs fall by a factor $>e^{l^{.1}}$ per paired step. ✔
  $H_0=e^{(2J+1)l^{.1}}<Z$, and the markers lie in $W_0$. ✔ The swing condition $c\equiv1\pmod{4\cdot\text{opposite}}$ is
  unaffected, since the marker classes do not touch the previous-prime classes. ✔

## 3. Challenges: substance and framing

* **(C1, substantive framing) The raw prices are essentially constant along the whole chain.** From (9),
  $\lambda<XZ_0/p\le X/(4N)$ and $s,t\le N$, so $s\lambda,t\lambda<X/4$. Hence over all $J+1$ states:
  * $A\in[X/4,\,5X/16)$, a variation of at most 25%;
  * $B=(Z_0+t\lambda)/4$ varies by a relative $O(NX/p)=p^{-1/3+o(1)}$ (unconditional), i.e. $1+o(1)$.

  So the advertised "drops of both reduced costs", and §11's factor $>e^{l^{.1}}$ per step, come **entirely** from
  designed marker gcds of increasing size, not from approach toward a payment. Both reduced costs end at
  $\asymp n^2/H_0$ and $\asymp p/(NH_0)$, which §11 "Last-cost gap" admits. The honest reading is a
  **method counterexample**: strictly decreasing reduced cost along canonical-owner swings, even by a factor
  $e^{l^{.1}}$ per step for $\gg\log_2p/\log_3p$ steps, at every large hard prime, is **not a progress measure** toward
  cost 1. That is a useful FRONTIER §6 line. As written, §0 "Result R2" reads like a positive descent result.
* (C2) The §0 phrase "real cancellation" is correct (the gcds are exact) but suggests organic cancellation. It is a
  prescribed CRT marker.
* (C3) The chain is designed, not found from an arbitrary start or a minimum. §0 Scope says so correctly. ✔
* (C4) Falsifiers F1–F4 in §0 are adequate for the R2 claim as scoped. There is no ES or eventual-ES claim. ✔

## 4. Replays

* **Symbolic (sympy, uv, `ulimit -v 2000000`).** With $p=(XZ_0-4)/\lambda$, $E=tX$, $W=sZ_0$, $u=(p+E)/(4s)$,
  $v=(p+W)/(4t)$, the definitions of §7 give exactly $A=(X+s\lambda)/4$, $B=(Z_0+t\lambda)/4$ and $L=st\lambda$, together
  with all five identities of (6). Also $k=(4AB-1)/(\lambda st)$. **PASS.**
* **Numeric toy chain (template, canonical owners, swing order).** Attempted, but it **timed out** at 900 s because my
  naive λ search was too slow. **Not completed; no evidence either way.** At the director's request it was not re-run.
* **Exponent margins.** Checked by hand (§1, §2). Not checked numerically, since they are only asymptotic ("sufficiently
  large $p$", no effective onset claimed).

## 5. Required fixes (by location)

* **F1 (§0 Result/Triage; §11 "Last-cost gap").** State C1: the raw $A$ varies by a factor $\le5/4$ and the raw $B$ by
  $1+o(1)$ across the chain, so all reduced-cost drops are marker artefacts. Change the triage from "scoped positive
  method" to METHOD-CX/BARRIER-SCOPED: "monotone reduced-cost descent along canonical swings is not a progress measure".
  Replace "real cancellation" with "a prescribed exact prime gcd".
* **F2 (§7/§8).** "Hard prime" is undefined in the note. §9 uses $p\equiv1\pmod8$: $u,v$ are odd only if $p+tX\equiv4
  \pmod8$, and the integrality of $A$ needs it too. Make $p\equiv1\pmod 8$ (e.g. $p\equiv1\pmod{24}$ or the Mordell
  classes) an explicit hypothesis.
* **F3 (§0 Label R2).** Update "prescribed final gcd sign" to "the independently prescribed signs of all $2(J+1)$ markers
  (§11), one chain per pattern". Update "Review R2: none" to cite this review.
* **F4 (§10).** State the Burgess margin: $r=4$ needs $n/W_0>p^{5/16+\varepsilon}$, which leaves $p^{-1/192}$ at
  $n=p^{1/3}$.
* **F5 (§11 wording).** Change "Take every prime $3\bmod4$" to "Take every marker $a_i,b_i\equiv3\pmod4$ (needed for the
  unit classes)". In §8, mark the single-$m$ statements as the special case superseded by §11, or say that both versions
  hold.
* **F6 (§8, minor).** Say explicitly that the chain traverses template states $J\to0$ (§11 says this; §8 only implies
  it). Optionally replace $O(1/Y)$ by $O(1/(Y\log Y))$ in §10.

## 6. Exact coverage

* **Checked:**
  * BG Thm 8: statement, proof skeleton (§10.2, Thm 5, Lemma 4), specialisation and margins;
  * Burgess, GRH, Linnik and PNT applications;
  * §9 and §10 sieve logic and the union bound;
  * the size, ceiling and sign conditions of §9;
  * the residue bookkeeping for the $m$ and §11 markers;
  * the §11 uniformity with enlarged $M$.
* **Not checked:**
  * §7's swing formulas (8) as a derivation independent of (9), the gcd identities (7) and the cross exits (arithmetic
    reviewer);
  * §§1–6 (R1, reviewed earlier);
  * any numeric instance of a full chain (toy timed out);
  * priority or literature novelty.
