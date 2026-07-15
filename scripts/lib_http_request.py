# Library Script: LS-HTTPREQUEST
# Purpose: Reusable/modular script for issuing an HTTP request via
#          Maximo's built-in http_handler, called from other scripts
#          via service.invokeScript(...).
#
# Setup: create a script named LS-HTTPREQUEST with the code below,
#        then create an attribute launch point that supplies the URL
#        and invokes it (see http_request_caller.py for an example).

from psdi.iface.router import HTTPHandler
from java.util import HashMap
from java.util import String

handler = HTTPHandler()  # instance of http_handler

vparams = HashMap()  # data structure to store our parameters/attributes
vparams.put("URL", url)              # URL parameter
vparams.put("HTTPMETHOD", "GET")     # HTTP method parameter

vResponseBytes = handler.invoke(vparams, None)  # submit and get response
vresponse = String(vResponseBytes, "utf-8")     # stringify the response
