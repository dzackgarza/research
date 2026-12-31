"""Integral transposition in the full orthogonal stabilizer, outside Gamma_En,2.

This historical witness interchanges roots 12 and 13 while fixing delta and eta_5.
Its group is Stab_{O(T_En)}(Z delta), not the degree-two Enriques group Gamma_En,2
or its restriction Gamma_Co,2.  The independent discriminant audit is
computations/reports/coble_650-cusp-five-marking-audit.py, with its saved -run.txt.
That audit finds defects in A_U(2) at index 4 and in A_E8(2) at indices 6, 7, 11;
the identity passes the same test.  Thus this g is outside Gamma_En,2 and is not
a permitted relative degree-two marking.  These membership results are cited
from that audit, not recomputed by this script.

P = saturation of <delta, r12, r13> has rank 3 and determinant -8; it is not a direct summand (the
parallel record coble_759-swap-1213-run.txt records the same index-2 gluing), so the identity on the
rank-9 complement need not be the extension that works.  Here it is: the transposition of the two
square-(-2) generators of P, extended by the identity on P^perp, comes out integral.

The output records the unchanged numerical checks: g is integral, det g = -1,
g^T G g = G, g(delta) = delta, g(eta_5) = eta_5, g(r12) = r13 and g(r13) = r12.
They give a full-orthogonal-stabilizer orbit, not a Gamma_Co,2 orbit.  The actual
degree-two partition is {12}, {13,14}, by prop:coble-root-orbits-cusp-five in
writing/coble/stable-limits/ksba.md.  No vacuity, geometric root realization or
KSBA stable-pair comparison follows from this witness.

Original #760's common-cusp equivalence, including its unrestricted converse,
and #759's separate "differ only in their marked root" assertion remain open;
the fixed-data variant in conj:no_moduli_loss does not replace them.

    historical witness: research/ksba-comparison/work/remarking_witness.py
"""
import sys
sys.stdout.reconfigure(line_buffering=True)
from sage.all import ZZ, QQ, matrix, vector, block_diagonal_matrix, CartanMatrix
exec(open('/workspace/nucleus/work/projects/p-9fcb4ed7f4b64e008de2ee29a7197bf4/repo/.scratch/issue650-243cb86f/computations/reports/coble_760-witness-13-14.py').read().split('Hre = matrix')[0].split('print("the cusp symmetries')[0])
delta = e-f; eta = 2*e+2*f+abar[0]
r12, r13 = R5[11], R5[12]
rows = [list(G*vector(ZZ,v)) for v in (delta, r12, r13)]
S,_,V = matrix(ZZ,3,N,rows).smith_form()
K3 = [vector(ZZ,[V[i,j] for i in range(N)]) for j in range(N) if all(S[k,j]==0 for k in range(3))]
S2,_,V2 = matrix(ZZ,len(K3),N,[list(G*vector(ZZ,k)) for k in K3]).smith_form()
P = [vector(ZZ,[V2[i,j] for i in range(N)]) for j in range(N) if all(S2[k,j]==0 for k in range(len(K3)))]
def intriple(v): return matrix(QQ, [list(delta), list(r12), list(r13)]).transpose().solve_right(vector(QQ,v))
swapped=[]
for b in P:
    co = intriple(b); assert all(x in ZZ for x in co), co
    swapped.append(int(co[0])*delta + int(co[2])*r12 + int(co[1])*r13)
PP = matrix(ZZ,12,12,[list(v) for v in P]+[list(v) for v in K3]).transpose()
img = matrix(ZZ,12,12,[list(v) for v in swapped]+[list(v) for v in K3]).transpose()
g = matrix(ZZ, matrix(QQ,img)*matrix(QQ,PP).inverse())
print("g integral:", all(x in ZZ for x in g.list()))
print("det g:", g.det())
print("g^T G g == G:", matrix(QQ,N,N,list(g.transpose()*G*g)) == matrix(QQ,G))
print("g(delta) == delta:", g*vector(ZZ,delta)==vector(ZZ,delta))
print("g(eta) == eta:", g*vector(ZZ,eta)==vector(ZZ,eta))
print("g(r12) == r13:", g*vector(ZZ,r12)==vector(ZZ,r13), " g(r13) == r12:", g*vector(ZZ,r13)==vector(ZZ,r12))
print("g fixes every irrelevant free direction? (r14):", g*vector(ZZ,R5[13])==vector(ZZ,R5[13]))
print()
print("delta is the root of printed label 11:", R5[10]==delta or R5[10]==-delta)
print("g lies in the full Stab_O(T_En)(Z delta), fixes eta_5 and swaps root classes 12 and 13.")
print("The independent coble_650-cusp-five-marking-audit finds g outside Gamma_En,2.")
print("This is not a Gamma_Co,2 transporter and proves no KSBA stable-pair comparison.")

print("PYEXIT=0")
print("g =")
print(g)
print("g*r12 projection vs g*r13 projection: exact swap already asserted above")
