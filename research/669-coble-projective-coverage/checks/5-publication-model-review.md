# Referee report, REVIEW 2 (wider coverage)
Target: `.ultramath/smx6h9o3i/m5/proof.md`, `wall_computation.py`, `wall_computation.txt`.
Verdict: **no gap found in the central theorem** (claims 1-4 as stated in its declared
scope, smooth degree-two covers). Three located non-fatal imprecisions below.
Independent arithmetic: `mixed_root_check.py` (own coordinates, run to exit 0).

## 1. What was checked, and where

### (a) Lattice and block model (exact, independent of m5's script)
Model of `prop:coble-enriques-ambient-isometry` / `prop:coble-block-compatibility`
(`the-heegner-line-and-the-coble-arithmetic-group/comparison-of-the-arithmetic-groups.md`,
ll. 420-446; `the-sign-involution.md`):

    L_K3 = U_1 (+) U_2 (+) U_3 (+) E8_1 (+) E8_2
    S_Co = Z*delta (+) Delta(U_2,U_3) (+) Delta(E8_1,E8_2)      ~ U(2)+E8(2)+<-2>
    T_Co = <zeta>   (+) Dm(U_2,U_3)    (+) Dm(E8_1,E8_2)        ~ <2>+U(2)+E8(2)
    Delta = {(x,x)}, Dm = {(x,-x)}, delta = e0-f0 (= -f^*K_S), zeta = e0+f0.

Writing e = e2+e3, f = f2+f3 (U(2) block of S_Co, e.f=2), e' = e2-e3, f' = f2-f3
(U(2) block of T_Co), H=e+f, s=e-f, t=e'-f', alpha=delta. Verified:

* H^2=4, s^2=t^2=-4, alpha^2=-2, H.s=H.t=alpha.s=alpha.t=0.
* A = 2H-alpha: A^2 = 14 = 2*deg(Yhat) = 2*7, A.s = A.t = 0, A.alpha = 2.
* **(s+t)/2 = e2 - f2 literally**, i.e. a basis vector of L_K3, so r=(s+t)/2 is
  integral *in coordinates*, without any appeal to an abstract gluing theorem;
  r^2 = -2 and **A.r = 0** (since H,t,alpha are all orthogonal to r exactly as needed).
* Discriminant blocks: q(e/2)=q(f/2)=0, q((e+f)/2)=1 and q((e-f)/2)=-1 = 1 in Q/2Z;
  q(e'/2)=q(f'/2)=0, q((e'+f')/2)=1, q((e'-f')/2)=-1 = 1. Since (e+f)/2 - (e-f)/2 = f
  in the block, each U(2) block has **exactly one** class of value 1 (mod 2Z),
  namely [s/2]=[H/2] resp. [t/2]=[(e'+f')/2]. An anti-isometry q_T o gamma = -q_S is
  injective on the block and sends value 1 to value -1 = 1, hence it sends
  [s/2] |-> [t/2]. Block compatibility (`prop:coble-block-compatibility`(1)(3), which
  is a proved Sage-checked proposition, and which also gives gamma_Co[alpha/2]=[zeta/2])
  is therefore *exactly* the input needed for r in L_K3 - and it holds.
  m5's `wall_computation.py` does not test this (see imprecision 1).
* t is primitive (coordinate gcd 1). Since t^2 = -4, the line Q*t contains no vector
  of square -2, so T_Co cap Q*t = Z*t contains no root. Hence no delta in Z_T has
  delta^perp cap D^+ = t^perp cap D^+, i.e. the Baire argument of proof.md Sec.5 that
  W_t is not swallowed by the pure (-2)-arrangement is correct. W_t is nonempty because
  t is negative, so t^perp has signature (2,8) and t^perp cap D^+ is a nonempty
  hypersurface in D^+ (sig (2,9)); the count "rank T_Co - 2 = 9" is right.

### (b) Genuine ampleness of A (the input of proof.md Sec.4)
`coble-lattice-conventions.md`, proof of `prop:one-node-period-image` ("The fibres"):
alpha_b = pihat_b^*e, H_b = pihat_b^* sigma^*O_Y(1,1), so
2H_b - alpha_b = pihat_b^*(sigma^*O_Y(2,2) - e) = pihat_b^*(-K_Yhat), Yhat = Bl_{p0}(P1xP1)
has degree 8-1 = 7, -K_Yhat ample, pihat_b finite => A ample on **every** one-node
member, not merely numerically. A is the same integral class 2H-alpha (H the degree-4
label h_M, alpha=[R]=f^*(-K_S) the ramification class, both intrinsic on the wider side
too). So Sec.4's contradiction (r^2=-2 algebraic => +-r effective; A.r=0 vs A ample)
is sound and uses no chamber choice.

