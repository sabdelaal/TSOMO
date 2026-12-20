# Examples

## illustrative-teaching-session.ttl

**This file is illustrative. It is not a research result and must not be cited as
evidence.**

- It was written by hand (drafted with an AI coding assistant) to check that the TSOMO
  patterns can be instantiated, validated with SHACL and queried.
- Every value is invented. Nothing was measured.
- The PMV and PPD values were not computed with a comfort model.
- The four criteria are arbitrary limits chosen so that the example contains compliant and
  non-compliant cases. They are not taken from any standard, which is why SHACL validation
  reports four warnings about missing `dcterms:source`.
- File names and row numbers of source records are fictitious.

Scenario: two teaching spaces, two kinds of teaching activity, two student groups, five
pseudonymised students and three teaching sessions. Each session has five observations
(air temperature, relative humidity, air speed, mean radiant temperature, occupancy
count), one PMV/PPD assessment and two or three thermal feedback events with three
responses each.

| Session | Space | Activity | Group | Air temp. (°C) | RH (%) | Occupancy / capacity | PMV | PPD (%) | Feedback (acceptable / total) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Room A | Lecture | 1 | 21.5 | 45 | 48 / 60 | −0.20 | 5.8 | 3 / 3 |
| 2 | Room A | Seminar | 2 | 24.5 | 50 | 20 / 60 | 0.40 | 8.3 | 0 / 2 |
| 3 | Room B | Lecture | 1 | 21.6 | 46 | 28 / 30 | −0.70 | 15.3 | 1 / 3 |

The evaluated ABox will be generated later by TSOMO-KGG from CSV or JSON source records.

Validate the example with:

```
python scripts/validate_shacl.py
```
