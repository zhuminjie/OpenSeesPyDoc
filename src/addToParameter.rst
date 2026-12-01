.. include:: sub.txt

========================
 addToParameter command
========================

.. function:: addToParameter(tag, <specific parameter args>)

   Map an additional object (element, node or load pattern) to an existing parameter. A
   change of the parameter value (``updateParameter``) or the sensitivity with respect
   to the parameter then include every mapped object.

   =============================   ===============================================================
   ``tag`` |int|                   integer tag identifying an existing parameter
   ``<specific parameter args>``   the object and its parameter identifiers, as for ``parameter``:

                                   * ``'element', eleTag, *args``
                                   * ``'node', nodeTag, *args``
                                   * ``'loadPattern', patternTag, *args``
   =============================   ===============================================================

.. note::

   ``'randomVariable'``, ``'region'`` and the special ``'disp'`` and ``'lambda'`` forms
   of ``parameter`` cannot be used with ``addToParameter``.

Examples
--------

One random variable controls the elastic modulus of two columns:

.. code-block:: python

   ops.randomVariable(62, 'lognormal', '-mean', 30000.0, '-stdv', 3000.0)
   ops.parameter(12, 'randomVariable', 62, 'element', 1, 'E')
   ops.addToParameter(12, 'element', 3, 'E')

.. seealso::

   :doc:`parameter`
