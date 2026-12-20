"""Validate TSOMO instance data against shapes/tsomo-shapes.ttl.

By default the illustrative example is validated together with the ontology,
so that the example scales defined in the ontology are checked as well and
subclass relations are available to sh:class and sh:targetClass.

Usage:
    python scripts/validate_shacl.py [DATA.ttl ...] [--report FILE]

Exit code 0 when there are no violations. Warnings are listed but do not fail.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

from pyshacl import validate
from rdflib import Graph, Namespace
from rdflib.namespace import RDF

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import EXAMPLE_TTL, ONTOLOGY_TTL, SHAPES_TTL, load, rel  # noqa: E402

SH = Namespace("http://www.w3.org/ns/shacl#")


def run_validation(data_files: list[Path]) -> tuple[list[dict], list[dict], str]:
    """Validate the given files together with the ontology."""
    data = Graph()
    for path in [ONTOLOGY_TTL, *data_files]:
        data += load(path)
    return validate_graph(data)


def validate_graph(data: Graph) -> tuple[list[dict], list[dict], str]:
    """Return (violations, warnings, report_text) for a data graph that already includes the ontology."""
    _, report_graph, report_text = validate(
        data,
        shacl_graph=load(SHAPES_TTL),
        inference="none",
        advanced=True,
        allow_warnings=True,
    )
    violations, warnings = [], []
    for result in report_graph.subjects(RDF.type, SH.ValidationResult):
        entry = {
            "focus": str(report_graph.value(result, SH.focusNode)),
            "path": str(report_graph.value(result, SH.resultPath) or ""),
            "message": " | ".join(sorted(str(m) for m in report_graph.objects(result, SH.resultMessage))),
            "shape": str(report_graph.value(result, SH.sourceShape) or ""),
        }
        severity = report_graph.value(result, SH.resultSeverity)
        (warnings if severity == SH.Warning else violations).append(entry)
    key = lambda e: (e["focus"], e["path"], e["message"])  # noqa: E731
    return sorted(violations, key=key), sorted(warnings, key=key), report_text


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("data", nargs="*", type=Path, default=[EXAMPLE_TTL])
    parser.add_argument("--report", type=Path, help="write the full pySHACL report text to this file")
    args = parser.parse_args()

    violations, warnings, text = run_validation(args.data)
    names = ", ".join(rel(p.resolve()) if p.resolve().is_relative_to(ONTOLOGY_TTL.parents[1]) else str(p) for p in args.data)
    print(f"== SHACL validation of {names} (+ ontology) against {rel(SHAPES_TTL)}")
    for entry in warnings:
        print(f"  WARN  {entry['focus']}: {entry['message']}")
    for entry in violations:
        print(f"  FAIL  {entry['focus']}: {entry['message']}")
    print(f"== {len(violations)} violations, {len(warnings)} warnings")
    if args.report:
        args.report.write_text(text, encoding="utf-8")
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main())
