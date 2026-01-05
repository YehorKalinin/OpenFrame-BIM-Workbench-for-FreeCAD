# -*- coding: utf-8 -*-
"""
Tests for Wall module
"""

import unittest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TestWall(unittest.TestCase):
    """Test cases for Wall object"""

    def setUp(self):
        """Set up test fixtures"""
        try:
            import FreeCAD
            self.doc = FreeCAD.newDocument("TestWall")
        except ImportError:
            self.skipTest("FreeCAD not available")

    def tearDown(self):
        """Clean up after tests"""
        try:
            import FreeCAD
            FreeCAD.closeDocument("TestWall")
        except:
            pass

    def test_wall_creation(self):
        """Test wall object creation"""
        try:
            import FreeCAD
            import OpenFrameBIM_Wall

            obj = self.doc.addObject("Part::FeaturePython", "Wall")
            OpenFrameBIM_Wall.Wall(obj)

            self.assertIsNotNone(obj)
            self.assertEqual(obj.Label, "Wall")
            self.assertTrue(hasattr(obj, 'Length'))
            self.assertTrue(hasattr(obj, 'Width'))
            self.assertTrue(hasattr(obj, 'Height'))
        except ImportError:
            self.skipTest("FreeCAD or OpenFrameBIM_Wall not available")

    def test_wall_properties(self):
        """Test wall properties"""
        try:
            import FreeCAD
            import OpenFrameBIM_Wall

            obj = self.doc.addObject("Part::FeaturePython", "Wall")
            OpenFrameBIM_Wall.Wall(obj)

            # Test default values
            self.assertEqual(obj.Length.Value, 4000.0)
            self.assertEqual(obj.Width.Value, 200.0)
            self.assertEqual(obj.Height.Value, 3000.0)
            self.assertEqual(obj.Material, "Concrete")

            # Test IFC properties
            self.assertEqual(obj.IfcType, "IfcWall")
            self.assertEqual(obj.PredefinedType, "SOLIDWALL")
        except ImportError:
            self.skipTest("FreeCAD or OpenFrameBIM_Wall not available")

    def test_wall_shape_generation(self):
        """Test wall shape generation"""
        try:
            import FreeCAD
            import OpenFrameBIM_Wall

            obj = self.doc.addObject("Part::FeaturePython", "Wall")
            OpenFrameBIM_Wall.Wall(obj)
            self.doc.recompute()

            self.assertTrue(hasattr(obj, 'Shape'))
            self.assertIsNotNone(obj.Shape)
            self.assertTrue(obj.Shape.isValid())
        except ImportError:
            self.skipTest("FreeCAD or OpenFrameBIM_Wall not available")


if __name__ == '__main__':
    unittest.main()
