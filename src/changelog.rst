.. include:: sub.txt

==============
  Change Log
==============

* **Unreleased** (changes from 3/19/2026 to 11/28/2026)

  * Add FAM_CS nD material (`#1767 <https://github.com/OpenSees/OpenSees/pull/1767>`__)
  * Add ``GPCConcreteUnconfined01`` and ``GPCConcreteConfined01`` geopolymer concrete materials (`#1829 <https://github.com/OpenSees/OpenSees/pull/1829>`__)
  * Add ``FrictionSpringDamper`` (`#1804 <https://github.com/OpenSees/OpenSees/pull/1804>`__)
  * Add MEFI-3D element (`#1772 <https://github.com/OpenSees/OpenSees/pull/1772>`__)
  * Add SuanPan section integration and warping derivative calculations (the author notes that torsion still has bugs)
  * Add ``CorotationalBattini`` 3D geometric transformation and ``-consistent`` option for 2D and 3D PDelta transformations
  * Add DDM response sensitivity for Steel01 isotropic hardening (`#1820 <https://github.com/OpenSees/OpenSees/pull/1820>`__), Concrete02 and Concrete02IS (`#1841 <https://github.com/OpenSees/OpenSees/pull/1841>`__), and ElasticBeam2d/3d (`#1864 <https://github.com/OpenSees/OpenSees/pull/1864>`__)
  * Add ``-binary`` option to ``printA`` (`#1859 <https://github.com/OpenSees/OpenSees/pull/1859>`__) and optional float32 storage for binary recorders (`#1860 <https://github.com/OpenSees/OpenSees/pull/1860>`__)
  * VTKHDF recorder: add element tags, node tags, force recording and ``-region`` filtering; add ``loadConst`` support for H5DRM (`#1761 <https://github.com/OpenSees/OpenSees/pull/1761>`__)
  * Add ``setTrialStrain`` and ``commitState`` to OpenSeesPy (`#1741 <https://github.com/OpenSees/OpenSees/pull/1741>`__)
  * Add ``-factorOnce`` to Newton algorithms (`#1748 <https://github.com/OpenSees/OpenSees/pull/1748>`__)
  * Add optional local non-viscous damping (``-lnvd``) to ``ExplicitBathe`` (`#1832 <https://github.com/OpenSees/OpenSees/pull/1832>`__)
  * UMFPACK: add 64-bit index support (`#1737 <https://github.com/OpenSees/OpenSees/pull/1737>`__, `#1744 <https://github.com/OpenSees/OpenSees/pull/1744>`__) and reuse of the numeric factorization (`#1762 <https://github.com/OpenSees/OpenSees/pull/1762>`__)
  * ElasticBeam 2D/3D: add optional ``G`` and ``Av`` for shear deformations (`#1760 <https://github.com/OpenSees/OpenSees/pull/1760>`__, `#1793 <https://github.com/OpenSees/OpenSees/pull/1793>`__) and linearly varying partial distributed load in 3D (`#1755 <https://github.com/OpenSees/OpenSees/pull/1755>`__)
  * MPCO recorder: support ``mixedBeamColumn`` and ``TwoNodeLinkSection`` (`#1721 <https://github.com/OpenSees/OpenSees/pull/1721>`__)
  * Add strain response to Tri31 (`#1803 <https://github.com/OpenSees/OpenSees/pull/1803>`__), ``localForce`` alias for ``corotTruss`` (`#1857 <https://github.com/OpenSees/OpenSees/pull/1857>`__) and optional ``beta`` for ConcreteZBH (`#1819 <https://github.com/OpenSees/OpenSees/pull/1819>`__)
  * Fix state, tangent and envelope reloading problems in HystereticSM and Hysteretic (`#1718 <https://github.com/OpenSees/OpenSees/pull/1718>`__, `#1745 <https://github.com/OpenSees/OpenSees/pull/1745>`__, `#1808 <https://github.com/OpenSees/OpenSees/pull/1808>`__, `#1816 <https://github.com/OpenSees/OpenSees/pull/1816>`__, `#1818 <https://github.com/OpenSees/OpenSees/pull/1818>`__, `#1823 <https://github.com/OpenSees/OpenSees/pull/1823>`__, `#1839 <https://github.com/OpenSees/OpenSees/pull/1839>`__)
  * Fix committed state restore in Concrete02 (`#1837 <https://github.com/OpenSees/OpenSees/pull/1837>`__) and R degradation in SteelMPF (`#1734 <https://github.com/OpenSees/OpenSees/pull/1734>`__)
  * Fix ``revertToLastCommit`` and serialization in CreepShrinkageACI209 (`#1763 <https://github.com/OpenSees/OpenSees/pull/1763>`__, `#1776 <https://github.com/OpenSees/OpenSees/pull/1776>`__)
  * TenNodeTetrahedron: fix volume integration (6x too small), heap overflow, ``setParameter`` and ``-doInitDisp`` (`#1833 <https://github.com/OpenSees/OpenSees/pull/1833>`__)
  * Fixes to thermal models and ``sendSelf``/``recvSelf`` (`#1728 <https://github.com/OpenSees/OpenSees/pull/1728>`__, `#1729 <https://github.com/OpenSees/OpenSees/pull/1729>`__, `#1730 <https://github.com/OpenSees/OpenSees/pull/1730>`__, `#1731 <https://github.com/OpenSees/OpenSees/pull/1731>`__, `#1732 <https://github.com/OpenSees/OpenSees/pull/1732>`__, `#1733 <https://github.com/OpenSees/OpenSees/pull/1733>`__, `#1736 <https://github.com/OpenSees/OpenSees/pull/1736>`__, `#1756 <https://github.com/OpenSees/OpenSees/pull/1756>`__), committed state storage (`#1726 <https://github.com/OpenSees/OpenSees/pull/1726>`__, `#1743 <https://github.com/OpenSees/OpenSees/pull/1743>`__) and Domain (`#1720 <https://github.com/OpenSees/OpenSees/pull/1720>`__)
  * Fix memory leaks in H5DRM (`#1715 <https://github.com/OpenSees/OpenSees/pull/1715>`__), fiber sections (`#1746 <https://github.com/OpenSees/OpenSees/pull/1746>`__, `#1750 <https://github.com/OpenSees/OpenSees/pull/1750>`__), GeneralizedEigenSolver and ``wipeAnalysis`` (`#1826 <https://github.com/OpenSees/OpenSees/pull/1826>`__)
  * Fiber sections with too many fibers now exit with a message (`#1752 <https://github.com/OpenSees/OpenSees/pull/1752>`__); prevent a buffer overflow in ForceBeamColumn (`#1790 <https://github.com/OpenSees/OpenSees/pull/1790>`__)
  * Fix integration weights of ConcentratedPlasticity and ConcentratedCurvature (`#1847 <https://github.com/OpenSees/OpenSees/pull/1847>`__, `#1848 <https://github.com/OpenSees/OpenSees/pull/1848>`__)
  * Fix stiffness matrices and ``revertToStart`` in corotational 2D, 3D and warping transformations
  * Fix tangent stiffness of SFI_MVLEM_3D (`#1770 <https://github.com/OpenSees/OpenSees/pull/1770>`__, `#1771 <https://github.com/OpenSees/OpenSees/pull/1771>`__), CatenaryCable self-weight (`#1798 <https://github.com/OpenSees/OpenSees/pull/1798>`__) and varying loads on ModElasticBeam3d (`#1805 <https://github.com/OpenSees/OpenSees/pull/1805>`__)
  * Fix sensitivity after ``loadConst`` (`#1851 <https://github.com/OpenSees/OpenSees/pull/1851>`__) and of hysteretic materials (`#1757 <https://github.com/OpenSees/OpenSees/pull/1757>`__), inertia load of Timoshenko beams (`#1856 <https://github.com/OpenSees/OpenSees/pull/1856>`__) and ground motion accelerations (`#1813 <https://github.com/OpenSees/OpenSees/pull/1813>`__)
  * Solver and analysis fixes: empty and 1x1 systems (`#1738 <https://github.com/OpenSees/OpenSees/pull/1738>`__), BandGeneral (`#1786 <https://github.com/OpenSees/OpenSees/pull/1786>`__), SuperLU (`#1809 <https://github.com/OpenSees/OpenSees/pull/1809>`__), ArpackSOE (`#1783 <https://github.com/OpenSees/OpenSees/pull/1783>`__), incremental MP constraints (`#1740 <https://github.com/OpenSees/OpenSees/pull/1740>`__)
  * Fix ``InitialStateAnalysis`` (`#1754 <https://github.com/OpenSees/OpenSees/pull/1754>`__), TwoNodeLink (`#1747 <https://github.com/OpenSees/OpenSees/pull/1747>`__), BarSlip ``ancLratio`` (`#1758 <https://github.com/OpenSees/OpenSees/pull/1758>`__), brickUP elements and SSPquadUP (`#1810 <https://github.com/OpenSees/OpenSees/pull/1810>`__, `#1811 <https://github.com/OpenSees/OpenSees/pull/1811>`__), corotational shell transformation (`#1854 <https://github.com/OpenSees/OpenSees/pull/1854>`__)
  * Fix several Tcl and Python commands, including ``print``/``printModel``, ``block2D``, solver options and ``-initialThenCurrent``, and a LimitState material crash without a limit curve
  * Remove ``CreepMaterial`` (`#1764 <https://github.com/OpenSees/OpenSees/pull/1764>`__, `#1765 <https://github.com/OpenSees/OpenSees/pull/1765>`__)

