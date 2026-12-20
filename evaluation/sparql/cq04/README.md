# CQ-04

> What proportion of environmental observations and thermal assessments met the applicable comfort criteria during each teaching session?

## How the question is read

For each session the query counts the observations for which compliance with a criterion is asserted (`tsomo:compliesWith` or `tsomo:doesNotComplyWith`) and the share that comply, and does the same for the thermal-comfort indicators produced by the session's thermal assessments. Observations with no asserted compliance are not counted. An assessment is represented by its indicators, so the assessment proportion is the share of evaluated PMV and PPD results that comply.

## Files

| File | Content |
|------|---------|
| [query.rq](query.rq) | SPARQL 1.1 query |
| [expected-results.csv](expected-results.csv) | Expected result for the illustrative dataset |
| [patterns.md](patterns.md) | Ontology patterns the query depends on |

## Dataset

The query is run over `ontology/tsomo.ttl` merged with
`examples/illustrative-teaching-session.ttl`. That example is hand-authored, its values
are invented, and it exists only to check that the ontology pattern can answer the
question. It is **not** a research result. The evaluated ABox will be generated later by
TSOMO-KGG from CSV or JSON source records and placed in this directory.

## How to run

```
python scripts/run_sparql_tests.py --only cq04
```

`expected-results.csv` is a regression baseline: it was recorded from the query output
after the output had been checked by hand against the illustrative data.
