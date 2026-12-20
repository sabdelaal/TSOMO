# SHACL validation

- Shapes: `shapes/tsomo-shapes.ttl`
- Data: `ontology/tsomo.ttl` merged with `examples/illustrative-teaching-session.ttl`
- Tool: pySHACL, no inference, SHACL-SPARQL constraints enabled

Run:

```
python scripts/validate_shacl.py --report evaluation/shacl/shacl-report.txt
```

`shacl-report.txt` is the unedited pySHACL report of the last run. Violations fail the
check. Warnings are listed and do not fail it.

Last recorded run (2026-12-20, pySHACL 0.40.2): 0 violations, 4 warnings. The four
warnings are the illustrative criteria, which cite no standard because their limits are
invented.

The shapes are also tested negatively: `tests/test_repository.py` breaks the example in
defined ways (for example a session with two spaces, a response whose scale point belongs
to another scale, an assessment without a PMV result) and requires each break to be
reported as a violation.

To validate other data: `python scripts/validate_shacl.py path/to/data.ttl`.
