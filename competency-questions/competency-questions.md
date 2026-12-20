# TSOMO competency questions

These ten competency questions state what the Teaching Space Occupant Management
Ontology (TSOMO) must be able to answer in version 0.1.0. Each one has a query package
under `evaluation/sparql/`.

## The questions

**CQ-01:**
How was the thermal quality of a specified teaching space perceived by students during a defined period?

**CQ-02:**
What air-temperature and relative-humidity ranges corresponded with acceptable or “no change” student feedback?

**CQ-03:**
Which teaching spaces or sessions received negative thermal feedback, and did students predominantly prefer warmer or cooler conditions?

**CQ-04:**
What proportion of environmental observations and thermal assessments met the applicable comfort criteria during each teaching session?

**CQ-05:**
During which teaching activities were students most and least satisfied with the thermal environment?

**CQ-06:**
What environmental conditions corresponded with acceptable thermal feedback for each type of teaching activity?

**CQ-07:**
How did thermal conditions and reported student experience vary across observed occupancy levels?

**CQ-08:**
Which teaching sessions met the applicable PMV/PPD criteria while also receiving negative thermal feedback?

**CQ-09:**
How was negative thermal feedback distributed across time, teaching space, activity and occupancy level?

**CQ-10:**
Were similar environmental conditions perceived differently across teaching spaces, activities or student groups, and which source records support each comparison?

## Coverage of the conceptual modules

Every question is answered through `tsomo:TeachingSession`; none joins feedback or
observations directly to a room.

| CQ | Teaching Space | Student | Teaching Activity | Feedback | Provenance | Package |
|----|:-:|:-:|:-:|:-:|:-:|---|
| CQ-01 | ✓ |   | ✓ (session) | ✓ |   | [cq01](../evaluation/sparql/cq01/README.md) |
| CQ-02 | ✓ |   | ✓ (session) | ✓ |   | [cq02](../evaluation/sparql/cq02/README.md) |
| CQ-03 | ✓ |   | ✓ (session) | ✓ |   | [cq03](../evaluation/sparql/cq03/README.md) |
| CQ-04 | ✓ |   | ✓ (session) | ✓ (assessment) |   | [cq04](../evaluation/sparql/cq04/README.md) |
| CQ-05 |   |   | ✓ | ✓ |   | [cq05](../evaluation/sparql/cq05/README.md) |
| CQ-06 | ✓ |   | ✓ | ✓ |   | [cq06](../evaluation/sparql/cq06/README.md) |
| CQ-07 | ✓ |   | ✓ (session) | ✓ |   | [cq07](../evaluation/sparql/cq07/README.md) |
| CQ-08 | ✓ |   | ✓ (session) | ✓ (assessment and feedback) |   | [cq08](../evaluation/sparql/cq08/README.md) |
| CQ-09 | ✓ |   | ✓ | ✓ |   | [cq09](../evaluation/sparql/cq09/README.md) |
| CQ-10 | ✓ | ✓ (group) | ✓ | ✓ | ✓ | [cq10](../evaluation/sparql/cq10/README.md) |

## Operational definitions used by the queries

The questions use words that the ontology deliberately does not fix. The query packages
make the following choices. They are stated in each query and can be changed without
changing the ontology.

| Term in the question | Reading in the queries |
|---|---|
| negative thermal feedback | feedback whose acceptability response selects `tsomo:Unacceptable` |
| acceptable feedback | feedback whose acceptability response selects `tsomo:Acceptable` |
| "no change" feedback | feedback whose preference response selects `tsomo:PreferNoChange` |
| satisfied | share of feedback events that are acceptable |
| met the applicable comfort criteria | compliance asserted in the data with `tsomo:compliesWith` / `tsomo:doesNotComplyWith` |
| occupancy level | observed occupancy count ÷ seating capacity: below 0.50 low, below 0.85 medium, otherwise high (illustrative thresholds) |
| similar environmental conditions | air temperature within 0.5 °C and relative humidity within 5 percentage points (illustrative tolerances) |

These readings refer to the example rating scales shipped with TSOMO. A deployment that
uses different scales must adapt the scale points named in the queries.

## Status

The queries have been run only against the hand-authored illustrative dataset
(`examples/illustrative-teaching-session.ttl`). That shows that the ontology pattern can
express each question. It is not an evaluation against research data. See
[the evaluation report](../evaluation/sparql/evaluation-report.md).

The source of these questions (literature, stakeholders, or both) has not been recorded
in this repository; see item 4.5 of
[PROJECT_METADATA_TEMPLATE.md](../PROJECT_METADATA_TEMPLATE.md).
