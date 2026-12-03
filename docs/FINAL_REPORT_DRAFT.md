# SourceVerify

## Final Solution Design and Implementation Report

**Course:** CEN4010 — Principles of Software Engineering  
**University:** Florida Atlantic University  
**Student:** Jake Vandergrift  
**Date:** December 2026  
**GitHub Repository:** https://github.com/Jakers2919/SourceVerify

---

## 1. Executive Summary

SourceVerify is a Python command-line prototype for identifying discrepancies between structured legal case-intake documents. It extracts labeled information, compares corresponding fields using deterministic rules, retains filenames and line numbers, presents findings for human review, and exports a JSON report with review decisions. An optional AI assistant can suggest follow-up questions but cannot determine which source is correct or approve a value.

The problem was informed by secondary research and a December 2, 2026 interview with an anonymous practicing litigation attorney. The interview supported the importance of reviewing conflicting facts and preserving original evidence; it was not a product evaluation.

In the recorded local demonstration, SourceVerify compared two synthetic documents, analyzed six fields, flagged three for review, recorded three `NEEDS FOLLOW-UP` decisions, and exported a JSON report. The last documented automated test execution reported **45 tests passed, zero failures, zero errors**. The project is an academic prototype, not a production legal application.

## 2. GitHub Repository and Prototype Access

**Repository:** https://github.com/Jakers2919/SourceVerify

**Access method:** Reproducible local execution; no hosted application is claimed.

From the repository root, run:

```bash
python3 -m src.main
```

Run the automated tests with:

```bash
python3 -m unittest discover -s tests -v
```

Python 3.10 or newer is recommended. The default workflow uses the Python standard library and included synthetic input files; it does not require an API key. Setup instructions and sample results are provided in `README.md` and `docs/TEST_RESULTS.md`.

## 3. Problem Scenario and Stakeholder Evidence

### 3.1 Problem Scenario

Legal case-intake staff may receive overlapping information in intake forms, incident reports, and related records. A date, time, or description can be recorded differently across documents. Manual comparison requires reviewers to notice the difference, locate the original sources, and determine whether clarification is needed. A simple summary that hides conflicting values would not solve this problem.

The prototype's demonstration scenario includes an intake form reporting an incident on **May 12, 2026** and an incident report reporting **May 14, 2026**. Neither date can be accepted solely because it appears in a source document. The appropriate system behavior is to flag the difference, show the evidence, and request human review.

### 3.2 Intended Users

Primary intended users are legal intake specialists and legal assistants who organize incoming case information. Attorneys and supervising staff are secondary stakeholders who may need to inspect unresolved discrepancies and review records. These are intended user roles, not evidence of adoption.

### 3.3 Research Method and Findings

Initial problem definition used secondary research about litigation-related document workflows. On **December 2, 2026**, the developer conducted a phone interview with an anonymous practicing litigation attorney. The interview was qualitative and occurred after the initial prototype had been built.

The stakeholder described the importance of checking inconsistent dates, timelines, and descriptions against original records, following up when facts disagree, and avoiding errors introduced by premature assumptions. The discussion also raised concerns about accuracy, confidentiality, and false positives. Potential future enhancements included handling common office document formats and prioritizing findings.

These observations informed the rationale for source traceability, human decision authority, and a bounded comparison workflow. They do **not** constitute a usability test, a firm endorsement, proof of market demand, or evidence of measured time savings. The interview is documented in `STAKEHOLDER_RESEARCH.md` without identifying the participant.

### 3.4 Problem-to-Solution Fit

| Observed problem or concern | SourceVerify response | Current boundary |
|---|---|---|
| Conflicting facts across documents | Compare corresponding labeled fields | Does not determine which value is true |
| Need to inspect original evidence | Retain source filenames and line numbers | Requires structured text input |
| Need for reviewer follow-up | Interactive review decisions and explanations | No shared team workflow |
| Accuracy and false-positive concerns | Deterministic rules and human oversight | No real-world accuracy benchmark |
| Confidentiality concerns | Synthetic demonstration data; AI off by default | No production security controls |

## 4. Requirements Analysis

