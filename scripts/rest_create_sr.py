# Purpose: REST-callable automation script that creates a Service
#          Request (SR) in Maximo.
#
# Example GET call:
#   http://localhost/maximo/oslc/script/createjsonsr?_lid=<user>&_lpwd=<password>&body=<text>&from=<phone>
#
# Or POST the data as a JSON payload instead:
#   POST http://localhost/maximo/oslc/script/createjsonsr
#   MAXAUTH: <base64-encoded-credentials>
#   {
#       "ticketid": "123456",
#       "siteid": "BEDFORD",
#       "description": "test SR from http call"
#   }

from psdi.server import MXServer

srSet = MXServer.getMXServer().getMboSet("SR", MXServer.getMXServer().getSystemUserInfo())
newSR = srSet.add()
newSR.setValue("DESCRIPTION", request.getQueryParam("Body"))
newSR.setValue("REPORTEDPHONE", request.getQueryParam("From"))
srSet.save()
