.. include:: sub.txt

=========================
 runSORMAnalysis command
=========================

.. function:: runSORMAnalysis(filename)

   Run a second-order reliability method (SORM) analysis, which corrects the FORM
   probability of failure for the curvature of the limit-state surface (Breitung's
   formula). ``runFORMAnalysis`` and ``findCurvatures`` must be called before this
   command.

   ==================   ============================================================
   ``filename`` |str|   name of the output file
   ==================   ============================================================

.. note::

   The results are available in the dictionaries ``ops.betaSORM[lsfTag]`` and
   ``ops.pfSORM[lsfTag]``, see :doc:`reliabilityresults`.

Examples
--------

Example:

.. code-block:: python

   ops.runFORMAnalysis('form.out')
   ops.findCurvatures('firstPrincipal')
   ops.runSORMAnalysis('sorm.out')
   print(ops.betaSORM[1], ops.pfSORM[1])
