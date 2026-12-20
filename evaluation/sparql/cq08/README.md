# CQ-08

> Which teaching sessions met the applicable PMV/PPD criteria while also receiving negative thermal feedback?

## How the question is read

A session meets the applicable PMV/PPD criteria when its assessment has at least one indicator that complies with an applicable criterion and no indicator that does not comply. Negative feedback is feedback whose acceptability response is *unacceptable*. The query lists the sessions that satisfy both conditions, with their PMV and PPD values and the count of negative feedback.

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
python scripts/run_sparql_tests.py --only cq08
```

`expected-results.csv` is a regression baseline: it was recorded from the query output
after the output had been checked by hand against the illustrative data.
