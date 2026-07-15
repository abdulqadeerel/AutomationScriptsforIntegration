# Purpose: Example of calling an external REST API (SurveyMonkey) directly
#          from an automation script using java.net, in three steps:
#          1) create a message in a collector
#          2) add a recipient to that message
#          3) send the message
#
# NOTE: The Bearer token, recipient email, and asset number below are
#       placeholders. The original document contained a live-looking
#       API token and personal email address, both redacted here since
#       this is a public repository. Store your token in a Maximo
#       system property or secure store rather than hard-coding it.

from java.lang import String
from java.io import BufferedReader, InputStreamReader
from java.net import URL, URLEncoder
from java.nio.charset import StandardCharsets
from com.ibm.json.java import JSONObject, JSONArray
from psdi.server import MXServer
from psdi.util.logging import MXLoggerFactory

logger = MXLoggerFactory.getLogger("maximo.script")
logger.debug("Entering SEND_SMS script")

vAsset = mbo.getString("ASSETNUM")

if vAsset == '<ASSET_NUMBER>':

    # 1) Create a new message in the collector -----------------------------
    # request: POST https://api.surveymonkey.net/v3/collectors/{{COLLECTOR_ID}}/messages
    baseUrl = "https://api.surveymonkey.net/v3/collectors/<COLLECTOR_ID>/messages/"
    requestUrl = URL(baseUrl)
    conn = requestUrl.openConnection()
    conn.setRequestMethod('POST')
    conn.setRequestProperty('Content-Type', 'application/json')
    conn.setRequestProperty("Authorization", "Bearer <SURVEYMONKEY_API_TOKEN>")
    conn.setDoOutput(True)  # enable writing

    payload = '{ "type": "invite", "subject": "Please help me by taking my survey", "is_branding_enabled": true, "embed_first_question": true}'
    os = conn.getOutputStream()
    os.write(payload)
    os.flush()

    # error handling
    if conn.getResponseCode() != 201:
        br = BufferedReader(InputStreamReader(conn.getErrorStream()))
        output = br.readLine()
        logger.error("Error: " + output)
        conn.disconnect()
        msg = "HTTP Error: " + str(conn.getResponseCode()) + " - " + str(conn.getResponseMessage() + " - " + output)
        logger.error(msg)
        service.error(str(conn.getResponseCode()), str(conn.getResponseMessage()))

    # response
    br = BufferedReader(InputStreamReader(conn.getInputStream()))
    output = br.readLine()
    logger.info("OK: " + output)

    res = JSONObject.parse(output)
    vId = res.get("id")

    mbo.setValue("DESCRIPTION_LONGDESCRIPTION", output)
    mbo.setValue("description", vId)
    conn.disconnect()

    # 2) Add a recipient to the message created in step 1 -------------------
    # request: POST https://api.surveymonkey.net/v3/collectors/{{COLLECTOR_ID}}/messages/{{MESSAGE_ID}}/recipients
    requestUrl = URL(baseUrl + vId + "/recipients")
    conn = requestUrl.openConnection()
    conn.setRequestMethod('POST')
    conn.setRequestProperty('Content-Type', 'application/json')
    conn.setRequestProperty("Authorization", "Bearer <SURVEYMONKEY_API_TOKEN>")
    conn.setDoOutput(True)

    payload = '{ "email": "<RECIPIENT_EMAIL>" }'
    os = conn.getOutputStream()
    os.write(payload)
    os.flush()

    if conn.getResponseCode() != 201:
        br = BufferedReader(InputStreamReader(conn.getErrorStream()))
        output = br.readLine()
        logger.error("Error: " + output)
        conn.disconnect()
        msg = "HTTP Error: " + str(conn.getResponseCode()) + " - " + str(conn.getResponseMessage() + " - " + output)
        logger.error(msg)
        service.error(str(conn.getResponseCode()), str(conn.getResponseMessage()))

    br = BufferedReader(InputStreamReader(conn.getInputStream()))
    output = br.readLine()
    logger.info("OK: " + output)
    conn.disconnect()

    # 3) Send the message now ------------------------------------------------
    # request: POST https://api.surveymonkey.net/v3/collectors/{{COLLECTOR_ID}}/messages/{{MESSAGE_ID}}/send
    requestUrl = URL(baseUrl + vId + "/send")
    conn = requestUrl.openConnection()
    conn.setRequestMethod('POST')
    conn.setRequestProperty('Content-Type', 'application/json')
    conn.setRequestProperty("Authorization", "Bearer <SURVEYMONKEY_API_TOKEN>")
    conn.setDoOutput(True)

    payload = '{ }'
    os = conn.getOutputStream()
    os.write(payload)
    os.flush()

    br = BufferedReader(InputStreamReader(conn.getInputStream()))
    output = br.readLine()
    logger.info("OK: " + output)
    conn.disconnect()
