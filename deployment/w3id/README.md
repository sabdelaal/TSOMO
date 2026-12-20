# /tsomo/

> These files are prepared for a pull request to
> [perma-id/w3id.org](https://github.com/perma-id/w3id.org), where they go in `ids/tsomo/`.
> The text below the line is the README submitted there. Registration status is recorded
> at the end of this file.

---

# /tsomo/

Persistent identifier for the **Teaching Space Occupant Management Ontology (TSOMO)**, an
OWL ontology for occupant-centric management of higher-education teaching spaces.

- Ontology IRI: `https://w3id.org/tsomo`
- Term namespace: `https://w3id.org/tsomo#`
- Preferred prefix: `tsomo`
- Redirect target: `https://sabdelaal.github.io/TSOMO/` (GitHub Pages)
- Documentation: `https://sabdelaal.github.io/TSOMO/docs/index.html`
- Source repository: `https://github.com/sabdelaal/TSOMO`

## Redirects

All redirects use HTTP 303.

| Request | `Accept` header | Redirects to |
|---|---|---|
| `/tsomo` | `text/turtle` | `ontology/tsomo.ttl` |
| `/tsomo` | `application/ld+json` | `ontology/tsomo.jsonld` |
| `/tsomo` | `application/rdf+xml` | `ontology/tsomo.rdf` |
| `/tsomo` | `application/n-triples` | `ontology/tsomo.nt` |
| `/tsomo` | anything else, `*/*`, or none | `docs/index.html` |
| `/tsomo/tsomo.ttl` (also `.rdf`, `.jsonld`, `.nt`, `.owl`) | any | `ontology/tsomo.<ext>` |
| `/tsomo/shapes` | any | `shapes/tsomo-shapes.ttl` |

## Contacts

- Safwan Abdel Aal (Ulster University), GitHub: [@sabdelaal](https://github.com/sabdelaal)

---

## Before submitting (checklist for the project owner)

Following <https://docs.w3id.org/guides/create-an-id> and
<https://docs.w3id.org/guides/content-negotiation>:

- [ ] The project owner has approved the submission.
- [ ] GitHub Pages is enabled and every redirect target above is live over HTTPS.
      Reviewers check this.
- [ ] GitHub Pages serves `.ttl` as `text/turtle`, `.jsonld` as `application/ld+json`,
      `.rdf` as `application/rdf+xml` and `.nt` as `application/n-triples`.
- [x] Versioned rules are left out until `releases/0.1.0/` is published.
- [x] The contact section names a maintainer with a GitHub username.
- [ ] No directory `ids/tsomo/` or case variant (`ids/TSOMO/`) exists in perma-id/w3id.org.
- [ ] Only `ids/tsomo/.htaccess` and `ids/tsomo/README.md` are added; no other file in
      that repository is touched.
- [ ] One squashed commit, with a message such as
      `tsomo: add redirect for TSOMO ontology namespace`.
- [ ] The repository's own checker passes:
      `(cd tools/check && npm ci)` then `node tools/check/bin/w3id-check.js`.

After the pull request is merged, test all five cases:

```
curl -sI -H 'Accept: text/turtle'          https://w3id.org/tsomo
curl -sI -H 'Accept: application/ld+json'  https://w3id.org/tsomo
curl -sI -H 'Accept: text/html'            https://w3id.org/tsomo
curl -sI -H 'Accept: */*'                  https://w3id.org/tsomo
curl -sI                                   https://w3id.org/tsomo
```

## What this draft deliberately does not contain

No `Options` directive, no `RewriteBase`, no `AddType`, no `User-Agent` matching, no 406
fallback, no 301 redirect, and no `raw.githubusercontent.com` target. The file
`tests/test_repository.py` checks these points and simulates the rules for the five
`Accept` cases above.
