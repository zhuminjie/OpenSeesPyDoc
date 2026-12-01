.. include:: sub.txt

=========================
 runFOSMAnalysis command
=========================

.. function:: runFOSMAnalysis(filename)

   Run a first-order second-moment (FOSM) analysis. The function evaluator and the
   gradient evaluator must be defined first.

   ==================   ============================================================
   ``filename`` |str|   name of the output file
   ==================   ============================================================

Examples
--------

Example:

.. code-block:: python

   ops.runFOSMAnalysis('fosm.out')
