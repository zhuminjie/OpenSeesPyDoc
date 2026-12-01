.. include:: sub.txt

===============================================================
  FORM analysis of a limit-state function of random variables 
===============================================================

#. The limit-state function is :math:`g = X_1^2 - 2 X_2` with a correlated lognormal and a Gumbel random variable. It is a good first test of the reliability commands, because no finite element model is needed.
#. ``randomVariable``, ``correlate`` and the Nataf ``probabilityTransformation`` define the probability model. A ``parameter`` that is attached to a random variable carries its value into the limit-state function, which reads it with ``par[paramTag]``.
#. The analytic gradients are given with ``gradPerformanceFunction`` and the ``'Implicit'`` gradient evaluator. Replace it with ``gradientEvaluator('FiniteDifference')`` to see that the answer is the same.
#. The reference results, from an independent computation, are written in the header of the script: the FORM reliability index is about 2.686 (:math:`p_f \approx 3.6 \cdot 10^{-3}`), and a Monte Carlo simulation gives :math:`p_f \approx 4.1 \cdot 10^{-3}`.
#. The results are read with the dictionaries described in :doc:`reliabilityresults`.

The source code is shown below, which can be downloaded :download:`here </pyExamples/ReliabilityToyFORM.py>`.

.. literalinclude:: /pyExamples/ReliabilityToyFORM.py
   :linenos:
