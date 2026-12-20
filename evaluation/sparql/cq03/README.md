# CQ-03

> Which teaching spaces or sessions received negative thermal feedback, and did students predominantly prefer warmer or cooler conditions?

## How the question is read

Negative feedback is defined operationally as feedback whose acceptability response is *unacceptable*. For every session with at least one negative feedback the query reports the space, the number of negative feedback events, how many of those preferred warmer and cooler conditions, and which preference predominated.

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
python scripts/run_sparql_tests.py --only cq03
```

`expected-results.csv` is a regression baseline: it was recorded from the query output
after the output had been checked by hand against the illustrative data.
