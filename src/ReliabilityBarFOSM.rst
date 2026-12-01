.. include:: sub.txt

==========================================================
  FOSM analysis of a bar with random resistance and load 
==========================================================

#. The resistance R and the load effect S are independent normal random variables. Three limit-state functions describe the same failure event: :math:`g_1 = R - S`, :math:`g_2 = \ln R - \ln S` and :math:`g_3 = R^2 - S^2`.
#. For :math:`g_1` the exact solution is :math:`\beta = (2000 - 1700)/\sqrt{135^2 + 200^2} = 1.243` (:math:`p_f = 0.107`). The other two functions give different results in FOSM, because it linearizes at the mean point and is not invariant with respect to the formulation of the limit state. FORM, which linearizes at the design point, gives the same result for all three.
#. The example is adapted from ``EXAMPLES/Reliability/bar.py`` in the OpenSees repository. The FOSM results are written to the output file.

The source code is shown below, which can be downloaded :download:`here </pyExamples/ReliabilityBarFOSM.py>`.

.. literalinclude:: /pyExamples/ReliabilityBarFOSM.py
   :linenos:
