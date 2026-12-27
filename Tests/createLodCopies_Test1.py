# createLodCopies.py

from maya import cmds

from LOD_Generator.callBacks import LODCallbacks

from LOD_Generator.Operators import Operators


class createLOD_Copies:

    def createLodCopies(self, *args) :
                        
        #Referance for LOD number slider

        self.lodNumMaxValue = cmds.intSliderGrp("lodSlider", query = True, value = True)

        #Referance for Decimation {%} slider

        self.basePercentValue = cmds.floatSliderGrp("basePercentField", q=True, value=True)

                                                                                                        
        print(self.basePercentValue, "self.basePercentValue")

                                                            
        print(self.lodNumMaxValue, "self.lodNumMaxValue")


        self.mySelection = cmds.ls(selection = True)


        if not self.mySelection:

            print("Nothing is selected!")

            return
                  
        else:

            self.createdLODs = []

            # Executes visibility check

            Operators.checkIfHidden(self)

            print("Object hidden test passed!")

            self.selectionAttr = (self.mySelection[0])                       

            print(self.selectionAttr, "'selectionAttr' == Model Selected")
                    
            lodNum = cmds.intSliderGrp("lodSlider", query = True, value = True)

            print("'Generate LOD's' pressed")

            print(lodNum, "Number of LOD's for this 'Generate'")

            # renaming the generated LOD's

            self.lodName = (self.selectionAttr + "_LOD_")

            print(self.lodName, "LOD name")

            ##########################################                       

            # The move command bellow force moves Object to center of world

            cmds.move(0, 0, 0, self.selectionAttr, absolute = True)

            print("Object now moved to center")


            # Record scale of selection
             
            # cmds.scale

            
            '''def bbox_size(obj):
                            bb = cmds.exactWorldBoundingBox(obj)
                            return [bb[3] - bb[0], bb[4] - bb[1], bb[5] - bb[2]]
            
            NewLOD, origCrate = self.mySelection, self.createdLODs
            NewLOD_size = bbox_size(NewLOD)
            origCrate_size = bbox_size(origCrate)
            cur = cmds.getAttr(NewLOD + '.scale')[0]
            
            f = max(origCrate_size) / max(NewLOD_size)
            cmds.scale(cur[0] * f, cur[1] * f, cur[2] * f, NewLOD, absolute=True) 

            print("LODs moved and scaled back")'''


            # The command bellow creates the name for new LOD 'group'

            self.lodGroup = cmds.group( em=True, n= self.selectionAttr + "_LOD_group")

            print(self.lodGroup, "Preffix for LOD group!")        


        for i in range(1, int(self.lodNumMaxValue) + 1):

            # Commands in charge of naming the new LODs 
            # generated from low loly to high
            ### Range has to start at 1 because i * 0 would return me 0 
            ## " + 1 " is because the LOD chain starts with level 0

            print(i, "the 'i' in the loop")
            
            NameLodNum = int(self.lodNumMaxValue) -i

            print(NameLodNum, "New updated LOD name ")                                

            print(i, "i")  


            # Command bellow duplicates model and adds it to tupple

            duplicate = cmds.duplicate(self.selectionAttr)[0]

            #######

            MySelected = self.selectionAttr

            ####### Create Xform comand for recording scale of mesh and
            ###### shifting to the right proportional to its size

            # command bellow 'temporarily' moves the new LOD 
                        
            cmds.move((45 * i) , 0, 0, duplicate, relative = True)


            print("Newly generated LOD moved to the left of the Orig model")        

            # Command bellow creates the New name  
            
            print(self.lodName, "lodName")                    
            
            newLodCopyName = (f"{self.lodName}{NameLodNum}")

            print(newLodCopyName, "New Name of 'generated' LOD")


            # Command bellow appends New name to the 
            # LOD duplicate

            duplicate = cmds.rename(duplicate, newLodCopyName) 

            # Command bellow appends New LOD name to 'Created LOds'
            # list for referance at the end of the code
            # for adding to group later

            self.createdLODs.append(newLodCopyName)

            basereductionPercent = self.basePercentValue

            print(basereductionPercent, "Base reduction percentage")

            # This function is the step between each LOD 
            # coppy tat is generated (Doesn't change)

            step = cmds.floatSliderGrp("stepInput", query = True, value = True)

            print(step, "Step Value after 'Generate'")                

            # This function == Highest LOD in the "Number of LOD's range" 
            # (After the -1)  
            
            # Update - Changing to - 2 is how I fixed LOD 0 to 
                # not change Polycount!            

            highestLod = lodNum - 2

            print( highestLod , "highestLod")

            # Function bellow callculates 'uniqe' reduction percentage for each LOD level

            reductionPercentage = ( basereductionPercent + (highestLod - i) *step )

            print(reductionPercentage, "reductionPercentage")

            # Command bellow exicutes the reduction operation on the LOD duplicate
                                    
            cmds.polyReduce(duplicate, ver=1, p = reductionPercentage,
            
                                                    keepQuadsWeight=0,
                                                        termination=0)
             
            print("Finished duplicating!")

            if i >= lodNum:
                
                print("created total of " f"{lodNum}" " LOD's")   
                
                # Command bellow appends each created LOD in turn to the 
                # group   

                cmds.parent(self.createdLODs, self.lodGroup)                     
                                                                            
                selectionAttrList = cmds.ls(selection = True)

                # Prints ALL of the duplicated LOD's!

                print(selectionAttrList, "selectionAttrList")

                # Functions bellow take the LOD group and move it to the center of the world
                # based on half of the width of the group from center of world
                # to the left

                print(selectionAttrList[-1], "furthst point from the center to left")

                # The "+ 1" is because of the naming that starts at "0"

                positionCeter = (45 * (self.lodNumMaxValue + 1)) /2

                
                # "-" because I want to drag the duplicate LODs back in the negative direction
                # LOD group moved to center

                cmds.move(-positionCeter, 0, 0, self.lodGroup, absolute = True)

                cmds.hide(self.selectionAttr)

                print("Orig model hidden")

                cmds.select(self.mySelection)


    def applyLodGeneration(self, *args) :


        self.lodNum = self.lodNumMaxValue = cmds.intSliderGrp("lodSlider", query = True, value = True)

        print(self.lodNum, "Lod max value")
            
        for i in range(1, self.lodNum + 1):

            print(i, "i")
                
            cmds.select((self.createdLODs)* i)

            cmds.move(0, 0, 0)

            # Scale the LODs back up again to orig size

            

            if i >= self.lodNum:
                    
                    print("Finished moving LODs to center")

                    cmds.select(clear = True)

                    return

createLOD_Copies()



