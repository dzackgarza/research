# Scoped component-period and conductor counterexample for research #669

## 0. Scope and result

This note does **not** construct a Kulikov smoothing or an adapted model on the accepted marked cusp-245 family.  It proves two self-contained facts about the explicit abstract `F_4` component and its glued quotient:

1. Its normalized-conductor period and four distinguished coordinates are exact: the period is `j=1728`.  Consequently this object cannot be the central stable fibre of an accepted degeneration whose Baily--Borel Type-II modulus is not `1728`.  This is a precise counterexample to promoting the abstract component to such an accepted realization.  The toroidal boundary point in `../../669-marked-cusp245-arc/work/corrected-cusp245-marking.md`, Section 4, may be chosen away from `j=1728`; its proper-graph curve construction and the later finite extensions preserve that boundary modulus.  If an accepted point has `j=1728`, this argument gives no obstruction; a genuine smoothing and gluing comparison would still have to be supplied.
2. On the abstract component, the actual root-retaining `0<kappa<1` contraction is different from the published quarter-point `kappa=1` contraction.  I prove the required positivity, identify the retained normalization and conductor pushout, and give the exact branch/conductor/ramification coefficients.  This is an abstract component calculation, not an asserted cusp-245 smoothing.

The exact acceptance clause defeated by using this component at a non-1728 accepted point is the **genuine-realization and explicit four-point/gluing requirement** in `prob:cusp2-245-stable-conductor-comparison`.  Independently, replacing the required `0<kappa<1` model by the quarter-point model violates the prescribed-generic-pair/KSBA-comparison clause in `prob:stable-proj` and `prob:cusp2-equivariant-contraction`.  No universal nonexistence theorem, and no assertion about the original global-dlt question or condition (A), is made.

## 1. Input equations and the three different divisors

On the negative-section complement of `Y=F_4`, the double cover used in the abstract component is

```
z^2=a(x)w^2+c_t(x),       a=x^4+1,
c_t=q(x)((x-1)^2+t(x+1)^2),   q=1+x^2+x^4+x^6+x^8+x^10.
```

Its boundary `E` has equation `s^2=a(x)` and involutions

```
delta(x,s)=(x,-s),       sigma(x,s)=(x^-1,s/x^2).
```

For `t != 0`, `sigma` has exactly four fixed points, all on `E`.  For `t=0`, let `V -> S_0` be the minimal resolution of the unique `A_1` point, `E_0` its exceptional curve, and `R` the strict transform of the double-cover ramification.  The component computation gives

```
H=R+E_0,   H^2=16,   R^2=14,   R.E_0=2,   E_0^2=-2,
K_V=-E,    E_0 cap E = empty,
```

and `H` is big and nef with `E_0` as its unique null curve.  On `V`, `sigma` fixes `E_0` pointwise and fixes four isolated points on `E`; `delta` fixes `R`, not `E_0`.  Indeed, in the standard smooth presentation of the `A_1`, the lifts are respectively scalar `i` and (up to the presentation involution) `(u,v) |-> (u,-v)`, so `delta` and `delta sigma` act nontrivially on `E_0=P^1`.  Thus `delta sigma` has no divisorial fixed component.  The second end in `gluing.md` likewise has only isolated `sigma`-fixed points on its boundary and two `delta`-fixed ruling fibres.

Write `psi:V -> W=V/sigma`, and put

```
C_0=psi(E_0),     D=psi(E),     R_W=psi(R).
```

These have different roles:

* `C_0` is the **normalized-cover quotient branch curve**, with `psi^*C_0=2E_0`;
* `D` is the **normalized conductor**, with `psi^*D=E` and four boundary `A_1` points;
* `R_W` is the **deck-ramification image**, with `psi^*R_W=R` in codimension one.

There is no additional diagonal branch divisor on this abstract retained normalization: the complete divisorial fixed locus of `sigma` is `E_0`, and that of `delta` is `R`.  The isolated fixed points and the normalized conductor must not be listed as extra ramification divisors.

## 2. The normalized conductor and its four coordinates

I compute `D=E/sigma` directly.  Set

```
xi=x+x^-1,          rho=s/x.
```

Both functions are `sigma`-invariant.  Since `x^2-xi*x+1=0` and `s=x*rho`, the field `C(E)` has degree at most two over `C(xi,rho)`.  It already has degree two over the `sigma`-fixed field, so

```
C(D)=C(xi,rho),       rho^2=xi^2-2,
```

where the equation follows from `s^2=x^4+1`.  Its smooth projective model is a conic, hence `P^1`.  Put

```
u=xi-rho.
```

On the affine conic `(xi-rho)(xi+rho)=2`, so `u` is a global coordinate on the smooth projective conic; the two points at infinity of the affine model have `u=0, infinity`.

Over `E`, the four fixed points of `sigma` are `(x,s)=(±1,±sqrt(2))`, with all four sign choices.  Their images on `D` are exactly

```
(2,sqrt2), (2,-sqrt2), (-2,sqrt2), (-2,-sqrt2)
```

in `(xi,rho)`, and therefore

