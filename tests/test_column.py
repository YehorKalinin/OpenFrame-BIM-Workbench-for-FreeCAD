# -*- coding: utf-8 -*-
"""
Tests for Column module
"""

import unittest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TestColumn(unittest.TestCase):
    """Test cases for Column object"""

    def setUp(self):
        """Set up test fixtures"""
        try:
            import FreeCAD
            self.doc = FreeCAD.newDocument("TestColumn")
        except ImportError:
            self.skipTest("FreeCAD not available")

    def tearDown(self):
        """Clean up after tests"""
        try:
            import FreeCAD
            FreeCAD.closeDocument("TestColumn")
        except:
            pass

    def test_column_creation(self):
        """Test column object creation"""
        try:
            import FreeCAD
            import OpenFrameBIM_Column

            obj = self.doc.addObject("Part::FeaturePython", "Column")
            OpenFrameBIM_Column.Column(obj)

            self.assertIsNotNone(obj)
            self.assertEqual(obj.Label, "Column")
            self.assertTrue(hasattr(obj, 'Width'))
            self.assertTrue(hasattr(obj, 'Depth'))
            self.assertTrue(hasattr(obj, 'Height'))
            self.assertTrue(hasattr(obj, 'ShapeType'))
        except ImportError:
            self.skipTest("FreeCAD or OpenFrameBIM_Column not available")

    def test_column_rectangular(self):
        """Test rectangular column"""
        try:
            import FreeCAD
            import OpenFrameBIM_Column

            obj = self.doc.addObject("Part::FeaturePython", "Column")
            OpenFrameBIM_Column.Column(obj)
            obj.ShapeType = "Rectangular"
            self.doc.recompute()

            self.assertTrue(hasattr(obj, 'Shape'))
            self.assertIsNotNone(obj.Shape)
            self.assertTrue(obj.Shape.isValid())
        except ImportError:
            self.skipTest("FreeCAD or OpenFrameBIM_Column not available")

    def test_column_circular(self):
        """Test circular column"""
        try:
            import FreeCAD
            import OpenFrameBIM_Column

            obj = self.doc.addObject("Part::FeaturePython", "Column")
            OpenFrameBIM_Column.Column(obj)
            obj.ShapeType = "Circular"
            self.doc.recompute()

            self.assertTrue(hasattr(obj, 'Shape'))
            self.assertIsNotNone(obj.Shape)
            self.assertTrue(obj.Shape.isValid())
        except ImportError:
            self.skipTest("FreeCAD or OpenFrameBIM_Column not available")


if __name__ == '__main__':
    unittest.main()
