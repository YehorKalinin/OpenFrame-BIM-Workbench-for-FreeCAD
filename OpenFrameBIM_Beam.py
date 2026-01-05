# -*- coding: utf-8 -*-
"""
OpenFrame BIM Workbench - Beam Tool
Copyright (C) 2026
"""

import FreeCAD
import FreeCADGui
import Part
import os
from PySide import QtCore, QtGui


class Beam:
    """
    The Beam object
    """

    def __init__(self, obj):
        """
        Initialize the Beam object
        """
        obj.Proxy = self
        self.Type = "Beam"

        # Beam properties
        obj.addProperty("App::PropertyLength", "Length", "Dimensions",
                        "Length of the beam").Length = 6000.0
        obj.addProperty("App::PropertyLength", "Width", "Dimensions",
                        "Width of the beam").Width = 300.0
        obj.addProperty("App::PropertyLength", "Height", "Dimensions",
                        "Height of the beam").Height = 500.0

        # Material properties
        obj.addProperty("App::PropertyString", "Material", "Material",
                        "Material of the beam").Material = "Concrete"

        # IFC properties
        obj.addProperty("App::PropertyString", "IfcType", "IFC",
                        "IFC Entity Type").IfcType = "IfcBeam"
        obj.addProperty("App::PropertyString", "PredefinedType", "IFC",
                        "IFC Predefined Type").PredefinedType = "BEAM"

        # Structural properties
        obj.addProperty("App::PropertyBool", "IsStructural", "Structural",
                        "Is this a structural element").IsStructural = True

    def execute(self, obj):
        """
        This function is executed when the object is recomputed
        """
        # Create a box representing the beam
        beam_shape = Part.makeBox(
            obj.Length.Value,
            obj.Width.Value,
            obj.Height.Value
        )

        obj.Shape = beam_shape

    def onChanged(self, obj, prop):
        """
        This function is executed when a property is changed
        """
        pass


class ViewProviderBeam:
    """
    View provider for the Beam object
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
        return os.path.join(os.path.dirname(__file__), "Resources", "icons", "Beam.svg")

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


class CommandBeam:
    """
    Command to create a Beam
    """

    def GetResources(self):
        return {
            'Pixmap': os.path.join(os.path.dirname(__file__), "Resources", "icons", "Beam.svg"),
            'MenuText': "Beam",
            'ToolTip': "Create a beam"
        }

    def IsActive(self):
        return FreeCAD.ActiveDocument is not None

    def Activated(self):
        """
        This function is executed when the command is activated
        """
        doc = FreeCAD.ActiveDocument
        obj = doc.addObject("Part::FeaturePython", "Beam")
        Beam(obj)
        ViewProviderBeam(obj.ViewObject)
        doc.recompute()
        FreeCADGui.SendMsgToActiveView("ViewFit")


# Register the command
FreeCADGui.addCommand('OpenFrameBIM_Beam', CommandBeam())