* **Version 3.8.0.0** (3/18/2026)

  * Pre-release 3.8.0.0a1 was uploaded on the same day. This period includes the OpenSees framework updates to 3.7.2 and 3.8.0.
  * Add ASDSteel1D (`#1643 <https://github.com/OpenSees/OpenSees/pull/1643>`__), CreepShrinkageACI209 (`#1656 <https://github.com/OpenSees/OpenSees/pull/1656>`__) and LinearElasticGGmax equivalent linear (`#1667 <https://github.com/OpenSees/OpenSees/pull/1667>`__, `#1671 <https://github.com/OpenSees/OpenSees/pull/1671>`__, `#1683 <https://github.com/OpenSees/OpenSees/pull/1683>`__) materials
  * ASDPlasticMaterial3D: more robust integration and more flow options (`#1689 <https://github.com/OpenSees/OpenSees/pull/1689>`__)
  * Add ``ExplicitBathe`` and ``ExplicitDifferenceStatic`` integrators (`#1696 <https://github.com/OpenSees/OpenSees/pull/1696>`__) and ``equationConstraint`` (`#1609 <https://github.com/OpenSees/OpenSees/pull/1609>`__)
  * Add PythonSparse interface for linear and eigen solvers (`#1676 <https://github.com/OpenSees/OpenSees/pull/1676>`__, `#1710 <https://github.com/OpenSees/OpenSees/pull/1710>`__) and LAPACK ``dsygvx`` eigen solver (`#1660 <https://github.com/OpenSees/OpenSees/pull/1660>`__); update ITPACK solver (`#1623 <https://github.com/OpenSees/OpenSees/pull/1623>`__)
  * Add VTKHDF recorder (`#1561 <https://github.com/OpenSees/OpenSees/pull/1561>`__, `#1616 <https://github.com/OpenSees/OpenSees/pull/1616>`__) and viscous PML variant (`#1585 <https://github.com/OpenSees/OpenSees/pull/1585>`__)
  * Add distributed moments as ``eleLoad`` for 2D beams (`#1650 <https://github.com/OpenSees/OpenSees/pull/1650>`__) and section integration for MVLEM and SFI-MVLEM (`#1674 <https://github.com/OpenSees/OpenSees/pull/1674>`__)
  * Add remesh option to ``mesh`` (`#1584 <https://github.com/OpenSees/OpenSees/pull/1584>`__), ``mixedBeamColumn`` to Tcl (`#1597 <https://github.com/OpenSees/OpenSees/pull/1597>`__) and gmsh recorder to Python
  * Add ``-numSubLevels`` and ``-numSubSteps`` for transient analysis in OpenSeesPy (`#1645 <https://github.com/OpenSees/OpenSees/pull/1645>`__) and ``sectionResponseType`` (`#1680 <https://github.com/OpenSees/OpenSees/pull/1680>`__)
  * Add lumped mass option for quad and brick elements (`#1683 <https://github.com/OpenSees/OpenSees/pull/1683>`__) and sparse system output in COO format (`#1630 <https://github.com/OpenSees/OpenSees/pull/1630>`__)
  * Add ``setParameter`` to NDMaterial wrappers (`#1640 <https://github.com/OpenSees/OpenSees/pull/1640>`__) and ElasticMultilinear (`#1695 <https://github.com/OpenSees/OpenSees/pull/1695>`__); add DDM to Steel02 (`#1711 <https://github.com/OpenSees/OpenSees/pull/1711>`__)
  * Major update of HystereticSM, including the new ``-rotY`` option (`#1699 <https://github.com/OpenSees/OpenSees/pull/1699>`__, `#1706 <https://github.com/OpenSees/OpenSees/pull/1706>`__)
  * Add mass lumping for MPIDiagonal (`#1685 <https://github.com/OpenSees/OpenSees/pull/1685>`__), optional analysis end time (`#1661 <https://github.com/OpenSees/OpenSees/pull/1661>`__, `#1662 <https://github.com/OpenSees/OpenSees/pull/1662>`__) and global penalty value for the Auto constraint handler (`#1607 <https://github.com/OpenSees/OpenSees/pull/1607>`__)
  * Major rework of geometric transformations (`#1628 <https://github.com/OpenSees/OpenSees/pull/1628>`__)
  * Fix transverse shear order between shell sections and nD materials (`#1606 <https://github.com/OpenSees/OpenSees/pull/1606>`__); make surface loads work for shells (`#1634 <https://github.com/OpenSees/OpenSees/pull/1634>`__)
  * Update twoNodeLinkSection (`#1579 <https://github.com/OpenSees/OpenSees/pull/1579>`__), ``fiberData`` (`#1594 <https://github.com/OpenSees/OpenSees/pull/1594>`__) and GroundMotion (`#1557 <https://github.com/OpenSees/OpenSees/pull/1557>`__); Path time series accepts lists or sequences (`#1603 <https://github.com/OpenSees/OpenSees/pull/1603>`__)
  * Fix SFI_MVLEM tangent (`#1613 <https://github.com/OpenSees/OpenSees/pull/1613>`__); add E_SFI_MVLEM_3D to MPCO recorder (`#1641 <https://github.com/OpenSees/OpenSees/pull/1641>`__); allow quad mesh with two-node lines (`#1629 <https://github.com/OpenSees/OpenSees/pull/1629>`__)
  * Add ``getCharacteristicLength`` to force-based beams (`#1642 <https://github.com/OpenSees/OpenSees/pull/1642>`__); update Lagrange constraint handling (`#1626 <https://github.com/OpenSees/OpenSees/pull/1626>`__, `#1694 <https://github.com/OpenSees/OpenSees/pull/1694>`__) and UniformDamping (`#1702 <https://github.com/OpenSees/OpenSees/pull/1702>`__)
  * Fix memory leak in ElementStateParameter (`#1688 <https://github.com/OpenSees/OpenSees/pull/1688>`__), MUMPS MPI communicator (`#1684 <https://github.com/OpenSees/OpenSees/pull/1684>`__), CreepShrinkageACI209 (`#1681 <https://github.com/OpenSees/OpenSees/pull/1681>`__) and empty vectors in HystereticSM (`#1648 <https://github.com/OpenSees/OpenSees/pull/1648>`__)
  * More efficient mixed beam-column state determination (`#1713 <https://github.com/OpenSees/OpenSees/pull/1713>`__); remove unnecessary Brick constructor output (`#1708 <https://github.com/OpenSees/OpenSees/pull/1708>`__)

