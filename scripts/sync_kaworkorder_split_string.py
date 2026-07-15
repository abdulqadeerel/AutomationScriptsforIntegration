# Script: SYNC.KAWORKORDER.USEREXIT.IN.BEFORE
# Object Structure: KAWORKORDER (Inbound)
# Purpose: Split a long description into two variables on the "NOTES:"
#          delimiter.

erData.breakData()

desc = erData.getCurrentData("DESCRIPTION_LONGDESCRIPTION")

desc1, desc2 = desc.split('NOTES:', 1)
