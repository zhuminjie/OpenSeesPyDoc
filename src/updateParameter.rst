.. include:: sub.txt

=========================
 updateParameter command
=========================

.. function:: updateParameter(tag, newValue)

   Set the value of a parameter. The new value is passed to every object that is mapped
   to the parameter. The command returns the parameter tag.

   ====================   ============================================================
   ``tag`` |int|          integer tag identifying the parameter.
   ``newValue`` |float|   the updated value to which the parameter needs to be set.
   ====================   ============================================================

.. note::

   Use this command to change a value without rebuilding the model, e.g. to compute
   finite difference sensitivities that check the DDM results (see
   :doc:`sensitivityex`). The new value is written to the mapped objects immediately and is used from the next
   analysis step on. Use ``reset`` to return the model to its initial state before a new run.

.. note::

   Scott M.H., Haukaas T. (2008). "Software framework for parameter updating and finite
   element response sensitivity analysis." Journal of Computing in Civil Engineering,
   22(5):281-291.

Examples
--------

Increase the elastic modulus by one percent:

.. code-block:: python

   E0 = ops.getParamValue(1)
   ops.updateParameter(1, 1.01*E0)

.. seealso::

   :doc:`parameter`, :doc:`getParamValue`, :doc:`setParameter`
