# -*- coding: utf-8 -*-
"""
OpenFrame BIM Workbench - IFC Import/Export Tools
Copyright (C) 2026
"""

import FreeCAD
import FreeCADGui
import os
from PySide import QtCore, QtGui


class ImportIFC:
    """
    Command to import IFC files
    """

    def GetResources(self):
        return {
            'Pixmap': os.path.join(os.path.dirname(__file__), "Resources", "icons", "IFC_Import.svg"),
            'MenuText': "Import IFC",
            'ToolTip': "Import an IFC file"
        }

    def IsActive(self):
        return True

    def Activated(self):
        """
        This function is executed when the command is activated
        """
        # Open file dialog
        filename = QtGui.QFileDialog.getOpenFileName(
            QtGui.QApplication.activeWindow(),
            "Select IFC file",
            "",
            "IFC files (*.ifc);;All files (*.*)"
        )

        if filename and filename[0]:
            self.importIFC(filename[0])

    def importIFC(self, filepath):
        """
        Import IFC file
        """
        try:
            import ifcopenshell
            import ifcopenshell.geom

            FreeCAD.Console.PrintMessage(f"Importing IFC file: {filepath}\n")

            # Open IFC file
            ifc_file = ifcopenshell.open(filepath)

            # Create settings for geometry processing
            settings = ifcopenshell.geom.settings()
            settings.set(settings.USE_PYTHON_OPENCASCADE, True)

            # Get document
            doc = FreeCAD.ActiveDocument
            if doc is None:
                doc = FreeCAD.newDocument("IFC_Import")

            # Process IFC entities
            products = ifc_file.by_type("IfcProduct")
            FreeCAD.Console.PrintMessage(f"Found {len(products)} products\n")

            for product in products:
                try:
                    # Skip if no representation
                    if not product.Representation:
                        continue

                    # Create geometry
                    shape = ifcopenshell.geom.create_shape(settings, product)
                    brep = shape.geometry.brep_data

                    # Import to FreeCAD
                    import Part
                    part_shape = Part.Shape()
                    part_shape.importBrepFromString(brep)

                    # Create FreeCAD object
                    obj = doc.addObject("Part::Feature", product.Name or "IfcObject")
                    obj.Shape = part_shape

                    # Add IFC properties
                    obj.addProperty("App::PropertyString", "IfcType", "IFC",
                                    "IFC Entity Type")
                    obj.IfcType = product.is_a()

                    obj.addProperty("App::PropertyString", "IfcGuid", "IFC",
                                    "IFC Global ID")
                    obj.IfcGuid = product.GlobalId

                    if hasattr(product, 'Name') and product.Name:
                        obj.Label = product.Name

                except Exception as e:
                    FreeCAD.Console.PrintWarning(
                        f"Could not process {product.is_a()}: {str(e)}\n"
                    )
                    continue

            doc.recompute()
            FreeCADGui.SendMsgToActiveView("ViewFit")
            FreeCAD.Console.PrintMessage("IFC import completed\n")

        except ImportError:
            FreeCAD.Console.PrintError(
                "IfcOpenShell is not installed. Please install it to use IFC import.\n"
                "Install with: pip install ifcopenshell\n"
            )
        except Exception as e:
            FreeCAD.Console.PrintError(f"Error importing IFC file: {str(e)}\n")


class ExportIFC:
    """
    Command to export IFC files
    """

    def GetResources(self):
        return {
            'Pixmap': os.path.join(os.path.dirname(__file__), "Resources", "icons", "IFC_Export.svg"),
            'MenuText': "Export IFC",
            'ToolTip': "Export to IFC file"
        }

    def IsActive(self):
        return FreeCAD.ActiveDocument is not None

    def Activated(self):
        """
        This function is executed when the command is activated
        """
        # Open file dialog
        filename = QtGui.QFileDialog.getSaveFileName(
            QtGui.QApplication.activeWindow(),
            "Save IFC file",
            "",
            "IFC files (*.ifc);;All files (*.*)"
        )

        if filename and filename[0]:
            self.exportIFC(filename[0])

    def exportIFC(self, filepath):
        """
        Export to IFC file
        """
        try:
            import ifcopenshell
            import ifcopenshell.api
            from datetime import datetime
            import uuid

            FreeCAD.Console.PrintMessage(f"Exporting to IFC file: {filepath}\n")

            # Create new IFC file
            ifc_file = ifcopenshell.api.run("project.create_file")

            # Create project
            project = ifcopenshell.api.run("root.create_entity", ifc_file,
                                            ifc_class="IfcProject",
                                            name="OpenFrame BIM Project")

            # Create site
            site = ifcopenshell.api.run("root.create_entity", ifc_file,
                                        ifc_class="IfcSite",
                                        name="Default Site")

            # Create building
            building = ifcopenshell.api.run("root.create_entity", ifc_file,
                                            ifc_class="IfcBuilding",
                                            name="Default Building")

            # Create storey
            storey = ifcopenshell.api.run("root.create_entity", ifc_file,
                                          ifc_class="IfcBuildingStorey",
                                          name="Ground Floor")

            # Assign hierarchy
            ifcopenshell.api.run("aggregate.assign_object", ifc_file,
                                 product=site, relating_object=project)
            ifcopenshell.api.run("aggregate.assign_object", ifc_file,
                                 product=building, relating_object=site)
            ifcopenshell.api.run("aggregate.assign_object", ifc_file,
                                 product=storey, relating_object=building)

            # Get all objects from FreeCAD document
            doc = FreeCAD.ActiveDocument
            for obj in doc.Objects:
                if not hasattr(obj, 'Shape'):
                    continue

                # Determine IFC type
                ifc_type = "IfcBuildingElementProxy"
                if hasattr(obj, 'IfcType') and obj.IfcType:
                    ifc_type = obj.IfcType
                elif hasattr(obj.Proxy, 'Type'):
                    type_map = {
                        'Wall': 'IfcWall',
                        'Column': 'IfcColumn',
                        'Beam': 'IfcBeam',
                        'Slab': 'IfcSlab'
                    }
                    ifc_type = type_map.get(obj.Proxy.Type, 'IfcBuildingElementProxy')

                # Create IFC element
                ifc_element = ifcopenshell.api.run("root.create_entity", ifc_file,
                                                    ifc_class=ifc_type,
                                                    name=obj.Label)

                # Assign to storey
                ifcopenshell.api.run("spatial.assign_container", ifc_file,
                                     product=ifc_element,
                                     relating_structure=storey)

            # Write file
            ifc_file.write(filepath)
            FreeCAD.Console.PrintMessage("IFC export completed\n")

        except ImportError:
            FreeCAD.Console.PrintError(
                "IfcOpenShell is not installed. Please install it to use IFC export.\n"
                "Install with: pip install ifcopenshell\n"
            )
        except Exception as e:
            FreeCAD.Console.PrintError(f"Error exporting IFC file: {str(e)}\n")


# Register the commands
FreeCADGui.addCommand('OpenFrameBIM_ImportIFC', ImportIFC())
FreeCADGui.addCommand('OpenFrameBIM_ExportIFC', ExportIFC())
