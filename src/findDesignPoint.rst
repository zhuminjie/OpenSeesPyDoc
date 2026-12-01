.. include:: sub.txt

=========================
 findDesignPoint command
=========================

.. function:: findDesignPoint(type, '-maxNumIter', maxNumIter, <print option>)

   Define the algorithm that finds the design point (the most probable failure point).
   The function evaluator, gradient evaluator, step-size rule, search direction and
   reliability convergence check must all be defined before this command.

   ====================   ===================================================================================================================================
   ``type`` |str|         design-point algorithm:

                          * ``'StepSearch'``  search with a step size and a step direction
   ``maxNumIter`` |int|   maximum number of iterations (default 100)
   ``print option``       optional output of points to a file; each option is followed by a file name:

                          * ``'-printAllPointsX'``, ``'-printAllPointsY'``  all points of the search, in the original (X) or in the standard normal (Y) space
                          * ``'-printDesignPointX'``, ``'-printDesignPointY'``  the design point
                          * ``'-printCurrentPointX'``, ``'-printCurrentPointY'``  the current point at each step
   ====================   ===================================================================================================================================

.. note::

   The command only defines the algorithm. The search is carried out by
   ``runFORMAnalysis``.

Examples
--------

Example:

.. code-block:: python

   ops.findDesignPoint('StepSearch', '-maxNumIter', 15)
