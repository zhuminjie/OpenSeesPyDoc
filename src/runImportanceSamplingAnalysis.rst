.. include:: sub.txt

=======================================
 runImportanceSamplingAnalysis command
=======================================

.. function:: runImportanceSamplingAnalysis(filename, '-type', type, '-variance', variance, '-maxNum', maxNum, '-targetCOV', cov, '-print', flag)

   Run an importance sampling simulation. The samples are drawn around the start values
   of the random variables (see ``startPoint`` and the ``'-startPoint'`` option of
   ``randomVariable``). For the best efficiency the start values should be the design
   point of a FORM analysis, which can be given with ``startPoint('-file', filename)``
   (a file with one value per random variable, in the order of definition; the design
   point is available in ``designPointXFORM``). The function evaluator must be defined
   first.

   ====================   ==============================================================================================================================================
   ``filename`` |str|     name of the output file
   ``type`` |str|         type of analysis (default ``'failureProbability'``):

                          * ``'failureProbability'``  estimate of the probability of failure
                          * ``'outCrossingFailureProbability'``  out-crossing failure probability
                          * ``'responseStatistics'``  statistics of the limit-state function. Sampling is then around the mean values, with ``'-variance'`` fixed to 1.0
                          * ``'saveGvalues'``  save the limit-state function values of all samples (``'-variance'`` must be 1.0)
   ``variance`` |float|   variance of the sampling density (default 1.0)
   ``maxNum`` |int|       maximum number of simulations (default 1000)
   ``cov`` |float|        target coefficient of variation of the estimated probability of failure; the simulation stops when it is reached (default 0.05)
   ``flag`` |int|         print flag (default 0)
   ====================   ==============================================================================================================================================

.. note::

   If no probability transformation or random number generator is defined,
   ``'AllIndependent'`` and ``'CStdLib'`` are created. Define
   ``probabilityTransformation('Nataf')`` first for correlated random variables.

.. note::

   The output file reports the reliability index, the estimated probability of failure,
   the number of simulations and the coefficient of variation of the estimate.

Examples
--------

Example:

.. code-block:: python

   ops.runImportanceSamplingAnalysis('is.out', '-type', 'failureProbability', '-variance', 1.0, '-maxNum', 50000, '-targetCOV', 0.02)
