.. include:: sub.txt

===================
 correlate command
===================

.. function:: correlate(rvTag1, rvTag2, rho)

   Define the correlation coefficient between two random variables.

   ================   ============================================================
   ``rvTag1`` |int|   tag of the first random variable
   ``rvTag2`` |int|   tag of the second random variable
   ``rho`` |float|    correlation coefficient between the two random variables, from -1 to 1
   ================   ============================================================

.. note::

   The correlation coefficient is the correlation of the random variables themselves (in
   the original space). The ``'Nataf'`` probability transformation computes the
   equivalent correlation in the standard normal space.

.. warning::

   Correlation is only taken into account when ``probabilityTransformation('Nataf')`` is
   defined. If no transformation was defined, the analysis commands create an
   ``'AllIndependent'`` transformation (with a warning message), which ignores correlation.

Examples
--------

Two correlated random variables:

.. code-block:: python

   ops.randomVariable(1, 'lognormal', '-mean', 10.0, '-stdv', 2.0)
   ops.randomVariable(2, 'gumbel', '-mean', 20.0, '-stdv', 5.0)
   ops.correlate(1, 2, 0.5)
   ops.probabilityTransformation('Nataf')
