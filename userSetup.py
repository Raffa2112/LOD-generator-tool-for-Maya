from maya import cmds, mel
import sys
import importlib
import traceback
import maya.utils

# Change path acording to plugin location :
TOOL_PATH = r"J:\New home for projects\Module_2\LOD_GenTool\LOD_GenTool_Repo\LOD generator tool for Maya"
if TOOL_PATH not in sys.path:

    sys.path.append(TOOL_PATH)
def start_lod_generator(*args):
    try:
        from LOD_Generator import mainWindow_UI
        from LOD_Generator import callBacks
        from LOD_Generator import Operators
        from LOD_Generator import createLodCopies
        importlib.reload(callBacks)
        importlib.reload(Operators)
        importlib.reload(createLodCopies)
        importlib.reload(mainWindow_UI)
        maya.utils.executeDeferred(mainWindow_UI.show_ui)
        print("LOD Generator STARTED")

    except Exception:

        print("LOD Generator failed to start:")

        traceback.print_exc()

def build_lod_menu():
    # Remove the old menu first so it never duplicates
    if cmds.menu("LODToolsMenu", exists=True):
        cmds.deleteUI("LODToolsMenu")

    main_window = mel.eval("$tmp = $gMainWindow")
    cmds.menu("LODToolsMenu", label="LOD Tools", parent=main_window)
    cmds.menuItem(label="LOD Generator", command=start_lod_generator)

# Run on Maya startup
start_lod_generator()
maya.utils.executeDeferred(build_lod_menu)

print("dsfdsfdfdf!!!!!")

