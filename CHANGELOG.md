# Changelog

All notable changes to the Teaching Space Occupant Management Ontology (TSOMO) are
recorded here. Versions follow [semantic versioning](https://semver.org/).

## [0.1.0] — unreleased (working version 0.1.0-dev)

First version of the ontology and of the repository. Nothing has been released, tagged
or published yet.

### Added

- Ontology `ontology/tsomo.ttl` with ontology IRI `https://w3id.org/tsomo` and term
  namespace `https://w3id.org/tsomo#`.
- Central pattern around `tsomo:TeachingSession`, which links one teaching space, one
  time interval, one teaching activity, student groups, observations, thermal
  assessments and thermal feedback.
- Four conceptual modules (Teaching Space, Student, Teaching Activity, Feedback),
  recorded on each term with `tsomo:conceptualModule`.
- 22 classes, 20 object properties, 10 datatype properties and one annotation property
  in the TSOMO namespace.
- Named individuals: five observable properties (air temperature, relative humidity, air
  speed, mean radiant temperature, occupancy count), the PMV/PPD assessment method, the
  unit `tsomo:MET`, and three example rating scales with twelve scale points.
- Selective reuse of BOT, SOSA, OWL-Time, PROV-O, QUDT and the Occupant Feedback
  Ontology, documented in `docs/ontology-reuse-matrix.md`.
- SHACL shapes `shapes/tsomo-shapes.ttl` for teaching sessions, observations, thermal
  feedback, feedback responses, rating scales, thermal assessments, indicators,
  criteria and source records.
- Ten competency questions with one SPARQL query package each under
  `evaluation/sparql/`.
- A hand-authored illustrative dataset, `examples/illustrative-teaching-session.ttl`.
  It is not a research result.
- Generated serialisations: RDF/XML, JSON-LD, N-Triples and OWL/XML.
- Scripts for RDF validation, serialisation, SHACL validation, SPARQL tests, HermiT
  reasoning, documentation generation and release checks; a test suite; a GitHub
  Actions workflow.
- WIDOCO documentation (`docs/index.html`) and WebVOWL visualisation (`webvowl/`).
- Draft w3id.org redirect configuration in `deployment/w3id/` (not submitted).

### Not yet done

- Authors, publisher, citation and DOI are placeholders.
- No thermal-comfort standard is named and no criterion values are defined.
- OOPS! and FOOPS! assessments have not been run.
- The namespace is not registered at w3id.org and nothing is published on GitHub Pages.
