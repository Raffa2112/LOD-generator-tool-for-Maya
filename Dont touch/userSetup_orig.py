import sys
import importlib
import traceback

# Change path acording to plugin location :

TOOL_PATH = r"J:\New home for projects\Module_2\LOD_GenTool\LOD_Generator_FinalTool"


if TOOL_PATH not in sys.path:

    sys.path.append(TOOL_PATH)

def start_lod_generator():
    try:
        from LOD_Generator import mainWindow_UI

        from LOD_Generator import callBacks

        from LOD_Generator import Operators

        from LOD_Generator import createLodCopies

        importlib.reload(callBacks)

        importlib.reload(Operators)

        importlib.reload(createLodCopies)

        importlib.reload(mainWindow_UI)

        import maya.utils

        maya.utils.executeDeferred(mainWindow_UI.show_ui)

        print("LOD Generator STARTED")

    except Exception:

        print("LOD Generator failed to start:")

        traceback.print_exc()

# Run on Maya startup

start_lod_generator()

