.. include:: sub.txt

=========================
 runFORMAnalysis command
=========================

.. function:: runFORMAnalysis(filename, '-relSens', flag)

   Run a first-order reliability method (FORM) analysis: find the design point of every
   limit-state function with the algorithm defined by ``findDesignPoint`` and compute
   the reliability index and the first-order probability of failure.

   ==================   ============================================================
   ``filename`` |str|   name of the output file
   ``flag`` |int|       with ``'-relSens', 1`` the sensitivity of the reliability index with respect to the mean and the standard deviation of the random variables is also computed and written to the file (columns ``delta`` and ``eta``)
   ==================   ============================================================

   The output file has one block for each limit-state function. It reports the value of the limit-state function at the start point and at the end point, the number of steps, the number of limit-state function evaluations, the reliability index ``beta`` and the first-order probability of failure ``pf1``. A table lists, for each random variable, the design point in the original space ``x*`` and in the standard normal space ``u*``, the gradient direction cosines ``alpha`` and the importance vector ``gamma``, which accounts for correlation.

.. note::

   The results are also available in Python dictionaries, see :doc:`reliabilityresults`:
   ``ops.betaFORM[lsfTag]``, ``ops.pfFORM[lsfTag]``, ``ops.designPointXFORM[lsfTag,
   rvTag]``, ``ops.designPointUFORM[lsfTag, rvTag]``, ``ops.alphaFORM[lsfTag, rvTag]``
   and ``ops.gammaFORM[lsfTag, rvTag]``.

.. note::

   Needed before the analysis: ``randomVariable``, ``parameter`` for each random
   variable, ``performanceFunction``, ``functionEvaluator``, ``gradientEvaluator``,
   ``startPoint``, ``stepSizeRule``, ``searchDirection``,
   ``reliabilityConvergenceCheck`` and ``findDesignPoint``.

Examples
--------

Complete FORM analysis of ``g = X1^2 - 2*X2`` with correlated lognormal and Gumbel
random variables; see also :doc:`ReliabilityToyFORM`:

.. code-block:: python

   ops.wipe(); ops.wipeReliability()
   ops.randomVariable(1, 'lognormal', '-mean', 10.0, '-stdv', 2.0)
   ops.randomVariable(2, 'gumbel', '-mean', 20.0, '-stdv', 5.0)
   ops.correlate(1, 2, 0.5)
   ops.probabilityTransformation('Nataf')
   ops.parameter(1, 'randomVariable', 1)
   ops.parameter(2, 'randomVariable', 2)
   ops.performanceFunction(1, 'par[1]**2 - 2*par[2]')
   ops.functionEvaluator('Python')
   ops.gradientEvaluator('FiniteDifference')
   ops.startPoint('Mean')
   ops.stepSizeRule('Fixed')
   ops.searchDirection('iHLRF')
   ops.reliabilityConvergenceCheck('Standard', '-e1', 1e-3, '-e2', 1e-3, '-print', 1)
   ops.findDesignPoint('StepSearch', '-maxNumIter', 10)
   ops.runFORMAnalysis('toy.out')
   print(ops.betaFORM[1], ops.pfFORM[1])
