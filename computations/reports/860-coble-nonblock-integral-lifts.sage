F2X.<X> = PolynomialRing(GF(2))
ZT.<T> = PolynomialRing(ZZ)
phi = {n: cyclotomic_polynomial(n, X) for n in (3, 5, 7, 9)}
assert phi[3] == X^2 + X + 1
assert phi[5] == X^4 + X^3 + X^2 + X + 1
assert phi[7] == (X^3 + X + 1)*(X^3 + X^2 + 1)
assert phi[9] == X^6 + X^3 + 1

CA = {n: matrix(ZZ, RootSystem(["A", n]).cartan_matrix()) for n in (2, 4, 6)}
CE6 = matrix(ZZ, RootSystem(["E", 6]).cartan_matrix())
B4 = matrix(ZZ, [[0, -1, 1, 1], [-1, 0, -1, 1], [1, -1, 0, -1], [1, 1, -1, 0]])
omega = {n: CA[n].inverse().column(0) for n in (2, 4, 6)}
eta_candidates = [CE6.inverse().column(j) for j in range(6)
                  if CE6.inverse().column(j).denominator() == 3]
assert eta_candidates
eta = eta_candidates[0]
assert eta.denominator() == 3
assert eta.dot_product(-CE6*eta) == -4/3
E6W = RootSystem(["E", 6]).root_lattice().weyl_group()
w9 = [w for w in E6W.conjugacy_classes_representatives() if w.order() == 9][0]
H9 = matrix(ZZ, w9.matrix())
assert H9.charpoly(T) == cyclotomic_polynomial(9, T)
assert H9.minimal_polynomial(T) == cyclotomic_polynomial(9, T)

def coxeter(n):
    A = matrix(ZZ, n, n)
    for i in range(n - 1):
        A[i + 1, i] = 1
    for i in range(n):
        A[i, n - 1] = -1
    return A

def block(matrices):
    return block_diagonal_matrix(matrices)

def qvalue(z, GE):
    zi = vector(ZZ, [ZZ(a) for a in z])
    return QQ(zi.dot_product(GE*zi) % 4)/4

