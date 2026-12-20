- **Not validated by domain experts.** No expert review of TSOMO has been carried out.
- **Tested only on an illustrative example.** The competency-question queries and SHACL
  shapes have been run against a small hand-authored dataset whose values are invented.
  Evaluation against data generated from real source records is future work.
- **No comfort criteria are defined.** TSOMO provides the class and properties for
  criteria but asserts no limit values and names no standard.
- **The met unit is not a QUDT term.** QUDT has no unit for metabolic rate in met, so
  TSOMO defines `tsomo:MET` and does not assert its conversion factor.
- **The example rating scales are defaults.** Their numeric codes must be checked against
  the survey instrument in use.
- **Compliance is asserted, not derived.** `tsomo:compliesWith` and
  `tsomo:doesNotComplyWith` record an outcome produced elsewhere.
- **Selective reuse.** External terms are declared without `owl:imports`. Reasoning over
  TSOMO alone does not include the full axioms of the reused ontologies.
- **Authorship, publisher and citation metadata are placeholders** until supplied by the
  project owner.
- **Publication status.** The namespace `https://w3id.org/tsomo` is not registered and the
  documentation is not published until the project owner approves those steps.
- OOPS! and FOOPS! assessments have not been run.
