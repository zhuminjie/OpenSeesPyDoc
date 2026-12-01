.. include:: sub.txt

==================
 spectrum command
==================

.. function:: spectrum(tag, type, *args)

   Create a power spectrum for a discretized random process (a stochastic ground motion
   model).

   ==============   =====================================================================================================================
   ``tag`` |int|    spectrum tag
   ``type`` |str|   spectrum type and its arguments:

                    * ``'jonswap'``, ``minFreq, maxFreq, alpha, wp, gamma``  JONSWAP spectrum
                    * ``'narrowband'``, ``minFreq, maxFreq, amplitude``  constant (narrow band) spectrum
                    * ``'points'``, ``f1, a1, f2, a2, ...``  spectrum given by pairs of frequency and amplitude, with at least two points
   ==============   =====================================================================================================================

Examples
--------

Example:

.. code-block:: python

   ops.spectrum(1, 'narrowband', 0.1, 20.0, 1.0)
   ops.spectrum(2, 'points', 0.1, 0.0, 1.0, 1.0, 20.0, 0.0)
