# Purpose: Example attribute-launch-point script that POSTs to a Zapier
#          webhook when a specific asset is updated.
#
# NOTE: Replace the placeholders below with your own webhook URL,
#       asset number, and recipient email(s) before use. The original
#       values (webhook path, asset number, and recipient emails) have
#       been redacted here since this is a public repository.

from java.net import URL, URLEncoder

vAsset = mbo.getString("ASSETNUM")

if vAsset == '<ASSET_NUMBER>':
    urltxt = (
        'https://hooks.zapier.com/hooks/catch/<ZAPIER_HOOK_ID>/<ZAPIER_HOOK_KEY>'
        '?ownerid=' + mbo.getString("assetnum") +
        '&ownertable=SR&email=<RECIPIENT_EMAIL_1>,<RECIPIENT_EMAIL_2>'
    )
    tempUrl = URL(urltxt)
    tempConn = tempUrl.openConnection()
    tempConn.setRequestMethod('POST')
    tempConn.setRequestProperty('Accept', 'application/json')
    br = tempConn.getInputStream()
    mbo.setValue("description", urltxt)
