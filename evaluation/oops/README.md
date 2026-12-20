# OOPS! (OntOlogy Pitfall Scanner!)

**Status: not run. This directory contains no result.**

OOPS! is a web service; using it sends the ontology to a third party
(`https://oops.linkeddata.es`). It has not been called, because that needs the project
owner's approval.

## How to run it

Web form: open <https://oops.linkeddata.es/>, paste the content of `ontology/tsomo.ttl`
(or, after publication, enter `https://w3id.org/tsomo`) and scan.

REST service:

```
curl -X POST https://oops.linkeddata.es/rest \
     -H "Content-Type: application/xml" \
     --data-binary @request.xml -o oops-response-0.1.0.xml
```

where `request.xml` is

```xml
<?xml version="1.0" encoding="UTF-8"?>
<OOPSRequest>
  <OntologyUrl></OntologyUrl>
  <OntologyContent><![CDATA[ ...content of ontology/tsomo.rdf... ]]></OntologyContent>
  <Pitfalls></Pitfalls>
  <OutputFormat>XML</OutputFormat>
</OOPSRequest>
```

## What to store here afterwards

- `oops-response-<version>.xml`: the unedited response;
- `oops-report-<version>.md`: date, ontology version, each pitfall reported with its
  importance level, and for each one whether it was fixed, accepted (with the reason) or
  is still open.

## What to expect

Because TSOMO reuses external terms without importing them, OOPS! may report pitfalls on
external terms (for example missing domain or range, missing annotations, P11 or P08).
TSOMO does not add axioms to external terms, so such findings would be recorded as
accepted with that reason, not "fixed". This is an expectation, not a result.
