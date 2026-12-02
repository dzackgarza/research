::: {.example #ex:coble-no-moduli-loss-counterexample title="One cusp-five stable pair has marked roots in different arithmetic orbits"}

Let $\xi$ be the AEGS cusp-five degeneration of @ex:ias-cusp-five-stable-limit, and choose an Enriques marking $h_0$ with $h_0\delta=r_{12}$. By @cor:coble-root-orbit-unique(1), there is $a\in\Gamma_{\En,2}$ with $a r_{12}=r_{13}$. Put $h_1=a\circ h_0$. The marked degenerations $(\xi,h_0)$ and $(\xi,h_1)$ have the same cusp and exactly the same KSBA stable pair, but their marked $T_\Co$-roots are $r_{12}$ and $r_{13}$, which lie in different $\Gamma_{\Co,2}$-orbits.

Consequently the identity isomorphism of stable pairs does not induce an element of $\Gamma_{\Co,2}$ carrying one marked root to the other. The stable-pair injection formerly asserted by `conj:no_moduli_loss` and the forward implication of its boundary Torelli formulation are false. A decorated comparison retaining these as distinct boundary data therefore cannot be identified with the unnormalized KSBA moduli boundary of stable pairs. This does not affect the normalized-closure theorem @cor:coble-polarized-semitoroidal-closures or address #671 Target B.
:::

::: {.proof}
- **<1>1. Both markings are legitimate.** By @cor:coble-root-orbit-unique(1), all $(-2)$-vectors of $T_\En$ lie in one $\Gamma_{\En,2}$-orbit, so such an $a$ exists. AEGS Definition 2.6 defines $\Gamma_{\En,2}$ precisely as the restrictions of K3 isometries commuting with the Enriques involution and fixing the degree-two polarization. Hence composition by $a$ preserves all degree-two marking compatibility conditions. No isometry outside $\Gamma_{\En,2}$ is used, and no normalized-closure theorem is invoked.

- **<1>2. The underlying stable pair and vanishing class are unchanged.** AEGS Example 4.14 supplies the K3 Kulikov model, the Enriques dlt quotient and the stable contraction, as summarized by @ex:ias-cusp-five-stable-limit. The folded labels $12$ and $13$ both have zero monodromy coordinate, so both root conditions are compatible with that model. The second marked root is $h_1\delta=a(h_0\delta)=r_{13}$, and
  $$
  h_1^{-1}(r_{13})=(a\circ h_0)^{-1}(r_{13})=h_0^{-1}(r_{12}).
  $$
  Thus both markings represent the same actual vanishing class. The K3 family, Enriques dlt quotient and KSBA stable pair are unchanged; only the permitted target marking has changed.

- **<1>3. No element of the actual $\Gamma_{\Co,2}$ carries $r_{12}$ to $r_{13}$.** Projection to $W=A_{U(2)}$ gives
  $$
  q_W(r_{12}/2)=1,\qquad q_W(r_{13}/2)=0,\qquad (\eta_5/2)|_W=0.
  $$
  Here $q_W(x,y)=xy$ over $\mathbb F_2$. Every element of $R_{\gent}$ preserves $W$ and $q_W$, so the same is true for the actual $\Gamma_{\Co,2}=R_{\gent}\cap\Orth^+(T_\Co)$. Signs vanish in the exponent-two discriminant group, and cusp translations do not change the last displayed zero projection. Thus $r_{12}$ and $r_{13}$ have different $\Gamma_{\Co,2}$-orbits, as independently certified by exact computation in `computations/reports/coble_650-cusp-five-marking-audit.py` and by @prop:coble-root-orbits-cusp-five.

- **<1>4. Q.E.D.** Steps <1>1 and <1>2 give two permitted decorations with exactly the same stable pair, and <1>3 distinguishes their root orbits. The common cone @thm:face-irrelevant-marking(3) is not used as a substitute for the actual stable pair: it is unchanged along with the fibre itself.
:::
