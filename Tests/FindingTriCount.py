'''import maya.api.OpenMaya as om
import maya.cmds as cmds


def get_selected_tri_count():
    sel = om.MGlobal.getActiveSelectionList()
    total_tris = 0

    for i in range(sel.length()):
        dag_path = sel.getDagPath(i)
        # Ensure we're looking at a mesh shape (handles transform selections)
        if dag_path.hasFn(om.MFn.kTransform):
            dag_path.extendToShape()
        if not dag_path.hasFn(om.MFn.kMesh):
            continue

        poly_iter = om.MItMeshPolygon(dag_path)
        while not poly_iter.isDone():
            total_tris += poly_iter.numTriangles()
            poly_iter.next()

    return total_tris


print(get_selected_tri_count())'''

import maya.cmds as cmds

selected = cmds.ls(selection=True, dag=True, type="mesh", noIntermediate=True) or []
tri_count = sum(cmds.polyEvaluate(m, triangle=True) or 0 for m in selected)
print(tri_count)