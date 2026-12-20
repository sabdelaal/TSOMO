# Teaching Space Occupant Management Ontology (TSOMO)

**Ontology IRI:** `https://w3id.org/tsomo` (not yet registered)

**Namespace:** `https://w3id.org/tsomo#`

**Preferred prefix:** `tsomo`

**Version:** `0.1.0-dev`

**Status:** Ontology Specification Draft. Not released, not published, not validated by experts.

**Licence:** [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for the ontology and documentation. The licence for the scripts is still to be decided.

**Authors:** Safwan Abdel Aal, Ibrahim Motawa (Ulster University)

## What TSOMO is for

TSOMO supports occupant-centric management of higher-education teaching spaces. It
connects BIM-derived teaching spaces, timetabled teaching sessions, teaching activities,
students and student groups, observed occupancy, environmental observations, personal
thermal parameters, the calculated indicators PMV and PPD, and student thermal sensation,
preference and acceptability. Every item can be traced to its source record. The
demonstration domain is student thermal comfort in university teaching spaces.

Automated HVAC control, energy optimisation, control strategies, academic-performance
prediction, causal effects of thermal conditions on learning, a complete digital twin and
AI-agent decision-making are **not** modelled. They are possible future applications.

## Central pattern

Everything is connected through `tsomo:TeachingSession`. Observations keep the teaching
space as their feature of interest, and the session supplies the educational and temporal
context.

```mermaid
flowchart LR
    Session["tsomo:TeachingSession"]
    Space["tsomo:TeachingSpace<br/>(bot:Space)"]
    Interval["time:Interval"]
    Activity["tsomo:TeachingActivity"]
    Group["tsomo:StudentGroup"]
    Student["tsomo:Student"]
    Obs["sosa:Observation"]
    Assess["tsomo:ThermalAssessment"]
    Ind["PMV / PPD<br/>tsomo:ThermalComfortIndicator"]
    Fb["tsomo:ThermalFeedback<br/>(ofo:Feedback)"]
    Resp["tsomo:FeedbackResponse"]
    Scale["tsomo:RatingScale"]
    Src["tsomo:SourceRecord"]

    Session -- occursIn --> Space
    Session -- "time:hasTime" --> Interval
    Session -- hasTeachingActivity --> Activity
    Session -- hasStudentGroup --> Group
    Group -- hasStudent --> Student
    Session -- hasObservation --> Obs
    Obs -- "sosa:hasFeatureOfInterest" --> Space
    Session -- hasThermalAssessment --> Assess
    Assess -- usesObservation --> Obs
    Assess -- hasIndicatorResult --> Ind
    Session -- hasThermalFeedback --> Fb
    Fb -- "ofo:isFeedbackOf" --> Student
    Fb -- "ofo:hasFeedbackResult" --> Resp
    Resp -- usesRatingScale --> Scale
    Session -. hasSourceRecord .-> Src
    Obs -. hasSourceRecord .-> Src
    Fb -. hasSourceRecord .-> Src
    Assess -. hasSourceRecord .-> Src
```

The four conceptual modules (Teaching Space, Student, Teaching Activity, Feedback) are a
way of organising one ontology. They are not separate files.

## Repository contents

| Path | Content |
|---|---|
| [ontology/tsomo.ttl](ontology/tsomo.ttl) | **The only ontology file edited by hand** |
| `ontology/tsomo.rdf`, `.jsonld`, `.nt`, `.owl` | Generated serialisations (RDF/XML, JSON-LD, N-Triples, OWL/XML) |
| [shapes/tsomo-shapes.ttl](shapes/tsomo-shapes.ttl) | SHACL shapes for instance data |
| [competency-questions/competency-questions.md](competency-questions/competency-questions.md) | The ten competency questions |
| [docs/ontology-reuse-matrix.md](docs/ontology-reuse-matrix.md) | Reuse decisions with source definitions |
| [docs/methodology.md](docs/methodology.md) | How the ontology was developed and checked |
| [docs/index.html](docs/index.html) | Generated documentation (WIDOCO) |
| [webvowl/](webvowl/README.md) | Generated WebVOWL visualisation |
| [examples/](examples/README.md) | Hand-authored illustrative dataset (not a research result) |
| [evaluation/](evaluation/README.md) | SPARQL, SHACL, HermiT, OOPS! and FOOPS! evaluation |
| [provenance/](provenance/README.md) | Provenance of the ontology and of the documentation |
| [releases/0.1.0/](releases/0.1.0/README.md) | Reserved for the frozen 0.1.0 files (not frozen yet) |
| [deployment/w3id/](deployment/w3id/README.md) | Draft w3id.org redirect files (not submitted) |
| [diagrams/](diagrams/README.md) | Diagram sources |
| `scripts/`, `tests/` | Validation and build tooling |

## Reused ontologies

BOT, SOSA, OWL-Time, PROV-O, QUDT (schema, units, quantity kinds) and the Occupant
Feedback Ontology, with Dublin Core Terms, VANN and MOD for metadata. Terms are reused
selectively and keep their original IRIs; there is no `owl:imports`.

## Running the checks

```
python -m venv .venv
.venv/Scripts/python -m pip install ".[dev]"      # Windows; use .venv/bin/python elsewhere

python scripts/validate_rdf.py                    # syntax, namespaces, labels, forbidden terms
python scripts/convert_serialisations.py --check  # generated files equal tsomo.ttl
python scripts/validate_shacl.py                  # illustrative example against the shapes
python scripts/run_sparql_tests.py                # ten competency-question queries
python scripts/check_release.py                   # versions, links, placeholders, release folder
python -m pytest                                  # all of the above plus negative SHACL tests
```

After editing `ontology/tsomo.ttl`:

```
python scripts/convert_serialisations.py          # regenerate .rdf, .jsonld, .nt, .owl
python scripts/build_docs.py                      # regenerate docs/index.html and webvowl/
python scripts/run_hermit.py                      # consistency check, writes evaluation/hermit/
```

OWL/XML conversion, HermiT and WIDOCO need Java 11 or later, `tools/robot.jar` and
`tools/widoco.jar`. The `tools/` folder is local and not committed. The scripts also read
`TSOMO_JAVA`, `TSOMO_ROBOT_JAR` and `TSOMO_WIDOCO_JAR`.

## Current evaluation status

| Check | Status |
|---|---|
| RDF and SPARQL syntax | run locally; see [evaluation/](evaluation/README.md) |
| SHACL validation of the illustrative example | run locally |
| Competency-question queries on the illustrative example | run locally |
| HermiT consistency | run locally; [report](evaluation/hermit/hermit-report.md) |
| OOPS! pitfall scan | **not run** |
| FOOPS! FAIR assessment | **not run** (needs the published IRI) |
| Expert validation | **not done** |
| Evaluation on data generated by TSOMO-KGG | **not done** |

## Citation

No citation is available yet. See [CITATION.cff](CITATION.cff) and
[PROJECT_METADATA_TEMPLATE.md](PROJECT_METADATA_TEMPLATE.md).
