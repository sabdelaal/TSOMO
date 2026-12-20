# TSOMO project metadata — information required from the project owner

This file lists every piece of project information that has **not** been supplied and that
must not be invented. Until a field is completed, the repository uses the placeholder shown
in the "Placeholder in use" column. Replace the placeholder everywhere it appears (the
"Used in" column says where) and then delete the row from the "still missing" state by
filling in the "Value" column.

Status of this file (2026-12-20): items 1.1, 1.2, 1.4, 3.1 and 3.2 have been supplied; 2.1, 3.3, 3.4 and 3.5 carry assumptions to confirm; **everything else is unfilled**.

## 1. People

| # | Field | Value | Placeholder in use | Used in |
|---|-------|-------|--------------------|---------|
| 1.1 | Creator(s) of the ontology: full names | Safwan Abdel Aal; Ibrahim Motawa (supplied 2026-12-20; a third name was removed at the owner's request the same day) | `TODO-CREATOR-NAME` | `ontology/tsomo.ttl` (`dcterms:creator`), `CITATION.cff`, `README.md`, WIDOCO config, `provenance/` |
| 1.2 | Author order | As listed in 1.1 (order as supplied 2026-12-20) | (none: order not asserted) | `CITATION.cff`, WIDOCO config |
| 1.3 | ORCID iD of each creator | | (omitted) | `ontology/tsomo.ttl`, `CITATION.cff`, WIDOCO config |
| 1.4 | Institutional affiliation of each creator | Ulster University, all three authors (ROR https://ror.org/01yp9g959) | `TODO-AFFILIATION` | `CITATION.cff`, WIDOCO config |
| 1.5 | Contributors (supervisors, reviewers), if they are to be credited, and in what role | | (omitted) | `ontology/tsomo.ttl` (`dcterms:contributor`), WIDOCO config |
| 1.6 | Contact email for the ontology | | (omitted) | `CITATION.cff`, `deployment/w3id/README.md` |

## 2. Organisation and legal

| # | Field | Value | Placeholder in use | Used in |
|---|-------|-------|--------------------|---------|
| 2.1 | Publisher (organisation name, and ROR or homepage IRI if available) | Ulster University (https://ror.org/01yp9g959). *Assumed from the authors' affiliation; confirm* | `TODO-PUBLISHER` | `ontology/tsomo.ttl` (`dcterms:publisher`), WIDOCO config |
| 2.2 | Copyright holder and year for `LICENSE` | | `TODO-COPYRIGHT-HOLDER` | `LICENSE` |
| 2.3 | Confirm licence for ontology and documentation: CC BY 4.0 (the default applied) | | CC BY 4.0 assumed | `ontology/tsomo.ttl`, `LICENSE`, `README.md` |
| 2.4 | Licence for the scripts and tests (code). CC BY 4.0 is not designed for software; MIT or Apache-2.0 are common choices | | Undecided: code carries no separate licence until this is answered | `LICENSE`, `pyproject.toml` |
| 2.5 | Funding acknowledgement, if any | | (omitted) | `README.md`, WIDOCO config |

## 3. Repository and publication

| # | Field | Value | Placeholder in use | Used in |
|---|-------|-------|--------------------|---------|
| 3.1 | GitHub username or organisation that will host the repository | **`sabdelaal`** (supplied 2026-12-20) | none | `deployment/w3id/.htaccess`, `deployment/w3id/README.md`, `README.md`, `ontology/tsomo.ttl` (source repository) |
| 3.2 | Repository name | **`TSOMO`** (supplied 2026-12-20), giving `https://sabdelaal.github.io/TSOMO/`. The path is case-sensitive | none | same as 3.1 |
| 3.3 | Whether the site is a project page (`/TSOMO/`) or lives in a folder of a user site (as OCCO does under `saiframahii.github.io/occo`) | *to confirm* | project page assumed | `deployment/w3id/.htaccess` |
| 3.4 | GitHub Pages source | *to confirm* | Assumed: branch `main`, folder `/ (root)`, with `.nojekyll`, so that `ontology/`, `docs/`, `webvowl/`, `shapes/` and `releases/` are all served. Choosing the `docs/` folder instead would break the redirect targets | `scripts/`, `.github/workflows/`, `deployment/w3id/.htaccess` |
| 3.5 | GitHub username(s) of the w3id.org maintainers. w3id.org requires at least one GitHub username in the contact information | `sabdelaal`, taken to be Safwan Abdel Aal. *Assumed; confirm* | `TODO-GITHUB-HANDLE` | `deployment/w3id/README.md`, `deployment/w3id/.htaccess` comments |
| 3.6 | Approval to: create the public repository, push, enable GitHub Pages, open the w3id.org pull request, create the `0.1.0` tag | | Not approved | (process gate, no file) |

## 4. Scholarly metadata

| # | Field | Value | Placeholder in use | Used in |
|---|-------|-------|--------------------|---------|
| 4.1 | DOI for the ontology (for example from Zenodo), if one will be minted | | (omitted) | `CITATION.cff`, `ontology/tsomo.ttl`, `README.md` |
| 4.2 | Publication to cite (`dcterms:bibliographicCitation`), if any | | (omitted) | `ontology/tsomo.ttl`, `CITATION.cff`, `README.md` |
| 4.3 | Preferred citation text for the ontology itself | | (omitted) | `CITATION.cff`, `README.md` |
| 4.4 | Research context statement (for example "developed as part of doctoral research at ..."), if it should appear | | (omitted) | `README.md`, `docs/methodology.md` |
| 4.5 | Name of the ontology-development methodology to state (for example LOT, NeOn, METHONTOLOGY), and the evidence base for the competency questions (literature review, stakeholder interviews, ...) | | Methodology described procedurally only; no named methodology or evidence base claimed | `docs/methodology.md`, WIDOCO config |
| 4.6 | Date to record as `dcterms:created` if earlier work on TSOMO predates this repository | | `2026-12-20` (date this repository was started) | `ontology/tsomo.ttl` |
| 4.7 | Ontology status wording (default: "Ontology Specification Draft") | | default applied | `ontology/tsomo.ttl`, `README.md` |

## 5. Domain decisions that need the owner's evidence or choice

These are modelling questions that the source ontologies do not settle. They are tracked
in full in `docs/ontology-reuse-matrix.md` (section "Unresolved decisions") once Phase 1 is
complete.

| # | Question | Value |
|---|----------|-------|
| 5.1 | Which thermal-comfort standard(s) define the criteria and scales in the demonstration (for example ISO 7730, ASHRAE 55, EN 16798-1), and which edition? Criterion thresholds will not be entered without a cited source | |
| 5.2 | Numeric coding of each rating scale as used in the actual survey instrument (for example sensation −3…+3; preference and acceptability codes) | |
| 5.3 | How students are identified in the data: pseudonymous identifiers only, or named individuals. This affects the `tsomo:Student` definition and the privacy note | |
| 5.4 | Whether personal thermal parameters (clothing, metabolic rate) are recorded per student, per session, or assumed from standard tables | |
| 5.5 | The controlled list of teaching-activity types (for example lecture, seminar, laboratory, examination) and its source | |
| 5.6 | Occupancy source: head count, sensor count, attendance register, or timetable enrolment. Enrolment is not an observation and would be modelled differently | |
| 5.7 | The BIM source and identifier scheme for spaces (IFC GlobalId, Revit element id, room number) | |
| 5.8 | Format and source systems of the CSV/JSON records that TSOMO-KGG will convert (timetable export, sensor logger, survey tool) | |
