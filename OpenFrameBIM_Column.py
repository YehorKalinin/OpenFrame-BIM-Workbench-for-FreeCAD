# -*- coding: utf-8 -*-
"""
OpenFrame BIM Workbench - Column Tool
Copyright (C) 2026
"""

import FreeCAD
import FreeCADGui
import Part
import os
from PySide import QtCore, QtGui


class Column:
    """
    The Column object
    """

    def __init__(self, obj):
        """
        Initialize the Column object
        """
        obj.Proxy = self
        self.Type = "Column"

        # Column properties
        obj.addProperty("App::PropertyLength", "Width", "Dimensions",
                        "Width of the column").Width = 400.0
        obj.addProperty("App::PropertyLength", "Depth", "Dimensions",
                        "Depth of the column").Depth = 400.0
        obj.addProperty("App::PropertyLength", "Height", "Dimensions",
                        "Height of the column").Height = 3000.0

        # Shape type
        obj.addProperty("App::PropertyEnumeration", "ShapeType", "Column",
                        "Type of column section").ShapeType = ["Rectangular", "Circular"]
        obj.ShapeType = "Rectangular"

        # Material properties
        obj.addProperty("App::PropertyString", "Material", "Material",
                        "Material of the column").Material = "Concrete"

        # IFC properties
        obj.addProperty("App::PropertyString", "IfcType", "IFC",
                        "IFC Entity Type").IfcType = "IfcColumn"
        obj.addProperty("App::PropertyString", "PredefinedType", "IFC",
                        "IFC Predefined Type").PredefinedType = "COLUMN"

    def execute(self, obj):
        """
        This function is executed when the object is recomputed
        """
        if obj.ShapeType == "Rectangular":
            # Create rectangular column
            column_shape = Part.makeBox(
                obj.Width.Value,
                obj.Depth.Value,
                obj.Height.Value
            )
        else:
            # Create circular column
            radius = obj.Width.Value / 2
            column_shape = Part.makeCylinder(
                radius,
                obj.Height.Value
            )

        obj.Shape = column_shape

    def onChanged(self, obj, prop):
        """
        This function is executed when a property is changed
        """
        if prop in ["Width", "Depth", "Height", "ShapeType"]:
            self.execute(obj)


class ViewProviderColumn:
    """
    View provider for the Column object
    """

    def __init__(self, obj):
        """
        Set this object to the proxy object of the actual view provider
        """
        obj.Proxy = self

    def attach(self, obj):
        """
        Setup the scene sub-graph of the view provider
        """
        self.Object = obj.Object

    def updateData(self, obj, prop):
        """
        If a property of the handled feature has changed
        """
        pass

    def getDisplayModes(self, obj):
        """
        Return a list of display modes
        """
        return ["Flat Lines", "Shaded", "Wireframe"]

    def getDefaultDisplayMode(self):
        """
        Return the name of the default display mode
        """
        return "Shaded"

    def setDisplayMode(self, mode):
        """
        Map the display mode defined in attach with those defined in getDisplayModes
        """
        return mode

    def onChanged(self, vp, prop):
        """
        If a property of the view provider has changed
        """
        pass

    def getIcon(self):
        """
        Return the icon which will appear in the tree view
        """
        return os.path.join(os.path.dirname(__file__), "Resources", "icons", "Column.svg")

    def __getstate__(self):
        """
        Called during document saving
        """
        return None

    def __setstate__(self, state):
        """
        Called during document restore
        """
        return None


class CommandColumn:
    """
    Command to create a Column
    """

    def GetResources(self):
        return {
            'Pixmap': os.path.join(os.path.dirname(__file__), "Resources", "icons", "Column.svg"),
            'MenuText': "Column",
            'ToolTip': "Create a column"
        }

    def IsActive(self):
        return FreeCAD.ActiveDocument is not None

    def Activated(self):
        """
        This function is executed when the command is activated
        """
        doc = FreeCAD.ActiveDocument
        obj = doc.addObject("Part::FeaturePython", "Column")
        Column(obj)
        ViewProviderColumn(obj.ViewObject)
        doc.recompute()
        FreeCADGui.SendMsgToActiveView("ViewFit")


# Register the command
FreeCADGui.addCommand('OpenFrameBIM_Column', CommandColumn())
