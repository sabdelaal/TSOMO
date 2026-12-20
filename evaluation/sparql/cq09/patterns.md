# CQ-09: ontology patterns required

- Session time interval: `time:hasTime` → `time:hasBeginning` → `time:inXSDDateTimeStamp`
- Session → space, activity, occupancy observation
- Feedback → session, acceptability response
- `xsd:dateTimeStamp` values are cast with `xsd:dateTime(STR(...))` before date functions are applied
