# Script: PUBLISH.MXASSETINTERFACE.EXTEXIT.OUT
# Channel: External exit processing class on the MXASSETINTERFACE
#          publish channel (Outbound)
# Purpose: Print interface context variables for troubleshooting.
#          Set logging to DEBUG to see the print statements in the logs.

if irData.getCurrentData("status") == 'OPERATING':
    print "test script"
    print "iface ifaceType " + ifaceType
    print "iface ifaceName " + ifaceName
    print "iface extSystem " + extSystem
    print "iface messageType " + messageType
    print "iface extSystem " + extSystem
