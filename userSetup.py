from maya import cmds, mel
import maya.utils

def start_lod_generator(*args):
    from LOD_Generator import mainWindow_UI
    mainWindow_UI.show_ui()

def build_lod_menu():
    # Remove the old menu first so it never duplicates
    if cmds.menu("LODToolsMenu", exists=True):
        cmds.deleteUI("LODToolsMenu")

    main_window = mel.eval("$tmp = $gMainWindow")
    cmds.menu("LODToolsMenu", label="LOD Tools", parent=main_window)
    cmds.menuItem(label="LOD Generator", command=start_lod_generator)

# Build the menu once Maya has finished loading
maya.utils.executeDeferred(build_lod_menu)