# TSOMO 0.1.0 — release notes (draft)

> **Not released.** This is the draft of the notes for release candidate 0.1.0. No tag
> exists, nothing is published, and the frozen files listed below are not in this
> directory yet. The working version is `0.1.0-dev`.

## What 0.1.0 will contain

- The first version of the Teaching Space Occupant Management Ontology
  (`https://w3id.org/tsomo`), built around `tsomo:TeachingSession`.
- SHACL shapes for TSOMO instance data.
- Ten competency questions with SPARQL queries.
- Human-readable documentation and a WebVOWL visualisation.

See [CHANGELOG.md](../../CHANGELOG.md) for the full list.

## Frozen files (to be created by `python scripts/check_release.py --freeze`)

| File | Status |
|---|---|
| `tsomo.ttl` | pending |
| `tsomo.rdf` | pending |
| `tsomo.jsonld` | pending |
| `tsomo.nt` | pending |
| `tsomo.owl` | pending |
| `tsomo-shapes.ttl` | pending |
| `docs/` (documentation snapshot) | pending |

## Release procedure

1. Complete [PROJECT_METADATA_TEMPLATE.md](../../PROJECT_METADATA_TEMPLATE.md) and replace
   every placeholder it lists.
2. Set `owl:versionInfo` to `0.1.0` in `ontology/tsomo.ttl` and in
   `shapes/tsomo-shapes.ttl`, and update `pyproject.toml`, `CITATION.cff`,
   `README.md`, `docs/widoco/config.properties` and `CHANGELOG.md` to match.
3. Run `python scripts/convert_serialisations.py` and `python scripts/build_docs.py`.
4. Run all checks (see the README). Every check must pass.
5. Run `python scripts/check_release.py --freeze`. It applies the release gate and, only
   if the gate passes, copies the frozen files into this directory.
6. Obtain the project owner's approval.
7. Only then create the tag `v0.1.0`.

## Known limitations at this version

Listed in the "Limitations" section of the documentation and in
`docs/widoco/limitations.md`.