* **Version 3.7.1.2** (2/21/2025)

  * Update damping via parameters for shell, zero-length, beam and solid elements (`#1566 <https://github.com/OpenSees/OpenSees/pull/1566>`__)
  * PFEM: add center node for FSI cells, fixes and remeshing (`#1574 <https://github.com/OpenSees/OpenSees/pull/1574>`__, `#1575 <https://github.com/OpenSees/OpenSees/pull/1575>`__)
  * Add load factor sensitivity (`#1568 <https://github.com/OpenSees/OpenSees/pull/1568>`__) and tangent sensitivity for zero-length element (`#1571 <https://github.com/OpenSees/OpenSees/pull/1571>`__)
  * J2PlateFibre: add mass density and handle negative yield stress (`#1573 <https://github.com/OpenSees/OpenSees/pull/1573>`__)
  * Use common PathSeries parsing for Tcl and Python (`#1570 <https://github.com/OpenSees/OpenSees/pull/1570>`__); add ``-subtractInit`` option to ``sp``
  * Limit iterations in static condensation (`#1560 <https://github.com/OpenSees/OpenSees/pull/1560>`__); fix element API (`#1559 <https://github.com/OpenSees/OpenSees/pull/1559>`__)

* **Version 3.7.0.6** (12/21/2024)

  * Add QbSandCPT and TzSandCPT models for axial response of piles in sand (`#1336 <https://github.com/OpenSees/OpenSees/pull/1336>`__, `#1531 <https://github.com/OpenSees/OpenSees/pull/1531>`__)
  * Add new runtime layer, OpenSeesRT (`#1469 <https://github.com/OpenSees/OpenSees/pull/1469>`__)
  * Recorders: add center of curvature (`#1512 <https://github.com/OpenSees/OpenSees/pull/1512>`__) and failed plate section output (`#1554 <https://github.com/OpenSees/OpenSees/pull/1554>`__); fix Node XML recorder (`#1547 <https://github.com/OpenSees/OpenSees/pull/1547>`__) and ``-closeOnWrite``
  * Add JSON output for IMK materials and ConcreteCM (`#1523 <https://github.com/OpenSees/OpenSees/pull/1523>`__, `#1524 <https://github.com/OpenSees/OpenSees/pull/1524>`__); improve messages and data output (`#1522 <https://github.com/OpenSees/OpenSees/pull/1522>`__)
  * Add points spectrum to Python (`#1525 <https://github.com/OpenSees/OpenSees/pull/1525>`__); add ``permSpec`` option for SuperLU and option to ignore initial node displacement for SP constraints
  * Fixes to KRAlphaExplicit, GimmeMCK and Newmark integrators (`#1511 <https://github.com/OpenSees/OpenSees/pull/1511>`__, `#1518 <https://github.com/OpenSees/OpenSees/pull/1518>`__, `#1527 <https://github.com/OpenSees/OpenSees/pull/1527>`__, `#1539 <https://github.com/OpenSees/OpenSees/pull/1539>`__)
  * Fix SeriesMaterial (`#1515 <https://github.com/OpenSees/OpenSees/pull/1515>`__), dispBeamColumnThermal 2D (`#1514 <https://github.com/OpenSees/OpenSees/pull/1514>`__), Py/Qz/Tz Simple materials (`#1530 <https://github.com/OpenSees/OpenSees/pull/1530>`__), ElasticMultiLinear with more than 64 points (`#1543 <https://github.com/OpenSees/OpenSees/pull/1543>`__) and ShallowFoundationGen (`#1528 <https://github.com/OpenSees/OpenSees/pull/1528>`__)
  * Add ``sendSelf``/``recvSelf`` to SAniSandMS (`#1532 <https://github.com/OpenSees/OpenSees/pull/1532>`__); use more precise Lobatto and Radau points (`#1549 <https://github.com/OpenSees/OpenSees/pull/1549>`__)
  * Remove ReeseStiffClayAboveWS, VuggyLimestone, CementedSoil, WeakRock and LiquefiedSand backbones from the Python interpreter (`#1517 <https://github.com/OpenSees/OpenSees/pull/1517>`__)

