
# SourceVerify — Software Requirements Specification

## 1. Introduction

### 1.1 Purpose

This document defines the functional and nonfunctional requirements for SourceVerify, a Python-based prototype that identifies and supports human review of inconsistent information across structured legal case-intake documents.

It establishes traceability between the problem, stakeholder evidence, requirements, implementation, validation, and limitations.

### 1.2 Problem Statement

Legal case information may appear in multiple documents. Corresponding facts can disagree, be missing, or remain uncertain.

Reviewers must identify these discrepancies, locate the original information, and determine whether clarification or further investigation is necessary.

SourceVerify demonstrates a bounded workflow for identifying these conditions without automatically deciding which source is correct.

### 1.3 Stakeholder Research

SourceVerify's requirements are informed by:

1. Publicly available legal-industry research.
2. A phone interview conducted December 2, 2026, with an anonymous practicing litigation attorney.

The interviewee described document review as involving comparisons of case facts, examination of supporting records, and follow-up when information is inconsistent.

The stakeholder identified potential value in discrepancy flagging, source references, and human oversight. Concerns included accuracy, confidentiality, and false positives.

The interview also identified possible future improvements, including PDF and Word support and prioritization of discrepancies.

These findings are qualitative. They do not establish industry-wide demand or prove that SourceVerify performs accurately in a law-office environment.

Supporting evidence: `STAKEHOLDER_RESEARCH.md`

### 1.4 Intended Stakeholders

**Primary users:**
- Legal intake specialists
- Paralegals and legal assistants

**Secondary users:**
- Attorneys reviewing case information
- Law-office administrators responsible for intake quality

A practicing litigation attorney provided stakeholder feedback. No intake specialist has formally evaluated the prototype.

### 1.5 Implemented Scope

The current prototype supports:

- Structured UTF-8 text document ingestion
- Labeled field extraction
- Deterministic field comparison
- Discrepancy classification
- Source filename and line-number traceability
- Interactive human review
- Review decision validation
- Local review history
- JSON report export
- Optional AI-assisted follow-up suggestions

The demonstration uses synthetic information.

SourceVerify is an academic proof of concept, not a production legal system.

## 2. Functional Requirements

### FR-01 — Document Ingestion

**Requirement:** The system shall read supported structured UTF-8 text documents containing labeled case information.

**Implementation:** `src/document_reader.py`

**Acceptance evidence:** Document reader tests and successful processing of the synthetic demonstration files.

**Status:** Implemented.

### FR-02 — Field Extraction

**Requirement:** The system shall extract labeled field-value pairs from supported documents.

**Implementation:** `src/document_reader.py`

**Acceptance evidence:** Field extraction tests.

**Status:** Implemented.

### FR-03 — Source Traceability

**Requirement:** The system shall preserve the source filename and line number associated with extracted information.

**Stakeholder rationale:** Reviewers need to locate the original information when investigating a discrepancy.

**Implementation:** Document reading, discrepancy detection, and reporting components.

**Acceptance evidence:** Source traceability tests and demonstration output.

**Status:** Implemented.

### FR-04 — Discrepancy Detection

**Requirement:** The system shall compare corresponding fields across supported documents and identify differences requiring attention.

**Stakeholder rationale:** Conflicting facts can increase review effort and require follow-up.

**Implementation:** `src/conflict_detector.py`

**Acceptance evidence:** Conflict detection tests.

**Status:** Implemented.

### FR-05 — Discrepancy Classification

**Requirement:** The system shall classify comparison results using defined categories.

Supported classifications:

- `CONFLICT`
- `MISSING INFORMATION`
- `UNCERTAIN`
- `CONSISTENT`
- `SINGLE SOURCE`

**Stakeholder rationale:** Reviewers benefit from distinguishing contradictions from incomplete or uncertain information.

**Implementation:** `src/conflict_detector.py`

**Acceptance evidence:** Classification tests.

**Status:** Implemented.

### FR-06 — Review Report Generation

**Requirement:** The system shall organize comparison results and identify fields requiring human attention.

**Implementation:** `src/review_report.py`

**Acceptance evidence:** Review report tests.

**Status:** Implemented.

### FR-07 — Human Review

**Requirement:** The system shall allow a human reviewer to examine flagged information and record a decision.

Supported decisions:

- `APPROVED`
- `NEEDS FOLLOW-UP`
- `REJECTED`

**Stakeholder rationale:** Automated detection must not replace professional judgment.

**Implementation:** `src/human_review.py` and `src/review_workbench.py`

**Acceptance evidence:** Human review and workbench tests.

**Status:** Implemented.

### FR-08 — Review Input Validation

**Requirement:** The system shall require a reviewer name and explanation for recorded decisions.

An `APPROVED` decision shall additionally require an approved value.

**Stakeholder rationale:** Review decisions should be explicit and explainable.

