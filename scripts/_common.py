"""Shared paths and helpers for the TSOMO maintenance scripts."""
from __future__ import annotations

from pathlib import Path

from rdflib import Graph

ROOT = Path(__file__).resolve().parent.parent

ONTOLOGY_IRI = "https://w3id.org/tsomo"
NAMESPACE = "https://w3id.org/tsomo#"

ONTOLOGY_DIR = ROOT / "ontology"
ONTOLOGY_TTL = ONTOLOGY_DIR / "tsomo.ttl"
SHAPES_TTL = ROOT / "shapes" / "tsomo-shapes.ttl"
EXAMPLE_TTL = ROOT / "examples" / "illustrative-teaching-session.ttl"
SPARQL_DIR = ROOT / "evaluation" / "sparql"
RELEASES_DIR = ROOT / "releases"

# Generated serialisations: file name -> rdflib format. tsomo.owl (OWL/XML)
# is produced with ROBOT because rdflib cannot write or read OWL/XML.
RDFLIB_SERIALISATIONS = {
    "tsomo.rdf": "xml",
    "tsomo.jsonld": "json-ld",
    "tsomo.nt": "nt",
}
OWL_XML = ONTOLOGY_DIR / "tsomo.owl"

RDF_SUFFIXES = {".ttl": "turtle", ".rdf": "xml", ".jsonld": "json-ld", ".nt": "nt"}


def load(path: Path, fmt: str | None = None) -> Graph:
    graph = Graph()
    graph.parse(path, format=fmt or RDF_SUFFIXES[path.suffix])
    return graph


def ontology() -> Graph:
    return load(ONTOLOGY_TTL)


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


class Report:
    """Collects check outcomes and prints them in a uniform way."""

    def __init__(self, title: str) -> None:
        self.title = title
        self.errors: list[str] = []
        self.warnings: list[str] = []
        self.passed: list[str] = []

    def ok(self, message: str) -> None:
        self.passed.append(message)

    def error(self, message: str) -> None:
        self.errors.append(message)

    def warn(self, message: str) -> None:
        self.warnings.append(message)

    def finish(self) -> int:
        print(f"== {self.title}")
        for message in self.passed:
            print(f"  PASS  {message}")
        for message in self.warnings:
            print(f"  WARN  {message}")
        for message in self.errors:
            print(f"  FAIL  {message}")
        print(
            f"== {len(self.passed)} passed, {len(self.warnings)} warnings, "
            f"{len(self.errors)} failed"
        )
        return 1 if self.errors else 0
