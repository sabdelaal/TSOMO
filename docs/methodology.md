# TSOMO development method

This document describes what was actually done to produce TSOMO 0.1.0-dev. It names no
formal ontology-engineering methodology, because none has been specified by the project
owner (item 4.5 of [PROJECT_METADATA_TEMPLATE.md](../PROJECT_METADATA_TEMPLATE.md)).

## 1. Requirements

- The purpose, scope and exclusions were given by the project owner and are recorded in
  the ontology header and in the documentation.
- Ten competency questions were given by the project owner and are recorded verbatim in
  [competency-questions.md](../competency-questions/competency-questions.md). Their
  evidence base (literature, stakeholders) is not recorded here.
- The central design requirement is that the teaching session, not the room, carries the
  context of every observation, assessment and feedback.

## 2. Reuse

A standards-first strategy was applied.

1. For each required concept, candidate terms were looked up in BOT, SOSA/SSN, OWL-Time,
   PROV-O, QUDT, the Occupant Feedback Ontology, Dublin Core Terms, VANN and MOD.
2. Each ontology was downloaded from its namespace IRI on 2026-12-20 and parsed. A
   candidate term was accepted only if it was present in that file. Its definition, domain
   and range were read from the file, not recalled.
3. Classroom, timetable and educational vocabularies were probed for resolvability
   (RealEstateCore, Brick, SAREF4BLDG, schema.org, AIISO, TEACH, VIVO, CCSO, xAPI, LRMI).
   None was adopted; the reasons are in the reuse matrix.
4. Terms are reused selectively in a flat file (MIREOT style): no `owl:imports`, original
   IRIs kept, no TSOMO copies of external terms, and no domain, range or cardinality axiom
   added to an external term.

The outcome, including terms that do not exist (for example a QUDT unit for met) and
terms that could not be verified, is in
[ontology-reuse-matrix.md](ontology-reuse-matrix.md).

The OCCO repository was used as a reference for repository structure and procedure only.
No OCCO text, class, evaluation result or generated documentation was copied, and OCCO's
`.htaccess` was not used.

## 3. Modelling decisions

| Decision | Reason |
|---|---|
| `tsomo:TeachingSession` is a `prov:Activity` with a time interval, not a `time:Interval` | A session has a time; it is not a time. |
| `tsomo:ThermalFeedback` is an act (`ofo:Feedback`, `prov:Activity`); each answer is a `tsomo:FeedbackResponse` entity | OFO defines feedback as an act. PROV-O makes activities and entities disjoint, so `prov:wasAttributedTo` cannot link feedback to a student; `ofo:isFeedbackOf` does. |
| `tsomo:ThermalAssessment` is a `prov:Activity`; PMV and PPD are generated entities | The inputs and outputs of the calculation stay explicit. |
| Observations are linked to assessments with a sub-property of `prov:wasInformedBy` | The SOSA–PROV alignment maps `sosa:Observation` to `prov:Activity`, so `prov:used` does not apply. |
| The feature of interest of an observation is the teaching space; `tsomo:hasObservation` adds the session | Physically the room is observed; the session supplies context. |
| Observable properties are named individuals of `sosa:ObservableProperty`, linked to QUDT quantity kinds | One uniform pattern; see the reuse matrix. |
| A student group is not a `prov:Collection` | `prov:hadMember` would classify students as entities. |
| One property, `tsomo:hasSourceRecord`, traces every resource | `prov:wasDerivedFrom` cannot have an activity as its subject. |
| Rating scales are configurable; the shipped scales are examples | Feedback systems differ. |
| Compliance with a criterion is asserted, not inferred | Thresholds depend on a standard that has not been named. |
| No cardinality axioms in OWL; requirements are in SHACL | Data validation is a closed-world task. |

## 4. Checks

| Check | Tool | Script |
|---|---|---|
| RDF and SPARQL syntax, namespaces, labels and definitions, forbidden terminology | rdflib | `scripts/validate_rdf.py` |
| Equivalence of generated serialisations | rdflib graph isomorphism; ROBOT round trip for OWL/XML | `scripts/convert_serialisations.py --check` |
| Instance-data constraints | pySHACL | `scripts/validate_shacl.py` |
| Competency questions | rdflib SPARQL 1.1 | `scripts/run_sparql_tests.py` |
| OWL 2 DL profile and logical consistency | ROBOT with HermiT | `scripts/run_hermit.py` |
| Versions, links, placeholders, release contents | — | `scripts/check_release.py` |
| Negative tests for the shapes; redirect-rule simulation | pytest | `tests/test_repository.py` |

Results are recorded under [evaluation/](../evaluation/README.md) only for tools that were
actually run.

## 5. What has not been done

- No review by domain experts.
- No evaluation on data generated from real source records. The instance data used so far
  are a hand-authored illustrative example.
- No OOPS! or FOOPS! assessment.
- No registration of the w3id.org namespace and no publication.

## 6. Use of an AI assistant

The ontology, shapes, queries, scripts, documentation and the illustrative dataset in this
repository were drafted with an AI coding assistant (Claude) under the direction of the
project owner. External term definitions were taken from the downloaded source files.
The evaluated instance data must not be produced this way: they are to be generated by
TSOMO-KGG from CSV or JSON source records.
