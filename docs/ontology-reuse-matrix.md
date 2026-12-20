# TSOMO ontology reuse matrix

This matrix records, for every concept TSOMO requires, which external term was considered,
what the source ontology says about it, and what was decided.

- **Date checked:** every row was checked on **2026-12-20** against the RDF served by the
  namespace IRI on that date, unless the row says otherwise.
- **Source definitions** are quoted exactly from the source file (`rdfs:comment`,
  `skos:definition`, `prov:definition` or `dcterms:description`).
- **Alignment methods:** *subclass* (`rdfs:subClassOf`), *sub-property*
  (`rdfs:subPropertyOf`), *direct reuse* (the external term is used as it is),
  *instance link* (a TSOMO individual points to an external individual), *none*.
- **Reuse pattern:** selective, MIREOT-style flat file. TSOMO has no `owl:imports`. Each
  reused term keeps its IRI and is declared in `ontology/tsomo.ttl` with its type, its
  source label and `rdfs:isDefinedBy`. A domain, range, sub-property or disjointness axiom
  is shown on an external term only where the source ontology states it; none has been added.

## 1. Sources inspected

| Ontology | IRI requested | Resolved to | Version found | Result |
|---|---|---|---|---|
| BOT | `https://w3id.org/bot` | `https://w3c-lbd-cg.github.io/bot/bot.ttl` | 0.3.2 | Turtle, 957 triples |
| SOSA | `http://www.w3.org/ns/sosa/` | `https://www.w3.org/ns/sosa/` | none stated | Turtle, 345 triples |
| SSN | `http://www.w3.org/ns/ssn/` | `https://www.w3.org/ns/ssn/` | none stated | Turtle, 520 triples |
| SOSA–PROV alignment | `http://www.w3.org/ns/sosa/prov/` | `https://www.w3.org/ns/sosa/prov/` | none stated | Turtle |
| OWL-Time | `http://www.w3.org/2006/time` | `https://www.w3.org/2006/time` | versionIRI `time#2016` | Turtle, 1296 triples |
| PROV-O | `http://www.w3.org/ns/prov-o` | `https://www.w3.org/ns/prov-o` | Recommendation 2013-04-30 | Turtle, 1146 triples |
| QUDT schema | `http://qudt.org/schema/qudt/` | `https://qudt.org/schema/qudt/` | none stated in file | Turtle, 2150 triples |
| QUDT units | `http://qudt.org/vocab/unit/` | `https://qudt.org/vocab/unit/` | none stated in file | Turtle, 86 859 triples |
| QUDT quantity kinds | `http://qudt.org/vocab/quantitykind/` | `https://qudt.org/vocab/quantitykind/` | none stated in file | Turtle, 30 772 triples |
| Occupant Feedback Ontology (OFO) | `https://w3id.org/ofo` | `https://alexdonkers.github.io/ofo/ofo.ttl` | 1.0 | Turtle, 315 triples |
| Dublin Core Terms | `http://purl.org/dc/terms/` | `https://www.dublincore.org/specifications/dublin-core/dcmi-terms/dublin_core_terms.ttl` | — | Turtle |
| VANN | `http://purl.org/vocab/vann/` | `https://vocab.org/vann/` (RDF at `vann-vocab-20100607.rdf`) | 2010-06-07 | RDF/XML |
| MOD | `https://w3id.org/mod` | `https://raw.githubusercontent.com/FAIR-IMPACT/MOD/main/versions/3.4/mod-v3.4.ttl` | 3.4.0 | Turtle |

## 2. Teaching Space module

