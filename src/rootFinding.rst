.. include:: sub.txt

=====================
 rootFinding command
=====================

.. function:: rootFinding(type, '-maxIter', maxIter, '-tol', tol, '-maxStepLength', maxStepLength)

   Define the root-finding algorithm, which is used by the ``'GradientProjection'``
   search direction and by the ``'Armijo'`` step-size rule to bring points back to the
   limit-state surface. The function evaluator must be defined first.

   =========================   ============================================================
   ``type`` |str|              root-finding algorithm:

                               * ``'Secant'``  secant method
   ``maxIter`` |int|           maximum number of iterations (default 50)
   ``tol`` |float|             tolerance (default 1e-3)
   ``maxStepLength`` |float|   maximum step length (default 1.0)
   =========================   ============================================================

Examples
--------

Example:

.. code-block:: python

   ops.rootFinding('Secant', '-maxIter', 50, '-tol', 1e-3)