* **Version 3.7.0.4** (9/10/2024)

  * Improve H5DRM file handling (`#1509 <https://github.com/OpenSees/OpenSees/pull/1509>`__); add overloaded ConcreteCM constructor (`#1510 <https://github.com/OpenSees/OpenSees/pull/1510>`__)
  * Fix builds for Windows and Apple Silicon (`#1461 <https://github.com/OpenSees/OpenSees/pull/1461>`__, `#1499 <https://github.com/OpenSees/OpenSees/pull/1499>`__, `#1506 <https://github.com/OpenSees/OpenSees/pull/1506>`__); fix a small bug in the straight pipe element (`#1507 <https://github.com/OpenSees/OpenSees/pull/1507>`__)

* **Version 3.7.0.3** (9/6/2024)

  * Add straight and curved pipe elements with pipe section and material (`#1503 <https://github.com/OpenSees/OpenSees/pull/1503>`__, `#1504 <https://github.com/OpenSees/OpenSees/pull/1504>`__)
  * Add ShellNLDKGTThermal and Beam3dThermalAction updates, and thermal shell sections to Python (`#1498 <https://github.com/OpenSees/OpenSees/pull/1498>`__)
  * Fix H5DRM (`#1489 <https://github.com/OpenSees/OpenSees/pull/1489>`__), CFSSSWP with MSVC (`#1490 <https://github.com/OpenSees/OpenSees/pull/1490>`__) and wiping of damping in Python (`#1488 <https://github.com/OpenSees/OpenSees/pull/1488>`__)
  * Updates to PVD recorder and JSON output (`#1492 <https://github.com/OpenSees/OpenSees/pull/1492>`__), MinMax NDMaterial (`#1497 <https://github.com/OpenSees/OpenSees/pull/1497>`__) and section representations (`#1400 <https://github.com/OpenSees/OpenSees/pull/1400>`__)
  * Fix trapezoidal load parsing in Tcl (`#1496 <https://github.com/OpenSees/OpenSees/pull/1496>`__) and energy parameter of the 3D force-based element (`#1502 <https://github.com/OpenSees/OpenSees/pull/1502>`__)

* **Version 3.7.0.1** (8/16/2024)

  * Add ASDConcrete1D (`#1449 <https://github.com/OpenSees/OpenSees/pull/1449>`__), ``twoNodeLinkSection`` (`#1473 <https://github.com/OpenSees/OpenSees/pull/1473>`__), MinMax NDMaterial (`#1482 <https://github.com/OpenSees/OpenSees/pull/1482>`__) and ForceBeamColumn3dThermal (`#1475 <https://github.com/OpenSees/OpenSees/pull/1475>`__)
  * Add Timoshenko beam-column to ``mesh`` (`#1472 <https://github.com/OpenSees/OpenSees/pull/1472>`__), more reliability commands to Python (`#1476 <https://github.com/OpenSees/OpenSees/pull/1476>`__) and 3D thermal beam load (`#1483 <https://github.com/OpenSees/OpenSees/pull/1483>`__)
  * Add ``setParameter`` to shell elements (`#1467 <https://github.com/OpenSees/OpenSees/pull/1467>`__); fix ``sendSelf``/``recvSelf`` (`#1462 <https://github.com/OpenSees/OpenSees/pull/1462>`__, `#1471 <https://github.com/OpenSees/OpenSees/pull/1471>`__)
  * Remove ShellANDeS and the previous ASDPlasticMaterial; replace H5DRM with H5DRMLoadPattern (`#1478 <https://github.com/OpenSees/OpenSees/pull/1478>`__, `#1485 <https://github.com/OpenSees/OpenSees/pull/1485>`__)

* **Version 3.6.0.3** (6/24/2024)

  * Add ASDCoupledHinge3D section (`#1422 <https://github.com/OpenSees/OpenSees/pull/1422>`__) and ``-doInitDisp`` option for FourNodeTetrahedron (`#1372 <https://github.com/OpenSees/OpenSees/pull/1372>`__)
  * Add Auto constraint handler and incremental SP and MP constraints (`#1450 <https://github.com/OpenSees/OpenSees/pull/1450>`__, `#1454 <https://github.com/OpenSees/OpenSees/pull/1454>`__)
  * Add inertia force from uniform excitation to PFEM elements (`#1455 <https://github.com/OpenSees/OpenSees/pull/1455>`__)
  * MasonPan12: compute panel shear strain and shear force (`#1448 <https://github.com/OpenSees/OpenSees/pull/1448>`__)
  * Fix X and/or B convergence tests (`#1456 <https://github.com/OpenSees/OpenSees/pull/1456>`__); share Tcl and Python section output commands (`#1451 <https://github.com/OpenSees/OpenSees/pull/1451>`__)
  * Update path and time data in ``sendSelf``/``recvSelf`` (`#1412 <https://github.com/OpenSees/OpenSees/pull/1412>`__); add ``getClassType`` to MVLEM elements (`#1457 <https://github.com/OpenSees/OpenSees/pull/1457>`__)

