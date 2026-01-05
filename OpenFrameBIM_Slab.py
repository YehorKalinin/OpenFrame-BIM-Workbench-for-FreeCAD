# -*- coding: utf-8 -*-
"""
OpenFrame BIM Workbench - Slab Tool
Copyright (C) 2026
"""

import FreeCAD
import FreeCADGui
import Part
import os
from PySide import QtCore, QtGui


class Slab:
    """
    The Slab object
    """

    def __init__(self, obj):
        """
        Initialize the Slab object
        """
        obj.Proxy = self
        self.Type = "Slab"

        # Slab properties
        obj.addProperty("App::PropertyLength", "Length", "Dimensions",
                        "Length of the slab").Length = 6000.0
        obj.addProperty("App::PropertyLength", "Width", "Dimensions",
                        "Width of the slab").Width = 6000.0
        obj.addProperty("App::PropertyLength", "Thickness", "Dimensions",
                        "Thickness of the slab").Thickness = 200.0

        # Material properties
        obj.addProperty("App::PropertyString", "Material", "Material",
                        "Material of the slab").Material = "Concrete"

        # IFC properties
        obj.addProperty("App::PropertyString", "IfcType", "IFC",
                        "IFC Entity Type").IfcType = "IfcSlab"
        obj.addProperty("App::PropertyString", "PredefinedType", "IFC",
                        "IFC Predefined Type").PredefinedType = "FLOOR"

        # Structural properties
        obj.addProperty("App::PropertyBool", "IsStructural", "Structural",
                        "Is this a structural element").IsStructural = True

    def execute(self, obj):
        """
        This function is executed when the object is recomputed
        """
        # Create a box representing the slab
        slab_shape = Part.makeBox(
            obj.Length.Value,
            obj.Width.Value,
            obj.Thickness.Value
        )

        obj.Shape = slab_shape

    def onChanged(self, obj, prop):
        """
        This function is executed when a property is changed
        """
        pass


class ViewProviderSlab:
    """
    View provider for the Slab object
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
        return os.path.join(os.path.dirname(__file__), "Resources", "icons", "Slab.svg")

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


class CommandSlab:
    """
    Command to create a Slab
    """

    def GetResources(self):
        return {
            'Pixmap': os.path.join(os.path.dirname(__file__), "Resources", "icons", "Slab.svg"),
            'MenuText': "Slab",
            'ToolTip': "Create a slab (floor or roof)"
        }

    def IsActive(self):
        return FreeCAD.ActiveDocument is not None

    def Activated(self):
        """
        This function is executed when the command is activated
        """
        doc = FreeCAD.ActiveDocument
        obj = doc.addObject("Part::FeaturePython", "Slab")
        Slab(obj)
        ViewProviderSlab(obj.ViewObject)
        doc.recompute()
        FreeCADGui.SendMsgToActiveView("ViewFit")


# Register the command
FreeCADGui.addCommand('OpenFrameBIM_Slab', CommandSlab())
