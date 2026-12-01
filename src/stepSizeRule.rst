.. include:: sub.txt

======================
 stepSizeRule command
======================

.. function:: stepSizeRule(type, ...)

   Define how the step size in the design-point search is determined.

   ==============   =============================================================================================================================================================================================================================================================================================================================================================================================================================================================
   ``type`` |str|   step-size rule:

                    * ``'Fixed'``  constant step size. Optional ``'-stepSize', stepSize`` (default 1.0)
                    * ``'Armijo'``  Armijo line search. The function evaluator and a merit function (``meritFunctionCheck``) must already be defined. Options: ``'-maxNum', n`` maximum number of step reductions (default 10), ``'-base', base`` (default 0.5), ``'-initial', b0, nShort`` initial step size (default 1.0) and number of short steps (default 2), ``'-sphere', radius, surfaceDistance, evolution`` (defaults 50.0, 0.1, 0.5) and ``'-print', flag`` (default 0)
   ==============   =============================================================================================================================================================================================================================================================================================================================================================================================================================================================

.. note::

   A ``'Fixed'`` step size is often sufficient. Use ``'Armijo'`` for more complex
   problems, for which a fixed step may not converge.

Examples
--------

Example:

.. code-block:: python

   ops.stepSizeRule('Fixed', '-stepSize', 1.0)

Example:

.. code-block:: python

   ops.stepSizeRule('Armijo', '-maxNum', 10, '-base', 0.5)
