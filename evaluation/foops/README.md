# FOOPS! (Ontology Pitfall Scanner for FAIR)

**Status: not run. This directory contains no result. TSOMO is not claimed to be FAIR
compliant.**

FOOPS! assesses an ontology through its published IRI: it checks content negotiation,
resolvable version IRIs, registry entries and metadata. Most of its checks cannot pass
before `https://w3id.org/tsomo` is registered and the files are published, so running it
now would mainly report that the IRI does not resolve.

## How to run it (after publication)

Web form: <https://foops.linkeddata.es/FAIR_validator.html>, enter `https://w3id.org/tsomo`.

REST service:

```
curl -X POST "https://foops.linkeddata.es/assessOntology" \
     -H "accept: application/json;charset=UTF-8" \
     -H "Content-Type: application/json;charset=UTF-8" \
     -d '{"ontologyUri": "https://w3id.org/tsomo"}' -o foops-response-0.1.0.json
```

## What to store here afterwards

- `foops-response-<version>.json`: the unedited response;
- `foops-report-<version>.md`: date, ontology version, the overall score exactly as
  returned, every failed check and what was done about it.

## Metadata already prepared for FOOPS!

Present in the ontology header: title, description, creation and modification dates,
licence, preferred prefix and namespace, version IRI and version info, status, source
repository.

Still missing and known to affect FOOPS! checks: creators and publisher (placeholders), a
citation, a DOI, registration in a vocabulary registry such as LOV, and the published,
content-negotiated IRI.
