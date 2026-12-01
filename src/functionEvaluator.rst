.. include:: sub.txt

===========================
 functionEvaluator command
===========================

.. function:: functionEvaluator(type, '-file', code)

   Define how the limit-state functions are evaluated. The function evaluator reverts
   the structural model to its start state and runs the user's analysis code before each
   evaluation of a limit-state function, then evaluates the limit-state function
   expression.

   ==============   =======================================================================================================================
   ``type`` |str|   type of function evaluator:

                    * ``'Python'``  the only type available in OpenSeesPy (``'Tcl'`` and ``'Matlab'`` report that they are not implemented)
   ``code`` |str|   optional string with Python statements that are executed before every evaluation of the limit-state function, typically the analysis commands. Not a file name. Within the string the ``ops`` module, the ``math`` functions and the parameter dictionary ``par`` are available
   ==============   =======================================================================================================================

.. warning::

   Define all limit-state functions with ``performanceFunction`` *before*
   ``functionEvaluator``. A limit-state function cannot be created once the function
   evaluator exists.

.. note::

   With no ``code`` (as for a limit-state function that only depends on the random
   variables) the model is not analyzed and only the limit-state expression is
   evaluated. If the finite element response is needed, pass the analysis commands as
   ``code``. If the DDM gradients are needed, add ``ops.computeGradients()`` when
   ``sensitivityAlgorithm('-computeByCommand')`` is used.

Examples
--------

A limit-state function that depends only on the random variables:

.. code-block:: python

   ops.functionEvaluator('Python')

Run 100 load steps and compute the DDM response sensitivities before each evaluation:

.. code-block:: python

   ops.sensitivityAlgorithm('-computeByCommand')
   ops.functionEvaluator('Python', '-file', 'ops.analyze(100); ops.computeGradients()')

Compute the sensitivities automatically at every step:

.. code-block:: python

   ops.sensitivityAlgorithm('-computeAtEachStep')
   ops.functionEvaluator('Python', '-file', 'ops.analyze(100)')
