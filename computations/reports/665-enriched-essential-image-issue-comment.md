Intended comment for research#665 (the issue connector here is read-only; the orchestrator posts it).

## `research-665-intrinsic-enriched-essential-image`: the four repairs to the arbitrary-base item

The review of `aafb186d26bb9fc92c9f975d0510d66c3b4bfd11` accepted the forgetful-map definition, the
connected fibre at complex points and the singleton fullness criterion, and asked for four repairs to
item 3 and its proof. All four are made; the accepted statements and every larger obligation are
unchanged.

**1. The period hypothesis is stated at each geometric point.** The fibre over $Y_b$ is
$F^{-1}(Y_b)$, nonempty and connected *exactly* when the period of $Y_b$ lies in $O$ and empty
otherwise by `thm:direct-projective-essential-image(1)`. Nothing is asserted about a geometric point
whose period lies outside $O$; no nonemptiness is claimed for arbitrary $Y/B$.

**2. Gerbe and triviality language removed.** No claim is made about fppf-local nonemptiness or local
isomorphism. Item 1 computes fibre categories at geometric points, and item 3 says that this is the
whole of what it computes: the object over $Y$ is a section of the stack *in groupoids* of pairs
$(j,c)$, and a computation of fibre categories does not decide the sections of a stack over a base.

**3. The inference from `prop:coble-cover-root-gerbe` is deleted.** A neutral $\mu_2$-gerbe has
sections and is not an equivalence, so non-equivalence to its base proves no absence of a section; on
that ground the cited proposition could not support the earlier obstruction claim. With the
inference gone, the arbitrary-base essential image is left explicitly undetermined by the
geometric-point statement alone, and no example of failure (nor of success) is claimed.

**4. Sections and isomorphisms of sections are distinguished.** The sentence identifying a lift with
another object-section is gone. A lift of a specified underlying isomorphism $\varphi:Y\to Y'$ is a
section over $B$ of the *enriched Isom sheaf* at the pair $(\xi,\xi')$ of object-sections, i.e. a
morphism $\xi\to\xi'$ lying over $\varphi$; item (2) is precisely the statement of when such a lift
exists at a complex point, and no lift over a general base is constructed.

`prob:B21`, `rmk:direct-coverage-scope`, the report status row and `open-questions.md` are brought
into line: they now say that the open question is whether the stack of second-involution data has a
section over the base, and that the geometric-point fibre computation does not decide it. No
gerbe or triviality assertion remains in these claims.

Retained as accepted: the definition of $F:\mathfrak R_2\to\mathcal K_2$, the connected 2-fibre at a
complex point of period in $O$ with band $\operatorname{im}(\operatorname{Aut}(b)\to\operatorname{Aut}(Y))$
and index $\lvert T(Y)\rvert$, and the criterion that the comparison on isomorphism sheaves is
surjective exactly when $T(Y)$ is a singleton.

Open and untouched: the arbitrary-base essential image and induced 2-fibres; the larger
all-isomorphisms target with its essential image, automorphism sheaves, fppf descent, diagonal and
atlas; the arrow-class comparison for $T(Y)$; quotient descent; the larger fppf comparison; the
excluded walls.

Checks: `docs_check --source` reports 45 findings, a set identical to the one at the base after
sorting, none on a line this commit touches; both touched pages render with `Output created` and no
Pandoc diagnostic; block structure balanced.
