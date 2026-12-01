.. include:: sub.txt

=========================
 searchDirection command
=========================

.. function:: searchDirection(type, ...)

   Define the algorithm that finds the search direction in the design-point search.

   ==============   =========================================================================================================================================================================================================================================
   ``type`` |str|   search direction:

                    * ``'iHLRF'``  the HL-RF search direction; with a ``'Fixed'`` step size of 1.0 it is the original HL-RF iteration and with an ``'Armijo'`` step size rule and an ``'AdkZhang'`` merit function it is the improved HL-RF (iHLRF) algorithm
                    * ``'PolakHe'``  Polak-He algorithm. Optional ``'-gamma', gamma`` and ``'-delta', delta`` (both default 1.0)
                    * ``'GradientProjection'``  gradient projection algorithm. Requires that ``stepSizeRule``, ``functionEvaluator`` and ``rootFinding`` are already defined
                    * ``'SQP'``  sequential quadratic programming. Optional ``'-c_bar', c_bar`` (default 200.0) and ``'-e_bar', e_bar`` (default 0.5)
   ==============   =========================================================================================================================================================================================================================================

.. note::

   The ``'PolakHe'`` and ``'SQP'`` objects also serve as merit functions, see
   ``meritFunctionCheck``.

Examples
--------

Example:

.. code-block:: python

   ops.searchDirection('iHLRF')

Example:

.. code-block:: python

   ops.searchDirection('SQP', '-c_bar', 200.0, '-e_bar', 0.5)
