# createLodCopies.py

from maya import cmds, mel

from LOD_Generator.callBacks import LODCallbacks

from LOD_Generator.Operators import Operators


class createLOD_Copies:


    def createLodCopies(self, *args) :
                        
        #Referance for LOD number slider

        self.lodNumMaxValue = cmds.intSliderGrp("lodSlider", query = True, value = True)

        #Referance for Decimation {%} slider

        self.basePercentValue = cmds.floatSliderGrp("basePercentField", q=True, value=True)
<<<<<<< Updated upstream

=======
>>>>>>> Stashed changes
                                                                                                        
        print(self.basePercentValue, "self.basePercentValue")

                                                            
        print(self.lodNumMaxValue, "self.lodNumMaxValue")


        self.mySelection = cmds.ls(selection = True)

        # Group for placing the text 

<<<<<<< Updated upstream
        ########################################################
=======
        #######################################################
>>>>>>> Stashed changes

       #self.textGroup = cmds.group(empty=True, name=f"text_group")

        self.textPairs = []

        ########################################################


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

            # Records the bounding box of selected mesh

            ########################################## 
        

            print("-------------------------------------------------------------------------------------------")

            
            bbox = cmds.exactWorldBoundingBox(self.selectionAttr)

            print ('Bounding box of ranges from: %f' % bbox[0], ', %f' % bbox[1], ', %f' % bbox[2])

            print (' to %f' % bbox[3], ', %f' % bbox[4], ', %f' % bbox[5])

            amountToMoveRight = ((bbox[3]-bbox[0])*1.5)

            print(amountToMoveRight, "is amount to move to right")

            #############################################

            meshWidth = bbox[3] - bbox[0]
            referenceWidth = 32.0      # width of the crate you tuned the 0.2 text on (see note below)
            textScale = 0.2 * (meshWidth / referenceWidth)

            #############################################


            #self.storeMeshBB = (tuple(bbox[:3]), tuple(bbox[3:]))

            #print(self.storeMeshBB)
           
           
            # ######################################                      

            # The move command bellow force moves Object to center of world

            cmds.move(0, 0, 0, self.selectionAttr, absolute = True)

            print("Object now moved to center")
                

            # Bellow the method for deleting any old LOD
            # group is called

            Operators.deleteLOD_Group(self)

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

            # command bellow 'temporarily' moves the new LOD 
                        
            cmds.move((amountToMoveRight * i) , 0, 0, duplicate, relative = True)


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

            ############################################################


            basereductionPercent = self.basePercentValue

            print(basereductionPercent, "Base reduction percentage")

            # This function is the step between each LOD 
            # coppy tat is generated (Doesn't change)

            step = cmds.floatSliderGrp("stepInput", query = True, value = True)

            print(step, "Step Value after 'Generate'")                

            # This function == Highest LOD in the "Number of LOD's range" 
            # (After the -1)             

            highestLod = lodNum - 1

            print( highestLod , "highestLod")

            # Function bellow callculates 'uniqe' reduction percentage for each LOD level

            reductionPercentage = ( basereductionPercent + (highestLod - i) *step )

            print(reductionPercentage, "reductionPercentage")

            # Command bellow exicutes the reduction operation on the LOD duplicate

            if NameLodNum != 0:

                cmds.polyReduce(duplicate, ver=1, p=reductionPercentage,
                                keepQuadsWeight=0,
                                termination=0)
                        
            
            print("Finished duplicating!")

            print(NameLodNum)

            # Need to print the names of all the generated LODs so that I can find their
            # tricount


            ##########

            print(newLodCopyName)

            # Finds out the tricount

            tri_count = cmds.polyEvaluate(newLodCopyName, triangle=True)



            print('The tricount of', newLodCopyName, 'is', tri_count)


            ##################################################################################

            # bbox = cmds.exactWorldBoundingBox() 

            # 1. Remember which type nodes exist BEFORE making a new one

            before = set(cmds.ls(type="type"))

            mel.eval("CreatePolygonType")

            # 2. Find the new type node, then write the LOD name into it

            new_nodes = list(set(cmds.ls(type="type")) - before)

            type_node = new_nodes[0]

            newNamesWithTC = f"LOD_{NameLodNum}\n{tri_count}_Tris"

            nameOfMeshNonRead = " ".join(f"{b:02x}" for b in newNamesWithTC.encode("utf-8"))

            cmds.setAttr(f"{type_node}.textInput", nameOfMeshNonRead, type="string")

            # 3. Grab the text mesh as before (still selected)
            textMesh = cmds.ls(selection=True, type="transform")[0]
                    

            cmds.scale(textScale, textScale, textScale, textMesh)

            self.textPairs.append((newLodCopyName, textMesh))
            
            
            ################################################################################
                                                                                                                                        
            
            if i >= lodNum:
                
                print("created total of " f"{lodNum}" " LOD's") 

                ###############################################################################
                

                # Command bellow appends each created LOD in turn to the 
                # group   

                cmds.parent(self.createdLODs[::-1], self.lodGroup)



                ###############################################################################  
  
                
                                    
                                                                            
                selectionAttrList = cmds.ls(selection = True)

                # Prints ALL of the duplicated LOD's!

                print(selectionAttrList, "selectionAttrList")

                # Functions bellow take the LOD group and move it to the center of the world
                # based on half of the width of the group from center of world
                # to the left

                print(selectionAttrList[-1], "furthst point from the center to left")

                # The "+ 1" is because of the naming that starts at "0"

                positionCeter = (amountToMoveRight * (self.lodNumMaxValue + 1)) /2
                
                # Moves the LOD group to the center of the world

                cmds.move(-positionCeter, 0, 0, self.lodGroup, absolute = True)

                cmds.hide(self.selectionAttr)

                print("Orig model hidden")

                cmds.select(self.mySelection)


        self.textGroup = cmds.group(empty=True, name="text_group")

        for lodName, textMesh in self.textPairs:
            # Where is the LOD now?
            lodBox = cmds.exactWorldBoundingBox(lodName)
            lodCentreX = (lodBox[0] + lodBox[3]) / 2
            lodBottomY = lodBox[1]
            lodCentreZ = (lodBox[2] + lodBox[5]) / 2

            # Where is the text now?
            textBox = cmds.exactWorldBoundingBox(textMesh)
            textCentreX = (textBox[0] + textBox[3]) / 2
            textTopY = textBox[4]
            textCentreZ = (textBox[2] + textBox[5]) / 2

            # Move the text so it sits centred, 1 unit below the LOD
            cmds.move(lodCentreX - textCentreX,
                    (lodBottomY - 4 * (textScale / 0.2)) - textTopY,
                    lodCentreZ - textCentreZ,
                    textMesh, relative=True)

            cmds.parent(textMesh, self.textGroup)

            # selects the target mesh again

            cmds.select(self.selectionAttr)


    ###################################################
         

    def applyLodGeneration(self, *args) :


        cmds.delete(self.textGroup)


        self.lodNum = self.lodNumMaxValue = cmds.intSliderGrp("lodSlider", query = True, value = True)

        print(self.lodNum, "Lod max value")
            
        for i in range(1, self.lodNum + 1):

            print(i, "i")
                
            cmds.select((self.createdLODs)* i)

            cmds.move(0, 0, 0)

            print("sdsad")

            if i >= self.lodNum:
                    
                    print("Finished moving LODs to center")

                    cmds.select(clear = True)

                    return

                    

createLOD_Copies()