**Implementation:** `src/human_review.py`

**Acceptance evidence:** Reviewer input validation tests.

**Status:** Implemented.

### FR-09 — Review History

**Requirement:** The system shall store completed review records in a local JSON file.

**Stakeholder rationale:** A review record supports accountability and later examination of decisions.

**Implementation:** `src/review_storage.py`

**Acceptance evidence:** Review storage tests.

**Status:** Implemented.

**Limitation:** Local JSON storage is not a secure, tamper-resistant production audit system.

### FR-10 — JSON Report Export

**Requirement:** The system shall export a structured report containing comparison results, source evidence, and human review information.

**Implementation:** `src/report_exporter.py`

**Acceptance evidence:** Report exporter tests and successful demonstration export.

**Status:** Implemented.

### FR-11 — Command-Line Execution

**Requirement:** The system shall provide a reproducible command-line workflow for running the prototype.

**Implementation:** `src/main.py`

**Acceptance evidence:** Interactive end-to-end demonstration.

**Status:** Implemented.

Execution:

```bash
python3 -m src.main
```

### FR-12 — Optional AI Follow-Up Suggestions

**Requirement:** When explicitly enabled and correctly configured, the system shall support AI-generated follow-up suggestions for flagged information.

The AI assistant shall not independently resolve discrepancies, approve information, or replace human decisions.

**Stakeholder rationale:** AI assistance must remain subordinate to professional review.

**Implementation:** `src/ai_review_assistant.py`

**Acceptance evidence:** Mocked AI integration tests.

**Status:** Optional integration implemented; live model effectiveness has not been validated.

### FR-13 — Graceful AI Unavailability

**Requirement:** The core review workflow shall remain usable when the optional AI feature is disabled or unavailable.

**Implementation:** AI assistant and review workbench integration.

**Acceptance evidence:** AI-disabled and missing-configuration tests.

**Status:** Implemented and tested.

## 3. Nonfunctional Requirements

### NFR-01 — Explainability

The system shall use defined comparison rules and present understandable classifications.

**Status:** Implemented within the supported structured-data scope.

### NFR-02 — Traceability

The system shall preserve source references so reviewers can locate the original evidence.

**Status:** Implemented.

### NFR-03 — Testability

Core components shall support automated testing using Python's `unittest` framework.

**Status:** Implemented.

### NFR-04 — Maintainability

The implementation shall separate document processing, discrepancy detection, human review, persistence, reporting, and optional AI responsibilities into modules.

**Status:** Implemented.

### NFR-05 — Reproducibility

The repository shall document how to run the prototype and automated tests.

**Status:** Implemented.

### NFR-06 — Human Authority

The system shall require human decisions for flagged discrepancies rather than automatically selecting a correct source.

**Status:** Implemented.

### NFR-07 — Privacy Boundaries

The academic demonstration shall use synthetic information rather than confidential client records.

**Stakeholder rationale:** Confidentiality is an important concern in legal workflows.

**Status:** Satisfied for the documented demonstration.

**Limitation:** Production-grade privacy controls are not implemented.

### NFR-08 — Reliability

The prototype shall handle representative invalid inputs and exception conditions without silently treating unresolved discrepancies as confirmed facts.

**Status:** Implemented for tested scenarios.

### NFR-09 — Security

The project shall avoid committing API credentials and shall document security limitations.

**Status:** Documented for the prototype.

**Limitation:** Authentication, encryption, access control, and production security controls remain out of scope.

## 4. Stakeholder-to-Requirement Traceability

| Stakeholder Finding | Related Requirements | Design Response |
|---|---|---|
| Case documents may contain conflicting information | FR-04, FR-05 | Detect and classify discrepancies |
| Information may be missing or uncertain | FR-05, FR-06 | Flag incomplete or uncertain fields |
| Reviewers need to inspect original evidence | FR-03, NFR-02 | Preserve filenames and line numbers |
| Professionals must retain decision authority | FR-07, NFR-06 | Human review workflow |
| Review decisions should be explainable | FR-08, FR-09 | Require explanations and record decisions |
| Accuracy and false positives are concerns | NFR-01, NFR-08 | Defined rules and explicit human verification |
| Confidentiality is important | NFR-07, NFR-09 | Synthetic demonstration data and documented boundaries |
| AI should not replace legal judgment | FR-12, FR-13 | Optional assistance with human authority |
| Real documents often use PDF or Word formats | Future requirement | Document ingestion expansion |
| Some discrepancies deserve greater attention | Future requirement | Discrepancy prioritization |

The interview supports the relevance of these design decisions. It does not independently verify their implementation or effectiveness.

## 5. Implementation and Validation Traceability

