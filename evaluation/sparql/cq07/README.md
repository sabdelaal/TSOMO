# CQ-07

> How did thermal conditions and reported student experience vary across observed occupancy levels?

## How the question is read

Each session is given an occupancy level from the ratio of its observed occupancy count to the seating capacity of its space. The thresholds used here (below 0.50 low, below 0.85 medium, otherwise high) are illustrative and are set in the query. For each level the query reports the number of sessions, the mean occupancy ratio, the mean air temperature, the mean PMV, the number of feedback events and the percentage that were *unacceptable*.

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
python scripts/run_sparql_tests.py --only cq07
```

`expected-results.csv` is a regression baseline: it was recorded from the query output
after the output had been checked by hand against the illustrative data.
