.. include:: sub.txt

=================================================================================
  FORM, FOSM and importance sampling analysis of a truss with random properties 
=================================================================================

#. A truss with a bilinear steel material is loaded in 55 load steps. The elastic modulus, the area and the yield strength are lognormal random variables. The limit-state function is a displacement :math:`g = 5.5 - U`.
#. Each random variable is connected to the model with a ``parameter(tag, 'randomVariable', rvTag, 'element', 1, ...)``. The parameter, random variable and limit-state function tags do not have to be the same or sequential.
#. ``functionEvaluator('Python', '-file', 'ops.analyze(55)')`` runs the analysis for every evaluation of the limit-state function, and ``sensitivityAlgorithm('-computeAtEachStep')`` makes the DDM gradients available during the analysis.
#. With the mean values the limit-state function is already negative, see the header of the script for the independent check of the design point.
#. The example is adapted from ``EXAMPLES/Reliability/truss2.py`` in the OpenSees repository.

The source code is shown below, which can be downloaded :download:`here </pyExamples/ReliabilityTrussFORM.py>`.

.. literalinclude:: /pyExamples/ReliabilityTrussFORM.py
   :linenos:
