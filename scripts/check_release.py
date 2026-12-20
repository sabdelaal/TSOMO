"""Release-readiness checks: versions, placeholders, links and release contents.

Checks:
  1. version consistency across ontology metadata, shapes, pyproject.toml,
     CITATION.cff, README.md, CHANGELOG.md and the releases/ directory;
  2. generated serialisations are up to date with ontology/tsomo.ttl;
  3. internal links in Markdown and HTML documentation resolve to files;
  4. unresolved placeholders (owner-supplied metadata still missing);
  5. contents of releases/<version>/.

Usage:
    python scripts/check_release.py              development mode
    python scripts/check_release.py --release    release gate
    python scripts/check_release.py --freeze     release gate, then copy the
                                                 frozen files into releases/<version>/

In development mode, missing owner metadata and an unfrozen release directory
are warnings. With --release they are failures, and the ontology version must
not carry a -dev suffix. --freeze never tags or publishes anything.
"""
from __future__ import annotations

import argparse
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import unquote

from rdflib import URIRef
from rdflib.namespace import OWL

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _common import ONTOLOGY_DIR, ONTOLOGY_IRI, RELEASES_DIR, ROOT, SHAPES_TTL, Report, load, ontology, rel  # noqa: E402
import convert_serialisations  # noqa: E402

RELEASE_FILES = ["tsomo.ttl", "tsomo.rdf", "tsomo.jsonld", "tsomo.nt", "tsomo.owl", "tsomo-shapes.ttl",
                 "RELEASE_NOTES.md"]
