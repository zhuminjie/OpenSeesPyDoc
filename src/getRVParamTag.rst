.. include:: sub.txt

=======================
 getRVParamTag command
=======================

.. function:: getRVParamTag(rvTag)

   Return the tag of the parameter to which a random variable is mapped. The random
   variable must be mapped to a parameter (``parameter(..., 'randomVariable', rvTag, ...)``);
   otherwise the result is undefined.

   ===============   ============================================================
   ``rvTag`` |int|   random variable tag
   ===============   ============================================================

Examples
--------

Define the performance-function gradient for every random variable of a finite element
model:

.. code-block:: python

   for rv in ops.getRVTags():
       param = ops.getRVParamTag(rv)
       ops.gradPerformanceFunction(1, rv, f'-ops.sensNodeDisp(2,1,{param})')