* **Version 3.6.0.2** (6/17/2024)

  * This period includes the OpenSees framework update to 3.6.0.
  * Add MEFI (`#1315 <https://github.com/OpenSees/OpenSees/pull/1315>`__), ModElasticBeam3d (`#1346 <https://github.com/OpenSees/OpenSees/pull/1346>`__), ASDShellT3 (`#1391 <https://github.com/OpenSees/OpenSees/pull/1391>`__), Inno3DPnPJoint (`#1357 <https://github.com/OpenSees/OpenSees/pull/1357>`__), 2D FSI (`#1423 <https://github.com/OpenSees/OpenSees/pull/1423>`__) and 3D warping (`#1373 <https://github.com/OpenSees/OpenSees/pull/1373>`__) elements
  * Add reinforced concrete membrane models (`#1324 <https://github.com/OpenSees/OpenSees/pull/1324>`__), ContinuumUniaxial (`#1321 <https://github.com/OpenSees/OpenSees/pull/1321>`__), ASDPlasticMaterial (`#1398 <https://github.com/OpenSees/OpenSees/pull/1398>`__), and Parallel3D and InitStrain wrappers (`#1397 <https://github.com/OpenSees/OpenSees/pull/1397>`__)
  * Add drift and envelope drift recorders (`#1312 <https://github.com/OpenSees/OpenSees/pull/1312>`__) and MPAccSeries time series (`#1313 <https://github.com/OpenSees/OpenSees/pull/1313>`__)
  * Python: add damping and ``region -damp`` (`#1322 <https://github.com/OpenSees/OpenSees/pull/1322>`__, `#1326 <https://github.com/OpenSees/OpenSees/pull/1326>`__), ElasticThermal (`#1337 <https://github.com/OpenSees/OpenSees/pull/1337>`__), TriSurfaceLoad (`#1367 <https://github.com/OpenSees/OpenSees/pull/1367>`__) and ``classType`` (`#1402 <https://github.com/OpenSees/OpenSees/pull/1402>`__)
  * ForceBeamColumn3d: add partial uniform and trapezoidal loads (`#1407 <https://github.com/OpenSees/OpenSees/pull/1407>`__, `#1439 <https://github.com/OpenSees/OpenSees/pull/1439>`__)
  * Add options to ASDShellQ4 (`#1393 <https://github.com/OpenSees/OpenSees/pull/1393>`__) and ASDConcrete3D (`#1396 <https://github.com/OpenSees/OpenSees/pull/1396>`__); add MPCO recorder outputs (`#1421 <https://github.com/OpenSees/OpenSees/pull/1421>`__)
  * Update TripleFrictionPendulumX to version 2.0 (`#1414 <https://github.com/OpenSees/OpenSees/pull/1414>`__)
  * Extensive ``sendSelf``/``recvSelf`` and ``revertToStart`` fixes, e.g. (`#1318 <https://github.com/OpenSees/OpenSees/pull/1318>`__, `#1323 <https://github.com/OpenSees/OpenSees/pull/1323>`__, `#1329 <https://github.com/OpenSees/OpenSees/pull/1329>`__, `#1381 <https://github.com/OpenSees/OpenSees/pull/1381>`__, `#1403 <https://github.com/OpenSees/OpenSees/pull/1403>`__, `#1411 <https://github.com/OpenSees/OpenSees/pull/1411>`__, `#1413 <https://github.com/OpenSees/OpenSees/pull/1413>`__, `#1420 <https://github.com/OpenSees/OpenSees/pull/1420>`__)
  * Improve energy calculation (`#1395 <https://github.com/OpenSees/OpenSees/pull/1395>`__); make Truss initial displacement optional (`#1385 <https://github.com/OpenSees/OpenSees/pull/1385>`__)
  * Allow 3 DOF per node in ZeroLengthContact2D (`#1342 <https://github.com/OpenSees/OpenSees/pull/1342>`__); fix corotational shells (`#1358 <https://github.com/OpenSees/OpenSees/pull/1358>`__)
  * Fix 10-node tetrahedron and SAniSandMS (`#1371 <https://github.com/OpenSees/OpenSees/pull/1371>`__) and ``-dampMats`` parsing (`#1435 <https://github.com/OpenSees/OpenSees/pull/1435>`__); update MVLEM elements (`#1441 <https://github.com/OpenSees/OpenSees/pull/1441>`__)
  * Fix memory leaks (`#1332 <https://github.com/OpenSees/OpenSees/pull/1332>`__, `#1339 <https://github.com/OpenSees/OpenSees/pull/1339>`__, `#1386 <https://github.com/OpenSees/OpenSees/pull/1386>`__)
  * Add APDVFD and APDFMD dampers (`#1388 <https://github.com/OpenSees/OpenSees/pull/1388>`__, `#1417 <https://github.com/OpenSees/OpenSees/pull/1417>`__), which were disabled within the same period (see below)
  * Remove Concrete01A (`#1316 <https://github.com/OpenSees/OpenSees/pull/1316>`__); MySQL is no longer a required package (`#1353 <https://github.com/OpenSees/OpenSees/pull/1353>`__)
  * Disable APDFMD, APDMD, APDVFD, CFSSSWP, CFSWSWP, FRPConfinedConcrete and RambergOsgoodSteel due to known issues and unreliable results (`#1440 <https://github.com/OpenSees/OpenSees/pull/1440>`__). The message is still in the source code on 11/28/2026.
  * Add or update warnings for Bilin02 and some ModIMK materials that point to replacements (`#1440 <https://github.com/OpenSees/OpenSees/pull/1440>`__)

* **Version 3.5.1.12** (11/28/2023)

  * No changes in the reviewed history could be attributed to this version.

* **Version 3.5.1.11** (11/23/2023)

  * No changes in the reviewed history could be attributed to this version.

* **Version 3.5.1.10** (11/22/2023)

  * Add a creep material wrapper, ``CreepMaterial``, which was removed later (`#1307 <https://github.com/OpenSees/OpenSees/pull/1307>`__, `#1308 <https://github.com/OpenSees/OpenSees/pull/1308>`__)

* **Version 3.5.1.9** (11/8/2023)

  * Add output to Bilin material (`#1302 <https://github.com/OpenSees/OpenSees/pull/1302>`__)

