# CQ-01: ontology patterns required

- `tsomo:ThermalFeedback` → `tsomo:aboutSession` → `tsomo:TeachingSession` → `tsomo:occursIn` → `tsomo:TeachingSpace` (feedback reaches the room only through the session)
- `tsomo:responseTime` on the feedback event for the period filter
- `ofo:hasFeedbackResult` → `tsomo:FeedbackResponse` subclasses → `tsomo:selectedScalePoint` → `tsomo:scalePointCode` and `rdfs:label`
- Subclass labels read from the ontology, so the ontology must be loaded with the data