| Required TSOMO meaning | Candidate | Candidate term IRI | Exact source definition | Decision | Reason | Alignment |
|---|---|---|---|---|---|---|
| A room in a university building where timetabled teaching happens | BOT | `https://w3id.org/bot#Space` | "A part of the physical world or a virtual world whose 3D spatial extent is bounded actually or theoretically, and provides for certain functions within the zone it is contained in." | **Reuse** | A teaching space is a bounded space with a function. BOT is the standard link to BIM-derived topology. | subclass: `tsomo:TeachingSpace ⊑ bot:Space` |
| Same | RealEstateCore | `https://w3id.org/rec#Classroom` | (no `rdfs:comment` in REC 4.0; only `rdfs:subClassOf rec:EducationalRoom`) | **Not adopted; unresolved** | The term resolves and is documented, but carries no textual definition, so a match with TSOMO's meaning cannot be verified. REC also imports Brick and DASH. | none |
| Same | Brick | `https://brickschema.org/schema/Brick#Space`, `#Room` | Space: same text as `bot:Space`. Room: "Base class for all more specific room types." | **Reject** | Both are marked `owl:deprecated true` in the file served. Brick has no classroom class. | none |
| Same | SAREF4BLDG | `https://saref.etsi.org/saref4bldg/BuildingSpace` | "An entity used to define the physical spaces of the building. A building space contains devices or building objects." | **Reject** | Device-oriented; BOT is preferred for BIM topology and was requested. | none |
| Same | schema.org | `https://schema.org/Room` | "A room is a distinguishable space within a structure, usually separated from other spaces by interior walls …" | **Reject** | Subclass of `schema:Accommodation`; wrong context. | none |
| BIM identifier of a space | — | — | — | **Define** `tsomo:bimIdentifier` | `dcterms:identifier` ("An unambiguous reference to the resource within a given context.") would fit, but a space may carry several identifiers and the BIM one must be distinguishable. | none |
| Seating capacity | — | — | — | **Define** `tsomo:seatingCapacity` | No verified term in the reused ontologies. Needed to relate occupancy counts to room size. | none |
| Observation of an environmental condition or of occupancy | SOSA | `http://www.w3.org/ns/sosa/Observation` | "Act of carrying out an (Observation) Procedure to estimate or calculate a value of a property of a FeatureOfInterest. Links to a Sensor to describe what made the Observation and how; links to an ObservableProperty to describe what the result is an estimate of, and to a FeatureOfInterest to detail what that property was associated with." | **Reuse** | Exact match. | direct reuse |
| What is observed | SOSA | `http://www.w3.org/ns/sosa/ObservableProperty` | "An observable quality (property, characteristic) of a FeatureOfInterest." | **Reuse** | Exact match. | TSOMO individuals typed with it |
| Observation → thing observed | SOSA | `http://www.w3.org/ns/sosa/hasFeatureOfInterest` | "A relation between an Observation and the entity whose quality was observed, or between an Actuation and the entity whose property was modified, or between an act of Sampling and the entity that was sampled." | **Reuse** | The feature of interest is the teaching space. | direct reuse |
| Observation → property | SOSA | `http://www.w3.org/ns/sosa/observedProperty` | "Relation linking an Observation to the property that was observed. The ObservableProperty should be a property of the FeatureOfInterest (linked by hasFeatureOfInterest) of this Observation." | **Reuse** | Exact match. | direct reuse |
| Observation → result | SOSA | `http://www.w3.org/ns/sosa/hasResult` | "Relation linking an Observation or Actuation or act of Sampling and a Result or Sample." | **Reuse** | The result node is a `qudt:QuantityValue`. | direct reuse |
| Observation time | SOSA | `http://www.w3.org/ns/sosa/resultTime` | "The result time is the instant of time when the Observation, Actuation or Sampling activity was completed." | **Reuse** | Range `xsd:dateTime` in the source. | direct reuse |
| Time the result applies to | SOSA | `http://www.w3.org/ns/sosa/phenomenonTime` | "The time that the Result of an Observation, Actuation or Sampling applies to the FeatureOfInterest. Not necessarily the same as the resultTime. May be an Interval or an Instant, or some other compound TemporalEntity." | **Reuse (optional)** | Available for interval averages; not required by the shapes. | direct reuse |
| Sensor | SOSA | `http://www.w3.org/ns/sosa/Sensor`, `http://www.w3.org/ns/sosa/madeBySensor` | Sensor: "Device, agent (including humans), or software (simulation) involved in, or implementing, a Procedure. …" madeBySensor: "Relation between an Observation and the Sensor which made the Observation." | **Reuse** | Exact match. Includes human head counts. | direct reuse |
| Grouping of observations | SOSA | `http://www.w3.org/ns/sosa/ObservationCollection` | not present in the file served at the SOSA namespace; it is defined in the separate `ssn/ext` file | **Not used** | Not part of core SOSA as served. The session already groups observations. | none |
| SSN cardinality axioms on observations | SSN | `http://www.w3.org/ns/ssn/` | e.g. exactly one `sosa:madeBySensor` and one `ssn:wasOriginatedBy` per observation | **Not copied** | These axioms are in SSN, not SOSA. TSOMO expresses its own requirements in SHACL. | none |
| Session → observation | — | — | — | **Define** `tsomo:hasObservation` | No SOSA term links an observation to the activity during which it was made. `sosa:hasFeatureOfInterest` must keep pointing to the space. | none |
| Numeric result | QUDT | `http://qudt.org/schema/qudt/QuantityValue` | "A *Quantity Value*" — the `dcterms:description` in the served schema ends there; the definition text is incomplete in the source (HTML markup removed) | **Reuse** | The source gives no usable definition text. Reuse rests on the label, on the QUDT class hierarchy and on established use of the class for a number with a unit. | direct reuse |
| Numeric value | QUDT | `http://qudt.org/schema/qudt/numericValue` | label "numeric value"; no definition text; declared `owl:AnnotationProperty` with no domain or range | **Reuse as declared** | Declared in TSOMO exactly as in the source (annotation property). OCCO's `rdfs:range xsd:double` for this property is not in the source and is not copied. | direct reuse |
| Unit of a value | QUDT | `http://qudt.org/schema/qudt/hasUnit` | "This property relates a factor unit to its unit or system of units with a unit of measure that is either: a) defined by the system, b) accepted for use by the system and is convertible to a unit of equivalent dimension that is defined by the system, c) a reference to the unit of measure of a quantity (variable or constant) of interest. …" | **Reuse** | Case (c). Range `qudt:Unit`, no domain. | direct reuse |
| Unit of a value | QUDT | `http://qudt.org/schema/qudt/unit` | does not exist in the schema served | **Reject** | Superseded by `qudt:hasUnit`. | none |
| Property → quantity kind | QUDT | `http://qudt.org/schema/qudt/hasQuantityKind` | label "has quantity kind"; range `qudt:QuantityKind`; no domain | **Reuse** | Links each TSOMO observable property to a QUDT quantity kind. | direct reuse |

