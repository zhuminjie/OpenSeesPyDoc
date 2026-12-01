.. include:: sub.txt

=======================
 transformUtoX command
=======================

.. function:: transformUtoX(*u, *rvTags)

   Transform a realization of independent standard normal random variables to the
   original random variable space and return the realization of the random variables. A
   probability transformation must be defined first. This is the basic building block of
   Monte Carlo simulation.

   ==================   ============================================================
   ``u`` |listf|        values of the standard normal variables, one for each random variable. By default the order is the order in which the random variables were defined (not necessarily the order of ``getRVTags()``). Pass ``rvTags`` to be explicit
   ``rvTags`` |listi|   optional list of random variable tags, one for each value of ``u``, that states which random variable each value of ``u`` belongs to
   ==================   ============================================================

.. note::

   Returns a list of floats, in the same order as the input values.

Examples
--------

Monte Carlo simulation of the probability that ``g = X1^2 - 2*X2`` is not positive:

.. code-block:: python

   import random
   ops.randomVariable(1, 'lognormal', '-mean', 10.0, '-stdv', 2.0)
   ops.randomVariable(2, 'gumbel', '-mean', 20.0, '-stdv', 5.0)
   ops.correlate(1, 2, 0.5)
   ops.probabilityTransformation('Nataf')

   nrv = len(ops.getRVTags())
   nfail, ntrials = 0, 100000
   for i in range(ntrials):
       u = [random.gauss(0.0, 1.0) for _ in range(nrv)]
       x = ops.transformUtoX(*u, 1, 2)
       if x[0]**2 - 2*x[1] <= 0.0:
           nfail += 1
   print(nfail/ntrials)
