# mainWindow_UI.py

from maya import cmds

from LOD_Generator.callBacks import LODCallbacks

from LOD_Generator.Operators import Operators

from LOD_Generator.createLodCopies import createLOD_Copies

WIN_NAME = "LOD_Window"

class LOD_Window(LODCallbacks, Operators):
    
    # Function to delete window if allready open

    def __init__(self, *args) :

        if cmds.window(WIN_NAME, exists=True):

            cmds.deleteUI(WIN_NAME, window=True)

        # Window opens from here:

        self.window = cmds.window(WIN_NAME, title="LOD Generator", widthHeight=(400, 400))
        
        cmds.columnLayout(adjustableColumn=True)

    
        cmds.separator(height=10, style = "none")


        # Description of tool title
        cmds.text(label="LOD Generator", height=40)

        cmds.separator(height=10, style='in')

        cmds.columnLayout(adjustableColumn=True)

        # Description of tool
        cmds.text(label="This is a tool for creating LODs for game assets." \
        " Adjust the 'Number of LODs' slider to input the number of desired LOD's. You can adjust the 'Step Input' and 'Base" \
        "Decimation (%)' sliders to tweak the poly reduction amount in the generated LOD chain. Once your'e done, click 'Apply' " \
        "to bring generated LOD's to world center.", wordWrap = True,  height = 40)

        cmds.columnLayout(adjustableColumn=True)

        cmds.separator(height=50, style='in')


        self.basePercentField = cmds.floatSliderGrp("basePercentField",
                        label='Base Decimation (%)',
                        field=True,                      
                        minValue=8,
                        maxValue=70,
                        value=50,                                
                        changeCommand= self.onBaseDecimationChanged
                        )
        
        
        self.baseDecimationValue = cmds.floatSliderGrp("basePercentField", q=True, value=True)



        self.stepCtrlFeild = cmds.floatSliderGrp("stepInput",
            label='Step Input',
            field=True,
            minValue=1,
            maxValue=30,
            value=15,               
            changeCommand=self.onStepChange
        )

        self.stepCtrlInput = cmds.floatSliderGrp("stepInput", q=True, value=True)


        self.lodNumInput = cmds.intSliderGrp("lodSlider", 
                                                field=True,
                                                label="Number of LODs",
                                                minValue=2,
                                                maxValue=5,
                                                value=5,
                                                changeCommand=self.onLodCountChanged
        )

        self.lodNumMaxValue = cmds.intSliderGrp("lodSlider", query = True, value = True)


        # Print Number of LODs!

        print(self.lodNumMaxValue, "number of LODs")


        cmds.separator(height=30, style='in')
        



        self.lod_logic = createLOD_Copies()
        
        ### ----- From here I started changing stuff 

        form = cmds.formLayout(height=30)

        self.generateLodButton = cmds.button(label="Generate LOD's",
                                        command=self.lod_logic.createLodCopies)

        self.applyButton = cmds.button(label="Apply",
                                command=self.lod_logic.applyLodGeneration)

        cmds.formLayout(form, e=True,
            attachForm=[
                (self.generateLodButton, 'left', 5),
                (self.generateLodButton, 'top', 0),
                (self.generateLodButton, 'bottom', 0),
                (self.applyButton, 'right', 5),
                (self.applyButton, 'top', 0),
                (self.applyButton, 'bottom', 0),
            ],
            attachPosition=[
                (self.generateLodButton, 'right', 2, 50),
                (self.applyButton, 'left', 2, 50),
            ])

        cmds.setParent('..')
        
                
        cmds.showWindow(self.window)

  
def show_ui():
    
    return LOD_Window()
