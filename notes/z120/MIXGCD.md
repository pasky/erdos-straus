# MIXGCD — square multiples and honest resplits

## §0

Result: For each prime $p\equiv1\pmod4$, at one $n=p s^2$ with $s$ a product of two distinct odd primes, a clean I triple reaches a clean II triple in one move and **every candidate least slot** $s^2 X$ in three moves, each move retaining one denominator between integral triples at that same $n$.
Label: PROVED (rel. Dirichlet and quadratic reciprocity) for the construction below. Assessment on the missing exit.
Scope: This puts all scaled solutions, **if any**, within four moves. The construction alone does not force the fourth move. No proof or disproof of ordinary ES.
Review: none
Triage: NULL for ES
STATUS delta: none

## 1. What can be forced at the multiple (checkpoint)

Write $S=s^2$, $n=p S$. Vertices are unordered positive integral triples for $4/n$, adjacent if they have an entry in common. No rational intermediate, signed entry, change of input, or known solution at $p$ is needed in the construction. The end test is divisibility throughout by $S$. Clean I (resp. II) means exactly one (resp. two) multiples of $n$, remaining slots coprime to $n$, as in Liu II [Zenodo 25677214](https://doi.org/10.5281/zenodo.25677214) §§2,6 (external, unrefereed). The example at $p=17,g=6$ in §6.6 of that paper concerns **fixed** Type I gcd, not this graph.

Take any finite list of integers $X>p/4$ prime to $p$, for instance every integer in $(p/4,3p/4]$. Write $k=4X-p$ and $K$ for the lcm of all the $k$; $(K,2p)=1$. Choose a large prime $r\equiv-p\pmod{4K}$. Choose an odd prime $d$ beyond these data with
$$4d\equiv-1\pmod r,\qquad (d/p)=-1,$$
where the symbol is Legendre; require $r^2\nmid 4d+1$. Put $t=(4d+1)/r$, so $t\equiv3\pmod4$ and $p,r\nmid t$ (at $p$ use $(-1/p)=1$). Choose a still larger prime $g$ with $4g\equiv-1\pmod t$, $(g/p)=-1$, $r\nmid 4g+1$. Put $f=(4g+1)/t\equiv3\pmod4$, prime to $pr$. All choices use CRT and Dirichlet in reduced classes. We have
$$(-r/d)=(d/r)=-1,\qquad (-f/g)=(-t/g)=(g/t)=-1,$$
by reciprocity (Jacobi on composite denominators). Thus $p s^2=-r\bmod d$ and $p s^2=-f\bmod g$ have unit roots. To force a cross-type move too, choose a larger prime $w\equiv-1\pmod f$ with $(w/p)=-1$. Again $(-f/w)=(w/f)=-1$. Take $s=r u$ with $u$ an arbitrarily large prime by Dirichlet, imposing
$$s\equiv1\pmod K,\qquad n\equiv-r\pmod d,\qquad n\equiv-f\pmod{gw}.$$

For $(a,b)=(f,g),(r,d)$ write $U_a=(n+a)/4$, $C_a=U_a/b$ and $B_a=(nt+1)/(4b)=t C_a-1$. There are adjacent triples
$$A_a=(U_a,\ bB_a C_a,\ n b B_a),$$
by $4b B_a C_a=n(1+B_a)+C_a$, retaining the last entry. Each has full gcd $b$ since $(B_a,C_a)=1$. At $f$ the triple is clean I: $(bB_a C_a,n)=1$. The same $U_f$ also has the clean II completion
$$U_f,\qquad n (U_f/w)(w+1)/f,\qquad n U_f (w+1)/f,$$
since $w\mid U_f, f\mid w+1$.

For **each** $X$ put $L=(n+r)/k$ (a positive multiple of four), $H=SX/r$. The path from $A_f$ goes to $A_r$, then
$$ (U_r,\ H k L,\ p H L),\qquad (S X,\ X L,\ p H L).$$
Check the last two triples by $k+p=4X$ and $k L=n+r$; the retained entries are $U_r$, then $pHL$. The final triple is not scaled throughout: $u\nmid XL$. Its full gcd is $Xr$ since $(S,L)=r$. The new gcd can be much larger than the starting one. This construction uses the second prime of $s$ to separate a factor of the offset from the independent choice of $n$ at the auxiliary primes.

At $SX$, a resplit into two further multiples of $S$ asks for two unit fractions summing to $k/(pX)$ after removing $S$. Equivalently a divisor of $(pX)^2$ is $-pX\bmod k$, by factoring $(k y-pX)(k z-pX)=(pX)^2$. This is precisely B2, not given by the path.

|Screen|Test|
|---|---|
|F1 odd squares|The two nonsquare choices at $p$ are prime-character inputs. No obstruction to scaled or mixed solutions at squares is asserted.|
|F2 numerator eight|The resplits do not impose an even gcd. Merely reaching designated slots cannot be used as payment.|
|F3 composite zeros|The target reduction and signs use primality, not a clean-II claim at 4545.|
|F4 restricted primes|All $X$ work at once, independently of any restricted hit; this includes 3361 and all fourteen prime zeros of (★).|
