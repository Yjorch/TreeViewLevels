import FreeCAD as App
import FreeCADGui as Gui
from PySide6 import QtWidgets
import os


ICON_DIR = os.path.join(
    os.path.dirname(__file__),
    "Resources",
    "Icons"
)

def collapse_branch(tree, item):

    tree.collapseItem(item)

    for i in range(item.childCount()):
        collapse_branch(tree, item.child(i))

def expand_to_depth(tree, item, current_depth, max_depth):

    if current_depth > max_depth:
        return

    tree.expandItem(item)

    for i in range(item.childCount()):
        expand_to_depth(
            tree,
            item.child(i),
            current_depth + 1,
            max_depth
        )


def show_level(level):

    doc = App.activeDocument()

    if not doc:
        return

    mw = Gui.getMainWindow()

    for tree in mw.findChildren(QtWidgets.QTreeWidget):

        root = tree.invisibleRootItem()

        for i in range(root.childCount()):

            item = root.child(i)

            if item.text(0) == doc.Name or item.text(0) == doc.Label:

                collapse_branch(tree, item)

                tree.expandItem(item)

                if level == 1:
                    return

                for j in range(item.childCount()):
                    expand_to_depth(
                        tree,
                        item.child(j),
                        1,
                        level - 1
                    )

                return

def expand_all():

    doc = App.activeDocument()

    if not doc:
        return

    mw = Gui.getMainWindow()

    for tree in mw.findChildren(QtWidgets.QTreeWidget):

        root = tree.invisibleRootItem()

        for i in range(root.childCount()):

            item = root.child(i)

            if item.text(0) == doc.Name or item.text(0) == doc.Label:

                expand_to_depth(
                    tree,
                    item,
                    1,
                    9999
                )

                return


class Level1_Command:

    def GetResources(self):
        return {
            "Pixmap": os.path.join(
                ICON_DIR,
                "TreeView_Collapse_Level1.svg"
            ),
            "MenuText": "TreeView Level 1",
            "ToolTip": "Show active document only"
        }

    def Activated(self):
        show_level(1)

    def IsActive(self):
        return True


class Level2_Command:

    def GetResources(self):
        return {
            "Pixmap": os.path.join(
                ICON_DIR,
                "TreeView_Collapse_Level2.svg"
            ),
            "MenuText": "TreeView Level 2",
            "ToolTip": "Show first level of active document"
        }

    def Activated(self):
        show_level(2)

    def IsActive(self):
        return True


class Level3_Command:

    def GetResources(self):
        return {
            "Pixmap": os.path.join(
                ICON_DIR,
                "TreeView_Collapse_Level3.svg"
            ),
            "MenuText": "TreeView Level 3",
            "ToolTip": "Show second level of active document"
        }

    def Activated(self):
        show_level(3)

    def IsActive(self):
        return True


class Level4_Command:

    def GetResources(self):
        return {
            "Pixmap": os.path.join(
                ICON_DIR,
                "TreeView_Collapse_Level4.svg"
            ),
            "MenuText": "TreeView Level 4",
            "ToolTip": "Show third level of active document"
        }

    def Activated(self):
        show_level(4)

    def IsActive(self):
        return True


class ExpandAll_Command:

    def GetResources(self):
        return {
            "Pixmap": os.path.join(
                ICON_DIR,
                "TreeView_Expand_ALL.svg"
            ),
            "MenuText": "TreeView Level ALL",
            "ToolTip": "Expand complete active document tree"
        }

    def Activated(self):
        expand_all()

    def IsActive(self):
        return True


Gui.addCommand(
    "TreeViewLevel1",
    Level1_Command()
)

Gui.addCommand(
    "TreeViewLevel2",
    Level2_Command()
)

Gui.addCommand(
    "TreeViewLevel3",
    Level3_Command()
)

Gui.addCommand(
    "TreeViewLevel4",
    Level4_Command()
)

Gui.addCommand(
    "TreeViewExpandAll",
    ExpandAll_Command()
)
