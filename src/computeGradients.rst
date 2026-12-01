.. include:: sub.txt

==========================
 computeGradients command
==========================

.. function:: computeGradients()

   Compute the DDM response sensitivities of the current state of the model with respect
   to all parameters. Call it after ``analyze`` when
   ``sensitivityAlgorithm('-computeByCommand')`` is used. The sensitivities are then
   read with ``sensNodeDisp``, ``sensNodeVel``, ``sensNodeAccel``, ``sensLambda``,
   ``sensSectionForce`` or ``sensNodePressure``.

.. note::

   An analysis integrator must exist (``integrator`` or ``analysis`` command) before this command,
   otherwise it reports that no integrator is created. It is not needed with
   ``'-computeAtEachStep'``, where the sensitivities are computed at the end of every
   successful step.

.. note::

   In a reliability analysis the function evaluator executes the analysis commands, so
   put ``ops.computeGradients()`` inside the code string of ``functionEvaluator``, e.g.
   ``'ops.analyze(10); ops.computeGradients()'``.

Examples
--------

Example:

.. code-block:: python

   ops.sensitivityAlgorithm('-computeByCommand')
   ops.analyze(10)
   ops.computeGradients()
   dUdE = ops.sensNodeDisp(2, 1, 1)
