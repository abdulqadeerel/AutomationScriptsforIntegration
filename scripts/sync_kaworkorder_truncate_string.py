# Script: SYNC.KAWORKORDER.USEREXIT.IN.BEFORE
# Object Structure: KAWORKORDER (Inbound)
# Purpose: Truncate TARGETDESC to its first 50 characters.

erData.breakData()

vTargetDesc = erData.getCurrentDataAsString("TARGETDESC")

erData.setCurrentData("TARGETDESC", vTargetDesc[0:49])
