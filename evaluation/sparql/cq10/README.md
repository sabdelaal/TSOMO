# CQ-10

> Were similar environmental conditions perceived differently across teaching spaces, activities or student groups, and which source records support each comparison?

## How the question is read

Two sessions have similar conditions when their air temperatures differ by at most 0.5 °C and their relative humidities by at most 5 percentage points (illustrative tolerances, set in the query). For each such pair whose mean thermal-sensation codes differ, the query reports the space, activity, student group, air temperature, relative humidity and mean sensation code of both sessions. It returns one row per supporting source record: the records behind the two observations and behind each feedback event of either session.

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
python scripts/run_sparql_tests.py --only cq10
```

`expected-results.csv` is a regression baseline: it was recorded from the query output
after the output had been checked by hand against the illustrative data.
