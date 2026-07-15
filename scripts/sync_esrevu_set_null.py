# Script: SYNC.ESREVU.EXTEXIT.IN
# Enterprise Service: ESREVU (Inbound)
# Purpose: Remove the personid if the incoming status is "Vacant".

erData.breakData()

status = erData.getCurrentData("status")

if status == "Vacant":
    erData.setCurrentData("personid", "")