### Observable properties: modelling decision

The five properties could be modelled as (a) named individuals of
`sosa:ObservableProperty`, (b) OWL classes, or (c) direct use of a QUDT quantity kind as
the observed property.

**Decision: (a) for all five, each with an instance link to a QUDT quantity kind where an
authoritative one exists.** One pattern is used throughout.

- (b) was rejected: classes would require one property instance per room and per
  property, which adds individuals that no competency question needs.
- (c) was rejected: QUDT has no quantity kind for air temperature as such, none for mean
  radiant temperature and none specific to occupancy, so three of the five would need a
  different pattern, and the patterns would be mixed.
- (a) keeps `sosa:observedProperty` values uniform, lets queries filter by one IRI, and
  still gives QUDT-aware tools the quantity kind.

| Required TSOMO meaning | Candidate term IRI | Exact source definition | Decision | Alignment |
|---|---|---|---|---|
| Air temperature | `http://qudt.org/vocab/quantitykind/AirTemperature` | does not exist | — | — |
| Air temperature | `http://qudt.org/vocab/quantitykind/DryBulbTemperature` | "The temperature of air measured by a thermometer freely exposed to the air, but shielded from radiation." | **Reuse** as the quantity kind of `tsomo:AirTemperature` | instance link |
| Relative humidity | `http://qudt.org/vocab/quantitykind/RelativeHumidity` | "*Relative Humidity* is the ratio of the partial pressure of water vapour in an air-water mixture to the saturated vapour pressure of water at a prescribed temperature. …" (LaTeX markup removed) | **Reuse** as the quantity kind of `tsomo:RelativeHumidity` | instance link |
| Air speed | `http://qudt.org/vocab/quantitykind/Speed` | "Speed is the magnitude of velocity." | **Reuse** as the quantity kind of `tsomo:AirSpeed` | instance link |
| Air speed | `http://qudt.org/vocab/quantitykind/Velocity` | "In kinematics, velocity is the speed of an object and a specification of its direction of motion. …" | **Reject** | Thermal-comfort air speed has no direction. |
| Mean radiant temperature | `http://qudt.org/vocab/quantitykind/MeanRadiantTemperature` | does not exist | — | — |
| Mean radiant temperature | `http://qudt.org/vocab/quantitykind/Temperature` | "Temperature is a physical property of matter that quantitatively expresses the common notions of hot and cold. …" | **Reuse** as the broader quantity kind of `tsomo:MeanRadiantTemperature` | instance link (broader kind; noted on the term) |
| Occupancy count | `http://qudt.org/vocab/quantitykind/Count` | "Count, also called the number of entities, is the number of individually identified objects or events, such as the inhabitants of a country, the turns in a coil or the molecules in a sample. It is a quantity of dimension one. Its values are integers, although statistics computed from counts need not be." | **Reuse** as the quantity kind of `tsomo:OccupancyCount` | instance link |
| Occupancy count | `http://qudt.org/vocab/quantitykind/Population` | "Population typically refers to the number of people in a single area, whether it be a city or town, region, country, continent, or the world, but can also represent the number of any kind of entity." | **Not used** | Geographic sense; `Count` is the safer match. |
| Occupancy count | `https://brickschema.org/schema/Brick#Occupancy_Count` | "Number of people in an area" | **Not used** | Matches, but would add a dependency on Brick for one term. Candidate for a future `skos:closeMatch`. |

