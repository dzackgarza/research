# The Type-II central constraint for the accepted exact-$N_0$ arc

## Scope

This note analyses only a smooth, $K$-trivial, reduced-SNC Kulikov completion over the **original** trait. It does not assume that the two generic automorphisms extend to it until that is stated explicitly. The punctured input is the accepted fine marked one-node Horikawa family, with logarithm $N_0$ and the two actual commuting involutions. No base change is made.

The conclusion is a necessary-condition theorem and an exact reduction of the adapted-divisor problem. It is not a construction of the missing equivariant nef Kulikov completion.

## 1. The monodromy invariant is primitive in the full K3 lattice

Write $\eta$ for the primitive null vector denoted by $u$ or $e'$ in the accepted notes, and write $\lambda$ for their displayed null vector. On $H^2(X_t,\mathbb Z)$,

$$N_0x=(x,\lambda)\eta-(x,\eta)\lambda,\qquad N_0^2=0\ne N_0.$$

AE23, Theorem 3.13, identifies the corresponding monodromy invariant with the class of $\lambda$ in $\eta^\perp/\mathbb Z\eta$. We check that this class has imprimitivity $k=1$ in the **full glued K3 lattice**, not just in $T_{\rm Co}$.

Suppose that $\lambda=k\mu$ in $\eta^\perp/\mathbb Z\eta$, with $k\ge2$ integral. Choosing representatives and changing $\mu$ by a multiple of $\eta$ gives

$$\lambda=k\mu+c\eta,\qquad Mx:=(x,\mu)\eta-(x,\eta)\mu,\qquad N_0=kM.$$

The formula for $M$ is integral because $\eta$ is primitive null and $\mu\in\eta^\perp$; this is just the standard transvection formula. Equivalently, $M=N_0/k$ is an integral endomorphism of $H^2(X_t,\mathbb Z)$ with $M^2=0$, so $\exp M=I+M$ is an integral isometry. It preserves $S_{\rm Co}$ and $T_{\rm Co}$: $N_0$ (and hence $M$) is zero on the former and preserves the latter over $\mathbb Q$. Since $T_{\rm Co}$ is primitive in the K3 lattice, integrality on $L_{K3}$ now gives $M(T_{\rm Co})\subset T_{\rm Co}$. The displayed integral matrix of $N_0$ on $T_{\rm Co}$ has all entries even and has entries $4,10,14$, so its entry gcd is $2$. Integrality of $M$ on $T_{\rm Co}$ now forces $k\mid2$, hence $k=2$.

For $k=2$, the following discriminant argument gives a contradiction. The endomorphism $M$ is zero on $S_{\rm Co,\mathbb Q}$, so $\exp M$ is trivial on $A_{S_{\rm Co}}$. Since $\exp M$ preserves the discriminant-glued K3 lattice, compatibility with the graph isomorphism $A_{S_{\rm Co}}\simeq A_{T_{\rm Co}}$ implies that it is also trivial on $A_{T_{\rm Co}}$. Therefore

$$M(T_{\rm Co}^{\vee})\subset T_{\rm Co}.$$

But $M=N_0/2$ for $k=2$, so this says that $\exp(N_0/2)$ acts trivially on $A_{T_{\rm Co}}$. The accepted direct calculation says precisely the opposite: `global-marking.md`, Section 3, states that the half transvection has nonzero correction $a_2/2+a_3/2$ in the $E_8(2)$ discriminant summand, and hence is not in the discriminant kernel. Its integrality assertion there is on $T_{\rm Co}$ and its dual, not on the full discriminant-glued K3 lattice. Thus $k\ne2$, and $k=1$.

**Primary-source consequence.** AE23, Theorem 3.13, says verbatim: “When $\lambda^2=0$, its imprimitivity is the number of double curves of $X_0$.” Since $N_0\ne0$ and $N_0^2=0$, every Kulikov model of this exact arc is Type II and has exactly one double curve. AE23, Proposition 3.3(3), says that the dual complex in Type II is “a segment decomposed into subsegments.” Therefore

$$X_0=V_-\cup_D V_+,$$

with two irreducible components and one smooth elliptic double curve $D=V_-\cap V_+$. There are no intermediate elliptic ruled components and no triple points.

In particular, the one-double-curve assertion in the accepted coordinate-log-stable note is correct on the full K3 lattice, but the discriminant-gluing check above is the needed justification; primitivity only in $T_{\rm Co}$ would not suffice.

## 2. A regular nonsymplectic extension cannot exchange the two components

Let $g$ be a regular involution of such a Kulikov total space $X\to C$, over $C$, and suppose that on a punctured fibre it is nonsymplectic and satisfies

$$g\eta=-\eta,\qquad g\lambda=-\lambda.$$

The accepted `unramified-ae-coordinate-log-stable.md`, Proposition 2.1 and its proof, verify these hypotheses for each of the two actual involutions: “each actual $I$ fixes $\alpha,H$ and negates $u,\lambda$.” Both are nonsymplectic on the punctured K3 fibres.

Choose a trivializing relative canonical $2$-form $\sigma$. Since $K_X\sim_C0$ and $g$ is regular on all of $X$, $g^*\sigma=c\sigma$ for a unit $c$ on the base. On the punctured fibres $c=-1$, hence $c=-1$ globally. Taking residues of $dt/t\wedge\sigma$ gives nonzero logarithmic canonical $2$-forms $\omega_\pm$ on $(V_\pm,D)$. Put $\vartheta_\pm=\operatorname{Res}_D\omega_\pm$; $d$-semistability gives $\vartheta_-=-\vartheta_+$ after identifying $D$ on the two components. This is exactly the residue observation used in AEGS, Proposition 4.8, proof.