### 4.1 Requirements Approach

Requirements were developed from the proposed intake-review scenario, selected academic scope, and later stakeholder feedback. The implemented specification contains **13 functional requirements (FR-01–FR-13)** and **9 nonfunctional requirements (NFR-01–NFR-09)**. The authoritative descriptions, identifiers, acceptance criteria, and implementation mappings are maintained in `REQUIREMENTS.md`.

The functional requirements collectively cover structured document reading, labeled field extraction, source traceability, discrepancy detection and classification, report preparation, human review and input validation, local review history, JSON export, command-line execution, and optional AI behavior with a safe fallback. This report summarizes them rather than redefining their identifiers.

### 4.2 Key Nonfunctional Concerns

| Concern | Design response | Evidence or limitation |
|---|---|---|
| Explainability | Defined comparison classifications | Classification tests |
| Traceability | Filename and original line number retention | Source-reference tests |
| Data integrity | Preserve conflicting candidate values | Report and export tests |
| Human authority | Explicit reviewer decision and explanation | Human-review validation tests |
| Testability | Independent Python modules and `unittest` | 45 tests in recorded run |
| Availability without AI | Optional integration disabled by default | Mocked configuration/fallback tests |
| Privacy | Synthetic inputs in demonstration | Production protections absent |

### 4.3 Scope and Acceptance

**In scope:** Structured UTF-8 text documents, deterministic comparison, five classifications, evidence references, interactive review, local JSON persistence, JSON report export, and optional AI-generated follow-up suggestions.

**Out of scope:** Arbitrary PDF/Word/scanned input, semantic fact verification, automatic legal decisions, graphical interface, multiuser authentication, secure production storage, and a live law-office deployment.

The main acceptance scenario requires the system to detect the two different incident dates, retain both sources, present the finding for human review, save a decision, and export the result. Additional tests cover missing or uncertain values, invalid review inputs, and AI unavailability.

## 5. Solution Architecture

![SourceVerify architecture diagram](SourceVerify_Architecture_Diagram.png)

**Figure 1. SourceVerify component and data-flow diagram.** The core comparison workflow is deterministic. Optional AI suggestions are separate from reviewer decisions. The image is stored at `docs/SourceVerify_Architecture_Diagram.png`.

### 5.1 Architectural Structure

SourceVerify uses a modular Python design. The command-line entry point coordinates document reading, comparison, report generation, human review, persistence, and export. Each component has a defined responsibility so that behavior can be tested independently.

| Component | Responsibility |
|---|---|
| `src/main.py` | Orchestrates the end-to-end CLI workflow |
| `src/document_reader.py` | Reads labeled text and records source locations |
| `src/conflict_detector.py` | Compares corresponding fields and classifies results |
| `src/review_report.py` | Organizes analysis findings for review |
| `src/review_workbench.py` | Displays findings and collects reviewer input |
| `src/human_review.py` | Represents and validates review decisions |
| `src/review_storage.py` | Saves and retrieves local review history |
| `src/report_exporter.py` | Writes the structured JSON case report |
| `src/ai_review_assistant.py` | Optionally suggests follow-up questions |

### 5.2 Design Choices and Alternatives

A deterministic comparison engine was selected instead of an AI-first decision engine because its classifications are reproducible and can be verified using specific test cases. An AI-only approach could produce variable outputs and make the basis for a classification harder to inspect. The optional assistant is therefore restricted to proposing questions after a finding is identified.

Structured text was chosen over immediate PDF or scanned-document ingestion to keep extraction reliable and the implementation feasible within the course scope. Local JSON was chosen over a database to make the prototype easy to run and inspect; it is not an appropriate substitute for secure production case storage. A CLI was selected over a graphical interface to focus development on the comparison and review workflow.

### 5.3 Decision Authority and Trust Boundaries

The comparison engine identifies conditions requiring attention; it does not verify real-world truth. A human reviewer chooses `APPROVED`, `NEEDS FOLLOW-UP`, or `REJECTED`, supplies a name and explanation, and provides an approved value when required. Optional AI output cannot change classifications or finalize decisions.

