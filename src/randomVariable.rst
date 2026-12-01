.. include:: sub.txt

========================
 randomVariable command
========================

.. function:: randomVariable(tag, dist, '-mean', mean, '-stdv', stdv, '-startPoint', startPoint, '-parameters', *params)

   Create a random variable with a user specified distribution. The distribution is
   defined either by its mean and standard deviation or directly by its parameters.

   ======================   ============================================================
   ``tag`` |int|            random variable tag (tags do not have to be sequential)
   ``dist`` |str|           random variable distribution:

                            * ``'normal'``
                            * ``'lognormal'``
                            * ``'gamma'``
                            * ``'shiftedExponential'``
                            * ``'shiftedRayleigh'``
                            * ``'exponential'``
                            * ``'rayleigh'``
                            * ``'uniform'``
                            * ``'beta'``
                            * ``'type1LargestValue'``
                            * ``'type1SmallestValue'``
                            * ``'type2LargestValue'``
                            * ``'type3SmallestValue'``
                            * ``'chiSquare'``
                            * ``'gumbel'``
                            * ``'weibull'``
                            * ``'laplace'``
                            * ``'pareto'``
                            * ``'python'``
   ``mean`` |float|         mean value (default 0.0). Ignored when ``'-parameters'`` is given
   ``stdv`` |float|         standard deviation (default 1.0). Ignored when ``'-parameters'`` is given
   ``startPoint`` |float|   starting point of the design-point search (default: the mean value of the distribution)
   ``params`` |listf|       the distribution parameters, in the order listed in the table below. Use these instead of ``mean`` and ``stdv``
   ======================   ============================================================

   The order of the values passed after ``'-parameters'`` for each distribution is:

   ========================   ============================================================
   ``'normal'``               ``mu, sigma``
   ``'lognormal'``            ``lambda, zeta`` (mean and standard deviation of ln X)
   ``'gamma'``                ``k, lambda``
   ``'shiftedExponential'``   ``lambda, x0``
   ``'shiftedRayleigh'``      ``u, x0``
   ``'exponential'``          ``lambda``
   ``'rayleigh'``             ``u``. Cannot be created from ``mean``/``stdv``
   ``'uniform'``              ``a, b`` (lower and upper bounds)
   ``'beta'``                 ``a, b, q, r``. Cannot be created from ``mean``/``stdv``
   ``'type1LargestValue'``    ``u, alpha``
   ``'type1SmallestValue'``   ``u, alpha``
   ``'type2LargestValue'``    ``u, k``
   ``'type3SmallestValue'``   ``epsilon, u, k``. Cannot be created from ``mean``/``stdv``
   ``'chiSquare'``            ``nu``
   ``'gumbel'``               ``u, alpha`` (same distribution as ``'type1LargestValue'``)
   ``'weibull'``              ``u, k``
   ``'laplace'``              ``alpha, beta``
   ``'pareto'``               ``k, u``. Cannot be created from ``mean``/``stdv``
   ========================   ============================================================

   .. note::

      The distributions ``'rayleigh'``, ``'beta'``, ``'type3SmallestValue'`` and
      ``'pareto'`` can only be defined with ``'-parameters'``. For all other
      distributions the parameters are computed from ``'-mean'`` and ``'-stdv'``. For
      ``'exponential'`` (``lambda = 1/mean``) and ``'chiSquare'`` (``nu = mean``) only
      ``'-mean'`` is used and ``'-stdv'`` is ignored.

   **User-defined distribution (python).** ``randomVariable(tag, 'python', '-file', module, '-function', func, '-mean', a, '-stdv', b)`` imports the Python module named ``module`` and calls ``func(opcode, x, a, b)`` whenever the distribution is queried, where ``a`` and ``b`` are the two values passed with ``'-mean'`` and ``'-stdv'``. The ``opcode`` is 1 for the PDF at ``x``, 2 for the CDF at ``x``, 3 for the inverse CDF at probability ``x``, 4 for the mean and 5 for the standard deviation; the function must return a float.

.. note::

   A random variable influences a structural analysis only after it is mapped to a
   parameter with ``parameter(paramTag, 'randomVariable', rvTag, ...)``. In OpenSeesPy
   every random variable must be mapped to a parameter before a FORM/SORM/FOSM analysis
   is run.

Examples
--------

Lognormal and Gumbel random variables defined by mean and standard deviation, a beta
distribution defined by its four parameters, and a normal variable with a starting point
away from its mean:

.. code-block:: python

   ops.randomVariable(1, 'lognormal', '-mean', 10.0, '-stdv', 2.0)
   ops.randomVariable(2, 'gumbel', '-mean', 20.0, '-stdv', 5.0)
   ops.randomVariable(3, 'beta', '-parameters', 0.0, 1.0, 2.0, 3.0)   # a, b, q, r
   ops.randomVariable(4, 'normal', '-mean', 50.0, '-stdv', 5.0, '-startPoint', 40.0)

The same lognormal variable defined with its distribution parameters ``lambda`` and
``zeta``:

.. code-block:: python

   import math
   zeta = math.sqrt(math.log(1 + (2.0/10.0)**2))
   lam = math.log(10.0) - 0.5*zeta**2
   ops.randomVariable(5, 'lognormal', '-parameters', lam, zeta)