### Units

| Quantity | Unit IRI | Verified | Source description |
|---|---|---|---|
| Air temperature, mean radiant temperature | `http://qudt.org/vocab/unit/DEG_C` | yes | label "Degree Celsius"; lists `quantitykind:DryBulbTemperature` and `quantitykind:Temperature` |
| Relative humidity | `http://qudt.org/vocab/unit/PERCENT_RH` | yes | "Percent relative humidity is the ratio of the partial pressure of water vapor to the equilibrium vapor pressure of water at a given temperature, expressed as a percentage." |
| Air speed | `http://qudt.org/vocab/unit/M-PER-SEC` | yes | label "Metre per Second"; lists `quantitykind:Speed` |
| Occupancy count | `http://qudt.org/vocab/unit/NUM` | yes | "\"Number\" is a unit for 'Dimensionless' …"; lists `quantitykind:Count` |
| Clothing insulation | `http://qudt.org/vocab/unit/CLO` | yes | "A C.G.S System unit for *Thermal Insulance* expressed as \"clo\"." |
| Metabolic rate | `http://qudt.org/vocab/unit/MET` | **does not exist** | No unit with label "met" or mentioning metabolism was found in the unit vocabulary. |
| PMV | `http://qudt.org/vocab/unit/UNITLESS` | yes | "An explicit unit to say something has no units." |
| PPD | `http://qudt.org/vocab/unit/PERCENT` | yes | "\"Percent\" is a unit for 'Dimensionless Ratio' expressed as %." |

## 3. Student module

