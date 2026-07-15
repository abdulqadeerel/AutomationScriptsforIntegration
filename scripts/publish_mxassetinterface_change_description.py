# Script: PUBLISH.MXASSETINTERFACE.EXTEXIT.OUT
# Channel: External exit processing class on the MXASSETINTERFACE
#          publish channel (Outbound)
# Purpose: Overwrite the outbound description when asset status is
#          OPERATING.

if irData.getCurrentData("status") == 'OPERATING':
    irData.setCurrentData("description", "helloworld")