```
u in {2-sqrt2, 2+sqrt2, -2+sqrt2, -2-sqrt2}.
```

These are the four distinguished points on the **normalized conductor**, not on the negative section `C` and not four points on the unnormalized conductor after the second pencil has been collapsed.

For comparison, the `delta`-ramification intersection with `D` is different.  It comes from `s=0`, `x^4=-1`, hence `rho=0` and `xi^2=2`.  It therefore has coordinates `u=±sqrt2`, disjoint from the preceding four-point set.

Order the four conductor points as

```
u1=2-sqrt2, u2=2+sqrt2, u3=-2+sqrt2, u4=-2-sqrt2.
```

The Mo"bius transformation sending `u1,u2,u3` to `0,1,infinity` sends `u4` to

```
lambda = ((u4-u1)(u2-u3))/((u4-u3)(u2-u1))
       = ((-4)*4)/((-2sqrt2)*(2sqrt2)) = 2.
```

Thus the Legendre orbit is `{-1,1/2,2}` and

```
j = 256(lambda^2-lambda+1)^3/(lambda^2(lambda-1)^2)
  = 256*27/4 = 1728.
```

The double cover of `D` branched at these four points is the original `E`; this is not a quotient by a nonzero translation or a two-isogenous replacement.

## 3. Exact period obstruction to the proposed identification

A comparison of the full marked cover families identifies their
upstairs stable K3 limits. [@AET23, arXiv:1903.09742v3, Theorem 3.17 and its proof]
recovers the Baily--Borel Type II modulus from that stable K3
limit: the elliptic double curve is retained in the normalization
data, or is recovered by resolving the corresponding elliptic
singularity if it is contracted. In the displayed abstract
pushout, the normalized conductor cover is the explicit
elliptic curve \(E\) computed in Section 2. Hence the proposed
full marked comparison forces
\[
 j(p)=j(E)=1728.
\]
This argument uses the cover and its actual normalization data.
A bare Coble quotient is not assigned this modulus by invoking
an Enriques conductor theorem outside its hypotheses.

The toroidal divisor over the 245 Baily--Borel curve has points
with \(j(p)\ne1728\). Choose one in the algebraic construction
of corrected-cusp245-marking.md, Section 4: the proper graph
closure of the actual level family surjects onto the toroidal
compactification, and the constructed curve has its puncture
in that actual family. Finite extensions preserve the chosen
central point and its elliptic modulus. Thus the proposed full
marked identification with this abstract object is impossible
at those points. This conclusion does not require freeness of
a residual coarse quotient or contact one of an algebraic arc.

Accordingly, the abstract `F_4` object is a **scoped countermodel** to the proposed promotion “the displayed component and gluing are the actual accepted stable central object.”  It does not rule out a different component at `j=1728`, or even this component there together with a newly proved smoothing.  The remaining false/unsupported input in the candidate is exactly the genuine marked realization in `prob:cusp2-245-stable-conductor-comparison`, including that point's component period and gluing—not the local quotient equations themselves.

## 4. The normalized log canonical class has exact order two

This checks that the abstract component is not being rejected for a spurious index-one reason.  For `t != 0`, let `q_t:S_t -> Z_t=S_t/sigma`.  It is unramified in codimension one, so

```
q_t^*(K_Z_t+D_t)=K_S_t+E=0.
```

The component calculation gives `2(K_Z_t+D_t)~0`.  It is not linearly trivial.  To see this, let `Theta` be a nowhere-zero global section of the trivial bundle `K_S_t+E`.  Since `S_t` is connected and projective, `sigma^*Theta=chi Theta` for a nonzero scalar `chi`.  At a fixed point on `E`, choose local coordinates `(u,v)` with `E={u=0}` and `sigma(u,v)=(-u,-v)`.  Write `Theta=h*du wedge dv/u`, where `h` is regular and nonvanishing at the point.  Evaluating `h` there gives

```
sigma^*(du wedge dv/u) = -du wedge dv/u,       chi=-1.
```

If `K_Z_t+D_t` were trivial, pulling back a nowhere-zero downstairs section would instead give a `sigma`-invariant nowhere-zero section upstairs, hence `chi=1`, a contradiction.  Hence its order is exactly two, as required for the abstract index-two normalized component.

## 5. The actual root-retaining abstract contraction for `0<kappa<1`

This section identifies what happens if one retains the root on the **abstract component only**.  It supplies no accepted-family comparison.

First `R` is irreducible.  It is the strict transform of the central branch curve `a(x)w^2+c_0(x)=0`.  Let `ell` be a linear factor of `q` over `C` at a simple root.  Since `gcd(a,c_0)=1`, `ell` does not divide `a`; since `q` is squarefree and the root differs from `1`, `ell^2` does not divide `c_0=q(x)(x-1)^2`.  Eisenstein's criterion in `C[x][w]` therefore proves irreducibility.  The ramification upstairs is isomorphic to the branch curve under `z=0`, so its strict transform `R` is irreducible as well.

Since `R` is an irreducible curve with `R^2=14>0`, it is big and nef: its intersection with a distinct irreducible curve is nonnegative, and its self-intersection is positive.  For `0<kappa<1`, put

