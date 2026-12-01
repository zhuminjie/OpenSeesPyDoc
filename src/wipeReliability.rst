.. include:: sub.txt

=========================
 wipeReliability command
=========================

.. function:: wipeReliability()

   Remove all reliability objects: random variables, correlations, limit-state
   functions, the probability transformation, random number generator, convergence
   check, search direction, merit function, step-size rule, root finding, design-point
   and curvature algorithms, function and gradient evaluators, and the
   FOSM/FORM/SORM/importance-sampling analysis objects.

.. note::

   ``wipe()`` removes the structural model, but the reliability objects are cleared by
   ``wipeReliability()``. Call both before defining a new model and a new reliability
   problem in the same Python session.

Examples
--------

Start a new reliability problem from a clean state:

.. code-block:: python

   ops.wipe()
   ops.wipeReliability()
