.. include:: sub.txt

=====================================
 reliabilityConvergenceCheck command
=====================================

.. function:: reliabilityConvergenceCheck(type, '-e1', e1, '-e2', e2, '-scaleValue', scaleValue, '-print', flag)

   Define the convergence criteria of the design-point search.

   ======================   =============================================================
   ``type`` |str|           convergence check:

                            * ``'Standard'``  both criteria must be satisfied
                            * ``'OptimalityCondition'``  optimality-condition based check
   ``e1`` |float|           tolerance on the limit-state function value, scaled by ``scaleValue`` (default 1e-3)
   ``e2`` |float|           tolerance on the distance from the design point to the line through the origin along the gradient, i.e. on the collinearity of the gradient vector and the vector of standard normal variables (default 1e-3)
   ``scaleValue`` |float|   value used to scale the limit-state function value. With the default 0.0 the scale is set by the analysis (the value at the starting point)
   ``flag`` |int|           print flag (default 1). Use 0 to suppress the convergence output of each step
   ======================   =============================================================

.. note::

   The check writes a log of every step to the file ``ConvergenceCheckLog.txt`` in the
   working directory.

Examples
--------

Example:

.. code-block:: python

   ops.reliabilityConvergenceCheck('Standard', '-e1', 1e-3, '-e2', 1e-3, '-print', 1)