All demonstration inputs are synthetic. The system lacks production authentication, encryption, secure retention controls, and formal audit protections. Sending confidential case information to an external AI service would require separate legal, privacy, and security review.

## 6. Solution Design: How the System Works

### 6.1 Input and Extraction

The included `data/intake_form.txt` and `data/incident_report.txt` contain labeled fields. The document reader extracts the values and retains each field's source filename and original line number.

### 6.2 Comparison and Classification

Corresponding fields are grouped and compared using defined rules. The supported categories are:

| Classification | Meaning |
|---|---|
| `CONFLICT` | Different known values are present |
| `MISSING INFORMATION` | A comparison includes an empty value |
| `UNCERTAIN` | A value indicates uncertainty, such as `Unknown` |
| `CONSISTENT` | Corresponding known values match |
| `SINGLE SOURCE` | A field is present in only one source |

These labels indicate what was observed in the documents; they do not establish which underlying fact is correct.

### 6.3 Human Review

The workbench presents flagged fields with their evidence. The reviewer records a decision and explanation. An approval additionally requires an approved value. Review records include reviewer information and timestamps.

### 6.4 Persistence and Export

Completed reviews are stored locally in `data/review_history.json`. The application exports the current case analysis and review information to `data/case_report.json`. These generated files are excluded from Git version control.

### 6.5 Optional AI Assistance

When explicitly enabled with `SOURCEVERIFY_ENABLE_AI=1` and a valid `OPENAI_API_KEY`, the optional integration can request follow-up question suggestions through the OpenAI Responses API. It is disabled by default. Missing configuration or unavailable suggestions do not prevent the deterministic review workflow from continuing. Validation used mocked responses; no live model-quality results are claimed.

## 7. Implementation Process

### 7.1 Development Environment

SourceVerify was developed in Visual Studio Code on macOS using Python, Git, and GitHub. Core functionality uses Python's standard library. Automated tests use `unittest`.

### 7.2 Incremental Development

Development progressed from problem definition and requirements to document parsing, comparison rules, report organization, human review, local persistence, optional AI integration, automated tests, and documentation. The repository commit history and `AI_DEVELOPMENT_LOG.md` provide supporting process evidence.

### 7.3 Example Debugging Correction

During integration testing, code attempted to access a `ReviewDecision` object with dictionary-style indexing. This produced a `TypeError` because the object was not subscriptable. The tests were corrected to use the object's attributes. The subsequent recorded test run passed all 45 tests. This is an example of why AI-assisted code and tests were executed and corrected rather than accepted without verification.

### 7.4 AI-Assisted Development Disclosure

ChatGPT assisted with planning, candidate code, debugging, tests, architecture explanations, and documentation. The developer ran the application, inspected outputs, addressed errors, and maintained the repository. Development assistance is distinct from the optional AI feature inside SourceVerify. The full disclosure is in `AI_DEVELOPMENT_LOG.md`.

## 8. Validation Evidence

### 8.1 Automated Test Results

The documented test command is:

```bash
python3 -m unittest discover -s tests -v
```

The last recorded execution reported:

```text
Ran 45 tests

OK
```

| Metric | Recorded result |
|---|---:|
| Total tests | 45 |
| Passed | 45 |
| Failures | 0 |
| Errors | 0 |

Tests cover extraction, classification, source traceability, reporting, reviewer validation, review history, JSON export, and optional AI integration with mocked responses. These are recorded results, not a claim that tests were rerun after every documentation edit.

### 8.2 End-to-End Demonstration

Run from the repository root:

```bash
python3 -m src.main
```

The documented demonstration used two synthetic documents and analyzed six fields. Three were consistent; three required review.

| Field | Intake form | Incident report | Classification |
|---|---|---|---|
| Incident date | May 12, 2026 | May 14, 2026 | `CONFLICT` |
| Injury description | Empty | Back pain | `MISSING INFORMATION` |
| Incident time | Unknown | 3:30 PM | `UNCERTAIN` |

The reviewer `Test Reviewer` recorded three `NEEDS FOLLOW-UP` decisions with explanations. The application saved review history and generated one JSON case report. Repeated local executions may add history records; those records are not evidence of distinct real cases.