```
B_kappa=R+kappa E_0=kappa H+(1-kappa)R.
```

For a curve `C != E_0`, `H.C>0` and `R.C>=0`, so `B_kappa.C>0`.  Also

```
B_kappa.E_0=2(1-kappa)>0,
B_kappa^2=14+4kappa-2kappa^2>0.
```

Nakai--Moishezon, after clearing denominators, proves that `B_kappa` is **ample**, not merely big and nef.  On the resolved quotient define

```
L_kappa=K_W+D+((1+kappa*epsilon)/2)C_0+epsilon R_W.
```

The exact Hurwitz formula gives

```
psi^*L_kappa=K_V+E+epsilon B_kappa=epsilon B_kappa.
```

Therefore the normalized pair is dlt/lc by the explicit `A_1` and SNC calculation, and its log canonical divisor is ample by finite descent.  In particular

```
L_kappa.C_0=2 epsilon(1-kappa)>0,
L_kappa^2=(epsilon^2/2)B_kappa^2
          =epsilon^2(7+2kappa-kappa^2).
```

No curve on this retained normalized component is contracted by its log canonical model.

The second-end gluing is now forced by the same section computation as in `gluing.md`, but with `V` in place of `S_0`.  Since `E_0 cap E=empty`, `B_kappa|_E=H|_E` for every `kappa`; so the old effective restriction to the second end is unchanged.  Ampleness on `V`, Serre vanishing on `V`, and the complete second-pencil linear system on the other end give the stable pushout

```
Xbar_kappa = V  \sqcup_{p_2:E -> P}  P
```

(set-theoretically, `V` with `E` mapped by `p_2`, together with `P`; the formula denotes the Ferrand pushout).  After quotienting by `sigma`, the retained normalization is `W=V/sigma`, with the same reduced conductor `D`, two pinch points, and two index-two crossing points computed in `gluing.md`.  The root branch `C_0` remains an interior curve, disjoint from `D`.  Finite-cover descent proves the glued pair slc and its polarization ample.  There is no quarter point on this root-retaining central object.

At `kappa=1`, instead, `B_1=H` has `H.E_0=0`; the root is contracted and one recovers `S_0` and the `1/4(1,1)` point of `Q=S_0/sigma`.  On `mu:W -> Q`, the component identities are

```
K_W=mu^*K_Q-(1/2)C_0,
mu^*R_Q=R_W+(1/2)C_0.
```

Consequently the log crepant pullback is exactly

```
mu^*(K_Q+D_Q+epsilon R_Q)
 =K_W+D+((1+epsilon)/2)C_0+epsilon R_W.
```

The required coefficient is `(1+kappa*epsilon)/2`; equality with `(1+epsilon)/2` occurs precisely at `kappa=1`.  So, on this abstract component, retaining the positive-degree root for `0<kappa<1` and contracting `C_0` over the quarter point are different models.  The latter cannot be substituted for the former without changing the accepted generic-pair and stable-Proj clause.

## 6. Exact verification

The independent exact-arithmetic verifier is `verify_component_comparison.py`, run in this directory by

```
PYTHONDONTWRITEBYTECODE=1 python3 verify_component_comparison.py
```

with exit status `0`.  Its retained output `verify_component_comparison.out` includes

```
fixed-point coordinates u = xi-rho: [2 - sqrt(2), sqrt(2) + 2, -2 + sqrt(2), -2 - sqrt(2)]
Legendre parameter after (q1,q2,q3) -> (0,1,oo): 2
j(D cover): 1728
Legendre orbit check: {1/2, 2, -1}
B_kappa^2 = -2*kappa**2 + 4*kappa + 14
B_kappa.E0 = 2 - 2*kappa
normalized quotient volume/epsilon^2 = -kappa**2 + 2*kappa + 7
8 - volume/epsilon^2 = (kappa - 1)**2
kappa=1/2: B^2=31/2, B.E0=1, quotient volume/eps^2=31/4
quarter/root coefficient equality ... iff [1]
ALL EXACT CHECKS PASS
```

The small independent hand checks are `lambda=2` from the two displayed cross-ratio quotients in Section 2, `j=256*27/4=1728`, and at `kappa=1/2`,

```
(R,E_0).B_{1/2}=(14,2)+(1/2)(2,-2)=(15,1),
```

which respectively give `R.B_{1/2}=15`, `E_0.B_{1/2}=1`, and hence `B_{1/2}^2=15+1/2=31/2`.

## 7. Final scope

The exact normalized conductor period and distinguished coordinates, the order-two check, and the root-retaining abstract contraction are proved above.  The local `A_1`/`1/4(1,1)` and Ferrand calculations in the source are not withdrawn.  What fails is their use as an identified accepted cusp-245 model: at every accepted non-1728 Type-II modulus there is an explicit normalized-conductor counterexample, and for `0<kappa<1` the quarter contraction has the wrong root weight.  A special-`1728` smoothing and comparison, or a different actual component carrying the accepted period and gluing, remains an open construction rather than a consequence of this note.
