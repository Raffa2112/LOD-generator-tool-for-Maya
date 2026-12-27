# operators.py

from maya import cmds

class Operators:   
    
    def deleteLOD_Group(self, *args):
        self.selection = cmds.ls(selection = True)
        print(self.selection)      
        if not self.selection:
            print("Nothing selected")
            return       
        self.target_group = f"{self.selection[0]}_LOD_group"        
        if not cmds.objExists(self.target_group):
            print("'No old group found'")
            return   
        self.type = cmds.findType(self.target_group, type = "transform")
        print(self.type, "self.type")
        print("'Old group' found!")
        cmds.delete(self.type)        
        # Delete any leftover text group first
        if cmds.objExists("text_group"):
            cmds.delete("text_group")
            print("Old text group deleted")
        if not cmds.objExists(self.target_group):               
            return
        print("Old group deleted") 

    def checkIfHidden(self, *args):
            self.selectionAttr = (self.mySelection[0])
            #  Answering if the target object is hidden:                                 
            self.isObjHidden = not cmds.getAttr(self.selectionAttr + ".visibility")
            # Ansering if object is hidden or not:
            print("is Object hidden: "f"{self.isObjHidden}")
            if not self.isObjHidden:
                print("Object indeed not hidden!")                            
                return
            else:
                print("Yes Object is hidden")
                cmds.showHidden(self.selectionAttr)
                print("Object un-hidden")


