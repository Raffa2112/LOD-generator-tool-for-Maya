# Debuger module for devs to modify tool

import sys
import importlib
import traceback

# Change path acording to plugin location :

TOOL_PATH = r"J:\New home for projects\Module_2\LOD_GenTool\LOD_Generator_FinalTool"

if TOOL_PATH not in sys.path:

    sys.path.append(TOOL_PATH)

def run():


    try:

        from LOD_Generator import mainWindow_UI
        from LOD_Generator import callBacks
        from LOD_Generator import Operators 
        from LOD_Generator import createLodCopies

        importlib.reload(callBacks)
        importlib.reload(Operators)
        importlib.reload(mainWindow_UI)
        importlib.reload(createLodCopies)


        mainWindow_UI.show_ui()

        # Print statements bellow are to allow dev to see clearly where debug starts

        print("______________________________________________________________________________________________________________________________________________________________________")

        print("LOD Generator START")

    except Exception:

        print("LOD Generator failed:")

        traceback.print_exc()

run()