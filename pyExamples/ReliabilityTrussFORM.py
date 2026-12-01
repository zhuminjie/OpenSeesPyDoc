"""
FORM, FOSM and importance sampling analysis of a truss element with a bilinear steel material.

* A truss element of length 144 in. is loaded by a horizontal force at the free node. The load
  is applied in 55 load steps (load factor 55, i.e. P = 55 * 25 kip).
* Random variables (lognormal, coefficient of variation 0.1): elastic modulus E (mean 30000 ksi),
  cross-sectional area A (mean 25 in2) and yield strength fy (mean 50 ksi).
* Limit-state function: g = 5.5 - U, the displacement U of the free node must stay below 5.5 in.
* The response gradients are computed with the direct differentiation method (DDM) at every step
  of the analysis (``-computeAtEachStep``), the function evaluator runs the analysis.

Adapted from EXAMPLES/Reliability/truss2.py of the OpenSees repository.

Note: with the mean values the displacement is about 7.5 in. (g < 0 at the mean point), so the
model is already in the failure domain at the mean point. An independent check with NumPy / SciPy
gives a design point at a distance of about 0.254 from the origin of the standard normal space
(the reliability index is therefore about -0.25: the sign is negative if g < 0 at the mean point).
The design point is about E = 29853, A = 25.34 and fy = 50.62.
"""
import openseespy.opensees as ops

ops.wipe()
ops.wipeReliability()
ops.model('basic', '-ndm', 2, '-ndf', 2)

# --- model
L = 144.0
ops.node(1, 0.0, 0.0)
ops.node(2, L, 0.0)
ops.fix(1, 1, 1)
ops.fix(2, 0, 1)

E = 30000.0
A = 25.0
fy = 50.0
ops.uniaxialMaterial('Hardening', 1, E, fy, 0.0, 100.0)   # E, sigmaY, H_iso, H_kin
ops.element('truss', 1, 1, 2, A, 1)

P = 25.0
ops.timeSeries('Linear', 1)
ops.pattern('Plain', 1, 1)
ops.load(2, P, 0.0)

ops.analysis('Static')

# --- random variables (tags need not be consecutive)
ops.randomVariable(62, 'lognormal', '-mean', E, '-stdv', 0.1*E)
ops.randomVariable(25, 'lognormal', '-mean', A, '-stdv', 0.1*A)
ops.randomVariable(33, 'lognormal', '-mean', fy, '-stdv', 0.1*fy)

# --- parameters: each connects one random variable with one value in the model
ops.parameter(12, 'randomVariable', 62, 'element', 1, 'E')
ops.parameter(13, 'randomVariable', 25, 'element', 1, 'A')
ops.parameter(14, 'randomVariable', 33, 'element', 1, 'fy')

# --- limit-state function of a finite element response: g = 5.5 - U
ops.performanceFunction(76, '5.5 - ops.nodeDisp(2, 1)')

# --- sensitivity and reliability tools
ops.sensitivityAlgorithm('-computeAtEachStep')
ops.randomNumberGenerator('CStdLib')
ops.probabilityTransformation('Nataf', '-print', 0)
ops.reliabilityConvergenceCheck('Standard', '-e1', 1e-2, '-e2', 1e-2, '-print', 1)
ops.functionEvaluator('Python', '-file', 'ops.analyze(55)')
ops.gradientEvaluator('FiniteDifference')     # or 'Implicit' together with gradPerformanceFunction
ops.searchDirection('iHLRF')
ops.meritFunctionCheck('AdkZhang', '-multi', 2.0, '-add', 10.0, '-factor', 0.5)   # used only by an Armijo step size rule
ops.stepSizeRule('Fixed', '-stepSize', 1.0)
ops.startPoint('Mean')
ops.findDesignPoint('StepSearch', '-maxNumIter', 15, '-printDesignPointX', 'designPointX.out')

# --- FORM
ops.runFORMAnalysis('ReliabilityTrussFORM.out')
for lsf in ops.getLSFTags():
    print(f'Limit-state function {lsf}: beta = {ops.betaFORM[lsf]:.4f}, pf = {ops.pfFORM[lsf]:.4e}')
    for rv in ops.getRVTags():
        print(f'   RV {rv}: x* = {ops.designPointXFORM[lsf, rv]:.4f}, alpha = {ops.alphaFORM[lsf, rv]:.4f}')

# --- FOSM
ops.runFOSMAnalysis('ReliabilityTrussFOSM.out')

# --- importance sampling. Samples are centered at the start values of the random variables (here the mean values);
#     to center them at the FORM design point, write the design point (one value per random variable, in
#     the order of definition) to a file and read it with startPoint('-file', filename).
ops.runImportanceSamplingAnalysis('ReliabilityTrussSIM1.out', '-type', 'failureProbability',
                                  '-variance', 1.0, '-maxNum', 5000, '-targetCOV', 0.01, '-print', 0)
