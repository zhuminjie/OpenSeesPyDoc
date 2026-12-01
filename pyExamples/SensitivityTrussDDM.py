"""
Response sensitivity of an elastic truss: DDM compared with a finite difference and with the exact derivative.

A truss element (length L, area A, elastic modulus E) is loaded by an axial force P at the free node.
The displacement of the free node is

    U = P*L/(E*A)     ->     dU/dE = -U/E,    dU/dA = -U/A,    dU/dP = U/P

The sensitivities with respect to E and A are computed with the direct differentiation method
(``sensitivityAlgorithm`` + ``sensNodeDisp``) and compared with a forward finite difference
that re-runs the model with a perturbed value and with the exact derivative above.
"""
import openseespy.opensees as ops

L, A, E, P = 144.0, 25.0, 30000.0, 25.0


def run(E=E, A=A, ddm=False):
    """Build and analyze the model in one load step. Returns U (and dU/dE, dU/dA if ddm)."""
    ops.wipe()
    ops.model('basic', '-ndm', 2, '-ndf', 2)
    ops.node(1, 0.0, 0.0)
    ops.node(2, L, 0.0)
    ops.fix(1, 1, 1)
    ops.fix(2, 0, 1)
    ops.uniaxialMaterial('Elastic', 1, E)
    ops.element('truss', 1, 1, 2, A, 1)
    ops.timeSeries('Linear', 1)
    ops.pattern('Plain', 1, 1)
    ops.load(2, P, 0.0)

    if ddm:
        ops.parameter(1, 'element', 1, 'E')   # parameter 1: elastic modulus of the material of element 1
        ops.parameter(2, 'element', 1, 'A')   # parameter 2: cross-sectional area of element 1

    ops.constraints('Plain')
    ops.numberer('Plain')
    ops.system('BandGeneral')
    ops.test('NormDispIncr', 1.0e-12, 10)
    ops.algorithm('Newton')
    ops.integrator('LoadControl', 1.0)
    ops.analysis('Static')
    if ddm:
        ops.sensitivityAlgorithm('-computeAtEachStep')   # sensitivities are computed at the end of each step

    ops.analyze(1)
    U = ops.nodeDisp(2, 1)
    if ddm:
        return U, ops.sensNodeDisp(2, 1, 1), ops.sensNodeDisp(2, 1, 2)
    return U


U, dUdE, dUdA = run(ddm=True)

h = 1.0e-4
dUdE_fd = (run(E=E*(1 + h)) - run(E=E*(1 - h))) / (2*E*h)   # central difference
dUdA_fd = (run(A=A*(1 + h)) - run(A=A*(1 - h))) / (2*A*h)

print(f'U                = {U:.6e}   (exact {P*L/(E*A):.6e})')
print(f'dU/dE   DDM      = {dUdE:.6e}   finite difference = {dUdE_fd:.6e}   exact = {-U/E:.6e}')
print(f'dU/dA   DDM      = {dUdA:.6e}   finite difference = {dUdA_fd:.6e}   exact = {-U/A:.6e}')
