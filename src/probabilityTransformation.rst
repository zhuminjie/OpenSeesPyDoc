.. include:: sub.txt

===================================
 probabilityTransformation command
===================================

.. function:: probabilityTransformation(type, '-print', flag)

   Define the transformation between the original random variable space (X) and the
   standard normal space (U).

   ==============   =====================================================================================
   ``type`` |str|   transformation type:

                    * ``'Nataf'``  Nataf transformation, for correlated or uncorrelated random variables
                    * ``'AllIndependent'``  transformation for statistically independent random variables
   ``flag`` |int|   print flag (default 0). Use a value greater than 0 to print transformation information
   ==============   =====================================================================================

.. note::

   ``'Nataf'`` can always be used in place of ``'AllIndependent'``: for uncorrelated
   random variables the two give the same result.

.. note::

   If no probability transformation is defined, ``findDesignPoint``,
   ``runFORMAnalysis``, ``runImportanceSamplingAnalysis``, ``rootFinding``,
   ``stepSizeRule('Armijo')`` and ``searchDirection('GradientProjection')`` create an
   ``'AllIndependent'`` transformation. Define the transformation once, before these
   commands, and with ``'Nataf'`` when random variables are correlated: redefining it
   afterwards deletes the object that they use.

Examples
--------

Example:

.. code-block:: python

   ops.probabilityTransformation('Nataf')