| Required TSOMO meaning | Candidate | Candidate term IRI | Exact source definition | Decision | Reason | Alignment |
|---|---|---|---|---|---|---|
| A student, possibly pseudonymised | PROV-O | `http://www.w3.org/ns/prov#Person` | "Person agents are people." | **Reuse** | A student is a person who bears responsibility for feedback. | subclass |
| Same | OFO | `https://w3id.org/ofo#Person` | "A member of the human race." | **Reuse** | Semantically valid, and required so that `ofo:isFeedbackOf` (range `ofo:Person`) can be used. | subclass |
| Student group | PROV-O | `http://www.w3.org/ns/prov#Collection` | "A collection is an entity that provides a structure to some constituents, which are themselves entities. These constituents are said to be member of the collections." | **Reject** | `prov:hadMember` has range `prov:Entity`; using it would classify every student as an entity as well as an agent. | none |
| Student group | AIISO | `http://purl.org/vocab/aiiso/schema#` (terms listed: Programme, Module, Course, …) | — | **Not adopted** | Resolves (HTML). Describes organisational structure; has no cohort or teaching-group class. | none |
| Group → member | — | — | — | **Define** `tsomo:StudentGroup`, `tsomo:hasStudent` | See above. | none |
| Pseudonymous identifier | — | — | — | **Define** `tsomo:pseudonymousIdentifier` | Makes the privacy-preserving identifier explicit. | none |
| Clothing insulation, metabolic rate as values | QUDT | `http://qudt.org/schema/qudt/QuantityValue` | as above | **Reuse** | A personal thermal parameter is a value with a unit. | subclass: `tsomo:PersonalThermalParameter ⊑ qudt:QuantityValue`, `prov:Entity` |
| Clothing insulation quantity kind | QUDT | `http://qudt.org/vocab/quantitykind/ThermalInsulance` | "*Thermal Insulance* is the reduction of heat transfer (the transfer of thermal energy between objects of differing temperature) between objects in thermal contact or in range of radiative influence. In building technology, this quantity is often called *Thermal Resistance*, with the symbol R." | **Verified; declared, not yet linked** | Declared in the flat file as the kind of `unit:CLO`. | none |
| Metabolic rate quantity kind | QUDT | `http://qudt.org/vocab/quantitykind/MetabolicRate` | does not exist | **Define** class `tsomo:MetabolicRate` and unit `tsomo:MET` | See unresolved decision U-2. | none |

## 4. Teaching Activity module

| Required TSOMO meaning | Candidate | Candidate term IRI | Exact source definition | Decision | Reason | Alignment |
|---|---|---|---|---|---|---|
| One timetabled occurrence of teaching | PROV-O | `http://www.w3.org/ns/prov#Activity` | "An activity is something that occurs over a period of time and acts upon or with entities; it may include consuming, processing, transforming, modifying, relocating, using, or generating entities." | **Reuse** | A session occurs over a period and involves spaces, people and records. | subclass: `tsomo:TeachingSession ⊑ prov:Activity` |
| Same | OWL-Time | `http://www.w3.org/2006/time#Interval` | "A temporal entity with an extent or duration" | **Reject as superclass** | A session has an interval; it is not one. | none |
| Same | schema.org | `https://schema.org/CourseInstance` | "An instance of a [[Course]] which is distinct from other instances because it is offered at a different time or location or through different media or modes of study or to a specific section of students." | **Not adopted** | A course instance is a whole offering (for example a semester run), not one timetabled meeting. | none |
| Same | schema.org | `https://schema.org/EducationEvent` | "Event type: Education event." | **Not adopted** | Too thin to verify a match; adds schema.org for one class. Candidate for a future `skos:closeMatch`. | none |
| Same | TEACH | `http://linkedscience.org/teach/ns#` | could not be retrieved | **Unresolved** | The namespace returned an anti-bot challenge page to an automated client, so the vocabulary could not be inspected. Not adopted. | none |
| Same | VIVO | `http://vivoweb.org/ontology/core` | could not be retrieved (HTTP 403) | **Unresolved** | Not adopted. | none |
| Same | CCSO | `https://w3id.org/ccso/ccso` | could not be retrieved (HTTP 404) | **Reject** | Does not resolve. | none |
| Kind of teaching activity | xAPI | `https://w3id.org/xapi/ontology#ActivityType` | (not examined in detail) | **Not adopted** | xAPI activities are learner-experience statements, a different sense of "activity". | none |
| Kind of teaching activity | — | — | — | **Define** `tsomo:TeachingActivity` | No verified term. Instances stand for kinds (lecture, seminar, …) supplied by the timetable. | none |
| Session → interval | OWL-Time | `http://www.w3.org/2006/time#hasTime` | "Supports the association of a temporal entity (instant or interval) to any thing" | **Reuse** | Exact match; no domain in the source. | direct reuse |
| Interval bounds | OWL-Time | `http://www.w3.org/2006/time#hasBeginning`, `#hasEnd` | "Beginning of a temporal entity" / "End of a temporal entity." | **Reuse** | Exact match. | direct reuse |
| Instant position | OWL-Time | `http://www.w3.org/2006/time#inXSDDateTimeStamp` | "Position of an instant, expressed using xsd:dateTimeStamp" | **Reuse** | Exact match. | direct reuse |
| Instant position | OWL-Time | `http://www.w3.org/2006/time#inXSDDateTime` | "Position of an instant, expressed using xsd:dateTime" | **Reject** | Marked `owl:deprecated true` in the source. | none |
| Session start and end | PROV-O | `http://www.w3.org/ns/prov#startedAtTime`, `#endedAtTime` | "The time at which an activity started. See also prov:endedAtTime." | **Not used** | Valid for a `prov:Activity`, but a second time pattern beside OWL-Time would be redundant. May be added by data publishers. | none |
| Session → space | PROV-O | `http://www.w3.org/ns/prov#atLocation` | "The Location of any resource." (range `prov:Location`) | **Not used** | Would classify every teaching space as a `prov:Location`; a typed TSOMO property is clearer. | none |
| Session → space, activity, group | — | — | — | **Define** `tsomo:occursIn`, `tsomo:hasTeachingActivity`, `tsomo:hasStudentGroup` | No verified external property with these domains and ranges. | none |

