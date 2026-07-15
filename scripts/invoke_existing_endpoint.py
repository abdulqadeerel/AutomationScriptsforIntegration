# Purpose: Example of invoking an existing Maximo End Point
#          (service.invokeEndpoint) from an automation script.
#
# NOTE: Recipient email has been redacted here since this is a public
#       repository. Replace placeholders before use.

from psdi.mbo import MboConstants
from java.util import HashMap, Calendar
from com.ibm.json.java import JSONObject

vAsset = mbo.getString("ASSETNUM")

if vAsset == '<ASSET_NUMBER>':
    map = HashMap()
    body1 = '{"email":"<RECIPIENT_EMAIL>"}'
    response = service.invokeEndpoint("SURVEY-SEND", map, body1)
    # resBody = JSONObject.parse(response)
    mbo.setValue("description", body1)
    # mbo.setValue("description", resBody.get("data")[1].get("attributes").get("email"))
