import sys
import importlib
import traceback
import maya.utils
from maya import cmds, mel

# Change path according to plugin location :
TOOL_PATH = r"J:\New home for projects\Module_2\LOD_GenTool\LOD_Generator_FinalTool"

if TOOL_PATH not in sys.path:
    sys.path.append(TOOL_PATH)


def open_lod_generator(*args):
    # Runs every time the menu item is clicked
    try:
        from LOD_Generator import callBacks
        from LOD_Generator import Operators
        from LOD_Generator import createLodCopies
        from LOD_Generator import mainWindow_UI

        importlib.reload(callBacks)
        importlib.reload(Operators)
        importlib.reload(createLodCopies)
        importlib.reload(mainWindow_UI)

        mainWindow_UI.show_ui()

        print("LOD Generator STARTED")

    except Exception:
        print("LOD Generator failed to start:")
        traceback.print_exc()


def build_lod_menu():
    # Delete the old menu if it exists, so it never gets duplicated
    if cmds.menu("LODToolsMenu", exists=True):
        cmds.deleteUI("LODToolsMenu")

    main_window = mel.eval("$tmp = $gMainWindow")
    cmds.menu("LODToolsMenu", label="LOD Tools", parent=main_window, tearOff=True)
    cmds.menuItem(label="LOD Generator", command=open_lod_generator)


# Run on Maya startup
maya.utils.executeDeferred(build_lod_menu)