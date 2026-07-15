# Automation Scripts for Integration (Maximo MIF)

Notes and reusable Jython automation-script snippets for customizing
Maximo's Integration Framework (MIF) — covering processing-class
hooks, object-structure scripts, outbound/inbound examples, calling
external REST/webhook services, and useful REST/OSLC query tips.

> ⚠️ **Redacted content:** the original notes included a live-looking
> API token, an API key, and a few personal email addresses. Those
> have been replaced with `<PLACEHOLDER>` values throughout this repo
> since it's public — swap in your own credentials locally, and store
> secrets in a system property / secrets manager rather than in code.

## Contents

- [Code-based customization concepts](#code-based-customization-concepts)
- [Object Structure processing class](#object-structure-processing-class)
- [Outbound channel examples](#outbound-channel-examples)
- [Inbound service examples](#inbound-service-examples)
- [Calling external services from a script](#calling-external-services-from-a-script)
- [Standard XML structure for integration messages](#standard-xml-structure-for-integration-messages)
- [End points and handlers](#end-points-and-handlers)
- [JSON mapping and REST/OSLC tips](#json-mapping-and-restoslc-tips)
- [Integration tools](#integration-tools)

---

## Code-based customization concepts

MIF provides placeholders in transaction flows to insert custom logic.
Older Maximo versions used Java classes; from 7.6.1 onward, automation
scripts (Jython) can do the same job. There are two main ways to
customize a message in flight:

- Writing a custom class / automation script to apply extra logic, or
- Using an XSL map to transform the inbound message when it arrives in MIF.

### External Exit classes (processing class)

External Exit provides a base class (`ExternalExit`) you extend to
customize channel and enterprise-service processing.

- **Outbound message:** input is the `irData` element, output is `erData`.
  `irData -> External Exit`
- **Inbound message:** input is `erData`, output is `irData`.
  `erData <- External Exit`

To use an external exit class, specify the Java class in the
**Processing Class** field on the publish/invocation channel. If
you're using an automation script instead, a predefined script class
is populated into that field automatically.

### User Exit class (before / after external exit)

`User Exit before -> External Exit -> User Exit after`

User Exit classes run before or after the External Exit class — an
alternate injection point for customization.

> If an MEA adapter for Oracle/SAP is installed, predefined external
> exit processing classes are already provided, so customization must
> happen at the User Exit level instead. If no external processing
> class is defined, it's your choice whether to implement in the
> external or user exit class.

## Object Structure processing class

Object structure integrations run at the object-structure processing
class level, which can also be developed as an automation script. For
example, for the `MXPERSON` object structure the script names would be
`OSIN.MXPERSON` (inbound) and `OSOUT.MXPERSON` (outbound).

Implicit methods available at this stage include `beforeMboData(ctx)`
and `afterMboData(ctx)`. `ctx` is just a conventional variable name —
use whatever name you like.

| Script | Purpose |
|---|---|
| [`scripts/osin_mxperson_map_country.py`](scripts/osin_mxperson_map_country.py) | Map an external `MYCOUNTRY` column into `COUNTRY` on inbound |
| [`scripts/osin_mxasset_decode_image.py`](scripts/osin_mxasset_decode_image.py) | Base64-decode incoming image data into the `IMAGE` attribute |

Reference: [IBM knowledge center — inbound processing functions](https://www.ibm.com/support/knowledgecenter/SSMAMS/com.ibm.mif.doc/mif_scripting/r_in_functions.html)

## Outbound channel examples

Flow: `Object Structure -> User Exit before External -> External Exit -> User Exit after External -> External System`

| Script | Purpose |
|---|---|
| [`scripts/publish_mxassetinterface_change_description.py`](scripts/publish_mxassetinterface_change_description.py) | Overwrite an asset's description when status is `OPERATING` |
| [`scripts/publish_mxassetinterface_change_po_line.py`](scripts/publish_mxassetinterface_change_po_line.py) | Loop over the `POLINE` child dataset and edit each line |
| [`scripts/publish_mxpointerface_skip_transaction.py`](scripts/publish_mxpointerface_skip_transaction.py) | Skip publishing a PO transaction when status is `WAPPR` |
| [`scripts/publish_mxassetinterface_debug_logging.py`](scripts/publish_mxassetinterface_debug_logging.py) | Print interface context variables for troubleshooting (set log level to DEBUG) |

## Inbound service examples

Normal web services are auto-created whenever an object structure is
created, and can be called over HTTP (e.g. `http://localhost:9080/meaweb/os/`).
Enterprise Services give more control — XSL maps, rules, and
external/user-exit classes in Java or automation script — and are
reached via a different URI, e.g.
`http://<server>:9080/meaweb/services/`.

| Script | Purpose |
|---|---|
| [`scripts/sync_esrevu_set_null.py`](scripts/sync_esrevu_set_null.py) | Clear `personid` when status is `Vacant` |
| [`scripts/sync_kaworkorder_split_string.py`](scripts/sync_kaworkorder_split_string.py) | Split a long description into two variables on a `NOTES:` delimiter |
| [`scripts/sync_kaworkorder_truncate_string.py`](scripts/sync_kaworkorder_truncate_string.py) | Truncate `TARGETDESC` to its first 50 characters |
| [`scripts/rest_create_sr.py`](scripts/rest_create_sr.py) | REST-callable script that creates a Service Request |

## Calling external services from a script

| Script | Purpose |
|---|---|
| [`scripts/lib_http_request.py`](scripts/lib_http_request.py) | Reusable library script (`LS-HTTPREQUEST`) wrapping Maximo's `http_handler` |
| [`scripts/http_request_caller.py`](scripts/http_request_caller.py) | Example of invoking the library script above and reading the response |
| [`scripts/zapier_post_request.py`](scripts/zapier_post_request.py) | POST to a Zapier webhook directly via `java.net`, no library script |
| [`scripts/invoke_existing_endpoint.py`](scripts/invoke_existing_endpoint.py) | Call a pre-configured Maximo End Point via `service.invokeEndpoint(...)` |
| [`scripts/surveymonkey_integration.py`](scripts/surveymonkey_integration.py) | Full 3-step example calling the SurveyMonkey REST API (create message → add recipient → send) |

## Standard XML structure for integration messages

```
<syncMXPERSON>        (root element)
    <MXPERSON>         (object structure element)
        <PERSON>        (object element)
            <PHONE></PHONE>
            <EMAIL></EMAIL>
            <SMS></SMS>
        </PERSON>
    </MXPERSON>
</syncMXPERSON>
```

Standard services do not support the use of object structures. The
root element of an XML message is the concatenation of the operation
and the associated object structure name, e.g. `QueryMXPERSON` /
`QueryMXPERSONResponse` for a query request/response pair, each
wrapping an `MXPERSONQuery` / `MXPERSONSet` element containing one or
more `<PERSON>` records.

## End points and handlers

Three common handler types:

1. HTTP
2. Interface tables (database)
3. File-based

Ways to call an external URL from Maximo: a **Publish Channel**, an
**End Point**, or directly from a script via `java.net`.

## JSON mapping and REST/OSLC tips

MIF provides a pluggable "mapper" at the Publish Channel and
Enterprise Service layers to convert Maximo XML to/from JSON, deployed
via the External Exit (so it supports async processing through the
JMS queues). It's comparable to using Java/Scripts/XSL for message
customization. **Note:** this does not support Invocation channels —
only Enterprise Service and Publish Channel.

- Query object-structure metadata as JSON: `http://<server>:9080/maximo/oslc/jsonschemas/MXPERSON`
- Old-style REST: `http://<server>:9080/maxrest/rest/os/mxperson/1?_lid=<user>&_lpwd=<password>&_format=json`
- New-style REST/OSLC: `http://<server>:9080/maximo/oslcos/mxperson/1?_lid=<user>&_lpwd=<password>&_format=xml`

### API Keys

A newer alternative to LDAP/Maximo authentication. Generate one under
**Administration > API Key > New** for your user, then pass it in the
query string:

```
https://<your-maximo-host>/maximo/oslc/os/MACCID_PERSON?querytemplate=1001&apikey=<YOUR_API_KEY>
```

### Query Template / Message Template

A named `SELECT` clause used in a REST query string instead of listing
every column (e.g. `oslc.select=personid,displayname`). Pre-build a
set of columns under **Object Structure > Select Action > Query
Template > New** (classic) or **Administration > Message Template >
New** (new UI).

### Query Definition

A named `WHERE` clause used in a REST query string instead of writing
out a long `oslc.where=...` clause. Built under **Object Structure >
Select Action > Query Definition > New**, or reuse an existing saved
application query.

- `appclause` — sourced from a saved query of an application
- `method` — sourced from an annotated method on the object structure definition class
- `osclause` — similar to the Where clause on an application's List tab
- `script` — a predefined automation script used to run the query

Example: `http://<server>/maximo/oslc/os/mxasset?_lean=1&savedQuery=ITSTOCK`

## Integration tools

### IBM App Connect Enterprise (ACE)

Formerly **IBM Integration Bus** / WebSphere Message Broker — an
Enterprise Service Bus (ESB) from the WebSphere product family.
Provides built-in connectivity to many cloud/on-prem apps (Box.com,
Coupa, Dropbox, Dynamics, NetSuite, Oracle CRM on Demand, EBS,
PeopleSoft, QuickBooks, Salesforce, SAP, Siebel, SugarCRM, Workday,
Zuora, and more). Can run on physical hardware, Docker, or a public
cloud (IBM Cloud, AWS, Azure).

- [IBM App Connect on IBM Cloud](https://cloud.ibm.com/catalog/services/app-connect)

### Toolkit v11.0

IBM's Integration Toolkit for developing ACE / Integration Bus flows
locally, which can then be deployed to IBM Cloud without maintaining
your own infrastructure.

- [Toolkit documentation](https://www.ibm.com/support/knowledgecenter/en/SSTTDS_11.0.0/com.ibm.etools.mft.doc/get-started-handson.html)
- [Download IBM App Connect Enterprise for Developers](https://www.ibm.com/account/reg/signup?formid=urx-32125)
