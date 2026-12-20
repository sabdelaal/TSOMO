"""Automated checks for the TSOMO repository.

Run with:  python -m pytest
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest
from rdflib import Graph, Literal, Namespace, URIRef
from rdflib.namespace import RDF, XSD

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_release  # noqa: E402
import convert_serialisations  # noqa: E402
import run_sparql_tests  # noqa: E402
import validate_rdf  # noqa: E402
import validate_shacl  # noqa: E402
from _common import EXAMPLE_TTL, ONTOLOGY_TTL, load  # noqa: E402

TSOMO = Namespace("https://w3id.org/tsomo#")
EX = Namespace("https://example.org/tsomo/illustrative/")
SOSA = Namespace("http://www.w3.org/ns/sosa/")
TIME = Namespace("http://www.w3.org/2006/time#")
OFO = Namespace("https://w3id.org/ofo#")
QUDT = Namespace("http://qudt.org/schema/qudt/")

COMPETENCY_QUESTIONS = {
    "CQ-01": "How was the thermal quality of a specified teaching space perceived by students during a defined period?",
    "CQ-02": "What air-temperature and relative-humidity ranges corresponded with acceptable or “no change” student feedback?",
    "CQ-03": "Which teaching spaces or sessions received negative thermal feedback, and did students predominantly prefer warmer or cooler conditions?",
    "CQ-04": "What proportion of environmental observations and thermal assessments met the applicable comfort criteria during each teaching session?",
    "CQ-05": "During which teaching activities were students most and least satisfied with the thermal environment?",
    "CQ-06": "What environmental conditions corresponded with acceptable thermal feedback for each type of teaching activity?",
    "CQ-07": "How did thermal conditions and reported student experience vary across observed occupancy levels?",
    "CQ-08": "Which teaching sessions met the applicable PMV/PPD criteria while also receiving negative thermal feedback?",
    "CQ-09": "How was negative thermal feedback distributed across time, teaching space, activity and occupancy level?",
    "CQ-10": "Were similar environmental conditions perceived differently across teaching spaces, activities or student groups, and which source records support each comparison?",
}


# --------------------------------------------------------------------- RDF --

def test_rdf_files_parse_and_terms_are_documented():
    assert validate_rdf.main() == 0


def test_generated_serialisations_are_equivalent():
    assert convert_serialisations.check() == 0


def test_versions_links_and_release_layout():
    report = check_release.Report("test")
    check_release.check_versions(report, release=False)
    check_release.check_links(report)
    assert report.errors == []


def test_release_gate_refuses_development_version():
    report = check_release.Report("test")
    check_release.check_versions(report, release=True)
    assert any("release gate" in e for e in report.errors)


def test_session_is_not_a_time_interval():
    onto = load(ONTOLOGY_TTL)
    from rdflib.namespace import RDFS
    supers = set(onto.transitive_objects(TSOMO.TeachingSession, RDFS.subClassOf))
    assert TIME.Interval not in supers and TIME.TemporalEntity not in supers


def test_no_tsomo_copy_of_an_external_term():
    """A reused term must not be re-declared under the TSOMO namespace."""
    onto = load(ONTOLOGY_TTL)
    tsomo_locals = {str(s)[len(str(TSOMO)):] for s in onto.subjects() if str(s).startswith(str(TSOMO))}
    external_locals = {
        re.split(r"[#/]", str(s))[-1]
        for s in onto.subjects(RDF.type, None)
        if isinstance(s, URIRef) and not str(s).startswith("https://w3id.org/tsomo")
    }
    # RelativeHumidity is a TSOMO observable property that points to the QUDT quantity
    # kind of the same local name; it is an instance link, not a copy.
    assert tsomo_locals & external_locals <= {"RelativeHumidity"}


# ------------------------------------------------------------------- SHACL --

def example_graph() -> Graph:
    graph = Graph()
    graph += load(ONTOLOGY_TTL)
    graph += load(EXAMPLE_TTL)
    return graph


def test_illustrative_example_conforms():
    violations, warnings, _ = validate_shacl.validate_graph(example_graph())
    assert violations == []
    # The only warnings are the four illustrative criteria that cite no standard.
    assert len(warnings) == 4 and all("criterion" in w["focus"] for w in warnings)


def _two_spaces(g):
    g.add((EX["session-1"], TSOMO.occursIn, EX["room-B"]))


def _no_space(g):
    g.remove((EX["session-1"], TSOMO.occursIn, None))


def _no_activity(g):
    g.remove((EX["session-1"], TSOMO.hasTeachingActivity, None))


def _no_group(g):
    g.remove((EX["session-1"], TSOMO.hasStudentGroup, None))


def _no_interval(g):
    g.remove((EX["session-1"], TIME.hasTime, None))


def _end_before_beginning(g):
    interval = g.value(EX["session-1"], TIME.hasTime)
    end = g.value(interval, TIME.hasEnd)
    g.remove((end, TIME.inXSDDateTimeStamp, None))
    g.add((end, TIME.inXSDDateTimeStamp, Literal("2026-03-02T08:00:00Z", datatype=XSD.dateTimeStamp)))


def _observation_without_result(g):
    g.remove((EX["obs-1-ta"], SOSA.hasResult, None))


def _observation_two_properties(g):
    g.add((EX["obs-1-ta"], SOSA.observedProperty, TSOMO.RelativeHumidity))


def _observation_without_result_time(g):
    g.remove((EX["obs-1-ta"], SOSA.resultTime, None))


def _observation_without_feature(g):
    g.remove((EX["obs-1-ta"], SOSA.hasFeatureOfInterest, None))


def _result_without_unit(g):
    g.remove((g.value(EX["obs-1-ta"], SOSA.hasResult), QUDT.hasUnit, None))


def _feedback_without_student(g):
    g.remove((EX["feedback-1-1"], OFO.isFeedbackOf, None))


def _feedback_two_sessions(g):
    g.add((EX["feedback-1-1"], TSOMO.aboutSession, EX["session-2"]))


def _feedback_without_time(g):
    g.remove((EX["feedback-1-1"], TSOMO.responseTime, None))


def _feedback_without_response(g):
    g.remove((EX["feedback-1-1"], OFO.hasFeedbackResult, None))


def _response_without_scale(g):
    g.remove((EX["resp-1-1-s"], TSOMO.usesRatingScale, None))


def _response_point_from_other_scale(g):
    g.remove((EX["resp-1-1-s"], TSOMO.selectedScalePoint, None))
    g.add((EX["resp-1-1-s"], TSOMO.selectedScalePoint, TSOMO.Acceptable))


def _response_without_original(g):
    g.remove((EX["resp-1-1-s"], TSOMO.originalResponse, None))


def _scale_point_without_code(g):
    g.remove((TSOMO.SensationNeutral, TSOMO.scalePointCode, None))


def _duplicate_scale_code(g):
    g.remove((TSOMO.SensationWarm, TSOMO.scalePointCode, None))
    g.add((TSOMO.SensationWarm, TSOMO.scalePointCode, Literal(3)))


def _assessment_without_session(g):
    g.remove((EX["assessment-1"], TSOMO.assesses, None))


def _assessment_without_method(g):
    g.remove((EX["assessment-1"], TSOMO.usesMethod, None))


def _assessment_without_inputs(g):
    g.remove((EX["assessment-1"], TSOMO.usesObservation, None))
    g.remove((EX["assessment-1"], TSOMO.usesPersonalParameter, None))


def _assessment_without_pmv(g):
    g.remove((EX["assessment-1"], TSOMO.hasIndicatorResult, EX["pmv-1"]))
    g.remove((EX["pmv-1"], None, None))


def _assessment_without_clothing(g):
    g.remove((EX["assessment-1"], TSOMO.usesPersonalParameter, EX["clo-1"]))


def _compliance_without_applicable_criterion(g):
    g.remove((EX["assessment-1"], TSOMO.hasApplicableCriterion, EX["criterion-pmv"]))


def _complies_and_does_not_comply(g):
    g.add((EX["pmv-1"], TSOMO.doesNotComplyWith, EX["criterion-pmv"]))


def _source_record_without_dataset(g):
    g.remove((EX["src-survey-1"], TSOMO.sourceDatasetIdentifier, None))


def _source_record_without_identifier(g):
    g.remove((EX["src-survey-1"], TSOMO.sourceRecordIdentifier, None))


def _orphan_source_record(g):
    g.add((EX["src-orphan"], RDF.type, TSOMO.SourceRecord))
    g.add((EX["src-orphan"], TSOMO.sourceDatasetIdentifier, Literal("x.csv")))
    g.add((EX["src-orphan"], TSOMO.sourceRecordIdentifier, Literal("row-1")))


def _session_without_source_record(g):
    g.remove((EX["session-1"], TSOMO.hasSourceRecord, None))


MUTATIONS = [
    _two_spaces, _no_space, _no_activity, _no_group, _no_interval, _end_before_beginning,
    _observation_without_result, _observation_two_properties, _observation_without_result_time,
    _observation_without_feature, _result_without_unit,
    _feedback_without_student, _feedback_two_sessions, _feedback_without_time, _feedback_without_response,
    _response_without_scale, _response_point_from_other_scale, _response_without_original,
    _scale_point_without_code, _duplicate_scale_code,
    _assessment_without_session, _assessment_without_method, _assessment_without_inputs,
    _assessment_without_pmv, _assessment_without_clothing,
    _compliance_without_applicable_criterion, _complies_and_does_not_comply,
    _source_record_without_dataset, _source_record_without_identifier, _orphan_source_record,
    _session_without_source_record,
]


@pytest.mark.parametrize("mutation", MUTATIONS, ids=lambda f: f.__name__.lstrip("_"))
def test_shapes_reject_broken_data(mutation):
    graph = example_graph()
    mutation(graph)
    violations, _, _ = validate_shacl.validate_graph(graph)
    assert violations, f"shapes did not report a violation for: {mutation.__name__}"


def test_assessment_with_other_method_does_not_need_pmv():
    """The PMV/PPD requirements apply only to the PMV/PPD method."""
    graph = example_graph()
    other = EX["other-method"]
    graph.add((other, RDF.type, TSOMO.AssessmentMethod))
    graph.remove((EX["assessment-1"], TSOMO.usesMethod, None))
    graph.add((EX["assessment-1"], TSOMO.usesMethod, other))
    _assessment_without_pmv(graph)
    violations, _, _ = validate_shacl.validate_graph(graph)
    assert violations == []


# ------------------------------------------------------------------ SPARQL --

def test_competency_questions_are_recorded_exactly():
    text = (ROOT / "competency-questions" / "competency-questions.md").read_text(encoding="utf-8")
    for label, question in COMPETENCY_QUESTIONS.items():
        assert f"**{label}:**\n{question}\n" in text, f"{label} is missing or has been reworded"


def test_every_competency_question_has_a_complete_package():
    directories = run_sparql_tests.cq_directories()
    assert [d.name for d in directories] == [f"cq{n:02d}" for n in range(1, 11)]
    for directory, (label, question) in zip(directories, COMPETENCY_QUESTIONS.items()):
        for name in ("README.md", "query.rq", "expected-results.csv", "patterns.md"):
            assert (directory / name).exists(), f"{directory.name}/{name} is missing"
        assert question in (directory / "README.md").read_text(encoding="utf-8")
        assert (directory / "query.rq").read_text(encoding="utf-8").startswith(f"# {label}: {question}")


@pytest.mark.parametrize("directory", run_sparql_tests.cq_directories(), ids=lambda d: d.name)
def test_competency_question_query(directory):
    passed, detail = run_sparql_tests.check(directory)
    assert passed, detail


def test_queries_join_through_the_session():
    """No query may attach feedback or assessments directly to a teaching space."""
    for directory in run_sparql_tests.cq_directories():
        query = (directory / "query.rq").read_text(encoding="utf-8")
        assert "tsomo:aboutSession" in query or "tsomo:TeachingSession" in query


# ----------------------------------------------------------------- HermiT ---

@pytest.mark.skipif(not convert_serialisations.robot_available(), reason="Java 11+ and tools/robot.jar required")
def test_ontology_and_example_are_consistent(tmp_path):
    merged = tmp_path / "merged.ttl"
    assert convert_serialisations.robot(
        "merge", "--input", str(ONTOLOGY_TTL), "--input", str(EXAMPLE_TTL), "--output", str(merged)).returncode == 0
    result = convert_serialisations.robot(
        "reason", "--reasoner", "hermit", "--input", str(merged), "--output", str(tmp_path / "out.ttl"))
    assert result.returncode == 0, result.stdout + result.stderr


@pytest.mark.skipif(not convert_serialisations.robot_available(), reason="Java 11+ and tools/robot.jar required")
def test_reasoner_detects_activity_entity_clash(tmp_path):
    """Guards the design decision: a session can never also be a source record."""
    bad = tmp_path / "bad.ttl"
    bad.write_text("@prefix tsomo: <https://w3id.org/tsomo#> .\n<urn:x> a tsomo:TeachingSession , tsomo:SourceRecord .\n",
                   encoding="utf-8")
    result = convert_serialisations.robot(
        "merge", "--input", str(ONTOLOGY_TTL), "--input", str(bad),
        "reason", "--reasoner", "hermit", "--output", str(tmp_path / "out.ttl"))
    assert result.returncode != 0


# ------------------------------------------------------------- w3id draft ---

HTACCESS = ROOT / "deployment" / "w3id" / ".htaccess"
PAGES = "https://sabdelaal.github.io/TSOMO/"


def directives() -> list[str]:
    return [line.strip() for line in HTACCESS.read_text(encoding="utf-8").splitlines()
            if line.strip() and not line.strip().startswith("#")]


def redirect(path: str, accept: str | None) -> str | None:
    """Minimal simulation of the RewriteCond/RewriteRule pairs in the draft file."""
    conditions: list[str] = []
    for line in directives():
        if line.startswith("RewriteCond"):
            _, variable, pattern = line.split(None, 2)
            assert variable == "%{HTTP_ACCEPT}"
            conditions.append(pattern)
            continue
        if line.startswith("RewriteRule"):
            _, pattern, target, flags = line.split(None, 3)
            holds = all(re.search(c, accept or "") for c in conditions)
            conditions = []
            match = re.search(pattern, path)
            if holds and match:
                assert flags == "[R=303,L]"
                return re.sub(r"\$(\d)", lambda m: match.group(int(m.group(1))), target)
    return None


def test_htaccess_follows_w3id_guidance():
    lines = directives()
    text = "\n".join(lines)
    assert lines[0].lower() == "rewriteengine on"
    for forbidden in ("Options", "RewriteBase", "AddType", "HTTP_USER_AGENT", "R=406", "R=301", "R=302",
                      "raw.githubusercontent.com", "rawgit"):
        assert forbidden not in text, f"{forbidden} must not be used"
    rules = [line for line in lines if line.startswith("RewriteRule")]
    assert all(rule.endswith("[R=303,L]") for rule in rules)
    assert all(PAGES in rule for rule in rules)
    assert "<github-username>" not in text
    # The last directive is an unconditional redirect to the HTML documentation.
    assert lines[-1] == f"RewriteRule ^$ {PAGES}docs/index.html [R=303,L]"
    assert not lines[-2].startswith("RewriteCond")
    assert r"application/ld\+json" in text and r"application/rdf\+xml" in text


@pytest.mark.parametrize("accept, expected", [
    ("text/turtle", "ontology/tsomo.ttl"),
    ("application/ld+json", "ontology/tsomo.jsonld"),
    ("application/rdf+xml", "ontology/tsomo.rdf"),
    ("application/n-triples", "ontology/tsomo.nt"),
    ("text/html", "docs/index.html"),
    ("text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8", "docs/index.html"),
    ("*/*", "docs/index.html"),
    (None, "docs/index.html"),
])
def test_htaccess_content_negotiation(accept, expected):
    assert redirect("", accept) == PAGES + expected


def test_htaccess_files_and_unknown_paths():
    assert redirect("tsomo.owl", None) == PAGES + "ontology/tsomo.owl"
    assert redirect("tsomo.ttl", "text/html") == PAGES + "ontology/tsomo.ttl"
    assert redirect("shapes", None) == PAGES + "shapes/tsomo-shapes.ttl"
    assert redirect("0.1.0", "text/turtle") is None  # added when 0.1.0 is published
    assert redirect("anything-else", "text/turtle") is None


def test_no_htaccess_in_website_root():
    assert not (ROOT / ".htaccess").exists()
    assert not (ROOT / "docs" / ".htaccess").exists()


# -------------------------------------------------------------- structure ---

@pytest.mark.parametrize("path", [
    "README.md", "CHANGELOG.md", "CITATION.cff", "PROJECT_METADATA_TEMPLATE.md", "LICENSE", "pyproject.toml",
    "ontology/tsomo.ttl", "ontology/tsomo.rdf", "ontology/tsomo.jsonld", "ontology/tsomo.nt", "ontology/tsomo.owl",
    "shapes/tsomo-shapes.ttl", "competency-questions/competency-questions.md",
    "docs/index.html", "docs/ontology-reuse-matrix.md", "docs/methodology.md",
    "diagrams/source", "diagrams/exported", "examples/README.md", "examples/illustrative-teaching-session.ttl",
    "evaluation/sparql/evaluation-report.md", "evaluation/shacl", "evaluation/hermit", "evaluation/oops",
    "evaluation/foops", "provenance", "releases/0.1.0", "webvowl",
    "scripts/validate_rdf.py", "scripts/convert_serialisations.py", "scripts/validate_shacl.py",
    "scripts/run_sparql_tests.py", "scripts/check_release.py",
    "deployment/w3id/.htaccess", "deployment/w3id/README.md", ".github/workflows/ci.yml",
])
def test_required_path_exists(path):
    assert (ROOT / path).exists()


def test_no_fabricated_evaluation_results():
    """OOPS! and FOOPS! have not been run, so their folders hold instructions only."""
    for name in ("oops", "foops"):
        files = sorted(p.name for p in (ROOT / "evaluation" / name).iterdir())
        assert files == ["README.md"], f"evaluation/{name} contains {files}"
