.. include:: sub.txt

============================
 modulatingFunction command
============================

.. function:: modulatingFunction(tag, type, filterTag, *args)

   Create a modulating function, the time envelope of a discretized random process,
   associated with a filter.

   ===================   ==================================================================================================================
   ``tag`` |int|         modulating function tag
   ``type`` |str|        modulating function type and its arguments:

                         * ``'gamma'``, ``filterTag, a, b, c``  amplitude ``a*t^b*exp(-c*t)``
                         * ``'constant'``, ``filterTag, amplitude``  constant amplitude
                         * ``'trapezoidal'``, ``filterTag, t1, t2, t3, t4, amplitude``  trapezoidal envelope, with ``t1 <= t2 <= t3 <= t4``
                         * ``'Koo'``, ``filterTag, t1, t2``  Koo envelope, with ``t1 <= t2``
   ``filterTag`` |int|   tag of an existing filter
   ===================   ==================================================================================================================

Examples
--------

Example:

.. code-block:: python

   ops.filter(1, 'standardAcceleration', 0.5, 0.05)
   ops.modulatingFunction(1, 'trapezoidal', 1, 0.0, 2.0, 10.0, 15.0, 1.0)