| Requirement | Primary Component | Validation |
|---|---|---|
| FR-01 | `document_reader.py` | Document reader tests |
| FR-02 | `document_reader.py` | Extraction tests |
| FR-03 | Document reader and reporting modules | Source traceability tests |
| FR-04 | `conflict_detector.py` | Conflict detection tests |
| FR-05 | `conflict_detector.py` | Classification tests |
| FR-06 | `review_report.py` | Review report tests |
| FR-07 | `human_review.py`, `review_workbench.py` | Human review and workbench tests |
| FR-08 | `human_review.py` | Reviewer input validation tests |
| FR-09 | `review_storage.py` | Review storage tests |
| FR-10 | `report_exporter.py` | Report exporter tests |
| FR-11 | `main.py` | Interactive end-to-end demonstration |
| FR-12 | `ai_review_assistant.py` | Mocked AI integration tests |
| FR-13 | AI assistant and workbench | AI-disabled and missing-configuration tests |

The validation descriptions refer to the documented test suite and demonstration, not to a production deployment.

## 6. Validation Results

The documented automated test suite was executed using:

```bash
python3 -m unittest discover -s tests -v
```

Recorded result:

```text
Ran 45 tests

OK
```

**Documented results:**

- Total tests: 45
- Passed: 45
- Failures: 0
- Errors: 0

The suite covers document processing, discrepancy detection, source traceability, human review, persistence, exporting, and optional AI integration.

AI integration tests used mocked responses.

No live AI effectiveness testing, real-client-data testing, or law-office deployment validation is claimed.

These results describe the recorded test run and should be rechecked before final submission.

## 7. End-to-End Demonstration

The prototype processed two synthetic case documents:

- `data/intake_form.txt`
- `data/incident_report.txt`

Six fields were compared.

Three fields were consistent, and three required review.

| Field | Classification | Observed Values |
|---|---|---|
| Incident Date | CONFLICT | May 12, 2026 / May 14, 2026 |
| Injury Description | MISSING INFORMATION | Empty / Back pain |
| Incident Time | UNCERTAIN | Unknown / 3:30 PM |

A human reviewer recorded three `NEEDS FOLLOW-UP` decisions with explanations.

The application saved review history and exported a JSON report.

This demonstrates the intended end-to-end workflow on synthetic inputs.

It does not establish accuracy across arbitrary legal documents.

## 8. Out-of-Scope Capabilities

The following capabilities are not implemented:

- PDF and Word document ingestion
- OCR for scanned documents
- Unstructured document extraction
- Graphical user interface
- Authentication and role-based access control
- Secure database-backed storage
- Production deployment
- Real client-data processing
- Independent factual verification
- Automatic legal conclusions
- Real-world law-office validation

These limitations define the boundaries of the current prototype.

## 9. Future Requirements

### FUT-01 — PDF and Word Support

Support extraction from common legal document formats.

**Source:** Stakeholder interview.

### FUT-02 — Discrepancy Prioritization

Allow reviewers to prioritize flagged information by defined importance criteria.

**Source:** Stakeholder interview.

### FUT-03 — Secure Case Management

Introduce appropriate authentication, access controls, protected storage, and case separation.

**Source:** Stakeholder confidentiality concerns and identified production limitations.

### FUT-04 — Improved Document Extraction

Support less-structured documents and evaluate extraction errors.

**Source:** Current input-format limitations.

### FUT-05 — Graphical Review Interface

Provide an accessible interface for reviewing documents, discrepancies, and decisions.

**Source:** Future usability and workflow evaluation needs.

### FUT-06 — Expanded Validation

Evaluate additional synthetic datasets, representative failure cases, and reviewer usability.

**Source:** Current testing limitations.

### FUT-07 — Controlled AI Evaluation

Evaluate AI-generated follow-up suggestions using approved test data, defined quality criteria, and appropriate safeguards.

**Source:** Current mocked-testing limitation.

These are proposed improvements, not completed features.

## 10. Acceptance and Completion Summary

The prototype demonstrates a bounded workflow that:

1. Reads structured text documents.
2. Extracts labeled information and source references.
3. Compares corresponding fields.
4. Classifies discrepancies.
5. Presents findings for human review.
6. Validates and records reviewer decisions.
7. Exports a structured report.
8. Continues to operate without optional AI assistance.

The documented demonstration and automated tests provide evidence for this implemented scope.

The stakeholder interview supports the relevance of the problem and several design priorities, but it does not constitute a formal acceptance test of the software.

## 11. Requirements Conclusion

SourceVerify implements a focused discrepancy-review workflow using deterministic classification, source traceability, human oversight, and JSON reporting.

The documented prototype completed an end-to-end demonstration using synthetic data and recorded 45 passing automated tests.

The December 2, 2026 stakeholder interview adds primary evidence supporting the problem and the importance of accuracy, confidentiality, and human authority.

Further validation, security controls, and document-processing capabilities would be necessary before considering real-world legal deployment.
