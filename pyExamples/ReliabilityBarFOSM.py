"""
FOSM analysis of a bar with random resistance R and random load effect S.

* R is normal, mean 2000, standard deviation 135
* S is normal, mean 1700, standard deviation 200

Three limit-state functions, which describe the same failure event:

    g1 = R - S,    g2 = log(R) - log(S),    g3 = R**2 - S**2

Adapted from EXAMPLES/Reliability/bar.py of the OpenSees repository.

Reference result for g1 (independent random variables): beta = (2000 - 1700)/sqrt(135**2 + 200**2) = 1.243
and pf = Phi(-beta) = 0.107. The three functions give different first order results because FOSM
linearizes the function at the mean values, and so depends on how the limit state is written
(the lack of invariance of the first order second moment method).
"""
import openseespy.opensees as ops

ops.wipe()
ops.wipeReliability()
ops.model('basic', '-ndm', 1)

R = 2000.0
S = 1700.0

ops.randomVariable(1, 'normal', '-mean', R, '-stdv', 135.0)
ops.randomVariable(2, 'normal', '-mean', S, '-stdv', 200.0)

ops.parameter(1, 'randomVariable', 1)
ops.parameter(2, 'randomVariable', 2)

ops.performanceFunction(1, 'par[1]-par[2]')
ops.performanceFunction(2, 'log(par[1])-log(par[2])')
ops.performanceFunction(3, 'pow(par[1],2)-pow(par[2],2)')

ops.functionEvaluator('Python')
ops.gradientEvaluator('FiniteDifference')
ops.probabilityTransformation('Nataf')

ops.runFOSMAnalysis('ReliabilityBarFOSM.out')
print('See ReliabilityBarFOSM.out for the reliability index of each limit-state function.')
