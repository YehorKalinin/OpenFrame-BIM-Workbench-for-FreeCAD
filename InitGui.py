# -*- coding: utf-8 -*-
"""
OpenFrame BIM Workbench - GUI Initialization Module
Copyright (C) 2026

This file is executed when FreeCAD GUI starts and loads the workbench.
"""

import FreeCAD
import FreeCADGui
import os


class OpenFrameBIMWorkbench(FreeCADGui.Workbench):
    """
    OpenFrame BIM Workbench class
    """

    def __init__(self):
        self.__class__.Icon = os.path.join(
            os.path.dirname(__file__),
            "Resources",
            "icons",
            "OpenFrameBIM.svg"
        )
        self.__class__.MenuText = "OpenFrame BIM"
        self.__class__.ToolTip = "Building Information Modeling tools for structural design"

    def Initialize(self):
        """
        This function is executed when FreeCAD starts
        """
        import OpenFrameBIM_Wall
        import OpenFrameBIM_Column
        import OpenFrameBIM_Beam
        import OpenFrameBIM_Slab
        import OpenFrameBIM_IFC

        # Create lists of commands
        self.structure_tools = [
            "OpenFrameBIM_Wall",
            "OpenFrameBIM_Column",
            "OpenFrameBIM_Beam",
            "OpenFrameBIM_Slab"
        ]

        self.ifc_tools = [
            "OpenFrameBIM_ImportIFC",
            "OpenFrameBIM_ExportIFC"
        ]

        # Create toolbars
        self.appendToolbar("Structure", self.structure_tools)
        self.appendToolbar("IFC", self.ifc_tools)

        # Create menus
        self.appendMenu("&OpenFrame BIM", self.structure_tools + self.ifc_tools)

        FreeCAD.Console.PrintMessage("OpenFrame BIM Workbench initialized\n")

    def Activated(self):
        """
        This function is executed when the workbench is activated
        """
        FreeCAD.Console.PrintMessage("OpenFrame BIM Workbench activated\n")

    def Deactivated(self):
        """
        This function is executed when the workbench is deactivated
        """
        pass

    def ContextMenu(self, recipient):
        """
        This is executed whenever the user right-clicks on screen
        """
        self.appendContextMenu("OpenFrame BIM", self.structure_tools)

    def GetClassName(self):
        """
        This function is mandatory if this is a full python workbench
        """
        return "Gui::PythonWorkbench"


# Add workbench to FreeCAD
FreeCADGui.addWorkbench(OpenFrameBIMWorkbench())
