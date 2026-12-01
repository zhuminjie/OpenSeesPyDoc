.. include:: sub.txt

======================
 Reliability Commands
======================

These commands are for reliability analysis in OpenSees. They estimate the probability that a limit-state function
:math:`g` is negative or zero (failure) when the model values (loads, material properties, geometry) are random.

Typical sequence of a finite element reliability analysis (FORM):

#. build the finite element model and define the analysis (``analysis``, ``integrator`` ...)
#. define the random variables (:doc:`randomVariable`), their correlation (:doc:`correlate`) and the
   :doc:`probabilityTransformation`
#. connect each random variable with a value in the model by a :doc:`parameter` (``parameter(tag, 'randomVariable', rvTag, ...)``)
#. define the limit-state functions (:doc:`performanceFunction`, optionally :doc:`gradPerformanceFunction`)
#. choose how the response gradients are obtained: ``sensitivityAlgorithm`` for DDM, see :doc:`senscmds`
#. define :doc:`functionEvaluator` (it runs the analysis) and :doc:`gradientEvaluator`
#. define the design point search: :doc:`startPoint`, :doc:`stepSizeRule`, :doc:`searchDirection`,
   :doc:`reliabilityConvergenceCheck` and :doc:`findDesignPoint`
#. run :doc:`runFORMAnalysis` and read the :doc:`reliabilityresults`

The commands are used in the examples of :doc:`reliabilityex`. The commands have to be issued in the order above where an
entry needs another one that must already exist (the warnings on the pages say which). ``wipeReliability`` deletes all of the
reliability objects, which is useful before a model is built again in the same Python session.

.. note::

   The Tcl command ``runMonteCarloAnalysis`` is not available in OpenSeesPy. Sampling is available with
   :doc:`runImportanceSamplingAnalysis`. The random variable queries are ``getMean``, ``getStdv``, ``getPDF``,
   ``getCDF`` and ``getInverseCDF``.

Random variables and probability transformation
-----------------------------------------------

#. :doc:`randomVariable`
#. :doc:`correlate`
#. :doc:`probabilityTransformation`
#. :doc:`transformUtoX`
#. :doc:`getRVTags`
#. :doc:`getRVParamTag`
#. :doc:`getRVValue`
#. :doc:`getMean`
#. :doc:`getStdv`
#. :doc:`getPDF`
#. :doc:`getCDF`
#. :doc:`getInverseCDF`

Limit-state functions and evaluators
------------------------------------

#. :doc:`performanceFunction`
#. :doc:`gradPerformanceFunction`
#. :doc:`getLSFTags`
#. :doc:`functionEvaluator`
#. :doc:`gradientEvaluator`

Design point search
-------------------

#. :doc:`startPoint`
#. :doc:`stepSizeRule`
#. :doc:`searchDirection`
#. :doc:`meritFunctionCheck`
#. :doc:`rootFinding`
#. :doc:`reliabilityConvergenceCheck`
#. :doc:`findDesignPoint`
#. :doc:`findCurvatures`

Analyses
--------

#. :doc:`runFOSMAnalysis`
#. :doc:`runFORMAnalysis`
#. :doc:`runSORMAnalysis`
#. :doc:`runImportanceSamplingAnalysis`
#. :doc:`randomNumberGenerator`
#. :doc:`reliabilityresults`

Random processes (stochastic ground motion)
-------------------------------------------

#. :doc:`filter`
#. :doc:`spectrum`
#. :doc:`modulatingFunction`

Utilities
---------

#. :doc:`wipeReliability`

.. toctree::
   :maxdepth: 1
   :hidden:

   randomVariable
   correlate
   probabilityTransformation
   transformUtoX
   getRVTags
   getRVParamTag
   getRVValue
   getMean
   getStdv
   getPDF
   getCDF
   getInverseCDF
   performanceFunction
   gradPerformanceFunction
   getLSFTags
   functionEvaluator
   gradientEvaluator
   startPoint
   stepSizeRule
   searchDirection
   meritFunctionCheck
   rootFinding
   reliabilityConvergenceCheck
   findDesignPoint
   findCurvatures
   runFOSMAnalysis
   runFORMAnalysis
   runSORMAnalysis
   runImportanceSamplingAnalysis
   randomNumberGenerator
   reliabilityresults
   filter
   spectrum
   modulatingFunction
   wipeReliability
