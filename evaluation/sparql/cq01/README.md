# CQ-01

> How was the thermal quality of a specified teaching space perceived by students during a defined period?

## How the question is read

The teaching space and the period are parameters, set in the `VALUES` clause (here Room A, 2 March 2026 UTC). The query counts the feedback responses given about sessions held in that space whose response time falls in the period, by kind of response and by scale point.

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
python scripts/run_sparql_tests.py --only cq01
```

`expected-results.csv` is a regression baseline: it was recorded from the query output
after the output had been checked by hand against the illustrative data.
