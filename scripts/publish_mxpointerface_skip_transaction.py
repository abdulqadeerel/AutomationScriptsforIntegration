# Script: PUBLISH.MXPOINTERFACE.USEREXIT.OUT.BEFORE
# Object Structure: MXPO | Publish Channel: MXPOPublish (Outbound)
# Purpose: Skip publishing the transaction entirely when status is WAPPR.

if irData.getCurrentData("status") == 'WAPPR':
    errorgroup = "iface"
    errorkey = "SKIP_TRANSACTION"
