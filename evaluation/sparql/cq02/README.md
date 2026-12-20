# CQ-02

> What air-temperature and relative-humidity ranges corresponded with acceptable or “no change” student feedback?

## How the question is read

Two feedback categories are reported separately: feedback whose acceptability response is *acceptable*, and feedback whose preference response is *no change*. For each category the query gives the minimum and maximum air temperature and relative humidity observed in the sessions the feedback was about. Feedback is matched to observations through the session; when a session has several observations of one property, all of them contribute to the range.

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
python scripts/run_sparql_tests.py --only cq02
```

`expected-results.csv` is a regression baseline: it was recorded from the query output
after the output had been checked by hand against the illustrative data.