def fixed_arf(qvalues, dimension):
    assert dimension % 2 == 0
    gauss = sum(1 if q == 0 else -1 for q in qvalues)
    magnitude = 2^(dimension//2)
    assert abs(gauss) == magnitude
    return ZZ((1 - gauss/magnitude)/2)

def certify(name, GD, hD, glues, scale, order, char_expected, min_expected,
            fixed_dimension, fixed_q_expected, fixed_arf_expected):
    assert hD.transpose()*GD*hD == GD
    assert abs(GD.det()) == scale^2
    generators = [scale*v for v in identity_matrix(ZZ, 11).rows()]
    generators += [scale*g for g in glues]
    H = matrix(ZZ, generators).hermite_form(include_zero_rows=False)
    assert H.nrows() == 11
    C = H.change_ring(QQ)/scale
    assert abs(C.det()) == 1/scale
    GE = C*GD*C.transpose()
    hE_rational = C.inverse().transpose()*hD*C.transpose()
    assert all(a in ZZ for a in GE.list())
    assert all(a in ZZ for a in hE_rational.list())
    GE = matrix(ZZ, GE)
    hE = matrix(ZZ, hE_rational)
    assert abs(GE.det()) == 1
    assert any(GE[i, i] % 2 == 1 for i in range(11))
    signature = QuadraticForm(QQ, GE).signature_vector()
    assert signature == (2, 9, 0), signature
    inertia = signature[:2]
    assert hE.transpose()*GE*hE == GE
    I11 = identity_matrix(ZZ, 11)
    assert hE^order == I11
    assert all(hE^(order/p) != I11 for p in prime_divisors(order))
    assert hE.multiplicative_order() == order
    G2 = GE.change_ring(GF(2))
    h2 = hE.change_ring(GF(2))
    k = G2.solve_right(vector(GF(2), GE.diagonal()))
    assert G2*k == vector(GF(2), GE.diagonal())
    assert h2*k == k
    characteristic_q = qvalue(k, GE)
    assert characteristic_q == 1/4
    functional = matrix(GF(2), [list(k*G2)])
    A0basis = list(functional.right_kernel().basis())
    assert len(A0basis) == 10
    B = matrix(GF(2), A0basis)
    assert (B*G2*B.transpose()).det() == 1
    J = matrix(GF(2), [k] + A0basis)
    assert J.is_invertible()
    H0 = matrix(GF(2), 10, 10)
    for i, b in enumerate(A0basis):
        H0[i, :] = B.solve_left(h2*b)
        assert H0[i]*B == h2*b
    new_action = J*h2.transpose()*J.inverse()
    expected_action = block_diagonal_matrix([matrix(GF(2), [[1]]), H0])
    assert new_action == expected_action
    assert J.inverse().transpose()*h2*J.transpose() == expected_action.transpose()
    assert H0.charpoly(X) == char_expected
    assert H0.minimal_polynomial(X) == min_expected
    fixed = list((H0 - 1).left_kernel().basis())
    assert len(fixed) == fixed_dimension
    F = matrix(GF(2), fixed)
    fixed_q = []
    for coefficients in VectorSpace(GF(2), fixed_dimension):
        fixed_part = vector(GF(2), 10) if fixed_dimension == 0 else coefficients*F
        z = vector(GF(2), [0] + list(fixed_part))*J
        assert h2*z == z
        assert z.dot_product(G2*k) == 0
        fixed_q.append(qvalue(z, GE))
    assert fixed_q == fixed_q_expected
    arf = fixed_arf(fixed_q, fixed_dimension)
    assert arf == fixed_arf_expected
    checked = 0
    ambient_q = []
    for f in VectorSpace(GF(2), 10):
        z = vector(GF(2), [0] + list(f))*J
        assert h2*z != z or f*(H0 - 1) == 0
        q_before = qvalue(z, GE)
        q_after = qvalue(h2*z, GE)
        assert q_before == q_after
        ambient_q.append(q_before)
        checked += 1
    assert checked == 1024
    assert fixed_arf(ambient_q, 10) == 0
    print("CASE", name)
    print("E basis H/scale =\n%s\n/%s" % (H, scale))
    print("GE =\n%s" % GE)
    print("hE =\n%s" % hE)
    print("det =", GE.det(), "signature =", inertia, "odd = True", "order =", order)
    print("char =", H0.charpoly().factor())
    print("min =", H0.minimal_polynomial().factor())
    print("characteristic q =", characteristic_q)
    print("fixed dimension =", fixed_dimension, "fixed q =", fixed_q, "fixed Arf =", arf)
    print("refinement vectors checked =", checked, "complement Arf = 0")

D17 = block([-CA[6], CA[2], -CA[2], matrix(ZZ, [[-28]])])
h17 = block([coxeter(6), coxeter(2), identity_matrix(ZZ, 2), identity_matrix(ZZ, 1)])
g17 = [vector(QQ, list(omega[6]) + [0]*4 + [3/7]),
       vector(QQ, [0]*6 + list(omega[2]) + list(omega[2]) + [0]),
       vector(QQ, [0]*10 + [1/2])]
certify("t17", D17, h17, g17, 42, 21,
        (X + 1)^2*phi[3]*phi[7], (X + 1)*phi[3]*phi[7],
        2, [0, 1/2, 1/2, 1/2], 1)

D18 = block([-CA[6], CA[2], -CA[2], matrix(ZZ, [[-7]])])
h18 = block([coxeter(6), coxeter(2), coxeter(2), identity_matrix(ZZ, 1)])
g18 = [vector(QQ, list(omega[6]) + [0]*4 + [1/7]),
       vector(QQ, [0]*6 + list(omega[2]) + list(omega[2]) + [0])]
certify("t18", D18, h18, g18, 21, 21,
        phi[3]^2*phi[7], phi[3]*phi[7], 0, [0], 0)

D22 = block([B4, -CE6, matrix(ZZ, [[-15]])])
h22 = block([coxeter(4), H9, identity_matrix(ZZ, 1)])
g22 = [vector(QQ, list(B4.inverse().column(0)) + [0]*6 + [2/5]),
       vector(QQ, [0]*4 + list(eta) + [1/3])]
certify("t22", D22, h22, g22, 15, 45, phi[5]*phi[9], phi[5]*phi[9], 0, [0], 0)

D13 = block([-CA[4], CA[2], -CA[2], diagonal_matrix(ZZ, [-1, -1, -5])])
h13 = block([coxeter(4), coxeter(2), coxeter(2), identity_matrix(ZZ, 3)])
g13 = [vector(QQ, list(omega[4]) + [0]*4 + [0, 0, 1/5]),
       vector(QQ, [0]*4 + list(omega[2]) + list(omega[2]) + [0]*3)]
certify("t13", D13, h13, g13, 15, 15,
        (X + 1)^2*phi[3]^2*phi[5], (X + 1)*phi[3]*phi[5],
        2, [0, 1/2, 1/2, 1/2], 1)

D14 = block([B4, -CA[2], -CA[2], -CA[2], matrix(ZZ, [[-15]])])
h14 = block([coxeter(4), coxeter(2), coxeter(2), coxeter(2), identity_matrix(ZZ, 1)])
g14 = [vector(QQ, list(B4.inverse().column(0)) + [0]*6 + [2/5]),
       vector(QQ, [0]*4 + 3*list(omega[2]) + [0]),
       vector(QQ, [0]*4 + list(omega[2]) + list(-omega[2]) + [0, 0] + [1/3])]
certify("t14", D14, h14, g14, 45, 15,
        phi[3]^3*phi[5], phi[3]*phi[5], 0, [0], 0)
