# research-665: relative presentation of the tuple -- correction addendum and status

Run `8f4838ae`, work unit `research-665-relative-essential-surjectivity`. **The determination is not
reached**: no proof of essential surjectivity and no nonpresented tuple. This file corrects a false
claim in its own earlier version and records where the actual argument stands. Nothing here is
inserted into the book: the withdrawn minimality remark stays out.

## Addendum: the earlier reduction was wrong twice

The earlier version of this file claimed that $K_Y^2=8$ and rank two characterise
$\PP^1\times\PP^1$. That is false.

*Every Hirzebruch surface has rank two and $K^2=8$.* For $\mathbb F_n$ one has
$\mathrm{Pic}=\ZZ C_0\oplus\ZZ f$ with $C_0^2=-n$, $f^2=0$, $C_0\cdot f=1$, so the rank is two for
every $n$; and $K_{\mathbb F_n}=-2C_0-(n+2)f$, so
$$K^2=4C_0^2+4(n+2)(C_0\cdot f)+(n+2)^2f^2=-4n+4n+8=8 .$$
In particular $\mathbb F_1$ has $-2K=4C_0+6f$ with $(-2K)^2=-16n+48=32$ at $n=1$, the same value as
$\PP^1\times\PP^1$. So neither $K_Y^2=8$ nor $(-2K_Y)^2=32$ distinguishes them, and *minimality is
not the issue either*: $\mathbb F_1$ is not minimal in the sense of ruling out contractible curves, it
is the blow-up of $\PP^2$ at a point, and the numerical invariants agree with $\PP^1\times\PP^1$
regardless.

*What actually separates them is evenness of the Picard lattice, together with the del Pezzo
condition.* A degree-eight del Pezzo surface is $\PP^1\times\PP^1$ or $\mathbb F_1$. The
$\mathbb F_1$ lattice is odd ($C_0^2=-1$), while $\PP^1\times\PP^1$ has the even unimodular
hyperbolic lattice $U$. This is the route the volume already takes: `thm:B24` computes in the
hyperbolic plane $e^\perp$ after contracting $e$, which exhibits the even lattice $U$ and hence
$\PP^1\times\PP^1$, not $\mathbb F_1$. Note that evenness alone does not suffice without the del Pezzo
condition, since $\mathbb F_2$ is not del Pezzo and also carries an even unimodular rank-two lattice;
so $-K_Y$ ample must be *derived*, not assumed.

*Class preservation, corrected.* The step "$j^*h=h$ gives $j^*A=A$" must not use $q^*$. For
$h=c^*A$ one has $c^*j^*A=j^*c^*A=j^*h=h=c^*A$, and $c^*$ is injective on relative Picard classes
because $c_*\OO_X=\OO_{X^\sharp}$ with the projection formula gives $c_*c^*=\mathrm{id}$; so
$j^*A=A$. The canonical section-ring automorphism gives the same conclusion, $j$ acting degree by
degree on $\bigoplus f_*L^m$. The separately accepted $q^*$ injectivity belongs to the preservation
of $h_S$ in `thm:atlas-inputs-for-the-presented-locus(1)` and is not used here.

## Where the actual determination stands

Essential surjectivity is the question whether every tuple of `def:resolved-coble-cover-tuple` is
carried by the displayed invariant $(4,4)$ family, fppf locally. The identification steps it needs,
and their state, are:

1. $j$ preserves $A$ and acts on $X^\sharp$; the quotient $Y=X^\sharp/\langle j\rangle$ with branch
   divisor $B$ exists over the base by invariants and Reynolds. **Available** (`lem:involution-stack(2)`).
2. $-K_Y=B/2$ ample, so $Y$ is a degree-eight del Pezzo. **Not derived**: it requires ampleness of $B$,
   which nothing in `def:resolved-coble-cover-tuple` supplies.
3. Evenness of $\mathrm{Pic}(Y)$ together with rank two, hence $Y=\PP^1\times\PP^1$, using the
   labelled hyperbolic $e^\perp$ and the even/odd Picard distinction of `thm:B24`. **Not transported
   relatively**: the corpus's computation is at labelled geometric points with its own hypotheses.
4. The identification of the involution induced by $\iota$ on $Y$ with the standard $\tau$, of the
   branch divisor and the odd cover eigensheaf with $\omega_Y^{-1}$ and a section of the invariant
   $(4,4)$ system, with all allowed base twists. **Not done.**
5. The corner statement: the unique node is $\tau$-fixed, so at a corner, with the other corners off
   the branch. **Done at geometric points** (the argument is that $\tau$ preserves the branch curve and
   a node away from the four fixed points would occur in an orbit of two); the relative version is not.
6. Comparison isomorphisms, their cocycle, and effective descent, giving the presentation over the
   base. **Not done** downstream of (2)--(4).

Smoothness of the candidate map remains a distinct obligation, untouched here. `def:resolved-coble-cover-tuple`
imposes none of $K_Y^2=8$, Picard parity or $e^\perp\cong U$, and this file does not add them to the
target.

## Checks

`python3 scripts/docs_check.py --source` on the touched page is reported in the commit message; the
page renders with no diagnostic. The withdrawal of the minimality remark is unchanged: it is not in
the book.
