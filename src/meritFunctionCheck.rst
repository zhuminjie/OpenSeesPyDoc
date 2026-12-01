.. include:: sub.txt

============================
 meritFunctionCheck command
============================

.. function:: meritFunctionCheck(type, ...)

   Define the merit function that checks the step size in the design-point search. A
   merit function is required by the ``'Armijo'`` step-size rule.

   ==============   ===============================================================================================================================================================================================================================================
   ``type`` |str|   merit function:

                    * ``'AdkZhang'``  Der Kiureghian-Zhang merit function. Optional ``'-multi', multi`` (default 2.0), ``'-add', add`` (default 10.0) and ``'-factor', factor`` (default 0.0). ``multi`` must not be less than 1.0 and ``add`` must not be negative
                    * ``'PolakHe'``  merit function of the Polak-He algorithm. ``searchDirection('PolakHe')`` must be defined first. Optional ``'-factor', factor`` (default 0.5)
                    * ``'SQP'``  merit function of the SQP algorithm. ``searchDirection('SQP')`` must be defined first. Optional ``'-factor', factor`` (default 0.5)
   ==============   ===============================================================================================================================================================================================================================================

Examples
--------

Improved HL-RF algorithm with an Armijo step-size rule:

.. code-block:: python

   ops.meritFunctionCheck('AdkZhang', '-multi', 2.0, '-add', 10.0)
   ops.stepSizeRule('Armijo')
   ops.searchDirection('iHLRF')
