# Script: OSIN.MXASSET
# Object Structure: MXASSET (Inbound)
# Purpose: Base64-decode incoming IMAGE data and store it on the IMAGE
#          attribute when the current Mbo is IMGLIB.
# Implicit method used: afterMboData(ctx)
#
# Note: 'ctx' is just a variable name for the context object — you can
# name it anything you like.

from org.apache.axiom.om.util import Base64

def afterMboData(ctx):
    if ctx.getMboName() == 'IMGLIB':
        ctx.getMbo().setValue(
            "IMAGE",
            Base64.decode(ctx.getData().getCurrentData("IMAGE"))
        )
