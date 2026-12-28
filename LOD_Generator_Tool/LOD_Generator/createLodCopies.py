# createLodCopies.py

# Imports Maya's Python commands and MEL
from maya import cmds, mel

# Imports the LOD callbacks class
from LOD_Generator.callBacks import LODCallbacks
# Imports the Operators class
from LOD_Generator.Operators import Operators


# Class that holds the LOD generation tools
class createLOD_Copies:
    # Function that runs when 'Generate LOD's' is pressed
    def createLodCopies(self, *args):
        #Referance for LOD number slider
        self.lodNumMaxValue = cmds.intSliderGrp("lodSlider", query=True, value=True)
        #Referance for Decimation {%} slider
        self.basePercentValue = cmds.floatSliderGrp("basePercentField", q=True, value=True)
        # Prints the decimation value
        print(self.basePercentValue, "self.basePercentValue")
        # Prints the number of LOD's
        print(self.lodNumMaxValue, "self.lodNumMaxValue")

        # Command below stores the selected objects
        self.mySelection = cmds.ls(selection=True)
        # Group for placing the text
        #self.textGroup = cmds.group(empty=True, name=f"text_group")
        # Creates an empty list to pair each LOD with its text
        self.textPairs = []

        # Checks if nothing is selected
        if not self.mySelection:
            # Tells the user nothing is selected
            print("Nothing is selected!")
            # Stops the function early
            return
        # Runs if something is selected
        else:
            # Creates an empty list for the generated LOD names
            self.createdLODs = []
            # Executes visibility check
            Operators.checkIfHidden(self)
            # Confirms the visibility check is done
            print("Object hidden test passed!")
            # Takes the first selected object as the model
            self.selectionAttr = self.mySelection[0]
            # Prints the selected model name
            print(self.selectionAttr, "'selectionAttr' == Model Selected")
            # Reads the number of LOD's from the slider
            lodNum = cmds.intSliderGrp("lodSlider", query=True, value=True)
            # Confirms the button was pressed
            print("'Generate LOD's' pressed")
            # Prints how many LOD's will be made
            print(lodNum, "Number of LOD's for this 'Generate'")

            # renaming the generated LOD's
            self.lodName = self.selectionAttr + "_LOD_"
            # Prints the LOD name prefix
            print(self.lodName, "LOD name")

            # Records the bounding box of selected mesh
            bbox = cmds.exactWorldBoundingBox(self.selectionAttr)
            # Prints the minimum corner of the bounding box
            print('Bounding box of ranges from: %f' % bbox[0], ', %f' % bbox[1], ', %f' % bbox[2])
            # Prints the maximum corner of the bounding box
            print(' to %f' % bbox[3], ', %f' % bbox[4], ', %f' % bbox[5])
            # Spacing between LOD's is 1.5 times the model width
            amountToMoveRight = (bbox[3] - bbox[0]) * 1.5
            # Prints the spacing amount
            print(amountToMoveRight, "is amount to move to right")
            # Calculates the width of the model
            meshWidth = bbox[3] - bbox[0]
            # Sets the width that the text size is based on
            referenceWidth = 32.0      # width of the crate you tuned the 0.2 text on (see note below)
            # Scales the text to match the model size
            textScale = 0.2 * (meshWidth / referenceWidth)
            #self.storeMeshBB = (tuple(bbox[:3]), tuple(bbox[3:]))
            #print(self.storeMeshBB)

            # The move command bellow force moves Object to center of world
            cmds.move(0, 0, 0, self.selectionAttr, absolute=True)
            # Confirms the object was moved
            print("Object now moved to center")

            # Bellow the method for deleting any old LOD
            # group is called
            Operators.deleteLOD_Group(self)
            # The command bellow creates the name for new LOD 'group'
            self.lodGroup = cmds.group(em=True, n=self.selectionAttr + "_LOD_group")
            # Prints the name of the new LOD group
            print(self.lodGroup, "Preffix for LOD group!")

        # Loops once for each LOD
        for i in range(1, int(self.lodNumMaxValue) + 1):
            # Commands in charge of naming the new LODs
            # generated from low loly to high
            ### Range has to start at 1 because i * 0 would return me 0
            ## " + 1 " is because the LOD chain starts with level 0
            # Prints the current loop number
            print(i, "the 'i' in the loop")
            # Calculates the LOD number, counting down to 0
            NameLodNum = int(self.lodNumMaxValue) - i
            # Prints the LOD number
            print(NameLodNum, "New updated LOD name ")
            # Prints the loop number again
            print(i, "i")

            # Command bellow duplicates model and adds it to tupple
            # Command below makes a copy of the model
            duplicate = cmds.duplicate(self.selectionAttr)[0]
            # command bellow 'temporarily' moves the new LOD
            # Command below offsets the copy along the X axis
            cmds.move(amountToMoveRight * i, 0, 0, duplicate, relative=True)
            # Confirms the copy was moved
            print("Newly generated LOD moved to the left of the Orig model")

            # Command bellow creates the New name
            # Prints the name prefix
            print(self.lodName, "lodName")
            # Joins the prefix and LOD number into the new name
            newLodCopyName = f"{self.lodName}{NameLodNum}"
            # Prints the new name
            print(newLodCopyName, "New Name of 'generated' LOD")
            # Command bellow appends New name to the
            # LOD duplicate
            duplicate = cmds.rename(duplicate, newLodCopyName)
            # Command bellow appends New LOD name to 'Created LOds'
            # list for referance at the end of the code
            # for adding to group later
            self.createdLODs.append(newLodCopyName)

            # Stores the base reduction percentage
            basereductionPercent = self.basePercentValue
            # Prints the base reduction percentage
            print(basereductionPercent, "Base reduction percentage")
            # This function is the step between each LOD
            # coppy tat is generated (Doesn't change)
            # Reads the step value from the slider
            step = cmds.floatSliderGrp("stepInput", query=True, value=True)
            # Prints the step value
            print(step, "Step Value after 'Generate'")
            # This function == Highest LOD in the "Number of LOD's range"
            # (After the -1)
            # Calculates the highest LOD number
            highestLod = lodNum - 1
            # Prints the highest LOD number
            print(highestLod, "highestLod")
            # Function bellow callculates 'uniqe' reduction percentage for each LOD level
            # Calculates the reduction percentage for this LOD
            reductionPercentage = basereductionPercent + (highestLod - i) * step
            # Prints the reduction percentage
            print(reductionPercentage, "reductionPercentage")

            # Command bellow exicutes the reduction operation on the LOD duplicate
            # Skips the reduction for LOD 0 to keep full detail
            if NameLodNum != 0:
                # Command below reduces the vertex count of the copy
                cmds.polyReduce(duplicate, ver=1, p=reductionPercentage,
                                keepQuadsWeight=0,
                                termination=0)
            # Confirms this copy is done
            print("Finished duplicating!")
            # Prints the LOD number
            print(NameLodNum)

            # Need to print the names of all the generated LODs so that I can find their
            # tricount
            # Prints the LOD name
            print(newLodCopyName)
            # Finds out the tricount
            tri_count = cmds.polyEvaluate(newLodCopyName, triangle=True)
            # Prints the triangle count
            print('The tricount of', newLodCopyName, 'is', tri_count)

            # bbox = cmds.exactWorldBoundingBox()
            # 1. Remember which type nodes exist BEFORE making a new one
            before = set(cmds.ls(type="type"))
            # Command below creates a new 3D text object
            mel.eval("CreatePolygonType")
            # 2. Find the new type node, then write the LOD name into it
            # Finds the type node that was just created
            new_nodes = list(set(cmds.ls(type="type")) - before)
            # Takes the first new type node
            type_node = new_nodes[0]
            # Builds the label with the LOD number and triangle count
            newNamesWithTC = f"LOD_{NameLodNum}\n{tri_count}_Tris"
            # Converts the label into the hex format the type node reads
            nameOfMeshNonRead = " ".join(f"{b:02x}" for b in newNamesWithTC.encode("utf-8"))
            # Writes the label into the 3D text
            cmds.setAttr(f"{type_node}.textInput", nameOfMeshNonRead, type="string")
            # 3. Grab the text mesh as before (still selected)
            # Stores the selected text mesh
            textMesh = cmds.ls(selection=True, type="transform")[0]
            # Command below resizes the text
            cmds.scale(textScale, textScale, textScale, textMesh)
            # Saves the LOD and its text as a pair
            self.textPairs.append((newLodCopyName, textMesh))

            # Checks if this is the last LOD
            if i >= lodNum:
                # Prints the total number of LOD's created
                print("created total of " f"{lodNum}" " LOD's")
                # Command bellow appends each created LOD in turn to the
                # group
                # Command below puts the LOD's into the group, in reverse order
                cmds.parent(self.createdLODs[::-1], self.lodGroup)
                # Stores the current selection
                selectionAttrList = cmds.ls(selection=True)
                # Prints ALL of the duplicated LOD's!
                print(selectionAttrList, "selectionAttrList")
                # Functions bellow take the LOD group and move it to the center of the world
                # based on half of the width of the group from center of world
                # to the left
                # Prints the last item in the selection
                print(selectionAttrList[-1], "furthst point from the center to left")
                # The "+ 1" is because of the naming that starts at "0"
                positionCeter = (amountToMoveRight * (self.lodNumMaxValue + 1)) / 2
                # Moves the LOD group to the center of the world
                cmds.move(-positionCeter, 0, 0, self.lodGroup, absolute=True)
                # Command below hides the original model
                cmds.hide(self.selectionAttr)
                # Confirms the original is hidden
                print("Orig model hidden")
                # Selects the original model again
                cmds.select(self.mySelection)

        # Creates an empty group for the text
        self.textGroup = cmds.group(empty=True, name="text_group")

        # Loops through each LOD and its text
        for lodName, textMesh in self.textPairs:
            # Where is the LOD now?
            # Gets the bounding box of the LOD
            lodBox = cmds.exactWorldBoundingBox(lodName)
            # Finds the centre of the LOD on X
            lodCentreX = (lodBox[0] + lodBox[3]) / 2
            # Finds the bottom of the LOD
            lodBottomY = lodBox[1]
            # Finds the centre of the LOD on Z
            lodCentreZ = (lodBox[2] + lodBox[5]) / 2

            # Where is the text now?
            # Gets the bounding box of the text
            textBox = cmds.exactWorldBoundingBox(textMesh)
            # Finds the centre of the text on X
            textCentreX = (textBox[0] + textBox[3]) / 2
            # Finds the top of the text
            textTopY = textBox[4]
            # Finds the centre of the text on Z
            textCentreZ = (textBox[2] + textBox[5]) / 2

            # Move the text so it sits centred, 1 unit below the LOD
            # Command below moves the text under its LOD
            cmds.move(lodCentreX - textCentreX,
                      (lodBottomY - 4 * (textScale / 0.2)) - textTopY,
                      lodCentreZ - textCentreZ,
                      textMesh, relative=True)
            # Puts the text into the text group
            cmds.parent(textMesh, self.textGroup)
            # selects the target mesh again
            cmds.select(self.selectionAttr)

    # Function that runs when 'Apply' is pressed
    def applyLodGeneration(self, *args):
        # Deletes the text group
        cmds.delete(self.textGroup)
        # Reads the number of LOD's from the slider
        self.lodNum = self.lodNumMaxValue = cmds.intSliderGrp("lodSlider", query=True, value=True)
        # Prints the number of LOD's
        print(self.lodNum, "Lod max value")

        # Loops once for each LOD
        for i in range(1, self.lodNum + 1):
            # Prints the loop number
            print(i, "i")
            # Selects the generated LOD's
            cmds.select(self.createdLODs * i)
            # Command below moves them to the center of the world
            cmds.move(0, 0, 0)
            # Checks if this is the last loop
            if i >= self.lodNum:
                # Confirms the LOD's have been moved
                print("Finished moving LODs to center")
                # Clears the selection
                cmds.select(clear=True)
                # Ends the function
                return


# Creates an instance of the class
createLOD_Copies()