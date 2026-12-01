.. include:: sub.txt

===================
 parameter command
===================

.. function:: parameter(tag, <specific parameter args>)

   Create a parameter. A parameter is a named handle on a number in the finite element
   model (a material property, a section dimension, a load magnitude, a nodal
   coordinate...). Parameters are used for three purposes: to update a model value after
   the model is built (``updateParameter``), as the variables of the direct
   differentiation method (DDM) response sensitivity analysis (``sensitivityAlgorithm``,
   ``sensNodeDisp``, ...) and to connect finite element values with the random variables
   of a reliability analysis (``randomVariable``). The command returns the parameter
   tag.

   =============================   =============================================================================================================================================================================================================================================================================================================
   ``tag`` |int|                   integer tag identifying the parameter. It must be unique among the parameters of the domain. Tags do not have to be consecutive
   ``<specific parameter args>``   one of the following forms:

                                   * *(no arguments)*  a parameter that is not attached to any object
                                   * ``value``  a parameter that is not attached to any object and has the initial value ``value``
                                   * ``'element', eleTag, *args``  parameter of element ``eleTag``. ``args`` are the parameter identifiers of the element, e.g. ``'E'``, ``'A'``, ``'section', 3, 'material', 1, 'E'``
                                   * ``'node', nodeTag, *args``  parameter of node ``nodeTag``, e.g. ``'coord', 1`` for the coordinate in direction 1 (shape parameter), or ``'mass', 'x'`` for the nodal mass in direction x
                                   * ``'loadPattern', patternTag, *args``  load parameter, e.g. ``'loadAtNode', nodeTag, dof`` or ``'elementLoad', eleTag, 'wy'``. ``'pattern'`` is accepted in place of ``'loadPattern'``
                                   * ``'region', regionTag, *args``  parameter of a mesh region
                                   * ``'node', nodeTag, 'disp', dof``  the displacement of a node, used as a response variable in limit-state functions
                                   * ``'loadPattern', patternTag, 'lambda'``  the load factor of a load pattern
                                   * ``'randomVariable', rvTag, ...``  associate the parameter with a random variable (not with the ``'disp'`` and ``'lambda'`` forms). This can be followed by any of the object forms above, or stand alone. Stand-alone, the parameter only carries the value of the random variable (as for a limit-state function that depends only on the random variables)
   =============================   =============================================================================================================================================================================================================================================================================================================

.. note::

   A parameter that is attached to a random variable receives the random variable's
   value in each step of the reliability analysis, and ``par[paramTag]`` (not
   ``par[rvTag]``) gives that value in a limit-state function.

.. note::

   The element, node and load pattern must exist when the parameter is created, so
   create parameters after the model (and the load pattern) has been defined. Use
   ``addToParameter`` to map further objects to the same parameter, so that one random
   variable controls many elements.

.. note::

   For the DDM, the parameter identifiers are those the element, section or material
   implements in its ``setParameter`` method. Examples: ``'E'`` and ``'A'`` for a
   ``truss`` element and its elastic material; ``'E'``, ``'fy'``, ``'b'`` for
   ``Steel01``; ``'fc'`` for ``Concrete01``. An identifier that the object does not know
   produces a warning; the parameter is still created but has no effect (zero
   sensitivity). Check the source of the object if in doubt.

.. note::

   Scott M.H., Haukaas T. (2008). "Software framework for parameter updating and finite
   element response sensitivity analysis." Journal of Computing in Civil Engineering,
   22(5):281-291.

Examples
--------

To identify the elastic modulus, E, of the material 1 at section 3 of element 4:

.. code-block:: python

   ops.parameter(1, 'element', 4, 'section', 3, 'material', 1, 'E')

To identify the elastic modulus, E, of elastic section 3 of element 4 (an elastic
section has no material):

.. code-block:: python

   ops.parameter(1, 'element', 4, 'section', 3, 'E')

To parameterize E for element 4 with material 1 (no section need to be defined):

.. code-block:: python

   ops.parameter(1, 'element', 4, 'material', 1, 'E')

Cross-sectional area of a truss element:

.. code-block:: python

   ops.parameter(2, 'element', 1, 'A')

A random variable that controls the elastic modulus of element 1:

.. code-block:: python

   ops.randomVariable(1, 'lognormal', '-mean', 29000.0, '-stdv', 2900.0)
   ops.parameter(1, 'randomVariable', 1, 'element', 1, 'E')

A random variable that only enters the limit-state function:

.. code-block:: python

   ops.parameter(3, 'randomVariable', 2)

The magnitude of a nodal load (load pattern 1, load at node 2, direction 1) and a nodal
coordinate:

.. code-block:: python

   ops.parameter(4, 'randomVariable', 3, 'loadPattern', 1, 'loadAtNode', 2, 1)
   ops.parameter(5, 'randomVariable', 4, 'node', 1, 'coord', 1)

A distributed element load:

.. code-block:: python

   ops.parameter(6, 'randomVariable', 5, 'loadPattern', 1, 'elementLoad', 2, 'wy')

The displacement of node 2 in direction 1 as a response variable:

.. code-block:: python

   ops.parameter(7, 'node', 2, 'disp', 1)
   ops.performanceFunction(1, '0.15 - par[7]')

.. seealso::

   :doc:`addToParameter`, :doc:`updateParameter`, :doc:`setParameter`,
   :doc:`randomVariable`, :doc:`sensitivityAlgorithm`
