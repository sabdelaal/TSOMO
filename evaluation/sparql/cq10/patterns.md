# CQ-10: ontology patterns required

- Session → space, activity, student group (`tsomo:hasStudentGroup`)
- Session → observations → `qudt:numericValue`
- Feedback → `tsomo:ThermalSensationResponse` → `tsomo:scalePointCode` (numeric code averaged per session)
- `tsomo:hasSourceRecord` → `tsomo:SourceRecord` → `tsomo:sourceDatasetIdentifier`, `tsomo:sourceRecordIdentifier`
