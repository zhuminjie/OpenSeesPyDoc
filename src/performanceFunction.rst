.. include:: sub.txt

=============================
 performanceFunction command
=============================

.. function:: performanceFunction(lsfTag, expression)

   Define a limit-state (performance) function. The limit-state function ``g`` is
   negative or zero in the failure domain and positive in the safe domain.

   When called with only the tag, ``performanceFunction(lsfTag)``, the limit-state
   function is evaluated at the current values of the parameters and its value is
   returned. In that form a function evaluator must already be defined.

   ====================   =========================================================================================
   ``lsfTag`` |int|       limit-state function tag (tags do not have to be sequential)
   ``expression`` |str|   a string with a Python expression that evaluates to a number. In the expression:

                          * ``par[paramTag]`` is the current value of the parameter with tag ``paramTag``
                          * the ``ops`` module, e.g. ``ops.nodeDisp(2, 1)``, and the ``math`` functions can be used
   ====================   =========================================================================================

.. warning::

   The keys of ``par`` are parameter tags, not random variable tags. The two are the
   same only when parameters and random variables were given the same tags, as in the
   toy problem below.

.. note::

   Define all limit-state functions before the function evaluator: a limit-state
   function cannot be created after ``functionEvaluator`` has been defined.

.. note::

   Reliability results of the limit-state function are stored in the dictionaries
   described in :doc:`reliabilityresults`.

Examples
--------

A limit-state function of two random variables mapped to parameters 1 and 2:

.. code-block:: python

   ops.parameter(1, 'randomVariable', 1)
   ops.parameter(2, 'randomVariable', 2)
   ops.performanceFunction(1, "par[1]**2 - 2*par[2]")

A limit-state function of a finite element response: the displacement of node 2 should
not exceed 3.5:

.. code-block:: python

   ops.performanceFunction(1, '3.5 - ops.nodeDisp(2, 1)')