* **Version 3.5.1.8** (10/31/2023)

  * Add TripleFrictionPendulumX (`#1220 <https://github.com/OpenSees/OpenSees/pull/1220>`__) and E-SFI-MVLEM-3D (`#1270 <https://github.com/OpenSees/OpenSees/pull/1270>`__) elements; add and revise PML elements (`#1276 <https://github.com/OpenSees/OpenSees/pull/1276>`__)
  * Add Ratchet (`#1248 <https://github.com/OpenSees/OpenSees/pull/1248>`__) and FRCC (`#1263 <https://github.com/OpenSees/OpenSees/pull/1263>`__) materials, Axial limit curve (`#1260 <https://github.com/OpenSees/OpenSees/pull/1260>`__), and Penalty wrapper to Python (`#1236 <https://github.com/OpenSees/OpenSees/pull/1236>`__)
  * Add ramp and sigmoid time series (`#1239 <https://github.com/OpenSees/OpenSees/pull/1239>`__) and thermal fiber sections for beams and shells (`#1285 <https://github.com/OpenSees/OpenSees/pull/1285>`__)
  * Python: add ShellDKGQ to ``block2D`` and PlasticDamageConcrete3d (`#1235 <https://github.com/OpenSees/OpenSees/pull/1235>`__), and ASI3D8 element (`#1297 <https://github.com/OpenSees/OpenSees/pull/1297>`__)
  * Add triangular shell elements to ``mesh`` (`#1261 <https://github.com/OpenSees/OpenSees/pull/1261>`__)
  * Add ``basicStiffness`` and ``basicDeformation`` recorder options (`#1294 <https://github.com/OpenSees/OpenSees/pull/1294>`__); ``sdfResponse`` accepts a time series (`#1292 <https://github.com/OpenSees/OpenSees/pull/1292>`__)
  * Diagonal system: add lumped matrix option and ``printA`` (`#1265 <https://github.com/OpenSees/OpenSees/pull/1265>`__, `#1266 <https://github.com/OpenSees/OpenSees/pull/1266>`__)
  * ElasticTimoshenkoBeam now takes a section tag (`#1273 <https://github.com/OpenSees/OpenSees/pull/1273>`__)
  * Fix HystereticSM (`#1223 <https://github.com/OpenSees/OpenSees/pull/1223>`__, `#1225 <https://github.com/OpenSees/OpenSees/pull/1225>`__, `#1278 <https://github.com/OpenSees/OpenSees/pull/1278>`__), IMKPeakOriented and IMKPinching (`#1289 <https://github.com/OpenSees/OpenSees/pull/1289>`__)
  * Update ``sendSelf``/``recvSelf`` of Pinching4, Steel4, ElasticMultiLinear and others (`#1264 <https://github.com/OpenSees/OpenSees/pull/1264>`__, `#1267 <https://github.com/OpenSees/OpenSees/pull/1267>`__, `#1282 <https://github.com/OpenSees/OpenSees/pull/1282>`__)
  * Fix time series start time (`#1238 <https://github.com/OpenSees/OpenSees/pull/1238>`__), PVD recorder (`#1256 <https://github.com/OpenSees/OpenSees/pull/1256>`__) and fiber distances (`#1271 <https://github.com/OpenSees/OpenSees/pull/1271>`__)
  * Fix ProfileSPD overflow (`#1232 <https://github.com/OpenSees/OpenSees/pull/1232>`__) and memory management (`#1246 <https://github.com/OpenSees/OpenSees/pull/1246>`__, `#1286 <https://github.com/OpenSees/OpenSees/pull/1286>`__)

* **Version 3.5.1.3** (6/7/2023)

  * Add TDConcreteNL to Tcl; fix resetting of input arguments (`#1218 <https://github.com/OpenSees/OpenSees/pull/1218>`__)

* **Version 3.5.1.2** (6/5/2023)

  * This period includes the OpenSees framework updates to 3.5.0 and 3.5.1.
  * Add E-SFI element (`#1184 <https://github.com/OpenSees/OpenSees/pull/1184>`__), GMG_CyclicReinforcedConcrete (`#1188 <https://github.com/OpenSees/OpenSees/pull/1188>`__) and TDConcreteNL (`#1211 <https://github.com/OpenSees/OpenSees/pull/1211>`__, `#1212 <https://github.com/OpenSees/OpenSees/pull/1212>`__) materials, and ``printX`` command (`#1209 <https://github.com/OpenSees/OpenSees/pull/1209>`__)
  * HystereticSM: new input format, envelope degradation and more options (`#1197 <https://github.com/OpenSees/OpenSees/pull/1197>`__, `#1205 <https://github.com/OpenSees/OpenSees/pull/1205>`__, `#1206 <https://github.com/OpenSees/OpenSees/pull/1206>`__, `#1210 <https://github.com/OpenSees/OpenSees/pull/1210>`__)
  * Secant accelerated Newton with one, two or three terms (`#1183 <https://github.com/OpenSees/OpenSees/pull/1183>`__)
  * Add ``-factorOnce`` to ModifiedNewton and improve embedded beam interface elements (`#1193 <https://github.com/OpenSees/OpenSees/pull/1193>`__, `#1208 <https://github.com/OpenSees/OpenSees/pull/1208>`__)
  * Improve ASDConcrete3D and add results (`#1201 <https://github.com/OpenSees/OpenSees/pull/1201>`__); add ``setParameter`` to enhancedQuad (`#1203 <https://github.com/OpenSees/OpenSees/pull/1203>`__)
  * Update SL material input parameters (`#1194 <https://github.com/OpenSees/OpenSees/pull/1194>`__), Mander backbone and energy calculations (`#1116 <https://github.com/OpenSees/OpenSees/pull/1116>`__)
  * Fix Series3D (`#1198 <https://github.com/OpenSees/OpenSees/pull/1198>`__), MPCO recorder in OpenSeesSP (`#1199 <https://github.com/OpenSees/OpenSees/pull/1199>`__), deletion of Fiber objects (`#1215 <https://github.com/OpenSees/OpenSees/pull/1215>`__) and argument reading (`#1196 <https://github.com/OpenSees/OpenSees/pull/1196>`__, `#1217 <https://github.com/OpenSees/OpenSees/pull/1217>`__)
  * Remove some calls that terminated the program (`#1186 <https://github.com/OpenSees/OpenSees/pull/1186>`__)

* **Version 3.4.0.8** (4/15/2023)

  * Make ``setTrialSectionDeformation`` pure virtual again (internal C++ change)

* **Version `3.4.0.7`<https://github.com/zhuminjie/OpenSeesPy/commit/169d1228baa23b5ea4f520fa3f6b6428dfb6d44e>_** (4/3/2023)

  * Update modalDamping command.
  * Making rigid diaphragm work in X-Y plane for 2D models
  * Making equalDOF use all DOFs if no DOFs are specified
  * Reverted ViscousDamper and BilinearOilDamper

