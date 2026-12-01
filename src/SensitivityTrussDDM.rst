.. include:: sub.txt

======================================================================
  DDM sensitivity of an elastic truss compared to finite differences 
======================================================================

#. The displacement of a truss element is :math:`U = PL/(EA)`, so the exact sensitivities are :math:`\partial U/\partial E = -U/E` and :math:`\partial U/\partial A = -U/A`.
#. ``parameter`` marks the elastic modulus and the area, ``sensitivityAlgorithm('-computeAtEachStep')`` activates the DDM and ``sensNodeDisp`` returns the sensitivity of the displacement after the step.
#. The DDM result is compared with a central finite difference, that is computed by re-running the model with a perturbed value, and with the exact derivative. Use the same check for a new element or material before it is used in a reliability analysis.

The source code is shown below, which can be downloaded :download:`here </pyExamples/SensitivityTrussDDM.py>`.

.. literalinclude:: /pyExamples/SensitivityTrussDDM.py
   :linenos:
