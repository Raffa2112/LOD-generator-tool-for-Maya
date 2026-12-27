from maya import cmds, mel

sel = cmds.ls(selection=True, type="transform")

label = sel[0] if sel else "NO SELECTION"

bbox = cmds.exactWorldBoundingBox(sel[0])  

mel.eval("CreatePolygonType")

type_transform = cmds.ls(selection=True, type="transform")[0]

history = cmds.listHistory(type_transform) or []

type_nodes = cmds.ls(history, type="type")

if type_nodes:

    nameOfMesh = " ".join(f"{b:02x}" for b in label.encode("utf-8"))

    cmds.setAttr(f"{type_nodes[0]}.textInput", nameOfMesh, type="string")

# Shrink, center the pivot, then move to the bottom center of the mesh

cmds.scale(0.2, 0.2, 0.2, type_transform)

cmds.xform(type_transform, centerPivots=True)

# the "-5" is the control for moving text down

cmds.move((bbox[0] + bbox[3]) / 2, bbox[1] - 2, (bbox[2] + bbox[5]) / 2,
          
          type_transform, rotatePivotRelative=True)




textMesh = cmds.ls(selection=True, type="transform")[0]
cmds.scale(0.2, 0.2, 0.2, textMesh)

self.textPairs.append((newLodCopyName, textMesh))