* **Version `3.4.0.6`<>_**
  * Add new ``pyversion`` command
  * Add new Series3D material wrapper
  * Add new ten-node tetrahedron element
  * Rename ``getFixedNodes``, ``getFixedDOFs``, ``getConstrainedNodes``, ``getConstrainedDOFs``, ``getRetainedNodes``, ``getRetainedDOFs``.
  * Add new ``ASDConcrete3D`` Plastic-Damage model

* **Version `3.4.0.5<https://github.com/zhuminjie/OpenSeesPy/tree/v3.4.0.5>`_** (11/29/2022) 

  * update to commit.
  * Fix ElasticBilin.
  * Update SimpleFractureMaterial.
  * Update ASDShellQ4 element.
  * Update LineMesh so that last element nodes not flipped.
  * Update BoucWenMaterial with parallel.
  * Fix ElasticMaterial tangent.
  * ZeroLength not require yaxis input for 2D and 3D models.
  * Add a, b parameter in ENTMaterial.
  * Add material testing command.
  * Add HystereticSmooth and Hysteretic Asym materials.
  * Update ElasticTimoshenkoBeam2D and ElasticTimoshenkoBeam3D
  * Update PM4Sand and PM4Silt materials.
  * Add ConcreteMcftNonlinear5 and ConcreteMcftNonlinear7 materials
  * Add Elastic Isotropic thermal material
  * Add Plate fiber thermal material
  * Add J2PlasticityTermal material
  * Add PlateRebarThermal material
  * Add PlateFromPlaneStressThermal material
  * Add beamWithHinges element
  * Update Parallel and Series materials
  * Update ElasticTubeSection3d 
  * Add HSSSectionIntegration
  * Add FRCC material
  * Add ElasticBDShearSection2d
  * Add ``OpenSeesInfo`` variable
  * Allow strings for section codes in SectionAggregator
  * Add GNG Material
  * Add Orthotropic material wrapper
  * Update PFEM with SSI only structure
  * Add getRVParamTag, getRVValue, gradPerformanceFunction for reliability
  * Add ``'-ele'`` and ``'-node'`` to ``rayleigh`` command
  * Add ``ResponseSpectrumAnalysis`` command
  * Add ``CoulombDamper`` material
  * Add `damping <https://github.com/OpenSees/OpenSees/pull/359>`_
  * Add command ``getPatterns``
  * Add PFEM 3D contact element
  * Add ``'-noFlush'`` option to ``analyze``
  * Add ``ConcentratedPlasticity`` and ``ConcentratedCurvature`` beam integrations

* **Version 3.4.0.2** (7/20/2022)

  * Update to commit `abebbee <https://github.com/OpenSees/OpenSees/tree/abebbeeb5006d9f1c623e713972787eb7db49746>`_.
  * Update sectionForce and sectionDeformation commands.
  * Update Tcl to Python converter.
  * Add IGA to OpenSees.
  * Update reliability commands.
  * Add DuctileFracture material
  * Update mass normalization for full gen lapack eigen solver
  * Add ReeseStiffClayBelowWS, ReeseStiffClayAboveWS, VuggyLimestone, CementedSoil, WeakRock backbone functions
  * Add 2D version of rigidDiaphragm
  * Add ShellNLDKGQ to mesh command
  * Update performanceFunction command
  * Add PythonEvaluator
  * Update startPoint, gradientEvaluator, randomNumberGenerator, searchDirection, meritFunctionCheck, stepSizeRule, rootFinding commands
  * Add runFOSMAnalysis command
  * Add findDesignPoints command
  * Add runFORMAnalysis command
  * Add BoucWenInfill material
  * Add TDConcrete material
  * Add MultiplierMaterial
  * Add TzSimple, PySimple2, SAniSandMS to OpenSeesPy
  * Add SPSW02 to OpenSeesPy
  * Add RegularizedHinge to beam integration
  * Add HystereticAsym and HystereticSmooth materials
  * Add fixedNodes and fixedDOFs commands
  * Add fixed/constrained/retained-Nodes/DOFs commands
  * Add constrainedDOFs and retainedDOFs commands
  * Add getConstraintMatrix command
  * Add timoshenkoBeamColumn element
  * Update NDFiberSection command
  * Update SFI_MVLEM_3D element
  * Update NDFiberSectionWarping2d material
  * Add MaterialBackbone
  * Update GradientInelasticBeamColumn3d
  * Update ElasticBeam2d and 3d

* **Version 3.4.0.1** (12/22/2021)

  * Update to OpenSees version `3.4.0 <https://github.com/OpenSees/OpenSees/releases/tag/v3.4.0>`_ at commit `3b28d0c <https://github.com/OpenSees/OpenSees/commit/3b28d0c8d34e5632e62d313585df8e8656277a5a>`_.
  * Add command for QzSimple2 material
  * Updates to PFEM
  * Add masonry elements
  * Add DBNL3D
  * Update to MixedBeamColumn
  * Add SMA material
  * Update to material test
  * Update to IMKBilin material
  * Update to J2CyclicBoundingSurface model
  * Add InertiaTruss element
  * Add SteelFractureDI material
  * Update to SectionIngegration
  * Update to HystereticMaterial
  * Add PySimple2 and TzSimple2 materials
  * Update to MultiLinear material
  * Add eleType command
  * Add ExpressNewton command
  * Add sectionTag command
  * Update to ASDAbsorbingBoundary3D element
  * Add TDConcrete elements
  * Update to forceBeamColumn
  * Add HSS to section command
  * Add SteelDRC material
  * Add SAniSandMS material
  * Add getNodeLoadTags command
  * Add getNDF command
  * Add startPoint command
  * Add getCrdTransfTags command
  * Add randomNumberGenerator command
  * Add commands for step size rule, function evaluator, and root finding
  * Add gradientEvaluator and performanceFunction commands
  * Add HarmonicSteadyState integrator
  * Add DowelType material
  * Add double membrane plate fiber section

* **Version 3.3.0.0** (6/4/2021)

  * Update to `3.3.0.0 <https://github.com/OpenSees/OpenSees/releases/tag/v3.3.0>`_ at commit `5c925e6 <https://github.com/OpenSees/OpenSees/commit/5c925e6a24bf3fbda58e57dde32cde658b3c5d5b>`_.