## 5. Feedback module

| Required TSOMO meaning | Candidate | Candidate term IRI | Exact source definition | Decision | Reason | Alignment |
|---|---|---|---|---|---|---|
| A student's statement about the thermal environment | OFO | `https://w3id.org/ofo#Feedback` | "An act of producing a statement of opinion on the state of a property." | **Reuse** | Exact match. Note that it is defined as an *act*. | subclass: `tsomo:ThermalFeedback ⊑ ofo:Feedback`, `prov:Activity` |
| Feedback → student | OFO | `https://w3id.org/ofo#isFeedbackOf` | "Relationship between feedback and the person that gave this feedback." (domain `ofo:Feedback`, range `ofo:Person`) | **Reuse** | Exact match. | direct reuse |
| Feedback → student | PROV-O | `http://www.w3.org/ns/prov#wasAttributedTo` | "Attribution is the ascribing of an entity to an agent." (domain `prov:Entity`) | **Reject** | Feedback is an act (`prov:Activity`), and PROV-O states `prov:Activity owl:disjointWith prov:Entity`. | none |
| Feedback → responses | OFO | `https://w3id.org/ofo#hasFeedbackResult` | "Linking feedback to its result." (domain `ofo:Feedback`, range `ofo:Result`) | **Reuse** | Exact match. | direct reuse |
| One answer | OFO | `https://w3id.org/ofo#Result` | "The outcome of an execution." | **Reuse** | A response is the outcome of the feedback act. | subclass: `tsomo:FeedbackResponse ⊑ ofo:Result`, `prov:Entity` |
| Feedback → evaluated property | OFO | `https://w3id.org/ofo#hasEvaluatedProperty` | "Relationship between feedback and the property it evaluates." (range `ofo:Property`) | **Not used in 0.1.0** | `ofo:Property` carries a cardinality restriction and a functional `ofo:isPropertyOf`; OFO does not align it with `sosa:ObservableProperty`. Left for a later version. | none |
| Feedback → session | — | — | — | **Define** `tsomo:aboutSession`, `tsomo:hasThermalFeedback` | `ofo:hasFeatureOfInterest` has range `ofo:FeatureOfInterest`, which would bring OFO's restriction onto sessions. | none |
| Response time | — | — | — | **Define** `tsomo:responseTime` | `sosa:resultTime` is described for observations, actuations and samplings; `prov:endedAtTime` means the end of an activity, which is close but not stated as a submission time. | none |
| Rating scale, scale point | — | — | — | **Define** `tsomo:RatingScale`, `tsomo:ScalePoint` and their properties | No verified term in the reused ontologies. SKOS concept schemes were considered and not adopted in 0.1.0, to keep the numeric code explicit. | none |
| PMV/PPD calculation | PROV-O | `http://www.w3.org/ns/prov#Activity` | as above | **Reuse** | A calculation is an activity that uses inputs and generates results. | subclass: `tsomo:ThermalAssessment ⊑ prov:Activity` |
| Assessment → observation | PROV-O | `http://www.w3.org/ns/prov#used` | "A prov:Entity that was used by this prov:Activity. For example, :baking prov:used :spoon, :egg, :oven ." (range `prov:Entity`) | **Reject for observations** | The SOSA–PROV alignment states `sosa:Observation rdfs:subClassOf prov:Activity`. | none |
| Assessment → observation | PROV-O | `http://www.w3.org/ns/prov#wasInformedBy` | "An activity a2 is dependent on or informed by another activity a1, by way of some unspecified entity that is generated by a1 and used by a2." | **Reuse** | Exact match for "calculation used the result of an observation". | sub-property: `tsomo:usesObservation ⊑ prov:wasInformedBy` |
| Assessment → personal parameter | PROV-O | `http://www.w3.org/ns/prov#used` | as above | **Reuse** | A parameter value is an entity. | sub-property: `tsomo:usesPersonalParameter ⊑ prov:used` |
| Assessment → PMV, PPD | PROV-O | `http://www.w3.org/ns/prov#generated` | no text definition; domain `prov:Activity`, range `prov:Entity`; inverse of `prov:wasGeneratedBy` | **Reuse** | The indicators are generated by the calculation. | sub-property: `tsomo:hasIndicatorResult ⊑ prov:generated` |
| Assessment method | PROV-O | `http://www.w3.org/ns/prov#Plan` | "A plan is an entity that represents a set of actions or steps intended by one or more agents to achieve some goals." | **Reuse** | A calculation method is such a set of steps. The SOSA–PROV alignment maps `sosa:Procedure` to `prov:Plan` in the same way. | subclass: `tsomo:AssessmentMethod ⊑ prov:Plan` |
| Assessment method | SOSA | `http://www.w3.org/ns/sosa/Procedure` | "A workflow, protocol, plan, algorithm, or computational method specifying how to make an Observation, create a Sample, or make a change to the state of the world (via an Actuator). …" | **Not used** | Defined for observations, samplings and actuations; a thermal assessment is none of these in TSOMO. | none |
| PMV, PPD | QUDT | quantity kinds | none found for PMV or PPD | **Define** `tsomo:PredictedMeanVote`, `tsomo:PredictedPercentageDissatisfied` | Results carry `qudt:numericValue` and `qudt:hasUnit`. | subclass of `qudt:QuantityValue`, `prov:Entity` |
| Comfort criterion | Dublin Core | `http://purl.org/dc/terms/Standard` | "A reference point against which other things can be evaluated or compared." | **Not used as superclass** | A criterion is one limit taken from a standard, not the standard. `dcterms:source` ("A related resource from which the described resource is derived.") cites the standard. | none |
| Comfort criterion, compliance | — | — | — | **Define** `tsomo:ThermalComfortCriterion`, `tsomo:hasApplicableCriterion`, `tsomo:compliesWith`, `tsomo:doesNotComplyWith`, `tsomo:lowerLimit`, `tsomo:upperLimit` | No verified term. | none |

