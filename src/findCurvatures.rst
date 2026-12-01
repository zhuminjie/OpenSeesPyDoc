.. include:: sub.txt

========================
 findCurvatures command
========================

.. function:: findCurvatures(type, ...)

   Define how the curvatures of the limit-state surface at the design point are found
   for the second order reliability method (SORM). A function evaluator must be
   defined and a FORM analysis must have been run before with ``runFORMAnalysis``.

   ==============   =======================================================================================================
   ``type`` |str|   curvature algorithm:

                    * ``'firstPrincipal'``  first principal curvature
                    * ``'bySearchAlgorithm'``  curvatures by a search algorithm. Optional integer: the number of curvatures
                    * ``'curvatureFitting'``  not implemented in OpenSeesPy (reports an error)
   ==============   =======================================================================================================

Examples
--------

Example:

.. code-block:: python

   ops.runFORMAnalysis('form.out')
   ops.findCurvatures('firstPrincipal')
   ops.runSORMAnalysis('sorm.out')
