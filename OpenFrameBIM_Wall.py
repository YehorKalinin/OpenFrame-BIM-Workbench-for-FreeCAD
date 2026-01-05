# -*- coding: utf-8 -*-
"""
OpenFrame BIM Workbench - Wall Tool
Copyright (C) 2026
"""

import FreeCAD
import FreeCADGui
import Part
import os
from PySide import QtCore, QtGui


class Wall:
    """
    The Wall object
    """

    def __init__(self, obj):
        """
        Initialize the Wall object
        """
        obj.Proxy = self
        self.Type = "Wall"

        # Wall properties
        obj.addProperty("App::PropertyLength", "Length", "Dimensions",
                        "Length of the wall").Length = 4000.0
        obj.addProperty("App::PropertyLength", "Width", "Dimensions",
                        "Width (thickness) of the wall").Width = 200.0
        obj.addProperty("App::PropertyLength", "Height", "Dimensions",
                        "Height of the wall").Height = 3000.0

        # Material properties
        obj.addProperty("App::PropertyString", "Material", "Material",
                        "Material of the wall").Material = "Concrete"

        # IFC properties
        obj.addProperty("App::PropertyString", "IfcType", "IFC",
                        "IFC Entity Type").IfcType = "IfcWall"
        obj.addProperty("App::PropertyString", "PredefinedType", "IFC",
                        "IFC Predefined Type").PredefinedType = "SOLIDWALL"

    def execute(self, obj):
        """
        This function is executed when the object is recomputed
        """
        # Create a box representing the wall
        wall_shape = Part.makeBox(
            obj.Length.Value,
            obj.Width.Value,
            obj.Height.Value
        )

        obj.Shape = wall_shape

    def onChanged(self, obj, prop):
        """
        This function is executed when a property is changed
        """
        pass


class ViewProviderWall:
    """
    View provider for the Wall object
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
        return os.path.join(os.path.dirname(__file__), "Resources", "icons", "Wall.svg")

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


class CommandWall:
    """
    Command to create a Wall
    """

    def GetResources(self):
        return {
            'Pixmap': os.path.join(os.path.dirname(__file__), "Resources", "icons", "Wall.svg"),
            'MenuText': "Wall",
            'ToolTip': "Create a wall"
        }

    def IsActive(self):
        return FreeCAD.ActiveDocument is not None

    def Activated(self):
        """
        This function is executed when the command is activated
        """
        doc = FreeCAD.ActiveDocument
        obj = doc.addObject("Part::FeaturePython", "Wall")
        Wall(obj)
        ViewProviderWall(obj.ViewObject)
        doc.recompute()
        FreeCADGui.SendMsgToActiveView("ViewFit")


# Register the command
FreeCADGui.addCommand('OpenFrameBIM_Wall', CommandWall())
