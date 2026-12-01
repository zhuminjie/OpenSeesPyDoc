.. include:: sub.txt

==============================
 sensitivityAlgorithm command
==============================

.. function:: sensitivityAlgorithm(type)

   Activate the DDM response sensitivity computation and select when it is carried out.
   The analysis integrator (``integrator``) has to be defined before this command,
   because the integrator performs the sensitivity computation, and the parameters
   (``parameter``) have to be defined before the analysis is run.

   ==============   =================================================================
   ``type`` |str|   when the sensitivities are computed:

                    * ``'-computeAtEachStep'``  automatically at the end of each step
                    * ``'-computeByCommand'``  by calling ``computeGradients``
   ==============   =================================================================

.. note::

   Integrators that implement the sensitivity computation include ``LoadControl``,
   ``DisplacementControl``, ``MinUnbalDispNorm``, ``ArcLength``, ``Newmark`` and
   ``HarmonicSteadyState``. With any other integrator the command is accepted, but no
   sensitivities are computed. Elements and materials must also implement the
   sensitivity methods; see the change log for the ones added recently (``Steel01``
   isotropic hardening, ``Concrete02``, ``ElasticBeamColumn`` ...).

.. note::

   The command needs an argument. Older documents spelled the second option
   ``'-compuateByCommand'``; the correct spelling is ``'-computeByCommand'``.

Examples
--------

Example:

.. code-block:: python

   ops.analysis('Static')
   ops.integrator('LoadControl', 1.0)
   ops.sensitivityAlgorithm('-computeAtEachStep')

.. seealso::

   :doc:`computeGradients`, :doc:`parameter`, :doc:`sensitivityex`
