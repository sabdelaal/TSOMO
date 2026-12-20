"""Regenerate every ontology serialisation from ontology/tsomo.ttl.

ontology/tsomo.ttl is the only file that is edited by hand. This script writes

    ontology/tsomo.rdf      RDF/XML      (rdflib)
    ontology/tsomo.jsonld   JSON-LD      (rdflib)
    ontology/tsomo.nt       N-Triples    (rdflib, lines sorted)
    ontology/tsomo.owl      OWL/XML      (ROBOT / OWL API; needs Java 11 or later)

Usage:
    python scripts/convert_serialisations.py            regenerate all files
    python scripts/convert_serialisations.py --check    verify the files on disk

--check parses every generated file and confirms that it represents the same
graph as tsomo.ttl. For OWL/XML, which rdflib cannot read, the file is converted
back to Turtle with ROBOT and compared; see `owl_xml_differences` for the two
kinds of difference that the OWL API introduces and that are tolerated.

Java and ROBOT are located through the environment variables TSOMO_JAVA and
TSOMO_ROBOT_JAR, then tools/ (a local, untracked folder), then the PATH.
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from rdflib import Graph
from rdflib.compare import isomorphic
from rdflib.namespace import OWL, RDF

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import ONTOLOGY_DIR, ONTOLOGY_TTL, OWL_XML, RDFLIB_SERIALISATIONS, ROOT, Report, load, rel  # noqa: E402

JSONLD_CONTEXT_PREFIXES = True


def find_java() -> str | None:
    if os.environ.get("TSOMO_JAVA"):
        return os.environ["TSOMO_JAVA"]
    for candidate in sorted((ROOT / "tools").glob("jdk*/bin/java*")):
        if candidate.name in ("java", "java.exe"):
            return str(candidate)
    return shutil.which("java")


def find_robot() -> Path | None:
    candidate = Path(os.environ.get("TSOMO_ROBOT_JAR", ROOT / "tools" / "robot.jar"))
    return candidate if candidate.exists() else None


def robot(*args: str) -> subprocess.CompletedProcess:
    java, jar = find_java(), find_robot()
    if not java or not jar:
        raise FileNotFoundError("Java or tools/robot.jar not found; see scripts/convert_serialisations.py")
    return subprocess.run([java, "-jar", str(jar), *args], capture_output=True, text=True, cwd=ROOT)


def robot_available() -> bool:
    try:
        return robot("--version").returncode == 0
    except (FileNotFoundError, OSError):
        return False


def write_rdflib(graph: Graph) -> None:
    for name, fmt in RDFLIB_SERIALISATIONS.items():
        target = ONTOLOGY_DIR / name
        if fmt == "nt":
            lines = sorted(line for line in graph.serialize(format="nt").splitlines() if line.strip())
            target.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
        elif fmt == "json-ld":
            text = graph.serialize(format="json-ld", indent=2, auto_compact=True)
            target.write_text(text + ("\n" if not text.endswith("\n") else ""), encoding="utf-8", newline="\n")
        else:
            target.write_text(graph.serialize(format=fmt), encoding="utf-8", newline="\n")
        print(f"  WROTE {rel(target)}")


def write_owl_xml() -> bool:
    if not robot_available():
        print("  SKIP  ontology/tsomo.owl: Java 11+ and tools/robot.jar are required for OWL/XML")
        return False
    result = robot("convert", "--input", str(ONTOLOGY_TTL), "--format", "owx", "--output", str(OWL_XML))
    if result.returncode != 0:
        print(f"  FAIL  ROBOT convert: {result.stdout}{result.stderr}")
        return False
    OWL_XML.write_text(OWL_XML.read_text(encoding="utf-8").replace("\r\n", "\n"), encoding="utf-8", newline="\n")
    print(f"  WROTE {rel(OWL_XML)}")
    return True


def owl_xml_differences(source: Graph) -> tuple[set, set] | None:
    """Compare tsomo.owl with the source graph after a ROBOT round trip.

    Returns (missing, unexpected) triples, or None when ROBOT is unavailable.
    Three effects of the OWL API are tolerated and removed before comparison:
    it adds rdf:type declarations for entities that are only referenced, it
    does not repeat owl:NamedIndividual typing in a uniform way, and it may
    write a symmetric axiom (owl:inverseOf, owl:disjointWith,
    owl:propertyDisjointWith) in the opposite direction.
    """
    if not robot_available():
        return None
    with tempfile.TemporaryDirectory() as tmp:
        back = Path(tmp) / "roundtrip.ttl"
        result = robot("convert", "--input", str(OWL_XML), "--format", "ttl", "--output", str(back))
        if result.returncode != 0:
            raise RuntimeError(f"ROBOT could not read tsomo.owl: {result.stdout}{result.stderr}")
        round_trip = load(back)

    symmetric = {OWL.inverseOf, OWL.disjointWith, OWL.propertyDisjointWith}

    def strip(graph: Graph) -> set:
        triples = {t for t in graph if not (t[1] == RDF.type and t[2] == OWL.NamedIndividual)}
        return triples | {(o, p, s) for s, p, o in triples if p in symmetric}

    src, rt = strip(source), strip(round_trip)
    missing = src - rt
    unexpected = {t for t in rt - src if t[1] != RDF.type}
    return missing, unexpected


def check() -> int:
    report = Report("Serialisation check (source: ontology/tsomo.ttl)")
    source = load(ONTOLOGY_TTL)
    report.ok(f"tsomo.ttl parses ({len(source)} triples)")
    for name, fmt in RDFLIB_SERIALISATIONS.items():
        path = ONTOLOGY_DIR / name
        if not path.exists():
            report.error(f"{name} is missing; run scripts/convert_serialisations.py")
            continue
        try:
            graph = load(path, fmt)
        except Exception as exc:  # parser errors differ per format
            report.error(f"{name} does not parse: {exc}")
            continue
        if isomorphic(source, graph):
            report.ok(f"{name} parses and is isomorphic to tsomo.ttl ({len(graph)} triples)")
        else:
            report.error(f"{name} is not equivalent to tsomo.ttl ({len(graph)} vs {len(source)} triples); regenerate it")
    if not OWL_XML.exists():
        report.error("tsomo.owl is missing; run scripts/convert_serialisations.py with Java and ROBOT available")
    else:
        differences = owl_xml_differences(source)
        if differences is None:
            report.warn("tsomo.owl not verified: Java 11+ and tools/robot.jar are required to read OWL/XML")
        else:
            missing, unexpected = differences
            if missing or unexpected:
                sample = "; ".join(" ".join(t.n3() for t in triple) for triple in sorted(missing | unexpected)[:5])
                report.error(
                    f"tsomo.owl differs from tsomo.ttl after round trip: {len(missing)} triples missing, "
                    f"{len(unexpected)} unexpected. First: {sample}"
                )
            else:
                report.ok("tsomo.owl (OWL/XML) round-trips through ROBOT to the same axioms and annotations as tsomo.ttl")
    return report.finish()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--check", action="store_true", help="verify generated files instead of writing them")
    args = parser.parse_args()
    if args.check:
        return check()
    print("== Regenerating serialisations from ontology/tsomo.ttl")
    write_rdflib(load(ONTOLOGY_TTL))
    write_owl_xml()
    return check()


if __name__ == "__main__":
    sys.exit(main())
