# Reading of m7's marked-curve proof (kind: model)

I read the exact two theorems and their limiting remarks. The total compactifications are not identified.

1. **Local ring.** The $\mu_4$-invariants are $u^mv^n$ with $m+n\equiv0\pmod4$. Modulo $uvA'$, only $u^{4k}$ and $v^{4k}$ survive; in particular $u^2v^2$ belongs to the defining ideal. The map $\mathbb C[[a,b]]/(ab)\to A/J$ is therefore well defined. Any $F=c+F_1(a)+F_2(b)$ with the second and third parts constant-free has no monomial divisible by $uv$ after substitution $a=u^4,b=v^4$, unless every coefficient is zero. Hence it is injective and the image is an ordinary node, with normalization $\mathbb C[[a]]\times\mathbb C[[b]]$ and delta length 1. This is a complete local proof, not an adjunction argument on a non-Cartier $\bar W$.

2. **Normalization and genus.** Off $C$, $\mu$ is an isomorphism; at the quarter point $W$ maps to the two coordinate axes, so the local lemma applies and there are no other singularities. Since $W$ is normal and $\mu|_W$ is finite birational, it is the normalization. The normalization short exact sequence then gives $p_a(\bar W)=g(W)+\delta=4+1=5$, with geometric genus 4. The fact that W itself is genus 4 follows from the established global degree-two data, not the invalid Cartier formula.

3. **Deligne--Mumford stabilization.** On $W+C$, the graph has two vertices of genera 4 and 0 and two edges joining them, hence $p_a=4+0+2-2+1=5$. The unique unstable valence-two rational component is C; contracting it turns those two edges into a self-loop. This is exactly the nodal $\bar W$ obtained above, whose normalization has genus 4, so it is DM stable. Thus $\operatorname{Stab}(W+C)=\bar W$ but $W\not\simeq\bar W$: the genera, singularity types and moduli differ. This does not invalidate a possible global morphism between total compactifications.

4. **Nearby Enriques ramification curve.** Smooth $(4,4)$ branch has genus 9. The free Coble quotient restriction is etale of degree two, so Riemann--Hurwitz is $16=2(2g-2)$, hence $g=5$. The arithmetic-genus continuity assertion follows without adding an unsupported planar equation.

5. **Four-point conductor.** Riemann--Hurwitz gives $D_i\simeq\mathbb P^1$; AEGS's simultaneous-negation local formula identifies the four marked points as $A_1$ singularities of $W_i$. Equivarance of the original two-end gluing carries this unordered four-point set correctly. Four distinct points satisfy pointed DM stability and no component is contracted. Ordered marking eliminates $\mathrm{PGL}_2$ freedom; unordered marking leaves only the finite subgroup preserving that set.

6. **Legendre modulus.** The normalization conductor has the original elliptic curve as the double cover branched at exactly these four points, with square-root bundle $\mathcal O(2)$ on $\mathbb P^1$ uniquely determined. Sending three points to $0,1,\infty$ gives $y^2=x(x-1)(x-\lambda)$; the displayed $j$ formula is independently recomputed below. The unnormalized four-tuple or a different gluing is not silently used. The corollary explicitly allows AEGS's separate smooth-elliptic alternative and therefore only imposes the necessary four-point hypothesis when that recovery mechanism is invoked.

7. **Quantifiers.** Picard-generality is used only for irreducibility, smoothness and transverse $C+W$; the explicit polynomial witnesses one ordinary node, not Picard-generality. No actual marked Coble root, regular $w_{\alpha_{10}}\iota_{\rm En}$, explicit fourth coordinate of a chosen degeneration, total moduli isomorphism or Type III exhaustion is asserted.

No gap was found in the marked-curve comparison or the conditional four-point conductor statement.