RELEASE_DOCS = "docs"
PLACEHOLDER = re.compile(r"TODO-[A-Z-]+|<github-username>")
PLACEHOLDER_EXEMPT = {"PROJECT_METADATA_TEMPLATE.md", "scripts/check_release.py", "tests/test_repository.py"}
TEXT_SUFFIXES = {".md", ".ttl", ".toml", ".cff", ".yml", ".yaml", ".properties", ".py", ".rq", ".htaccess", ""}
SKIP_PARTS = {".git", "tools", "__pycache__", ".pytest_cache", "releases", "node_modules"}
GENERATED_DOC_PARTS = {"resources", "webvowl", "sections"}
LINK_MD = re.compile(r"\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
LINK_HTML = re.compile(r"""(?:href|src)\s*=\s*["']([^"']+)["']""", re.IGNORECASE)


def base_version(version: str) -> str:
    return re.sub(r"[-.]dev\d*$", "", version)


def versions() -> dict[str, str]:
    """Collect the version stated in each place it is recorded."""
    found: dict[str, str] = {}
    onto = ontology()
    subject = URIRef(ONTOLOGY_IRI)
    found["ontology owl:versionInfo"] = str(onto.value(subject, OWL.versionInfo))
    found["ontology owl:versionIRI"] = str(onto.value(subject, OWL.versionIRI))
    shapes = load(SHAPES_TTL)
    found["shapes owl:versionInfo"] = str(next(iter(shapes.objects(None, OWL.versionInfo)), ""))
    for label, path, pattern in [
        ("pyproject.toml version", "pyproject.toml", r'(?m)^version\s*=\s*"([^"]+)"'),
        ("CITATION.cff version", "CITATION.cff", r'(?m)^version:\s*"?([^"\n]+)"?'),
        ("README.md version", "README.md", r"\*\*Version:\*\*\s*`?([0-9][^\s`]*)"),
    ]:
        file = ROOT / path
        match = re.search(pattern, file.read_text(encoding="utf-8")) if file.exists() else None
        found[label] = match.group(1).strip() if match else ""
    return found


def check_versions(report: Report, release: bool) -> str:
    found = versions()
    version = found["ontology owl:versionInfo"]
    base = base_version(version)
    before = len(report.errors)
    if not re.fullmatch(r"\d+\.\d+\.\d+(-dev)?", version):
        report.error(f"owl:versionInfo '{version}' is not MAJOR.MINOR.PATCH or MAJOR.MINOR.PATCH-dev")
    if found["ontology owl:versionIRI"] != f"{ONTOLOGY_IRI}/{base}":
        report.error(f"owl:versionIRI is {found['ontology owl:versionIRI']}, expected {ONTOLOGY_IRI}/{base}")
    for label in ("shapes owl:versionInfo", "CITATION.cff version", "README.md version"):
        if found[label] != version:
            report.error(f"{label} is '{found[label]}', expected '{version}'")
    # pyproject uses the PEP 440 spelling of a development version.
    expected_py = base + (".dev0" if version.endswith("-dev") else "")
    if found["pyproject.toml version"] != expected_py:
        report.error(f"pyproject.toml version is '{found['pyproject.toml version']}', expected '{expected_py}'")
    changelog = (ROOT / "CHANGELOG.md").read_text(encoding="utf-8") if (ROOT / "CHANGELOG.md").exists() else ""
    if f"[{base}]" not in changelog:
        report.error(f"CHANGELOG.md has no entry for [{base}]")
    if not (RELEASES_DIR / base).is_dir():
        report.error(f"releases/{base}/ does not exist")
    if release and version.endswith("-dev"):
        report.error(f"release gate: owl:versionInfo is still '{version}'; set it to '{base}' before release")
    if len(report.errors) == before:
        report.ok(f"version {version} (release {base}) is consistent in ontology, shapes, pyproject, CITATION, README, CHANGELOG, releases/")
    return base


def check_serialisations(report: Report) -> None:
    if convert_serialisations.check() != 0:
        report.error("generated serialisations are missing or out of date (see output above)")
    else:
        report.ok("generated serialisations are equivalent to ontology/tsomo.ttl")


def link_targets(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8", errors="replace")
    if path.suffix == ".md":
        text = re.sub(r"```.*?```", "", text, flags=re.DOTALL)
        text = re.sub(r"`[^`\n]*`", "", text)
        return LINK_MD.findall(text)
    return LINK_HTML.findall(text)


def check_links(report: Report) -> None:
    before = len(report.errors)
    checked = 0
    for path in sorted(ROOT.rglob("*")):
        if path.suffix not in (".md", ".html") or SKIP_PARTS.intersection(path.parts):
            continue
        # Third-party pages bundled by WIDOCO and WebVOWL are not ours to check.
        if GENERATED_DOC_PARTS.intersection(path.relative_to(ROOT).parts):
            continue
        for target in link_targets(path):
            if re.match(r"^(?:[a-z][a-z0-9+.-]*:|//|#)", target, re.IGNORECASE):
                continue  # external link or same-page anchor
            file_part = unquote(target.split("#")[0].split("?")[0])
            if not file_part:
                continue
            checked += 1
            if not (path.parent / file_part).exists():
                report.error(f"{rel(path)}: broken internal link '{target}'")
    if len(report.errors) == before:
        report.ok(f"{checked} internal documentation links resolve")


def check_placeholders(report: Report, release: bool) -> None:
    hits: dict[str, set[str]] = {}
    for path in sorted(ROOT.rglob("*")):
        if not path.is_file() or SKIP_PARTS.intersection(path.parts):
            continue
        if path.suffix not in TEXT_SUFFIXES or rel(path) in PLACEHOLDER_EXEMPT:
            continue
        if GENERATED_DOC_PARTS.intersection(path.relative_to(ROOT).parts):
            continue
        for match in PLACEHOLDER.findall(path.read_text(encoding="utf-8", errors="replace")):
            hits.setdefault(match, set()).add(rel(path))
    if not hits:
        report.ok("no unresolved placeholders")
        return
    for placeholder in sorted(hits):
        message = f"placeholder {placeholder} remains in {', '.join(sorted(hits[placeholder]))}"
        (report.error if release else report.warn)(message + " (see PROJECT_METADATA_TEMPLATE.md)")


def check_release_dir(report: Report, base: str, release: bool) -> None:
    directory = RELEASES_DIR / base
    missing = [name for name in RELEASE_FILES if not (directory / name).exists()]
    if not (directory / RELEASE_DOCS / "index.html").exists():
        missing.append(f"{RELEASE_DOCS}/index.html")
    if missing:
        message = f"releases/{base}/ is not frozen yet; missing: {', '.join(missing)}"
        (report.error if release else report.warn)(message)
        return
    frozen = load(directory / "tsomo.ttl")
    info = str(frozen.value(URIRef(ONTOLOGY_IRI), OWL.versionInfo))
    if info != base:
        report.error(f"releases/{base}/tsomo.ttl states owl:versionInfo '{info}', expected '{base}'")
    else:
        report.ok(f"releases/{base}/ holds all frozen files with owl:versionInfo {base}")


def freeze(base: str) -> None:
    directory = RELEASES_DIR / base
    for name in ["tsomo.ttl", "tsomo.rdf", "tsomo.jsonld", "tsomo.nt", "tsomo.owl"]:
        shutil.copy2(ONTOLOGY_DIR / name, directory / name)
    shutil.copy2(SHAPES_TTL, directory / SHAPES_TTL.name)
    target = directory / RELEASE_DOCS
    if target.exists():
        shutil.rmtree(target)
    shutil.copytree(ROOT / "docs", target, ignore=shutil.ignore_patterns("widoco"))
    print(f"  FROZE releases/{base}/ (ontology, shapes, documentation snapshot)")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--release", action="store_true", help="apply the release gate")
    parser.add_argument("--freeze", action="store_true", help="release gate, then copy frozen files")
    args = parser.parse_args()
    release = args.release or args.freeze

    report = Report("Release check" + (" (release gate)" if release else " (development mode)"))
    base = check_versions(report, release)
    check_serialisations(report)
    check_links(report)
    check_placeholders(report, release)
    if args.freeze and not report.errors:
        freeze(base)
    check_release_dir(report, base, release and not args.freeze or bool(args.freeze and not report.errors))
    return report.finish()


if __name__ == "__main__":
    sys.exit(main())