* **Version 3.2.2.9** (1/28/2021)

  * The pip installation will only install needed libraries based on the
    Operating System, i.e. Windows, Linux, or Mac. The installation time
    and size are now one third of before.
  * Bug fixes for Pinching4Material, Concrete07, H5DRM,
    RCCircularSectionIntegration, ResponseSpectrumAnalysis,
    PML, FiberSection2d, DriftRecorder,

* **Version 3.2.2.8** (1/8/2021)

  * Linux version is tested with Centos 7, 8, Ubuntu 18.04, 20.04, Fedora, and Debian.
  * Mac version uses MacPorts for installing Python and dependencies.
  * Bug fixes for recorders, FourNodeTetrahedron, ASD_SMA_3K, nodeMass,
  * Add ExpressNewton, RockingBC, CBDI3d, Concrete02IS
  * Update PETSc Solver, ZeroLengthSection, ForceBeamColumn3d, OOHystereticMaterial, SSPbrickUP, HardeningMaterial, BilinearOilDamper, 

* **Version 3.2.2.6** (10/15/2020)

  * OpenSeesPy is available now on Mac, just type `import openseespy.opensees as ops` on the MacOS. Python3.8 is required and HomeBrew Python is strongly recommended.
  * SixNodeTri element by Seweryn
  * PostProcessing package ops_vis by Seweryn
  

* **Version 3.2.2.5** (9/16/2020)

  * Fix a Windows issue for virtual environment

* **Version 3.2.2.4** (9/10/2020)

  * Bug fixes in Truss and ForceBeamColumn2d
  * Adding `ops.__version__` variable
  * Bug fixes in 3D elastic beam
  * Bug fixes in Tri31
  * Adding `ops_vis` module for plotting
  * OpenSees commit b0f6b06

* **Version 3.2.2.3** (8/11/2020)

  * Fix typos in documentation
  * Add `testNorm` and `testIter` commands
  * Add Python3.7 and Python 3.8 support
  * Support latest Anaconda
  * Improvements of ploting commands
  * `ShellDKGT` command
  * Include OpenSees commits upto 380239c on 8/9

* **Version 3.2.2.1** (5/18/2020)

  * add gimmeMCK integrator

* **Version 3.2.2** (5/8/2020)

  * Fix Get_Renderiing tab problem
  * Ship with dependent libraries for more Linux systems

* **Version 3.2.0** (4.17.2020)

  * Add background mesh command
  * Add partition command
  * Add OpenSeesPy test
  * Many bug fixes

* **Version 3.1.5.11** (1.10.2020)

  * Change versioning method. First two digits match the current `OpenSees`_ framework version. The last two digits are the versions for OpenSeesPy.
  * For Windows, only support the Python version that corresponds to the current version of `Anaconda`_.
  * Add openseespy.postprocessing.Get_Rendering 
  * Add '-init' option to Newmark integrator
  * Some function can return empty or one-element lists
  * Spaces in string input will be automatically removed
  * Bug fixes

* **Version 0.5.4**

  * Support Mac
  * Support Python3.7 on Windows and Linux

* **Version 0.5.3**

  * Fix bug in LimitState UniaxialMaterial
  * Automatic trimming spaces for string inputs
  * Some output commands return lists instead of ints, such as nodeDisp etc.

* **Version 0.5.2**

  * Add package openseespy.postprocessing
  * Add setStartNodeTag command
  * modalDamping: bug fixes
  * Add Steel02Fatiuge material
  * Add Concrete02IS material
  * Add HardeningMaterial2 material
  * Add hystereticBackone command
  * Add stiffnessDegradation command
  * Add strengthDegradation command
  * Add unloadingRule command

* **Version 0.4.2019.7**

  * Parallel: the Linux version is enabled with parallel capability
  * Python stream: add no echo
  * Mesh: add CorotTruss
  * TriMesh: can create line elements
  * QuadMesh: can create line and triangular elements
  * Python inputs: more flexible input types
  * Commands: add ExplicitDifference integrator

* **Version 0.3.0**

  * Add logFile command
  * Add partial uniform load fo ForceBeamColumn
  * Add ShellDKGT element
  * Add '-V' option in Newmark and HHT
  * Fix bugs in wipe and Mesh
  * Various PFEM updates
  * Update to OpenSees 3.0.3

* **Version 0.2.0** (`8a3d622 <https://github.com/OpenSees/OpenSees/tree/8a3d6225a14ef52c7711248e1a9e65fe298454c6>`_)

  * OpenSeesPy now can print messages and errors in Jupyter Notebook and other Windows based Python applications
  * Add setParameter command
  * Add nodeDOFs command
  * Add setNumThread and getNumThread commands in a multi-threaded environment
  * Add logFile command
  * printA and prinbB can return matrix and vector as lists
  * Fix bugs in updateMaterialStage
  * PM4Sand improvements
  * Add CatenaryCable element to OpenSeesPy


* **Version 0.1.1** (`f9f45fe <https://github.com/OpenSees/OpenSees/tree/f9f45fe7cf0094cd99fd92c2f794187b42cf9289>`_)

  * Update to OpenSees 3.0.2




* **Version 0.0.7** (`b75db21 <https://github.com/zhuminjie/OpenSees/tree/b75db21028c2dbbca55ea86d081893ff9b0f0be3>`_)

  * Add "2D wheel-rail" element
  * PVD recorder allows to set a path
  * Add "sdfResponse" function for single dof dynamic analysis
  * Fix a bug in Joint2D
  * Fix typo in UCSD UP elements
  * Fix bugs in PressureIndependMultiYield
  * Add JSON print options to some materials and elements
  

* **Version 0.0.6** (`cead6e8 <https://github.com/OpenSees/OpenSees/tree/cead6e858e20b02345a28de379f962b41d0796e9>`_)

  * Add "nonlinearBeamColumn" element for backward compatability
  * Add "updateMaterialStage" function
  * Add "RCCircular" seciton
  * Add "quadr" patch for backward compatibility
  * Fix bugs in "Steel01Thermal" material
  * Fix bugs in Truss
  * Fix bugs in eleNodes function
  * Fix bugs in ZeroLength element
  * Fix bugs in FiberSection2d
  * Fix bugs in PFEMLinSOE

* **Version 0.0.5** (`215c63d <https://github.com/OpenSees/OpenSees/tree/215c63dec501438a166a9be67db0ff1427d316ba>`_)

  * Update to OpenSees 3.0.0
