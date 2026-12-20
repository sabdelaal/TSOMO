# HermiT logical-consistency check

Run:

```
python scripts/run_hermit.py
```

The script uses ROBOT (which bundles HermiT) to check that `ontology/tsomo.ttl` is in the
OWL 2 DL profile, that it is consistent and has no unsatisfiable class, and that it stays
consistent when merged with the illustrative example. It writes
[hermit-report.md](hermit-report.md) with the commands, exit codes and tool output of the
run. If Java 11+ or `tools/robot.jar` is missing, nothing is written.

Alternative, in Protégé: open `ontology/tsomo.ttl`, choose *Reasoner → HermiT*, then
*Start reasoner*, and check for inconsistency messages and for classes equivalent to
`owl:Nothing`.

What this check does not show: TSOMO reuses external terms without importing their
ontologies, so only the axioms copied into the flat file (for example
`prov:Activity owl:disjointWith prov:Entity`) take part in reasoning.
