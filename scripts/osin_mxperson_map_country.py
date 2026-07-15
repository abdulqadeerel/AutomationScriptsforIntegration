# Script: OSIN.MXPERSON
# Object Structure: MXPERSON (Inbound)
# Purpose: Import data into the COUNTRY column, where in the external
#          system the equivalent column is named MYCOUNTRY.
# Implicit method used: beforeMboData(ctx)
#
# Note: 'ctx' is just a variable name for the context object — you can
# name it anything you like.

def beforeMboData(ctx):
    ctx.getMbo().setValue("COUNTRY", ctx.getData().getCurrentData("MYCOUNTRY"))
