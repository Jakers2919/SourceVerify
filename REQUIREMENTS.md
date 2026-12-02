
# SourceVerify — Software Requirements

## 1. Project Purpose

SourceVerify is a Python-based prototype designed to help law-office intake staff identify inconsistent, missing, and uncertain information across structured case documents.

The system supports human review rather than automatically determining which information is correct.

## 2. Problem Statement

Case intake information may be recorded differently across multiple documents.

For example, an intake form may list an incident date of May 12, 2026, while an incident report lists May 14, 2026.

Without a structured comparison process, staff may overlook inconsistencies or spend additional time locating their sources.

SourceVerify demonstrates a workflow for identifying and reviewing these discrepancies.

## 3. Intended Users

### Primary User: Intake Specialist

The intake specialist reviews flagged information, examines source evidence, and records decisions.

### Secondary User: Supervising Attorney

A supervising attorney may use the exported report to understand unresolved discrepancies and review recorded decisions.

The current prototype does not implement separate user roles or permissions.

## 4. Functional Requirements

| ID | Requirement | Implementation | Verification |
|---|---|---|---|
| FR-01 | Read structured text documents | document_reader.py | test_document_reader.py |
| FR-02 | Extract labeled field-value pairs | document_reader.py | test_document_reader.py |
| FR-03 | Preserve source filenames and line numbers | document_reader.py | test_source_traceability.py |
| FR-04 | Detect conflicting values | conflict_detector.py | test_conflict_detector.py |
| FR-05 | Identify missing and uncertain values | conflict_detector.py | test_conflict_detector.py |
| FR-06 | Classify consistent and single-source fields | conflict_detector.py | test_conflict_detector.py |
| FR-07 | Generate a structured review report | review_report.py | test_review_report.py |
| FR-08 | Display flagged evidence to a reviewer | review_workbench.py | Manual demonstration |
| FR-09 | Record human review decisions | human_review.py | test_human_review.py |
| FR-10 | Require reviewer identity and explanation | human_review.py | test_human_review.py |
| FR-11 | Save and load review history | review_storage.py | test_review_storage.py |
| FR-12 | Export analysis and review decisions to JSON | report_exporter.py | test_report_exporter.py |
| FR-13 | Preserve evidence line numbers in exported reports | report_exporter.py | test_source_traceability.py |

## 5. Nonfunctional Requirements

### NFR-01: Explainability

The system shall use documented deterministic rules for classifying extracted facts.

### NFR-02: Traceability

Each extracted fact shall retain its source document name and original line number.

### NFR-03: Testability

Core processing components shall be independently testable using Python's unittest framework.

### NFR-04: Data Integrity

The system shall preserve original candidate values rather than silently replacing conflicting information.

### NFR-05: Human Oversight

The system shall require an explicit human decision before a flagged value is considered approved.

### NFR-06: Portability

The prototype shall run with Python 3.10 or newer without third-party dependencies.

## 6. Example Acceptance Scenario

Given:

- An intake form containing "Incident Date: May 12, 2026"
- An incident report containing "Incident Date: May 14, 2026"

When:

- SourceVerify reads and analyzes both documents

Then:

1. The incident date is classified as CONFLICT.
2. Both candidate values are retained.
3. Each value is associated with its source document and line number.
4. The discrepancy appears in the human review workbench.
5. A reviewer can record a decision and explanation.
6. The final JSON report includes the evidence and recorded decision.

## 7. Verification Evidence

The prototype has successfully demonstrated:

- Six analyzed fields
- Three fields requiring human review
- Three consistent fields
- Three recorded review decisions
- Source-document and line-number traceability
- Successful JSON report generation
- 38 passing automated tests

These results are based on synthetic demonstration documents.

## 8. Scope and Constraints

### Included

- Structured text ingestion
- Rule-based comparison
- Human review
- JSON persistence
- Source traceability
- Automated testing

### Excluded

- Real client documents
- PDF and Word document parsing
- AI-based extraction or interpretation
- User authentication
- Secure production storage
- Automatic legal determinations

## 9. Future Requirements

Potential future enhancements include:

- Support for additional document formats
- Secure user authentication
- Database-backed case records
- Role-based reviewer permissions
- A graphical user interface
- Larger-scale evaluation using synthetic cases

These are proposed enhancements, not implemented features.
