.. include:: sub.txt

=================================
 gradPerformanceFunction command
=================================

.. function:: gradPerformanceFunction(lsfTag, rvTag, expression)

   Define the gradient of a limit-state function with respect to one random variable,
   i.e. the partial derivative ``dg/dX`` of the limit-state function with respect to the
   random variable. The expressions are used when the ``'Implicit'`` gradient evaluator
   is selected. With that evaluator an expression must be given for every random variable of the
   limit-state function; a missing one stops the analysis.

   ====================   ============================================================
   ``lsfTag`` |int|       tag of an existing limit-state function
   ``rvTag`` |int|        random variable tag
   ``expression`` |str|   a string with a Python expression for the derivative, with the same rules as the expression of ``performanceFunction``
   ====================   ============================================================

.. note::

   For finite element reliability, the gradient of the performance function can be
   written with the response sensitivity commands (``sensNodeDisp``, ``sensLambda``,
   ...). Those commands return the derivative with respect to the parameter value, so no
   scaling is needed. They are available when direct differentiation (DDM) is supported
   by the elements and materials of the model.

Examples
--------

Analytical gradients of ``g = X1^2 - 2*X2``:

.. code-block:: python

   ops.gradPerformanceFunction(1, 1, "2*par[1]")
   ops.gradPerformanceFunction(1, 2, "-2")

Gradient of ``g = 3.5 - U`` from the DDM displacement sensitivity:

.. code-block:: python

   for rv in ops.getRVTags():
       param = ops.getRVParamTag(rv)
       ops.gradPerformanceFunction(1, rv, f'-ops.sensNodeDisp(2,1,{param})')