### 8.3 Output Inspection and Exception Cases

The exported JSON was inspected using:

```bash
python3 -m json.tool data/case_report.json
```

Representative automated exception tests address missing source documents, invalid reviewer selections, missing names or explanations, incomplete approvals, empty history, no-review cases, missing AI configuration, and empty AI suggestions.

### 8.4 Evidence Interpretation

| Evidence | Supports | Does not establish |
|---|---|---|
| 45 passing tests | Expected behavior for tested cases | Correctness for all inputs |
| Local end-to-end run | Complete synthetic workflow | Production reliability |
| JSON inspection | Readable exported JSON | Secure storage or tamper resistance |
| Mocked AI tests | Integration and fallback behavior | Live suggestion quality |
| One attorney interview | Problem relevance and design concerns | Usability, endorsement, or measured benefit |

Further details are in `docs/TEST_RESULTS.md`.

## 9. Risks, Limitations, and Future Work

### 9.1 Current Limitations

SourceVerify accepts structured labeled text, not arbitrary PDF, Word, or scanned files. It does not independently verify factual truth, understand complex legal meaning, or guarantee detection of every discrepancy. It uses local JSON rather than secure multiuser storage and lacks production authentication, encryption, and audit controls. The test corpus is synthetic and limited. Live AI suggestions have not been evaluated. No law-office pilot, measured time savings, or error-rate reduction is claimed.

### 9.2 Risk Controls in the Prototype

The demonstration uses synthetic data, preserves original evidence, keeps classifications deterministic, requires human decisions, and disables AI by default. These controls reduce some prototype risks but do not make the system suitable for confidential client data.

### 9.3 Future Development

Priorities include PDF/Word ingestion with reliable citations to original pages, broader discrepancy examples, a graphical review interface, role-based access, secure storage and audit controls, additional stakeholder interviews, controlled usability testing, and carefully governed live AI evaluation. These are proposed improvements, not implemented features.

## 10. Conclusion

SourceVerify demonstrates a bounded approach to a real document-review concern: conflicting or incomplete information should be visible, traceable, and reviewed by a person rather than silently accepted. Its modular Python implementation combines deterministic discrepancy detection, evidence references, human review, local persistence, JSON reporting, and optional AI follow-up suggestions.

The recorded demonstration processed two synthetic documents, identified three findings among six fields, saved three human decisions, and exported a report. The documented automated suite passed 45 tests. A stakeholder interview strengthened the problem rationale while also highlighting the need for accuracy and confidentiality safeguards. The prototype establishes a testable foundation for future evaluation, not production readiness.

## 11. References and Project Evidence

**Project repository:** Vandergrift, J. (2026). *SourceVerify*. https://github.com/Jakers2919/SourceVerify

**Secondary industry context:** Holland & Knight LLP. *Litigation and Dispute Resolution*. https://www.hklaw.com/en/services/practices/litigation-and-dispute-resolution/litigation-and-dispute-resolution

**Stakeholder research:** Anonymous practicing litigation attorney, phone interview, December 2, 2026. Paraphrased findings documented in `STAKEHOLDER_RESEARCH.md`. No employer affiliation or endorsement is implied.

**Supporting repository evidence:**

- `README.md` — Setup, workflow, and reproducible commands.
- `REQUIREMENTS.md` — FR-01–FR-13, NFR-01–NFR-09, acceptance criteria, and traceability.
- `ARCHITECTURE.md` — Components, design rationale, boundaries, and diagrams.
- `STAKEHOLDER_RESEARCH.md` — Interview method, findings, and limitations.
- `AI_DEVELOPMENT_LOG.md` — AI-assisted development and human verification.
- `docs/TEST_RESULTS.md` — Automated tests, demonstration, and evidence limits.
- `docs/SourceVerify_Architecture_Diagram.png` — Visual architecture diagram.
- `src/` and `tests/` — Implementation and automated test suite.

**Reproduction:** From the repository root, run `python3 -m src.main` for the synthetic demonstration or `python3 -m unittest discover -s tests -v` for automated tests. The default workflow does not require a live AI service.
