"""
FORM analysis of a limit-state function that only depends on the random variables.

    g(X1, X2) = X1**2 - 2*X2

* X1 is lognormal with mean 10 and standard deviation 2.
* X2 is Gumbel (largest value) with mean 20 and standard deviation 5.
* The correlation coefficient of X1 and X2 is 0.5 (Nataf transformation).

No finite element model is needed. The structure of the script is the same as for a finite
element reliability analysis: random variables -> parameters -> limit-state function ->
function / gradient evaluators -> design point search -> FORM analysis.

Reference result (independent check with NumPy / SciPy and the Nataf transformation):
beta = 2.686, pf = 3.6e-3. A Monte Carlo simulation with the same random variables gives
pf = 4.1e-3, which indicates the error of the linearization at the design point.
"""
import openseespy.opensees as ops

ops.wipe()
ops.wipeReliability()
ops.model('basic', '-ndm', 1)   # the domain is needed for the parameters

# --- random variables and their correlation
ops.randomVariable(1, 'lognormal', '-mean', 10.0, '-stdv', 2.0)
ops.randomVariable(2, 'gumbel', '-mean', 20.0, '-stdv', 5.0)
ops.correlate(1, 2, 0.5)
ops.probabilityTransformation('Nataf')

# --- parameters: carry the value of each random variable into the limit-state function
ops.parameter(1, 'randomVariable', 1)
ops.parameter(2, 'randomVariable', 2)

# --- limit-state function and its gradient
ops.performanceFunction(1, 'par[1]**2 - 2*par[2]')
ops.gradPerformanceFunction(1, 1, '2*par[1]')
ops.gradPerformanceFunction(1, 2, '-2')

# --- evaluators and the design point search
ops.functionEvaluator('Python')
ops.gradientEvaluator('Implicit')      # use the expressions above; 'FiniteDifference' gives the same answer
ops.startPoint('Mean')
ops.stepSizeRule('Fixed', '-stepSize', 1.0)
ops.searchDirection('iHLRF')
ops.reliabilityConvergenceCheck('Standard', '-e1', 1.0e-6, '-e2', 1.0e-6, '-print', 0)
ops.findDesignPoint('StepSearch', '-maxNumIter', 30)

# --- FORM
ops.runFORMAnalysis('ReliabilityToyFORM.out')

print('beta   =', ops.betaFORM[1])
print('pf     =', ops.pfFORM[1])
for rv in ops.getRVTags():
    print(f'RV {rv}: x* = {ops.designPointXFORM[1, rv]:.4f}, u* = {ops.designPointUFORM[1, rv]:.4f}, '
          f'alpha = {ops.alphaFORM[1, rv]:.4f}, gamma = {ops.gammaFORM[1, rv]:.4f}')