## 6. Provenance of source records

| Required TSOMO meaning | Candidate | Candidate term IRI | Exact source definition | Decision | Reason | Alignment |
|---|---|---|---|---|---|---|
| A row or record in a source file | PROV-O | `http://www.w3.org/ns/prov#Entity` | "An entity is a physical, digital, conceptual, or other kind of thing with some fixed aspects; entities may be real or imaginary." | **Reuse** | A record is a digital thing with fixed aspects. | subclass: `tsomo:SourceRecord ⊑ prov:Entity` |
| Generated resource → source record | PROV-O | `http://www.w3.org/ns/prov#wasDerivedFrom` | "A derivation is a transformation of an entity into another, an update of an entity resulting in a new one, or the construction of a new entity based on a pre-existing entity." (domain `prov:Entity`) | **Reject as the single property** | Sessions, observations, feedback and assessments are activities, which cannot be the subject. | none |
| Same | PROV-O | `http://www.w3.org/ns/prov#hadPrimarySource` | no text definition in the source file; sub-property of `prov:wasDerivedFrom`, domain `prov:Entity` | **Reject as the single property** | Same reason. Data publishers may add it for entities. | none |
| Same | PROV-O | `http://www.w3.org/ns/prov#wasInfluencedBy` | "Because prov:wasInfluencedBy is a broad relation, its more specific subproperties (e.g. prov:wasInformedBy, prov:actedOnBehalfOf, prov:wasEndedBy, etc.) should be used when applicable." (domain and range: Activity ∪ Agent ∪ Entity) | **Reuse as super-property** | The only PROV relation that accepts activities and entities as subject. | sub-property: `tsomo:hasSourceRecord ⊑ prov:wasInfluencedBy` |
| Dataset and record identifiers | Dublin Core | `http://purl.org/dc/terms/identifier` | "An unambiguous reference to the resource within a given context." | **Not used** | A source record needs two distinguishable identifiers (dataset and record). | none |
| Same | — | — | — | **Define** `tsomo:sourceDatasetIdentifier`, `tsomo:sourceRecordIdentifier` | See above. | none |

