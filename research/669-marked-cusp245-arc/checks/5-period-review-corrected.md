# Publication review: period selection and monodromy

## Verdict

**First genuine gap found; the marked arc construction does not establish Theorem A as written.**

The first unproved implication is in the section **“Why an actual marked arc exists”**. The proof computes monodromy for a *transverse* branch but subsequently constructs only an *arbitrary* hyperplane-section branch with generic point in $U$. It never proves that the constructed branch is transverse, nor that its intersection multiplicity with the relevant discriminant is one. Consequently the exact displayed $N$ and the claimed initial invariant $\lambda$ (equivalently, initial $m=1$) are unsupported.

I reviewed the marked proof at `.ultramath/smx6h9o3i/m6/marked-cusp245.md`, its verifier and output, the named propositions in `writing/coble` at confirmed revision `57a72ee5a6d73d35393b5d82e6a048d4e0caf9e7`, and the supplied local arXiv:1903.09742v3 primary text.

## Exact location and missing hypothesis

The proof says (marked file, lines 121--130):

> “Choose a point $p$ of that closure over the open 245 Type II boundary curve. The open Type II cone fixes the monodromy plane; the local toric description of the Type II extension identifies the logarithm of monodromy on a branch **transverse to the discriminant** with the displayed $N$, up to the harmless monodromy sign determined by orientation and to a finite base change.
>
> There is a dense algebraic open $U$ in this closure ... Through $p$ choose an integral curve whose generic point lies in $U$ (hyperplane sections in a projective embedding provide one) and normalize it.”

It later concludes (lines 149--150):

> “In particular the initial unramified branch has invariant $\lambda$ ...”

The missing hypothesis is precisely that the integral branch actually selected has intersection multiplicity **one** with the discriminant in the stated Type II local chart (and is in the regime where that local chart applies). Neither proper/surjective boundary selection nor generic membership in $U$ implies this. Normalizing a curve does not reduce its contact order with a divisor.

The choice of $p$ over a Baily--Borel boundary point also supplies only the period boundary point. `@prop:ksba-period-extension-normalized-closure` proves an extension of the period map; it does not assert a transverse branch or calculate its integral logarithm.

## Verified normalization gap

The selected branch can have contact order $k>1$ in the very local toric description being invoked. If $q$ is the normal coordinate, the normalized local arc $q=t^k$ has the same boundary limit and has its generic point in the punctured interior. Its oriented unit loop traverses the basic normal loop $k$ times, so its logarithm is $kN$, not the displayed $N$. This elementary local model is enough to show that the stated selection operations do not prove $k=1$; no external intersection-multiplicity quotation is needed.

Genericity in $U$ excludes neither $k>1$ nor this local behavior, and hyperplane-section existence supplies no contact-order bound. Normalization of the arc leaves $q=t^k$ with the same $k$.

Allowing a further finite base change does not bridge the gap. Under $t=s^r$, monodromy changes from $T$ to $T^r$, hence from $N=\log T$ to $rN$. Starting with $kN$, a degree-$r$ base change therefore gives $rkN$, never $N$ when $k>1$. This directly affects both Theorem A(1), which displays $N$ using the fixed $\lambda$, and Theorem A(3) together with the proof’s assertion that the initial unramified branch has $m=1$. The later careful bookkeeping of $m$ begins only after the unjustified initial equality.

The transported-invariance identities do not supply the missing normalization: $N\alpha_{10}=0$ remains true after multiplying $N$ by $k$, as do the algebraic isotropy and primitivity calculations. Those calculations distinguish no value of the branch contact order.

## Corrected source audit

An earlier draft of this review used AE23 section locators not established against the supplied reviewer text; those locators are withdrawn and are not premises of the finding above.

The directly checked local primary file is Alexeev--Engel--Thompson, *Stable pair compactification of moduli of K3 surfaces of degree 2*, arXiv:1903.09742v3. Its **Proposition 2.29** verifies the independent scaling assertion used here: after an order-$N$ ramified base change and standard resolution, its final sentence reads, “the base change multiplies the monodromy invariant $\lambda\mapsto N\lambda$.” This agrees with the direct computation $T\mapsto T^r$, $\log T\mapsto r\log T$ above. The proposition supplies scaling only; it does not establish transversality or set the initially selected arc’s coefficient to one.

The two worktree propositions were checked separately. `@prop:ksba-period-extension-normalized-closure` supplies only the extension argument quoted above. `@prop:coble-type-ii-root-does-not-determine-pair` selects actual boundary points and hyperplane-section curves but never calculates their logarithms or contact orders. Neither fills the normalization gap.

## What was checked and is not the objection

* I reran `verify_cusp245.py` with bytecode writing disabled. Its output is byte-identical to `verify_cusp245.out`. It verifies $\lambda^2=0$, the displayed $\ell$, $\ell_2=1$, $\ell_{10}=0$, the zero-set rank, and the weighted numerical identities. It contains no arc, discriminant, monodromy-transport, or contact-order computation.
* `@prop:coble-type-ii-root-does-not-determine-pair` uses the same proper/surjective boundary-point and hyperplane-section construction to obtain actual pairs. It computes no logarithm or intersection multiplicity, so it cannot fill the additional normalization obligation here.
* The Type II construction in that proposition does support the assertion that actual contracted pairs can be spread out over a punctured branch once such a branch is selected. My objection is the unproved integral monodromy of the selected branch, not the disclaimed full geometric classification.
* I do not object to $\ell_{10}=0$ giving the formal vanishing $N\alpha_{10}=0$ for the displayed abstract operator, nor to orientation accounting being able to change its sign. Neither establishes the actual selected arc’s coefficient.

This finding is independent of the excluded $\kappa=1$, Enriques-action, conductor-dictionary, retained-component, and Type II/III exhaustion problems. I express no approval of the arc statement or of the later Kulikov/stable-completion steps on the basis of this bounded review.