### (c) The common group (the load-bearing citation)
`thm:B25` (proof-strategies-and-research-programs.md ll. 204-224): Gamma_lab =
Gamma^geom = Gamma^Hdg = Gamma^cong_{Co,2} cap Orth^+(T_Co), where Gamma_lab is defined
as the *restriction image* of ambient isometries preserving (I_Co,I_dP,H,alpha) and the
period component. `thm:gamma-co-2-comparison`(1),(4) gives R_gent = Gamma^cong_{Co,2}
and Gamma_{Co,2} = R_gent cap Orth^+(T_Co) = H of `lem:d2-degree-two-base`. Hence m5's
Gamma = R_gent cap O^+(T_Co) is the four-label group = the wider stack's H: both
period quotients are literally D^+/H. This is what makes "P_dir is Gamma-invariant"
meaningful, and it holds because Gamma_lab is a restriction image (re-marking a
label-carrying marking by a label-preserving lift stays label-carrying).
Positively: the proof is right to use the four-label group and *not* the
chamber-preserving group, which `thm:chamber-subscript-image` shows is strictly smaller
at b_star and would not preserve P_dir as defined (no chamber in its definition).

### (d) Realization, Torelli, density
`lem:d2-degree-two-base`(2): the wider smooth image in D^+/H is **exactly**
(D^+ minus Z_T)/H, and every point of it "is realized by an actual polarized cover with
these two integral labels" (alpha, h_M). Its realization input, AEH Lemma 2.7(1) (read
in `aeh-nonsympK3.txt` ll. 232-250), assumes precisely (i) x in D_rho minus Delta_rho,
Delta_rho ranging over roots of (L^G)^perp = T_Co, i.e. Z_T, and (ii) the existence of
an **ample** line bundle with class in L^G - supplied by the chamber argument of that
proof, not just a nef combination. So the test objects at W_t minus Z_T are genuine
smooth Coble covers (AEH's sigma exists, L^G = S_Co is the invariant lattice, the
quotient is smooth Coble by `thm:coble-period-surjectivity`), and they are special:
t in Pic, so Pic superset-of <S_Co, t>. `thm:coble-degree-two-torelli` gives the
bijection on isomorphism classes of the *wider* problem with (D^+ minus Z_T)/H, which is
what (2) and (4) need; no direct-stack Torelli is required. Density/openness of
W_t minus Z_T: countable, locally finite proper closed analytic subsets + Baire, correct.

### (e) The two questions flagged in the task
*Q: can P_dir differ from the intrinsic wider K2 without destroying nonsurjectivity?*
P_dir is the set of periods of all label-carrying markings of one-node tuples, so
P_dir/Gamma is the exact direct period image, and it is Gamma-invariant. Nothing weaker
is used: if Q = F(b) then x_Q = gamma x_b with gamma in H, and Gamma-invariance gives
x_Q in P_dir; x_Q is in W_t by choice, so x_Q in P_dir cap W_t contradicts (1). The
wider set being strictly larger than P_dir is exactly the point, not a defect.
*Q: must the W_t test objects be genuine smooth Coble surfaces?* Yes, and they are; the
counterexample would collapse if the realization stopped at K3s-with-involution, since
K_2^an is a stack of covers of Coble surfaces. The two labels alpha (=[R]) and h_M are
part of the realization, so A = 2h_M - alpha is defined on the test objects too, and
A.r = 0 there - consistent, since A need not be ample off the direct locus (r effective,
A.r = 0). That is a self-consistency check the proof earns but does not state.

## 2. Located imprecisions (none of them break the argument)

1. `wall_computation.py`, `Ar = ip(H, s)` and output line
   `r^2 = -2 ; A.r = 0`. `ip(H,s)` is H.s, not A.r; A.r=0 is asserted nowhere in the
   script (it is true, because H.t = alpha.t = alpha.s = 0; I recomputed it in
   `mixed_root_check.py`). The printed "All exact assertions passed" therefore does not
   cover the one pairing that the ampleness contradiction needs. A referee will ask for
   that line to be replaced by `A.r = ip(2H-alpha, r)`.
2. proof.md Sec.5, "Since P_dir is Gamma-invariant, a representative in that same orbit
   would lie in P_dir cap W_t". The invariant set is P_dir; **W_t is not Gamma-invariant**.
   Witness: t+zeta has square -2, pairs with t by -4, and its reflection lies in
   Otilde(T_Co) (all pairings of t and zeta with the dual classes of the two relevant
   discriminant blocks are integral) hence in Gamma, yet it sends t to -3t-4*zeta. The
   deduction is still correct, but only because the representative in question is x_Q
   itself; the sentence should say so, or a reader may reinstate it as gamma(W_t)=W_t,
   which is false.
3. proof.md Sec.3, "re-marking a tuple by a label-preserving ambient isometry changes
   neither the tuple nor any of the calculations below". Gamma-invariance of P_dir is
   the citation to `thm:B25`'s restriction-image definition, not a self-evident remark;
   the one-line justification is true but is exactly where the whole of claim (3) rests.
   (Related: it must not be strengthened to the chamber-preserving group.)

## 3. What was NOT checked, and does not need to be
No KSBA/degeneration, no cusp 245, no D16 conductor statement, no stable-pair
classification was consulted; proof.md Sec.7 correctly disclaims them. The
source-level statements used are exactly the ones m5 cites plus
`prop:gamma-cong-eq-heegner` and `prop:coble-block-compatibility` behind `thm:B25`.
Terminology mismatch only: "Target-B" does not occur anywhere in
`.scratch/669-referee/main/writing/coble/` at this revision; the objects named are the
D2b / wider smooth polarized problem.
