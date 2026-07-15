# Script: PUBLISH.MXASSETINTERFACE.EXTEXIT.OUT
# Channel: External exit processing class (Outbound)
# Purpose: Iterate the POLINE child dataset and overwrite the
#          description on each line.

lines = irData.getChildrenData("POLINE")
i = 0

if lines is not None:
    for value in lines:
        i += 1
        irData.setAsCurrent(lines, i)
        irData.setCurrentData("description", "helloworld")

irData.setParentAsCurrent()
