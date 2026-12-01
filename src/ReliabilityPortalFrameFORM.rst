.. include:: sub.txt

============================================================================
  FORM analysis of a portal frame with material, load and shape parameters 
============================================================================

#. Four random variables are connected to the model: the elastic modulus of the two columns, a nodal load, a nodal coordinate (shape parameter) and a distributed load on the girder.
#. ``addToParameter`` maps the elastic modulus of the second column to the parameter of the first, so one random variable controls both.
#. A ``parameter(tag, 'node', 2, 'disp', 1)`` gives the displacement of node 2 as a response variable in the limit-state function. The gradients are obtained from the DDM: the ``'Implicit'`` gradient evaluator uses one ``gradPerformanceFunction`` expression per random variable, written with ``sensNodeDisp``.
#. The example is adapted from ``EXAMPLES/Reliability/portalframe.py`` in the OpenSees repository.

The source code is shown below, which can be downloaded :download:`here </pyExamples/ReliabilityPortalFrameFORM.py>`.

.. literalinclude:: /pyExamples/ReliabilityPortalFrameFORM.py
   :linenos:
