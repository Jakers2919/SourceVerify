
# SourceVerify — Software Requirements Specification

## 1. Introduction

### 1.1 Purpose

This document defines the functional and nonfunctional requirements for SourceVerify, a Python-based prototype for detecting and reviewing inconsistencies across structured legal intake documents.

It also describes the implemented scope, validation approach, and known limitations.

### 1.2 Problem Statement

Legal intake workflows may involve multiple documents containing information about the same incident.

When corresponding details disagree, are missing, or remain uncertain, reviewers must identify the discrepancy and determine what additional verification is required.

SourceVerify demonstrates a structured method for identifying these conditions while preserving the original evidence and maintaining human oversight.

### 1.3 Intended Stakeholders

The intended stakeholders include:

- Legal intake specialists
- Paralegals
- Attorneys reviewing case information
- Law-office administrators responsible for intake quality

These are proposed stakeholder groups.

No direct stakeholder interviews, law-office pilots, or production evaluations were completed.

### 1.4 Project Scope

The implemented prototype supports:

- Structured text document ingestion
- Labeled field extraction
- Deterministic field comparison
- Discrepancy classification
- Source filename and line-number traceability
- Interactive human review
- Review decision validation
- Local review history
- JSON report generation
- Optional AI-assisted follow-up suggestions

The prototype uses synthetic data.

It is not intended for production legal use.

## 2. Functional Requirements

### FR-01 — Document Ingestion

**Requirement:** The system shall read structured UTF-8 text documents containing labeled case information.

**Implementation:** `src/document_reader.py`

**Status:** Implemented

### FR-02 — Field Extraction

**Requirement:** The system shall extract labeled field-value pairs from supported documents.

**Implementation:** `src/document_reader.py`

**Status:** Implemented

### FR-03 — Source Traceability

**Requirement:** The system shall preserve the original source filename and line number for extracted information.

**Implementation:** Document reading, discrepancy detection, and reporting components

**Status:** Implemented

### FR-04 — Discrepancy Detection

**Requirement:** The system shall compare corresponding fields across documents and identify differences requiring attention.

**Implementation:** `src/conflict_detector.py`

**Status:** Implemented

### FR-05 — Discrepancy Classification

**Requirement:** The system shall classify comparison results using defined categories.

Supported classifications:

- CONFLICT
- MISSING INFORMATION
- UNCERTAIN
- CONSISTENT
- SINGLE SOURCE

**Implementation:** `src/conflict_detector.py`

**Status:** Implemented

### FR-06 — Review Report Generation

**Requirement:** The system shall organize comparison results and identify fields requiring human review.

**Implementation:** `src/review_report.py`

**Status:** Implemented

### FR-07 — Human Review

**Requirement:** The system shall allow a human reviewer to examine flagged information and record a decision.

Supported decisions:

- APPROVED
- NEEDS FOLLOW-UP
- REJECTED

**Implementation:** `src/human_review.py` and `src/review_workbench.py`

**Status:** Implemented

### FR-08 — Review Input Validation

**Requirement:** The system shall require a reviewer name and explanation for recorded decisions.

An APPROVED decision shall also require an approved value.

**Implementation:** `src/human_review.py`

**Status:** Implemented

### FR-09 — Review History

**Requirement:** The system shall store completed review records in a local JSON file.

**Implementation:** `src/review_storage.py`

**Status:** Implemented

### FR-10 — JSON Report Export

**Requirement:** The system shall export a structured report containing comparison results, source evidence, and human review information.

**Implementation:** `src/report_exporter.py`

**Status:** Implemented

### FR-11 — Command-Line Execution

**Requirement:** The system shall provide a reproducible command-line workflow for running the demonstration.

**Implementation:** `src/main.py`

**Status:** Implemented

Execution command:

```bash
python3 -m src.main
```

### FR-12 — Optional AI Follow-Up Suggestions

**Requirement:** When explicitly enabled and correctly configured, the system shall support AI-generated follow-up suggestions for flagged information.

The assistant shall not automatically resolve discrepancies or replace human decisions.

**Implementation:** `src/ai_review_assistant.py`

**Status:** Implemented as an optional integration; tested using mocked responses rather than live API calls.

### FR-13 — Graceful AI Unavailability

**Requirement:** The core review workflow shall remain usable when the optional AI feature is disabled or unavailable.

**Implementation:** AI assistant and review workbench integration

**Status:** Implemented and tested

## 3. Nonfunctional Requirements

### NFR-01 — Explainability

The system shall use defined comparison rules and provide understandable discrepancy classifications.

**Status:** Implemented within the supported structured-data scope

### NFR-02 — Traceability

The system shall preserve source references so reviewers can locate original evidence.

**Status:** Implemented

### NFR-03 — Testability

Core components shall support automated testing using Python's unittest framework.

**Status:** Implemented

### NFR-04 — Maintainability

The implementation shall separate major responsibilities into modules.

**Status:** Implemented

### NFR-05 — Reproducibility

The repository shall provide instructions for running the prototype and automated tests.

**Status:** Implemented

### NFR-06 — Human Authority

The system shall require human decisions for flagged discrepancies rather than automatically selecting a correct source.

**Status:** Implemented

### NFR-07 — Privacy Boundaries

The academic demonstration shall use synthetic information rather than confidential client records.

**Status:** Satisfied for the documented demonstration

Production-grade privacy controls are not implemented.

### NFR-08 — Reliability

The prototype shall handle representative invalid inputs and exception conditions without silently treating unresolved discrepancies as confirmed facts.

**Status:** Implemented for tested scenarios

### NFR-09 — Security

The project shall avoid committing API credentials and shall document security limitations.

**Status:** Documented for the prototype

Authentication, encryption, and production security controls remain out of scope.

## 4. Requirements Traceability Matrix

| Requirement | Primary Component | Validation |
|---|---|---|
| FR-01 | document_reader.py | Document reader tests |
| FR-02 | document_reader.py | Extraction tests |
| FR-03 | Document reader and reporting modules | Source traceability tests |
| FR-04 | conflict_detector.py | Conflict detection tests |
| FR-05 | conflict_detector.py | Classification tests |
| FR-06 | review_report.py | Review report tests |
| FR-07 | human_review.py, review_workbench.py | Human review and workbench tests |
| FR-08 | human_review.py | Reviewer input validation tests |
| FR-09 | review_storage.py | Review storage tests |
| FR-10 | report_exporter.py | Report exporter tests |
| FR-11 | main.py | Interactive end-to-end demonstration |
| FR-12 | ai_review_assistant.py | Mocked AI integration tests |
| FR-13 | AI assistant and workbench | AI-disabled and missing-configuration tests |

This matrix links the implemented functionality to the supporting validation activities.

## 5. Validation Results

The final automated test suite was executed using:

```bash
python3 -m unittest discover -s tests -v
```

The observed result was:

```text
Ran 45 tests

OK
```

- Total tests: 45
- Passed: 45
- Failures: 0
- Errors: 0

The test suite covers document processing, discrepancy detection, source traceability, human review, persistence, exporting, and optional AI integration.

AI integration tests used mocked responses.

No live API testing or real-law-office validation is claimed.

## 6. End-to-End Demonstration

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

The reviewer recorded three NEEDS FOLLOW-UP decisions with explanations.

The application saved review history and exported a JSON report.

## 7. Out-of-Scope Requirements

The following capabilities were not implemented:

- PDF and Word document ingestion
- OCR for scanned documents
- Unstructured document extraction
- A graphical user interface
- Authentication and role-based access control
- Secure database-backed storage
- Production deployment
- Real client-data processing
- Independent factual verification
- Automatic legal conclusions
- Real-world law-office validation

These limitations define the boundaries of the current prototype.

## 8. Future Requirements

Potential future requirements include:

- Support for additional document formats
- Secure case management
- Improved extraction from unstructured documents
- A graphical reviewer interface
- Role-based access permissions
- Database-backed persistence
- Stronger audit logging
- Stakeholder usability evaluation
- Expanded testing datasets
- Live AI evaluation with appropriate safeguards

These are proposed improvements, not completed features.

## 9. Requirements Conclusion

SourceVerify implements a focused document discrepancy review workflow with source traceability, deterministic classification, human review, and JSON reporting.

The final prototype demonstrates its core requirements using synthetic data and 45 passing automated tests.

Its current scope is appropriate for an academic proof of concept, while real-world deployment would require additional stakeholder validation, security controls, and document-processing capabilities.
