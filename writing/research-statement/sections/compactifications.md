## Compactifications

My work builds on the theory of compactifications of K3 surfaces.
In compactification problems, one allows smooth surfaces to degenerate into surfaces with controllable and well-understood singularities.
Our primary choices of compactifications include the following:

- The Baily-Borel compactification [@BB66], which is amenable to lattice theory.
  However, surfaces on the boundary lack clear interpretations as limits of smooth surfaces.
  These compactifications are generally "small", since they involve adjoining finitely many components of dimension at most two, and thus the boundary is comprised of points and modular curves with various level structures.
  In favorable cases, the number of boundary cusps and their incidence relations can be concretely computed, and thus the boundary can be encoded in an incidence diagram.

- Toroidal compactifications, which can be studied using toric geometry.
  These are determined by the data of a collection of fans ranging over the Baily-Borel cusps.
  However, there are infinitely many choices of such data, and it is often unclear which choices (if any) lead to modular compactifications.
  Again in favorable cases, these fans can be described explicitly.

- The semitoroidal compactifications of [@Loo02] which simultaneously generalize both of the above.
  They are similarly specified by a collection of infinite-type "semifans", of which there is not an *a priori* distinguished choice.
  However, the boundary strata can be studied using tools from Hodge theory, Picard-Lefschetz theory, lattice-theoretic techniques, and the rich combinatorial structures of Coxeter groups and integral affine geometry.

- The KSBA stable pair compactifications.
  An alternative from the log minimal model program, this yields a moduli space whose boundary strata admit strong geometric interpretations as limiting surfaces with controlled singularities.
  However, this comes at a cost -- it is generally very difficult to classify or describe the boundary.

A central theme in my research is to construct KSBA compactifications and classify their boundary strata by relating them to particular choices of semitoroidal compactifications.
In this way, one can construct compactifications that are simultaneously modular and amenable to explicit computations.
In [@AEGS25], we prove the following:

::: {.theorem #thm:aegs-normalization-comparison-morphism title="Normalization comparison for degree-two Enriques moduli"}
There is an isomorphism
\[
\qty{ \overline{F_{\En, 2}} }^\nu \cong \overline{F_{\En, 2}}^{{\mcf}}
\]
between the normalization of the KSBA compactification of \( F_{\En, 2} \), the moduli space of degree two numerically polarized Enriques surfaces, and a semitoroidal compactification associated to an explicit collection of semifans \( {\mcf} \).

The semifan data \( {\mcf} \) can be combinatorially described in terms of tilings of hyperbolic spaces by polytopes, Coxeter diagrams, and integral affine spheres with involutions.
There is a complete classification of KSBA stable limits of such Enriques surfaces in terms of ADE+BC surfaces.
Furthermore, the structure of \( \del \overline{F_{\mathrm{En}, 2}} \) can be read off of Coxeter diagrams in a straightforward manner.
:::
