.. include:: sub.txt

======================
 Sensitivity Commands
======================

These commands are for sensitivity analysis in OpenSees: the response sensitivities are computed by the direct
differentiation method (DDM). A parameter (:doc:`parameter`) identifies each value of the model whose influence on the response is wanted.
The sensitivities are then computed during the analysis (:doc:`sensitivityAlgorithm`) and read with the ``sens...`` commands.

Typical sequence:

#. build the model and define the analysis with a sensitivity-capable integrator (e.g. ``LoadControl``, ``DisplacementControl``, ``Newmark``)
#. define the parameters (:doc:`parameter`, :doc:`addToParameter`)
#. activate the computation with :doc:`sensitivityAlgorithm`
#. ``analyze``, then (with ``'-computeByCommand'``) :doc:`computeGradients`
#. read :doc:`sensNodeDisp`, :doc:`sensNodeVel`, :doc:`sensNodeAccel`, :doc:`sensLambda`, :doc:`sensSectionForce` or :doc:`sensNodePressure`

The sensitivities are also the gradients that are needed by the reliability analysis, see :doc:`reliabilitycmds`.
The examples are listed in :doc:`sensitivityex`.

Parameters
----------

#. :doc:`parameter`
#. :doc:`addToParameter`
#. :doc:`updateParameter`
#. :doc:`setParameter`
#. :doc:`getParamTags`
#. :doc:`getParamValue`

Computing the sensitivities
---------------------------

#. :doc:`sensitivityAlgorithm`
#. :doc:`computeGradients`

Reading the sensitivities
-------------------------

#. :doc:`sensNodeDisp`
#. :doc:`sensNodeVel`
#. :doc:`sensNodeAccel`
#. :doc:`sensLambda`
#. :doc:`sensSectionForce`
#. :doc:`sensNodePressure`

.. toctree::
   :maxdepth: 1
   :hidden:

   parameter
   addToParameter
   updateParameter
   setParameter
   getParamTags
   getParamValue
   sensitivityAlgorithm
   computeGradients
   sensNodeDisp
   sensNodeVel
   sensNodeAccel
   sensLambda
   sensSectionForce
   sensNodePressure
