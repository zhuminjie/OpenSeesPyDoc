.. include:: sub.txt

================
 filter command
================

.. function:: filter(tag, type, period, dampingRatio)

   Create a filter of a discretized random process (a stochastic ground motion model).
   The filter is used by ``modulatingFunction``.

   ========================   ============================================================================================
   ``tag`` |int|              filter tag
   ``type`` |str|             filter type:

                              * ``'standard'`` or ``'standardDisplacement'``  displacement response of a linear oscillator
                              * ``'standardVelocity'``  velocity response of a linear oscillator
                              * ``'standardAcceleration'``  acceleration response of a linear oscillator
                              * ``'Koo'``  Koo filter
   ``period`` |float|         natural period of the oscillator
   ``dampingRatio`` |float|   damping ratio of the oscillator
   ========================   ============================================================================================

Examples
--------

Example:

.. code-block:: python

   ops.filter(1, 'standardAcceleration', 0.5, 0.05)
