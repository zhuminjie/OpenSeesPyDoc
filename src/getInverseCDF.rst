.. include:: sub.txt

=======================
 getInverseCDF command
=======================

.. function:: getInverseCDF(rvTag, p)

   Return the value of the inverse cumulative distribution function (quantile) of a
   random variable at probability ``p``.

   ===============   ============================================================
   ``rvTag`` |int|   random variable tag
   ``p`` |float|     probability, between 0 and 1
   ===============   ============================================================

Examples
--------

The 5% quantile of a lognormal random variable:

.. code-block:: python

   ops.randomVariable(1, 'lognormal', '-mean', 10.0, '-stdv', 2.0)
   x05 = ops.getInverseCDF(1, 0.05)
