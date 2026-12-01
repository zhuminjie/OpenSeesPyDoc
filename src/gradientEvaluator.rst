.. include:: sub.txt

===========================
 gradientEvaluator command
===========================

.. function:: gradientEvaluator(type, '-pert', pert)

   Define how the gradient of the limit-state function with respect to the random
   variables is computed. A function evaluator must be defined first.

   ================   =========================================================================================================================================================================================================================================================================
   ``type`` |str|     type of gradient evaluator:

                      * ``'FiniteDifference'``  forward finite differences. The structural analysis is repeated for each perturbed random variable
                      * ``'Implicit'``  uses the expressions given with ``gradPerformanceFunction``; one expression is required for every random variable of each limit-state function, otherwise the gradient computation fails. The expressions can use the response sensitivities of the direct differentiation method (DDM). ``'OpenSees'`` is accepted as a synonym, but it requires that an integrator (``integrator`` or ``analysis``) already exists
   ``pert`` |float|   accepted for compatibility but currently ignored. The forward-difference step of each random variable is 0.001 times its standard deviation
   ================   =========================================================================================================================================================================================================================================================================

.. note::

   ``'FiniteDifference'`` works for any model but costs one extra analysis per random
   variable per iteration. ``'Implicit'`` with DDM is much cheaper for models with many
   random variables, but requires that all elements and materials involved implement the
   sensitivity methods. See :doc:`sensitivityex` for how to check DDM against finite
   differences.

Examples
--------

Example:

.. code-block:: python

   ops.gradientEvaluator('FiniteDifference')

Example:

.. code-block:: python

   ops.gradientEvaluator('Implicit')
