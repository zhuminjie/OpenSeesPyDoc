.. include:: sub.txt

===============================
 randomNumberGenerator command
===============================

.. function:: randomNumberGenerator(type)

   Define the random number generator used by the sampling analyses.

   ==============   ============================================================
   ``type`` |str|   random number generator:

                    * ``'CStdLib'``  the C standard library generator
   ==============   ============================================================

.. note::

   If no generator is defined, ``runImportanceSamplingAnalysis`` creates a ``'CStdLib'``
   generator.

Examples
--------

Example:

.. code-block:: python

   ops.randomNumberGenerator('CStdLib')