If $g$ preserves the components, then $g^*\omega_\pm=-\omega_\pm$ and hence $g|_D^*\vartheta_\pm=-\vartheta_\pm$. If instead $g$ exchanges them, then $g^*\omega_+=-\omega_-$. Taking residues and using $\vartheta_-=-\vartheta_+$ therefore gives
$$g|_D^*\vartheta_+=-\vartheta_-=\vartheta_+,$$
so $g|_D$ preserves a nonzero holomorphic $1$-form. In this exchange case $g|_D$ is consequently a translation and acts as $+1$ on $H^1(D,\mathbb Z)$. On the other hand, functoriality of specialization (equivalently, an equivariant choice of Clemens collapse) and AE23's identification $c_t^*(H^1(D,\mathbb Z))=I$, where $I$ is the saturation of $\mathbb Z\eta+\mathbb Z\lambda$, show that $g|_D$ acts as $-1$ on $H^1(D,\mathbb Z)$. This rules out the exchange case.

Hence $g$ preserves each of $V_-$ and $V_+$. The residue identities now give $g|_D^*\vartheta=-\vartheta$ for the nonzero holomorphic $1$-form $\vartheta$. Consequently, after choosing an origin on $D$,

$$g|_D(z)=-z+b.$$

Such an elliptic involution has exactly four fixed points. This agrees with, but does not assume the extra fixed-locus hypotheses of, AEGS Proposition 4.8.

## 3. Application to the two actual fixed divisors

Assume now that **both** actual involutions extend regularly to the same Kulikov model. Section 2 gives

$$\iota_{\rm Co}|_D(z)=-z+b_{\rm Co},\qquad
\iota_{\rm dP}|_D(z)=-z+b_{\rm dP},$$

and both preserve $V_-$ and $V_+$. Their commuting product acts on $D$ by the translation $z\mapsto z+b_{\rm dP}-b_{\rm Co}$, of order dividing two.

Let $\mathcal R$ and $\mathcal E$ be the flat closures in $X$ of the actual punctured ramification divisor $R^*$ and covering-fixed exceptional curve $E^*$. They are effective relative Cartier divisors, with nonempty central curves $R_0$ and $E_0$. Each is stable under the group: this holds on the dense punctured family, and the regular action identifies its transform with another closure of the same punctured divisor. Hence the literal sum $\mathcal R+\kappa\mathcal E$ is invariant under both involutions. Closedness of fixed loci gives

$$R_0\subset\operatorname{Fix}(\iota_{\rm dP}),\qquad
E_0\subset\operatorname{Fix}(\iota_{\rm Co}).$$

If $D$ were contained in the support of $R_0$, then $\iota_{\rm dP}$ would fix every point of $D$, contradicting its exactly four fixed points on $D$. The same argument with $\iota_{\rm Co}$ excludes $D\subset\operatorname{Supp}E_0$. Each component $V_\pm$ has dimension two, while $R_0$ and $E_0$ are purely one-dimensional Cartier divisors on the local complete-intersection surface $X_0$, so neither contains $V_-$ or $V_+$. Type II has no triple points.

For every real $0<\kappa<1$, the literal central cycle

$$B_{\kappa,0}=R_0+\kappa E_0$$

therefore contains **no component, double curve, or triple point of $X_0$**. More precisely, its intersections with $D$ lie in the four-point fixed set of the corresponding elliptic involution. The flat closure of $E^*$ also automatically supplies an effective central specialization of the fixed root; no purity or irreducibility claim is needed.

## 4. Exact remaining failed hypothesis

The argument above does **not** produce a model to which Sections 2–3 apply. The precise missing hypothesis for the requested construction is:

> **Simultaneous regular nef Kulikov filling.** On the original trait, there exists one smooth $K$-trivial reduced-SNC Kulikov completion of the accepted punctured family to which both actual involutions extend regularly and on which the flat class $R+\kappa E$ is relatively big and nef for the chosen $0<\kappa<1$.

Kulikov–Persson–Pinkham/Hassett–Tschinkel supplies an unramified Kulikov model but neither regularity of these two actions nor this nef extension. Shepherd–Barron supplies a nef Kulikov model for a quasipolarization but not regularity of the two given tangent-selected actions. The separately constructed invariant stable section ring is not such a smooth $K$-trivial filling.

If the displayed missing hypothesis is established for the literal divisors $R,E$, then Section 3 supplies their invariant effective adapted sum, its central support-avoidance, and root effectivity without an additional recognizability theorem. The modification is an isomorphism over the punctured trait, so the generic marked pair is unchanged; working over the original trait leaves the logarithm exactly $N_0$, and the two regular extensions commute because they do so generically. If a section change replaces these literal closures, its central support requires a new check. Thus recognizability and stratum avoidance are no longer the first gap for the literal $R+\kappa E$: the first gap is precisely the simultaneous regular nef $K$-trivial filling above.

## Primary sources read

* AE23 (`ae23.txt`), Definition 3.1; Proposition 3.3; Definitions 3.10–3.12; Theorem 3.13; the Clemens-collapse discussion immediately after Theorem 3.13.
* Hassett–Tschinkel (`ht.txt`), Theorem 35 and its proof, including the Type-II and Shepherd–Barron paragraphs.
* AEGS (`aegs-primary.txt`), Proposition 4.8 and its proof, specifically the Type-II residue analysis. Its global conclusion is not applied outside its hypotheses; only the residue mechanism is reproduced above.
* Accepted `global-marking.md`, Sections 2–3, and `unramified-ae-coordinate-log-stable.md`, Proposition 2.1.
