# callBacks.py

from maya import cmds

# Callbacks for every time Tool detects user input:
class LODCallbacks(): 

    def onBaseDecimationChanged(self, *args):
        self.baseDecimationValue = cmds.floatSliderGrp("basePercentField", q=True, value=True)
        print(self.baseDecimationValue, "Base Decimation %")

    def onStepChange(self, *args):
        self.onStepChangeValue = cmds.floatSliderGrp("stepInput", q=True, value=True)
        print(self.onStepChangeValue, "Step Slider value")
        
    def onLodCountChanged(self, *args):
        # LOD Count variable (Also Max LODs):
        self.lod_count = cmds.intSliderGrp("lodSlider", q=True, value=True)
        self.step_count = cmds.floatSliderGrp("stepInput", q=True, value=True)
        # Variable to know where to snap "step value" to on each LOD level : 
        lod_to_step = {
            1: 9,
            2: 27.7,
            3: 27.3,
            4: 27.9,
            5: 27.2
        }
        # Variable to know where to snap "base Decimation value" to on each LOD level :
        lod_to_decimation = {
            1: 8.5,
            2: 46.7,
            3: 42.4,
            4: 28.8,
            5: 12.5
        }
        step_valueJump = lod_to_step.get(
                    self.lod_count,
                    cmds.floatSliderGrp("stepInput", q=True, value=True)
                ) 
        print(step_valueJump, "step_valueJump")
        # Function for snaping "Base Decimation (%)" into default preset :
        decimation_valueJump = lod_to_decimation.get(
                        self.lod_count,
                        cmds.floatSliderGrp("basePercentField", q=True, value=True)
                    )       
        print(decimation_valueJump, "decimation_valueJump")
        # Reference for changing "step" slider
        cmds.floatSliderGrp(
            "stepInput",
            e=True,
            value=step_valueJump
        )
        # Reference for changing "decimation" slider
        cmds.floatSliderGrp(
            "basePercentField",
            e=True,
            value=decimation_valueJump
        )
        # Print statement to update user on new values
        print(f"LOD Count: {self.lod_count} => Step Input: {step_valueJump} => Base Decimation: {decimation_valueJump}%")
        
        