# CQ-09

> How was negative thermal feedback distributed across time, teaching space, activity and occupancy level?

## How the question is read

For every session the query reports the date and starting hour (UTC), the space, the activity, the occupancy level (same illustrative thresholds as CQ-07), the number of feedback events and the number that were negative (*unacceptable*). Sessions with no negative feedback are kept, so that the distribution can be read against the total.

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
python scripts/run_sparql_tests.py --only cq09
```

`expected-results.csv` is a regression baseline: it was recorded from the query output
after the output had been checked by hand against the illustrative data.
