.. include:: sub.txt

=============================
 Reliability analysis results
=============================

The reliability analyses write a text file and, for FORM and SORM, also store their main results in Python
dictionaries of the ``openseespy.opensees`` module. The dictionaries are created by the analysis and can be read
afterwards like any other module attribute, e.g. ``ops.betaFORM[1]``. They are filled by the commands
:doc:`runFORMAnalysis` and :doc:`runSORMAnalysis`. The FOSM and importance sampling analyses only write the output file.

``lsfTag`` is the tag of the limit-state function (see :doc:`performanceFunction`) and ``rvTag`` is the tag of the random
variable (see :doc:`randomVariable`).

===================================   ============================================================================================
Dictionary                            Content
===================================   ============================================================================================
``betaFORM[lsfTag]``                  reliability index :math:`\beta` of the first order reliability method
``pfFORM[lsfTag]``                    first order probability of failure :math:`\Phi(-\beta)`
``designPointXFORM[lsfTag, rvTag]``   design point :math:`x^*` in the original space
``designPointUFORM[lsfTag, rvTag]``   design point :math:`u^*` in the standard normal space
``alphaFORM[lsfTag, rvTag]``          direction cosines (importance measure) :math:`\alpha` of the random variables
``gammaFORM[lsfTag, rvTag]``          importance vector :math:`\gamma`, which accounts for the correlation of the random variables
``curvatureFORM[lsfTag]``             first principal curvature of the limit-state surface at the design point
``betaSORM[lsfTag]``                  generalized reliability index of the second order reliability method (Breitung)
``pfSORM[lsfTag]``                    second order probability of failure (Breitung)
===================================   ============================================================================================

Notes
-----

#. The dictionaries ``betaFORM``, ``pfFORM``, ``curvatureFORM``, ``betaSORM`` and ``pfSORM`` use the limit-state function tag as the key.
   The dictionaries ``designPointXFORM``, ``designPointUFORM``, ``alphaFORM`` and ``gammaFORM`` use the tuple ``(lsfTag, rvTag)`` as key.
#. The limit-state functions and the random variables can be listed with :doc:`getLSFTags` and :doc:`getRVTags`.
#. The dictionaries are created and filled by the analysis, so they exist only after ``runFORMAnalysis`` or ``runSORMAnalysis`` has been run.

Example
-------

.. code-block:: python

   ops.runFORMAnalysis('form.out')
   for lsf in ops.getLSFTags():
       print(f'beta = {ops.betaFORM[lsf]:.4f}, pf = {ops.pfFORM[lsf]:.3e}')
       for rv in ops.getRVTags():
           print(f'   RV {rv}: x* = {ops.designPointXFORM[lsf, rv]:.4f}, '
                 f'alpha = {ops.alphaFORM[lsf, rv]:.4f}, gamma = {ops.gammaFORM[lsf, rv]:.4f}')
