# CQ-07: ontology patterns required

- Occupancy as a `sosa:Observation` with observed property `tsomo:OccupancyCount`, linked to the session by `tsomo:hasObservation`
- `tsomo:seatingCapacity` of the session's space
- Session → assessment → `tsomo:PredictedMeanVote`
- Per-session feedback subquery, so that joins with observations do not multiply feedback counts
