# Counterexample to marked-root boundary Torelli at cusp $5$

**Claim.** Let $\xi$ be the AEGS cusp-five degeneration of `ex:ias-cusp-five-stable-limit`. Choose a permitted Enriques marking $h_0$ with $h_0\delta=r_{12}$. By `thm:b2-zero-cusps` and `thm:cusp-diagram-tco(1)`, there are $h_0,a$ in the cusp-line stabilizer of $\Gamma_{\mathrm{En},2}$ with $h_0\delta=r_{12}$ and $a r_{12}=r_{13}$. Put $h_1=a\circ h_0$. The marked degenerations $(\xi,h_0)$ and $(\xi,h_1)$ have exactly the same stable pair and literal cusp line, but their marked roots are $r_{12}$ and $r_{13}$, in different actual $\Gamma_{\mathrm{Co},2}$-orbits. Hence `conj:no_moduli_loss` and the forward implication of its boundary Torelli formulation are false.

- **Assume:** the Enriques-marking convention of `rmk:coble-marking-conventions` and the cusp-five degeneration of `ex:ias-cusp-five-stable-limit`.
- **Prove:** the displayed counterexample.

- **<1>1.** Both markings are permitted and preserve the literal cusp line.
  - Proof: The B2 pair theorem and `thm:cusp-diagram-tco(1)` put $(\eta_5,\delta)$, $(\eta_5,r_{12})$ and $(\eta_5,r_{13})$ in one $\Gamma_{\mathrm{En},2}$-orbit, because there is exactly one Coble $0$-cusp over Sterk's cusp five. Choose $h_0,a$ in its cusp-line stabilizer with the displayed root actions. AEGS Definition 2.6 consists of the restrictions of K3 isometries that commute with the Enriques involution and fix the degree-two polarization. Hence composition by $a$ preserves every compatibility condition for a degree-two marking, and both preserve $\ZZ\eta_5$. This uses no isometry outside $\Gamma_{\mathrm{En},2}$ and no normalized-closure assertion.

- **<1>2.** The second marked root is $r_{13}$, and the cusp is unchanged.
  - Proof: By definition $h_1\delta=a(h_0\delta)=a r_{12}=r_{13}$. The same underlying degeneration has the same cusp and the same actual vanishing class. The two markings give two representatives of that one geometric object, exactly the distinction that `rmk:coble-marking-conventions` makes between a marked root and the underlying stable pair. AEGS Example 4.14 supplies the actual model, and its folded-label lengths at $12$ and $13$ are both zero, independently confirming compatibility there.

- **<1>3.** The two roots are not equivalent under the actual $\Gamma_{\mathrm{Co},2}$.
  - Proof: Projection to $W=A_{U(2)}$ gives $q_W(r_{12}/2)=1$ and $q_W(r_{13}/2)=0$, with $\eta_5/2$ projecting to zero. Every element of $R_{\mathrm{gent}}$ preserves $W$ and its quadratic form, hence so does $\Gamma_{\mathrm{Co},2}=R_{\mathrm{gent}}\cap O^+(T_{\mathrm{Co}})$. Signs vanish in the exponent-two discriminant group, and cusp translation changes no projected value. Therefore no element of the actual group transports the second marked root to the first, consistent with `prop:coble-root-orbits-cusp-five`.

- **<1>4.** Q.E.D.
  - Proof: The stable pair is identical, while the smaller root-transport group cannot identify the two decorations. A decorated semitoroidal comparison that retains these two boundary data therefore cannot be identified with the unnormalized KSBA boundary of stable pairs. The normalized-closure theorem and #671 Target B are not asserted or affected.
