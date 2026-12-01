.. include:: sub.txt

====================
 startPoint command
====================

.. function:: startPoint(type)

.. function:: startPoint('-file', filename)

   Define the point in the original space at which the design-point search starts, for
   all random variables.

   ==================   ==============================================================================
   ``type`` |str|       starting point:

                        * ``'Mean'``  the mean value of each random variable (usually the best choice)
                        * ``'Zero'``  zero for each random variable, ``'Origin'`` is a synonym
   ``filename`` |str|   name of a text file with white-space separated numbers, exactly one starting value for every random variable, in the order in which the random variables were defined
   ==================   ==============================================================================

.. note::

   A start value for a single random variable can also be defined with the
   ``'-startPoint'`` option of ``randomVariable``. ``startPoint('Mean')`` overwrites the
   start values of all random variables.

Examples
--------

Example:

.. code-block:: python

   ops.startPoint('Mean')
