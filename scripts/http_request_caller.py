# Purpose: Example of invoking the LS-HTTPREQUEST library script and
#          reading back the response. Using JavaScript instead of
#          Jython for the caller makes JSON parsing easier by default.

from java.util import HashMap

vParams = HashMap()
vParams.put("url", "http://<maximo-server>:9080/maximo/oslc/whoami?_lid=<user>&_lpwd=<password>")

service.invokeScript("LS-HTTPREQUEST", vParams)  # call the http script

vjsonResp = vParams.get("vResponse")  # get the response from the http call
countries = vjsonResp
