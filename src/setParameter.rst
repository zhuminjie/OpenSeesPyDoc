.. include:: sub.txt

======================
 setParameter command
======================

.. function:: setParameter('-val', newValue, '-ele', *eleTags, *args)

.. function:: setParameter('-val', newValue, '-eleRange', start, end, *args)

   Set a value of the elements, without creating a parameter. The new value is assigned
   to the property identified by ``args`` in all selected elements.

   ====================   ============================================================
   ``newValue`` |float|   the updated value to which the parameter needs to be set.
   ``eleTags`` |listi|    a list of element tags. ``'-eles'`` and ``'-element'`` are accepted in place of ``'-ele'``
   ``start`` |int|        start element tag
   ``end`` |int|          end element tag
   ``args`` |lists|       a list of strings for the element parameter, e.g. ``'material', 1, 'E'``
   ====================   ============================================================

One of ``'-ele'`` or ``'-eleRange'`` must follow ``newValue``; otherwise the next
   argument is discarded.

Examples
--------

Set the elastic modulus of material 1 in elements 1 to 4:

.. code-block:: python

   ops.setParameter('-val', 30000.0, '-ele', 1, 2, 3, 4, 'material', 1, 'E')

Set the yield strength of the steel material in elements 5 to 12:

.. code-block:: python

   ops.setParameter('-val', 50.0, '-eleRange', 5, 12, 'material', 1, 'fy')

.. seealso::

   :doc:`parameter`, :doc:`updateParameter`