## 7. Ontology metadata

| Requirement | Term IRI | Source definition | Decision |
|---|---|---|---|
| Title, description, dates, creator, publisher, licence | `http://purl.org/dc/terms/title`, `description`, `created`, `modified`, `creator`, `publisher`, `license` | e.g. creator: "An entity responsible for making the resource."; license: "A legal document giving official permission to do something with the resource." | **Reuse**, declared as annotation properties |
| Preferred prefix and namespace | `http://purl.org/vocab/vann/preferredNamespacePrefix`, `preferredNamespaceUri` | present in the VANN RDF | **Reuse** |
| Status | `https://w3id.org/mod#status` | present in MOD 3.4 as `owl:DatatypeProperty`, no comment | **Reuse**, declared as an annotation property so that it can be used in the ontology header under OWL 2 DL |
| Source repository | `https://schema.org/codeRepository` | "Link to the repository where the un-compiled, human readable code and related code is located (SVN, GitHub, CodePlex)." (`schema:domainIncludes schema:SoftwareSourceCode`, a usage hint and not an `rdfs:domain`) | **Reuse**, declared as an annotation property; see U-7 |
| Version | `owl:versionIRI`, `owl:versionInfo` | OWL 2 | **Reuse** |

## 8. Unresolved decisions

| ID | Question | Current handling |
|---|---|---|
| U-1 | Which thermal-comfort standard and edition defines the PMV/PPD method and the criteria? | `tsomo:PMVPPDMethod` names the method without a standard. No criterion instance and no limit value is in the ontology. |
| U-2 | Unit of metabolic rate. QUDT has no met. | `tsomo:MET` is defined as a non-QUDT unit. Its conversion to W/m² is not asserted. |
| U-3 | Numeric codes of the example rating scales. | Defaults (−3…+3; −1, 0, +1; 1, 0) are marked as examples to be checked against the survey instrument. |
| U-4 | `rec:Classroom` has no definition. Should a `skos:closeMatch` be added? | Not aligned. |
| U-5 | TEACH and VIVO could not be retrieved by an automated client. | Not adopted; a manual check in a browser is still open. |
| U-6 | Should feedback also name the evaluated property through `ofo:hasEvaluatedProperty`? | Not used in 0.1.0. |
| U-7 | `schema:codeRepository` is intended by schema.org for software source code. Is it acceptable for an ontology repository, or should another property be used? | Used as an annotation on the ontology header; it adds no axiom. |
| U-8 | Controlled list of teaching-activity kinds and its source. | Left to the timetable data. |
| U-9 | Whether personal thermal parameters are per student, per session or assumed. | The class allows all three; no property links a parameter to a student yet. |
