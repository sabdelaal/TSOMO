"""Syntax and term checks for all RDF and SPARQL files in the repository.

Checks:
  1. every Turtle, RDF/XML, JSON-LD and N-Triples file parses;
  2. every SPARQL query parses;
  3. no unresolved namespaces: every IRI in the TSOMO namespace that is used in
     a shape, example or query is defined in the ontology, every external term
     used as a class or property in the ontology is declared there, and no IRI
     uses a near-miss spelling of a known namespace;
  4. every TSOMO term has an English rdfs:label, an rdfs:comment and
     rdfs:isDefinedBy <https://w3id.org/tsomo>;
  5. no OCCO term and no lighting terminology has been carried over from the
     reference repository.

Usage:
    python scripts/validate_rdf.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

from rdflib import Graph, Literal, URIRef
from rdflib.namespace import OWL, RDF, RDFS
from rdflib.plugins.sparql import prepareQuery

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import NAMESPACE, ONTOLOGY_IRI, ONTOLOGY_TTL, RDF_SUFFIXES, ROOT, Report, load, rel  # noqa: E402

RDF_DIRS = ["ontology", "shapes", "examples", "provenance", "releases", "evaluation"]
SKIP_PARTS = {"tools", ".git", "node_modules"}

# Canonical namespaces of the vocabularies TSOMO reuses. An IRI that starts with
# the host part but not with the canonical namespace is reported.
CANONICAL = {
    "w3id.org/tsomo": ["https://w3id.org/tsomo#", "https://w3id.org/tsomo/shapes", "https://w3id.org/tsomo/0.",
                       "https://w3id.org/tsomo"],
    "w3id.org/bot": ["https://w3id.org/bot#"],
    "w3id.org/ofo": ["https://w3id.org/ofo#"],
    "w3id.org/mod": ["https://w3id.org/mod#"],
    "www.w3.org/ns/sosa": ["http://www.w3.org/ns/sosa/"],
    "www.w3.org/ns/ssn": ["http://www.w3.org/ns/ssn/"],
    "www.w3.org/ns/prov": ["http://www.w3.org/ns/prov#", "http://www.w3.org/ns/prov-o#"],
    "www.w3.org/2006/time": ["http://www.w3.org/2006/time#", "http://www.w3.org/2006/time"],
    "qudt.org/schema/qudt": ["http://qudt.org/schema/qudt/", "http://qudt.org/schema/qudt"],
    "qudt.org/vocab/unit": ["http://qudt.org/vocab/unit/", "http://qudt.org/vocab/unit"],
    "qudt.org/vocab/quantitykind": ["http://qudt.org/vocab/quantitykind/", "http://qudt.org/vocab/quantitykind"],
    "purl.org/dc/terms": ["http://purl.org/dc/terms/"],
    "purl.org/vocab/vann": ["http://purl.org/vocab/vann/"],
    "www.w3.org/ns/shacl": ["http://www.w3.org/ns/shacl#"],
}

# Terms from the reference repository's domain that must not appear in TSOMO.
FORBIDDEN = re.compile(
    r"w3id\.org/occo|\boccoo?:|\b(illuminance|luminaire|luminance|lighting|daylight\w*|dimm(?:ing|er)|"
    r"glare|lux|visual comfort|actuat\w+|control strateg\w+)\b",
    re.IGNORECASE,
)
FORBIDDEN_SCAN = ["ontology", "shapes", "examples", "evaluation/sparql"]
FORBIDDEN_SUFFIXES = {".ttl", ".rq", ".rdf", ".jsonld", ".nt", ".owl", ".csv"}
# The ontology states its exclusions in one scope note; that sentence is allowed.
FORBIDDEN_ALLOWED_CONTEXT = "Out of scope for this version"

TERM_TYPES = [OWL.Class, OWL.ObjectProperty, OWL.DatatypeProperty, OWL.AnnotationProperty, OWL.NamedIndividual]
BUILTIN = ("http://www.w3.org/1999/02/22-rdf-syntax-ns#", "http://www.w3.org/2000/01/rdf-schema#",
           "http://www.w3.org/2002/07/owl#", "http://www.w3.org/2001/XMLSchema#",
           "http://www.w3.org/ns/shacl#")


def rdf_files() -> list[Path]:
    files = []
    for directory in RDF_DIRS:
        for path in sorted((ROOT / directory).rglob("*")):
            if path.suffix in RDF_SUFFIXES and not SKIP_PARTS.intersection(path.parts):
                files.append(path)
    return files


def query_files() -> list[Path]:
    return sorted((ROOT / "evaluation").rglob("*.rq"))


def iris(graph: Graph) -> set[str]:
    return {str(term) for triple in graph for term in triple if isinstance(term, URIRef)}


def tsomo_terms(graph: Graph) -> set[URIRef]:
    return {s for s in graph.subjects() if isinstance(s, URIRef) and str(s).startswith(NAMESPACE)}


def check_parsing(report: Report) -> dict[Path, Graph]:
    graphs: dict[Path, Graph] = {}
    for path in rdf_files():
        try:
            graphs[path] = load(path)
        except Exception as exc:  # parser errors differ per format
            report.error(f"{rel(path)} does not parse: {str(exc).splitlines()[0]}")
    report.ok(f"{len(graphs)} RDF files parse")
    parsed = 0
    for path in query_files():
        try:
            prepareQuery(path.read_text(encoding="utf-8"))
            parsed += 1
        except Exception as exc:
            report.error(f"{rel(path)} is not valid SPARQL: {str(exc).splitlines()[0]}")
    report.ok(f"{parsed} SPARQL queries parse")
    return graphs


def check_namespaces(report: Report, graphs: dict[Path, Graph]) -> None:
    onto = graphs.get(ONTOLOGY_TTL) or load(ONTOLOGY_TTL)
    defined = {str(s) for s, _, _ in onto.triples((None, RDF.type, None)) if isinstance(s, URIRef)}
    before = len(report.errors)

    # (a) near-miss namespaces in any file
    for path, graph in graphs.items():
        for iri in sorted(iris(graph)):
            for host, namespaces in CANONICAL.items():
                if host in iri and not any(iri.startswith(ns) for ns in namespaces):
                    report.error(f"{rel(path)}: <{iri}> does not use the canonical namespace for {host}")

    # (b) TSOMO terms used outside the ontology must be defined in it
    used: dict[str, set[str]] = {}
    for path, graph in graphs.items():
        if "ontology" in path.parts or "releases" in path.parts:
            continue
        for iri in iris(graph):
            if iri.startswith(NAMESPACE):
                used.setdefault(iri, set()).add(rel(path))
    for path in query_files():
        text = path.read_text(encoding="utf-8")
        for local in set(re.findall(r"\btsomo:([A-Za-z_][\w-]*)", text)):
            used.setdefault(NAMESPACE + local, set()).add(rel(path))
    for iri in sorted(used):
        if iri not in defined:
            report.error(f"<{iri}> is used in {', '.join(sorted(used[iri]))} but is not defined in the ontology")

    # (c) external classes and properties used in ontology axioms must be declared
    structural = {RDFS.subClassOf, RDFS.subPropertyOf, RDFS.domain, RDFS.range, OWL.inverseOf,
                  OWL.disjointWith, OWL.propertyDisjointWith, RDF.type}
    for s, p, o in onto:
        for term in ((s, o) if p in structural else ()) + (p,):
            iri = str(term)
            if not isinstance(term, URIRef) or iri.startswith(BUILTIN) or iri == ONTOLOGY_IRI:
                continue
            if iri not in defined:
                report.error(f"ontology uses <{iri}> without declaring its type")
    if len(report.errors) == before:
        report.ok(f"no unresolved namespaces ({len(used)} TSOMO terms used outside the ontology are all defined)")


def check_annotations(report: Report, onto: Graph) -> None:
    before = len(report.errors)
    terms = sorted(tsomo_terms(onto))
    for term in terms:
        local = str(term)[len(NAMESPACE):]
        if not any((term, RDF.type, t) in onto for t in TERM_TYPES):
            report.error(f"tsomo:{local} has no OWL type")
        labels = [o for o in onto.objects(term, RDFS.label) if isinstance(o, Literal) and o.language == "en"]
        if len(labels) != 1:
            report.error(f"tsomo:{local} must have exactly one English rdfs:label (found {len(labels)})")
        comments = [o for o in onto.objects(term, RDFS.comment) if isinstance(o, Literal) and o.language == "en"]
        if len(comments) != 1 or len(str(comments[0]).strip()) < 20:
            report.error(f"tsomo:{local} must have exactly one English rdfs:comment giving a definition")
        if (term, RDFS.isDefinedBy, URIRef(ONTOLOGY_IRI)) not in onto:
            report.error(f"tsomo:{local} lacks rdfs:isDefinedBy <{ONTOLOGY_IRI}>")
    if len(report.errors) == before:
        report.ok(f"all {len(terms)} TSOMO terms have a type, an English label, a definition and rdfs:isDefinedBy")


def check_forbidden(report: Report) -> None:
    before = len(report.errors)
    scanned = 0
    for directory in FORBIDDEN_SCAN:
        for path in sorted((ROOT / directory).rglob("*")):
            if path.suffix not in FORBIDDEN_SUFFIXES or not path.is_file():
                continue
            scanned += 1
            for number, line in enumerate(path.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                if FORBIDDEN_ALLOWED_CONTEXT in line:
                    continue
                match = FORBIDDEN.search(line)
                if match:
                    report.error(f"{rel(path)}:{number} contains reference-repository terminology: '{match.group(0)}'")
    if len(report.errors) == before:
        report.ok(f"no OCCO terms or lighting terminology in {scanned} ontology, shape, example and query files")


def main() -> int:
    report = Report("RDF validation")
    graphs = check_parsing(report)
    check_namespaces(report, graphs)
    check_annotations(report, graphs.get(ONTOLOGY_TTL) or load(ONTOLOGY_TTL))
    check_forbidden(report)
    return report.finish()


if __name__ == "__main__":
    sys.exit(main())
